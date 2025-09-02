@echo off
cd /d %~dp0
echo Starting ShopHub Ecommerce Website...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start the development server
py manage.py runserver

pause
