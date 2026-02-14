@echo off
echo ==========================================
echo Setting up Simple RAG Q&A System...
echo ==========================================

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH.
    pause
    exit /b
)

:: Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

:: Activate virtual environment
call venv\Scripts\activate

:: Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

:: Run Ingestion
echo Running document ingestion...
python src/ingest.py

:: Run CLI
echo.
echo Setup complete! Launching CLI...
python src/cli.py

pause
