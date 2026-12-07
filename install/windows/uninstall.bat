@echo off
del "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\PowerMate.lnk" 2>nul
python -m pip uninstall -y powermate-driver
echo Removed. Restart Windows to stop the running copy. / Removido. Reinicie o Windows para parar a copia em execucao.
pause
