@echo off
cd /d "%~dp0"
py -m pip install -r requirements-dev.txt || exit /b 1
py -m unittest discover -s tests -v || exit /b 1
py -m PyInstaller --onefile --windowed --name PP2-MIDI-Extractor src/main.py || exit /b 1
pause
