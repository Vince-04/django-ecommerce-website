@echo off
echo Starting ShopHub Ecommerce Website...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start the development server
python manage.py runserver

pause
