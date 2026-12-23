@echo off
echo Running BeyondMimic Stage 1 (Unitree G1)...
call conda activate E:\beyondmimic\env
python "%~dp0..\scripts\run_play_windows.py" --repo E:\beyondmimic\whole_body_tracking --num_envs 2
pause
