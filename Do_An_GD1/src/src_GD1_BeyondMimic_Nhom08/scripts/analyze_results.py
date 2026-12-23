#!/usr/bin/env python3
"""
analyze_results.py — Nhóm 08 (15DHTH07, HUIT) — Đề tài HR-13: BeyondMimic (Unitree G1)

Phân tích định lượng kết quả thực nghiệm giữa Smoke Test (vòng 49/50, Run rgv9doln)
và Huấn luyện chính thức (vòng 999/1000, Run 5y3zsgn0):
  - Đọc số liệu từ configs/experiment_config_nhom08.json
  - Tính toán mức cải thiện tương đối (%) hoặc hệ số tăng (x)
  - Xuất bảng CSV tổng hợp (`outputs/results_comparison_50_vs_1000.csv`)
  - Vẽ biểu đồ so sánh 4 biểu đồ con (`outputs/chart_comparison_beyondmimic.png`)
"""

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def compute_change(v50: float, v1000: float, direction: str) -> str:
    if v50 == 0:
        return f"+{v1000:.2f} (từ 0)"
    if direction == "higher":
        if v50 < 0 < v1000:
            return f"Âm → Dương (+{v1000 - v50:.2f})"
        ratio = v1000 / v50
        return f"Tăng {ratio:.1f}x"
    pct = (v1000 - v50) / abs(v50) * 100.0
    sign = "+" if pct > 0 else ""
    return f"{sign}{pct:.1f}%"


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    cfg_path = root / "configs" / "experiment_config_nhom08.json"
    out_dir = root / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    metrics = data["comparison_metrics"]

    # 1. Xuất bảng CSV tổng hợp
    csv_path = out_dir / "results_comparison_50_vs_1000.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Chi_so", "Vong_49_50_SmokeTest", "Vong_999_1000_Walk1_1000", "Xu_huong_tot", "Bien_dong"])
        for m in metrics:
            chg = compute_change(m["iter_49"], m["iter_999"], m["better"])
            writer.writerow([m["name"], m["iter_49"], m["iter_999"], m["better"], chg])

    print(f"[OK] Đã xuất bảng tổng hợp CSV: {csv_path}")

    # 2. Vẽ biểu đồ so sánh định lượng
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, axes = plt.subplots(2, 2, figsize=(10.5, 6.6), dpi=220)
    fig.patch.set_facecolor("white")
    fig.suptitle(
        "So sánh định lượng BeyondMimic (Unitree G1): Vòng 49/50 vs. Vòng 999/1000 (Run 5y3zsgn0)",
        fontsize=12, fontweight="bold", color="#0F2544", y=0.97
    )

    m_map = {m["key"]: m for m in metrics}
    labels = ["Smoke Test\n(Vòng 49/50)", "walk1_1000\n(Vòng 999/1000)"]
    navy, teal, slate, amber, green = "#0F2544", "#2563EB", "#94A3B8", "#D97706", "#0D9488"

    # (1) Mean Reward
    ax = axes[0, 0]
    vals = [m_map["mean_reward"]["iter_49"], m_map["mean_reward"]["iter_999"]]
    bars = ax.bar(labels, vals, color=[slate, navy], width=0.46)
    ax.axhline(0, color="#64748B", linewidth=0.8)
    ax.set_title("Mean Reward (Cao hơn là tốt hơn)", fontsize=10.5, fontweight="bold")
    ax.set_ylim(-2.0, 14.0)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width()/2, v + (0.35 if v >= 0 else -0.35),
                f"{v:+.2f}", ha="center", va=("bottom" if v >= 0 else "top"), fontweight="bold")

    # (2) Mean Episode Length
    ax = axes[0, 1]
    vals = [m_map["mean_ep_len"]["iter_49"], m_map["mean_ep_len"]["iter_999"]]
    bars = ax.bar(labels, vals, color=[slate, green], width=0.46)
    ax.set_title("Mean Episode Length - bước (Cao hơn là tốt hơn)", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, 410)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width()/2, v + 10, f"{v:.2f}", ha="center", va="bottom", fontweight="bold")

    # (3) Errors & Early Termination
    ax = axes[1, 0]
    err_keys = ["err_joint_vel", "err_anchor_ang_vel", "err_body_ang_vel", "term_ee_body_pos"]
    err_lbls = ["Joint Vel\nError", "Anchor Ang\nVel Error", "Body Ang\nVel Error", "EE Pos\nTerm. (/10)"]
    e50 = [m_map[k]["iter_49"] / (10.0 if k == "term_ee_body_pos" else 1.0) for k in err_keys]
    e1000 = [m_map[k]["iter_999"] / (10.0 if k == "term_ee_body_pos" else 1.0) for k in err_keys]
    x = np.arange(len(err_lbls))
    w = 0.35
    ax.bar(x - w/2, e50, width=w, label="Vòng 49/50", color=slate)
    b2 = ax.bar(x + w/2, e1000, width=w, label="Vòng 999/1000", color=amber)
    ax.set_xticks(x)
    ax.set_xticklabels(err_lbls, fontsize=8.5)
    ax.set_title("Giảm sai số & chấm dứt sớm (Thấp hơn là tốt hơn)", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, 32)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=False, fontsize=8.5)
    for b in b2:
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.6, f"{b.get_height():.1f}",
                ha="center", va="bottom", fontsize=8, fontweight="bold", color="#92400E")

    # (4) Episode Reward Components
    ax = axes[1, 1]
    rw_keys = ["rw_anchor_pos", "rw_anchor_ori", "rw_body_pos", "rw_body_ori", "rw_body_lin_vel", "rw_body_ang_vel"]
    rw_lbls = ["Anchor\nPos", "Anchor\nOri", "Body\nPos", "Body\nOri", "Body\nLinVel", "Body\nAngVel"]
    r50 = [m_map[k]["iter_49"] for k in rw_keys]
    r1000 = [m_map[k]["iter_999"] for k in rw_keys]
    x2 = np.arange(len(rw_lbls))
    ax.bar(x2 - w/2, r50, width=w, label="Vòng 49/50", color=slate)
    b2 = ax.bar(x2 + w/2, r1000, width=w, label="Vòng 999/1000", color=teal)
    ax.set_xticks(x2)
    ax.set_xticklabels(rw_lbls, fontsize=8.2)
    ax.set_title("Tăng trưởng các thành phần Episode Reward", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, 0.72)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=False, fontsize=8.5)
    for b in b2:
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.015, f"{b.get_height():.2f}",
                ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#1E3A8A")

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    chart_path = out_dir / "chart_comparison_beyondmimic.png"
    plt.savefig(chart_path, dpi=220)
    plt.close()
    print(f"[OK] Đã xuất biểu đồ so sánh: {chart_path}")


if __name__ == "__main__":
    main()
