@echo off
echo Running BeyondMimic Stage 1 (Unitree G1)...
call conda activate E:\beyondmimic\env
cd /d E:\beyondmimic\whole_body_tracking

python scripts/csv_to_npz.py ^
    --input_file motions/walk1_subject1.csv ^
    --input_fps 30 ^
    --output_name walk1_subject1 ^
    --headless ^
    --kit_args="--/app/vulkan=false"

python -c "import h5py, runpy, sys; sys.argv=['scripts/replay_npz.py', '--registry_name=daovothienduy19-i-h-c-c-ng-th-ng-org/wandb-registry-motions/walk1_subject1', '--kit_args=--/app/vulkan=false']; runpy.run_path('scripts/replay_npz.py', run_name='__main__')"
pause
