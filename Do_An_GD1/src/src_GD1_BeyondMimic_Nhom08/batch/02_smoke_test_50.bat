@echo off
echo Running BeyondMimic Stage 1 (Unitree G1)...
call conda activate E:\beyondmimic\env
cd /d E:\beyondmimic\whole_body_tracking

python scripts/rsl_rl/train.py ^
    --task=Tracking-Flat-G1-v0 ^
    --registry_name=daovothienduy19-i-h-c-c-ng-th-ng-org/wandb-registry-motions/walk1_subject1 ^
    --headless ^
    --num_envs=1024 ^
    --max_iterations=50 ^
    --logger wandb ^
    --log_project_name beyondmimic_g1 ^
    --run_name walk1_smoke_test ^
    --kit_args="--/app/vulkan=false"
pause
