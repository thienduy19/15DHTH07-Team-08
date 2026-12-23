#!/usr/bin/env python3
"""
run_play_windows.py — Nhóm 08 (15DHTH07, HUIT) — Đề tài HR-13: BeyondMimic (Unitree G1)

Wrapper khởi chạy `scripts/rsl_rl/play.py` ổn định trên Windows 11 + NVIDIA RTX 4060:
  1. Nạp trước `h5py` để tránh xung đột DLL (mã 0xc0000139) với omni.sensors.nv.common.
  2. Gán module giả cho `osqp` để né lỗi Windows fatal exception: access violation từ
     extension `isaacsim.robot.wheeled_robots` (không dùng cho robot 2 chân Unitree G1).
  3. Chèn `scripts/rsl_rl` vào `sys.path` để tránh lỗi `ModuleNotFoundError: cli_args`.
  4. Tự động truyền `--kit_args=--/app/vulkan=false` ép backend đồ họa DirectX 12.

Ví dụ chạy bằng W&B Run 5y3zsgn0 (chính thức 1.000 vòng):
    python scripts/run_play_windows.py --repo E:\beyondmimic\whole_body_tracking

Ví dụ chạy bằng checkpoint cục bộ (model_999.pt):
    python scripts/run_play_windows.py --repo E:\beyondmimic\whole_body_tracking ^
        --local --load_run 2026-12-22_22-28-55_walk1_1000 --checkpoint model_999.pt
"""

import argparse
import os
import runpy
import sys
import types
from pathlib import Path

DEFAULT_WANDB_PATH = "daovothienduy19-i-h-c-c-ng-th-ng/beyondmimic_g1/5y3zsgn0"


def build_play_argv(args: argparse.Namespace, play_script: Path) -> list[str]:
    argv = [
        str(play_script),
        f"--task={args.task}",
        f"--num_envs={args.num_envs}",
        "--kit_args=--/app/vulkan=false",
    ]
    if args.local:
        argv.extend([
            f"--load_run={args.load_run}",
            f"--checkpoint={args.checkpoint}",
        ])
    else:
        argv.append(f"--wandb_path={args.wandb_path}")

    if args.headless:
        argv.append("--headless")
    if args.video:
        argv.extend([
            "--video",
            f"--video_length={args.video_length}",
            "--enable_cameras",
        ])
    return argv


def main() -> int:
    parser = argparse.ArgumentParser(description="Chạy play.py (BeyondMimic Unitree G1) an toàn trên Windows 11.")
    parser.add_argument("--repo", type=Path, default=Path(r"E:\beyondmimic\whole_body_tracking"),
                        help="Thư mục gốc whole_body_tracking.")
    parser.add_argument("--task", default="Tracking-Flat-G1-v0", help="Tên tác vụ Isaac Lab.")
    parser.add_argument("--num_envs", type=int, default=2, help="Số môi trường song song khi demo.")
    parser.add_argument("--wandb_path", default=DEFAULT_WANDB_PATH, help="Đường dẫn W&B run (entity/project/run_id).")
    parser.add_argument("--local", action="store_true", help="Dùng checkpoint cục bộ thay vì tải từ W&B.")
    parser.add_argument("--load_run", default="2026-12-22_22-28-55_walk1_1000", help="Tên thư mục run cục bộ.")
    parser.add_argument("--checkpoint", default="model_999.pt", help="Tên tệp checkpoint cục bộ.")
    parser.add_argument("--headless", action="store_true", help="Chạy không mở cửa sổ GUI.")
    parser.add_argument("--video", action="store_true", help="Bật ghi video tự động từ Isaac Lab.")
    parser.add_argument("--video_length", type=int, default=300, help="Độ dài video tính theo bước.")
    parser.add_argument("--dry_run", action="store_true", help="Chỉ in cấu hình và lệnh thực thi, không chạy.")
    args = parser.parse_args()

    repo_dir = args.repo.resolve()
    rsl_rl_dir = repo_dir / "scripts" / "rsl_rl"
    play_script = rsl_rl_dir / "play.py"

    play_argv = build_play_argv(args, play_script)

    if args.dry_run:
        print("[DRY-RUN] Working dir :", repo_dir)
        print("[DRY-RUN] sys.path[0] :", rsl_rl_dir)
        print("[DRY-RUN] sys.argv    :", play_argv)
        return 0

    if not play_script.exists():
        print(f"[ERROR] Không tìm thấy {play_script}. Vui lòng kiểm tra lại --repo.")
        return 1

    # 1. Preload h5py để tránh xung đột hdf5_hl.dll với Isaac Sim 4.5
    try:
        import h5py  # noqa: F401
    except ImportError:
        print("[WARN] Không tìm thấy h5py trong môi trường hiện tại; tiếp tục chạy.")

    # 2. Vô hiệu hóa osqp nhằm vượt lỗi Access Violation của extension wheeled_robots
    sys.modules["osqp"] = types.ModuleType("osqp")

    # 3. Thêm scripts/rsl_rl vào sys.path để nạp được cli_args.py
    os.chdir(repo_dir)
    sys.path.insert(0, str(rsl_rl_dir))
    sys.argv = play_argv

    print("[INFO] Khởi chạy BeyondMimic play.py với cấu hình Windows D3D12...")
    print("       Lệnh:", " ".join(play_argv))
    runpy.run_path(str(play_script), run_name="__main__")
    return 0


if __name__ == "__main__":
    sys.exit(main())
