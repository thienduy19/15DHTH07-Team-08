# Mã nguồn Giai đoạn 1 — Nhóm 08 (15DHTH07) — HR-13: BeyondMimic (Unitree G1)

Thư mục này chứa toàn bộ **script tự động hóa, bản vá tương thích Windows 11, kịch bản thực thi đường ống, mã phân tích định lượng và tệp cấu hình thực nghiệm** do Nhóm 08 xây dựng cho Đồ án Học Máy (010110103612) — Đề tài **HR-13: BeyondMimic** trên robot hình người **Unitree G1**.

## Cấu trúc thư mục

```text
src_GD1_BeyondMimic_Nhom08/
├── README.md                                  # Tài liệu hướng dẫn kỹ thuật
├── scripts/
│   ├── patch_onnx_windows.py                  # Tự động vá lỗi IndexError dòng 18 & 36 (my_on_policy_runner.py)
│   ├── run_play_windows.py                    # Wrapper khởi chạy play.py (preload h5py, mock osqp, D3D12)
│   ├── analyze_results.py                     # Đọc log, xuất bảng CSV & vẽ biểu đồ so sánh 49/50 vs 999/1000
│   └── export_codebase_for_git.bat            # Robocopy mã nguồn whole_body_tracking sạch để đẩy lên GitHub
├── batch/
│   ├── 01_convert_and_replay.bat              # Chạy csv_to_npz.py (30->50 FPS) & replay_npz.py
│   ├── 02_smoke_test_50.bat                   # Chạy Smoke Test 50 vòng (rgv9doln)
│   ├── 03_train_walk1_1000.bat                # Chạy huấn luyện chính thức 1.000 vòng (5y3zsgn0)
│   └── 04_play_demo_5y3zsgn0.bat              # Chạy GUI Demo từ W&B Run 5y3zsgn0
├── configs/
│   └── experiment_config_nhom08.json          # Thông số phần cứng, siêu tham số, W&B IDs & 18 chỉ số kết quả
├── patches/
│   └── my_on_policy_runner_windows.diff       # Bản vá unified diff cho my_on_policy_runner.py
└── outputs/
    ├── results_comparison_50_vs_1000.csv      # Bảng số liệu đối chiếu xuất từ analyze_results.py
    └── chart_comparison_beyondmimic.png       # Biểu đồ định lượng xuất từ analyze_results.py
```

## Hướng dẫn chạy lại trên Windows 11 + RTX 4060

1. **Áp dụng bản vá xuất ONNX (chạy 1 lần):**
   ```cmd
   conda activate E:\beyondmimic\env
   python scripts/patch_onnx_windows.py --repo E:\beyondmimic\whole_body_tracking
   ```
2. **Chạy huấn luyện 1.000 vòng:** Chạy `batch/03_train_walk1_1000.bat`
3. **Chạy kiểm thử GUI (`play.py`):** Chạy `batch/04_play_demo_5y3zsgn0.bat` (hoặc chạy cục bộ bằng `python scripts/run_play_windows.py --local`)
4. **Tái tạo bảng CSV & biểu đồ định lượng:**
   ```cmd
   python scripts/analyze_results.py
   ```
5. **Đóng gói kèm kho mã nguồn gốc `whole_body_tracking` lên GitHub:**
   Chạy `scripts/export_codebase_for_git.bat` để sao chép sạch toàn bộ tệp Python/URDF/cấu hình từ `E:\beyondmimic\whole_body_tracking` (tự động loại bỏ `.git`, `logs`, `wandb`, `*.pt`, `*.mp4` để tránh lỗi >100 MB của GitHub).

## Ghi nhận nguồn gốc mã nguồn
* Khung huấn luyện lõi `whole_body_tracking` dựa trên mã nguồn mở chính thức của bài báo *BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion* (Liao et al., 2025) chạy trên NVIDIA Isaac Lab v2.1.0 / Isaac Sim v4.5.0.
* Các thành phần trong gói này là các bản vá tương thích Windows 11, wrapper vượt lỗi DLL (`h5py`/`osqp`), cấu hình RTX 4060 (`num_envs=1024`, D3D12), script tái lập pipeline và công cụ phân tích kết quả do Nhóm 08 (Đào Võ Thiên Duy & Trần Nguyễn Tấn Phúc) phát triển.
