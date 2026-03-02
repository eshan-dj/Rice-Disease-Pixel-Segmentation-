@echo off
cd /d "%~dp0"

echo Checking/Creating virtual environment...
if not exist "venv" (
    python -m venv venv
)

call venv\Scripts\activate.bat

python -c "import streamlit" 2>nul
if %errorlevel% neq 0 (
    echo Installing dependencies because app didn't launch...
    pip install -r requirements.txt
)

python -c "import tensorflow as tf; print(tf.__version__)" > temp_tf_ver.txt
set /p tf_ver=<temp_tf_ver.txt
del temp_tf_ver.txt
echo Found TensorFlow version: %tf_ver%
if "%tf_ver%" LSS "2.20.0" (
    echo TensorFlow version is too old. Upgrading...
    pip install --upgrade -r requirements.txt
)

echo Running Streamlit App...
streamlit run app.py
pause
