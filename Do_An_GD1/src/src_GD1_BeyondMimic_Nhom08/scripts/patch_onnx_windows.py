#!/usr/bin/env python3
"""
patch_onnx_windows.py — Nhóm 08 (15DHTH07, HUIT) — Đề tài HR-13: BeyondMimic (Unitree G1)

Tự động vá lỗi IndexError: list index out of range khi xuất tệp ONNX trên Windows 11
trong tệp `source/whole_body_tracking/whole_body_tracking/utils/my_on_policy_runner.py`
(tại cả 2 vị trí: dòng 18 và dòng 36).

Nguyên nhân:
    Mã nguồn gốc tách chuỗi đường dẫn bằng `policy_path.split("/")[-2]`, trong khi
    Windows sử dụng dấu gạch chéo ngược `\`, khiến danh sách chỉ còn 1 phần tử.

Cách sử dụng:
    python scripts/patch_onnx_windows.py --repo E:\beyondmimic\whole_body_tracking
    python scripts/patch_onnx_windows.py --repo E:\beyondmimic\whole_body_tracking --verify
    python scripts/patch_onnx_windows.py --repo E:\beyondmimic\whole_body_tracking --restore
"""

import argparse
import shutil
import sys
from pathlib import Path

TARGET_REL_PATH = Path("source") / "whole_body_tracking" / "whole_body_tracking" / "utils" / "my_on_policy_runner.py"
OLD_EXPR = 'policy_path.split("/")[-2]'
NEW_EXPR = 'policy_path.replace("\\", "/").split("/")[-2]'


def patch_file(target: Path, verify_only: bool = False, restore: bool = False) -> int:
    if not target.exists():
        print(f"[ERROR] Không tìm thấy tệp mục tiêu: {target}")
        return 1

    backup = target.with_suffix(target.suffix + ".bak")

    if restore:
        if not backup.exists():
            print(f"[ERROR] Không tìm thấy bản sao lưu: {backup}")
            return 1
        shutil.copy2(backup, target)
        print(f"[OK] Đã khôi phục bản gốc từ {backup}")
        return 0

    content = target.read_text(encoding="utf-8")
    old_count = content.count(OLD_EXPR)
    new_count = content.count(NEW_EXPR)

    print(f"[INFO] Kiểm tra tệp: {target}")
    print(f"       - Số vị trí chưa vá ({OLD_EXPR}): {old_count}")
    print(f"       - Số vị trí đã vá   ({NEW_EXPR}): {new_count}")

    if verify_only:
        for lineno, line in enumerate(content.splitlines(), start=1):
            if "policy_path" in line:
                print(f"       Dòng {lineno:>3}: {line.strip()}")
        return 0 if (old_count == 0 and new_count >= 2) else 2

    if old_count == 0:
        if new_count >= 2:
            print("[OK] Tệp đã được vá đầy đủ trước đó (không cần sửa thêm).")
            return 0
        print("[WARN] Không tìm thấy biểu thức gốc để vá; vui lòng kiểm tra thủ công.")
        return 2

    if not backup.exists():
        shutil.copy2(target, backup)
        print(f"[OK] Đã tạo bản sao lưu tại: {backup}")

    patched = content.replace(OLD_EXPR, NEW_EXPR)
    target.write_text(patched, encoding="utf-8")

    # Verify again
    check_text = target.read_text(encoding="utf-8")
    rem_old = check_text.count(OLD_EXPR)
    now_new = check_text.count(NEW_EXPR)
    print(f"[OK] Đã vá xong! Còn lại chưa vá: {rem_old} | Đã vá thành công: {now_new}")
    for lineno, line in enumerate(check_text.splitlines(), start=1):
        if "policy_path" in line:
            print(f"     Dòng {lineno:>3}: {line.strip()}")
    return 0 if rem_old == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Vá lỗi xuất ONNX trên Windows trong my_on_policy_runner.py (BeyondMimic)."
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(r"E:\beyondmimic\whole_body_tracking"),
        help="Đường dẫn thư mục gốc của kho whole_body_tracking.",
    )
    parser.add_argument("--verify", action="store_true", help="Chỉ kiểm tra trạng thái vá, không ghi tệp.")
    parser.add_argument("--restore", action="store_true", help="Khôi phục tệp gốc từ bản .bak.")
    args = parser.parse_args()

    target = args.repo / TARGET_REL_PATH
    return patch_file(target, verify_only=args.verify, restore=args.restore)


if __name__ == "__main__":
    sys.exit(main())
