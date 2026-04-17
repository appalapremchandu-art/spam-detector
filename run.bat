@echo off
echo Starting environment setup...
if exist venv rmdir /s /q venv
python -m venv venv
call venv\Scripts\activate.bat
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo Training Model Pipeline...
set PYTHONIOENCODING=utf8
python train_model.py
echo Starting Flask App...
python app.py
pause