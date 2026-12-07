@echo off
chcp 65001 >nul
title PowerMate Driver - Install
cd /d "%~dp0..\.."

where python >nul 2>nul
if errorlevel 1 (
  echo Installing Python...
  winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements
  set "PATH=%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Python312\Scripts;%PATH%"
)
where python >nul 2>nul || (echo Python not found. Install it from python.org and run again. & pause & exit /b 1)

echo Installing powermate-driver...
python -m pip install --upgrade .
python -m powermate_driver --init-config

for /f "delims=" %%P in ('python -c "import sys,os;print(os.path.join(os.path.dirname(sys.executable),'pythonw.exe'))"') do set "PYW=%%P"
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\PowerMate.lnk'); $s.TargetPath='%PYW%'; $s.Arguments='-m powermate_driver'; $s.Save()"
start "" "%PYW%" -m powermate_driver

echo.
echo Done! / Pronto! Turn the knob to test. / Gire o botao para testar.
pause
