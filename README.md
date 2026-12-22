# Đồ án Học Máy — Giai đoạn 1: HR-13 BeyondMimic (Unitree G1)

Repository lưu trữ hồ sơ, tài liệu báo cáo, nhật ký thực nghiệm, phân công công việc và liên kết minh chứng cho **Đồ án học phần Học Máy (010110103612)** — **Nhóm 08**, lớp **15DHTH07**, Trường Đại học Công Thương TP.HCM (HUIT), giảng viên hướng dẫn **Nguyễn Tuấn Anh**.

## 1. Thông tin chung & Thành viên nhóm

| Hạng mục | Chi tiết |
| :--- | :--- |
| **Đề tài** | HR-13: BeyondMimic — *From Motion Tracking to Versatile Humanoid Control via Guided Diffusion* (Unitree G1) |
| **Phạm vi Giai đoạn 1** | Tiền xử lý chuyển động, kiểm chứng phát lại (`replay_npz.py`), huấn luyện PPO 1.000 vòng (`walk1_1000`), kiểm thử GUI (`play.py`) & quay video demo |
| **Lớp / Học phần** | `15DHTH07` — Mã LHP: `010110103612` (HK1, 2026–2027) |
| **Giảng viên hướng dẫn** | Nguyễn Tuấn Anh |
| **Repository** | `https://github.com/thienduy19/15DHTH07-Team-08` |
| **W&B / Forge Run chính** | `https://forge.coreweave.com/wandb/daovothienduy19-i-h-c-c-ng-th-ng/beyondmimic_g1/runs/5y3zsgn0` |
| **W&B Registry Artifact** | `daovothienduy19-i-h-c-c-ng-th-ng-org/wandb-registry-motions/walk1_subject1` |
| **Video Demo (134,03 MB — Google Drive)** | `https://drive.google.com/drive/folders/1skXdFhViQwuYQK2zGvysLjxvXidQghF1?usp=drive_link` |

### Đánh giá đóng góp thành viên

| STT | Họ và tên | MSSV | Vai trò | Đánh giá & Tỷ lệ đóng góp |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Đào Võ Thiên Duy | `2001240103` | Nhóm trưởng | **50%** — Cài đặt Isaac Sim/Lab Windows, xử lý lỗi kỹ thuật, huấn luyện PPO 1.000 vòng (`5y3zsgn0`), chạy `play.py` quay demo & phân tích định lượng |
| 2 | Trần Nguyễn Tấn Phúc | `2001240372` | Thành viên | **50%** — Nghiên cứu lý thuyết BeyondMimic/PPO, hỗ trợ dữ liệu W&B, ghi nhật ký thực nghiệm & sổ tay 6 lỗi Windows, biên soạn báo cáo chuẩn HUIT & đóng gói nộp bài |
| 3 | Phạm Quỳnh Như | `2001240345` | Thành viên | **0%** — Không tham gia thực hiện |

## 2. Cấu trúc thư mục hiện tại

```text
15DHTH07-Team-08/
├── .gitignore
├── README.md
├── BTCN/
│   ├── HocMay_BTCN_2001240103.zip
│   └── BTCN_TranNguyenTanPhuc_2001240375.zip
├── BTN/
│   └── HocMay_BTN_Nhom08_15DHTH07.zip
├── Do_An_GD1/
│   ├── BaoCao_DoAn_HocMay_BeyondMimic_Nhom08.docx
│   ├── 02_Nhat_Ky_Thuc_Nghiem_BeyondMimic_Nhom08.docx
│   ├── 03_Bang_Phan_Cong_Cong_Viec_Nhom08.docx
│   └── 04_Huong_Dan_Chay_Va_Danh_Muc_Nop_Bai_Nhom08.docx
└── do_an_cuoi ky_DA-09_Nhom 8.zip

3. Môi trường thực nghiệmHệ điều hành: Windows 11 Home Single Language (26H2, Build 26300)CPU / RAM: Intel Core i5-13500HX (14 nhân / 20 luồng) / 16.103 MB RAM + 39.655 MB Page/SwapGPU: NVIDIA GeForce RTX 4060 Laptop (7.956 MB VRAM, Driver 621.40)Đồ họa & Môi trường: DirectX 12 (--/app/vulkan=false), 
Conda env E:\beyondmimic\env (Python 3.10), Isaac Sim 4.5.0, Isaac Lab 2.1.0, whole_body_tracking, wandb 0.24.24. 
Tóm tắt kết quả thực nghiệmTiền xử lý dữ liệu: Chuyển đổi motions/walk1_subject1.csv (7.840 khung, 30 FPS, ~261,3 s) sang 13.065 khung (50 FPS) và đẩy lên W&B Registry.Smoke Test (50 vòng, ID rgv9doln): Hoàn tất trong 1 phút 19 giây (1.228.800 timesteps, 16.273 steps/s), sinh model_0.pt, model_49.pt và .onnx.Huấn luyện chính thức (walk1_1000, 1.000 vòng, ID 5y3zsgn0): Hoàn tất trong 25 phút 37 giây (24.576.000 timesteps, 16.278 steps/s, ~1,51 s/vòng), lưu model_0.pt, model_500.pt, model_999.pt và .onnx.Chỉ số (RSL-RL / W&B)Smoke 
Test (49/50)Chính thức (999/1000)Nhận xétMean reward-0.20+11.42
Cải thiện mạnh từ âm sang dươngMean episode length7.80344.97Tăng gấp 44,2 lầnMean action noise std0.870.42Giảm 51,7%Metrics / error_joint_vel26.430812.7880Giảm 51,6%Termination / ee_body_pos130.95831.1667
Giảm 99,1% lỗi kết thúc sớmLịch sử các run W&B cục bộ (wandb/)run-20261222_214557-ngx83h0s — Khởi tạo & kiểm tra đồng bộ W&B.run-20261222_220722-xrt5o4ex — Smoke Test lần 1 (dừng ở my_on_policy_runner.py dòng 36 khi xuất ONNX).run-20261222_221035-1845kkam — Smoke Test lần 2 (phát hiện bản vá đầu mới sửa dòng 18).run-20261222_221640-rgv9doln — Smoke Test lần 3 (50 vòng hoàn chỉnh).run-20261222_222919-5y3zsgn0 — Huấn luyện chính thức 1.000 vòng (walk1_1000).5. 
Các sự cố Windows đã xử lý & Lệnh tái lậpXác thực W&B & Registry: Nâng wandb lên 0.24.2, dùng đúng org Registry motions.Tài sản URDF / USD: Bổ sung unitree_description (urdf, meshes) và 
chuẩn hóa đường dẫn thư mục tạm.Vulkan trên Laptop GPU: Chuyển sang D3D12 bằng --kit_args="--/app/vulkan=false".Xung đột DLL h5py (0xc0000139): Preload h5py trước khi khởi tạo SimulationApp.Lỗi xuất ONNX (IndexError): Vá cả dòng 18 và 36 trong my_on_policy_runner.py bằng policy_path.replace("\\", "/").split("/")[-2].Lỗi osqp & cli_args ở play.py: Chạy qua wrapper runpy chèn scripts/rsl_rl vào sys.path, preload h5py và giả lập module osqp.DOSconda activate E:\beyondmimic\env
cd /d E:\beyondmimic\whole_body_tracking

:: Huấn luyện 1.000 vòng (headless, D3D12)
python scripts/rsl_rl/train.py --task=Tracking-Flat-G1-v0 --registry_name=daovothienduy19-i-h-c-c-ng-th-ng-org/wandb-registry-motions/walk1_subject1 --headless --num_envs=1024 --max_iterations=1000 --logger wandb --log_project_name beyondmimic_g1 --run_name walk1_1000 --kit_args="--/app/vulkan=false"

:: Kiểm thử GUI play.py (bypass osqp & h5py)
python -c "import types, sys, runpy, h5py; sys.path.insert(0, 'scripts/rsl_rl'); sys.modules['osqp']=types.ModuleType('osqp'); sys.argv=['scripts/rsl_rl/play.py', '--task=Tracking-Flat-G1-v0', '--num_envs=2', '--wandb_path=daovothienduy19-i-h-c-c-ng-th-ng/beyondmimic_g1/5y3zsgn0', '--kit_args=--/app/vulkan=false']; runpy.run_path('scripts/rsl_rl/play.py', run_name='__main__')"
