@echo off
cd /d "%~dp0..\.."
echo Turn and press the knob. Ctrl+C to quit. / Gire e aperte. Ctrl+C para sair.
python -m powermate_driver --test
pause
