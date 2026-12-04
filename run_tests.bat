@echo off
echo ========================================
echo Stockly Signal Radar - Test Suite
echo ========================================
echo.

REM Check if backend is running
echo Checking if backend is running...
curl -s http://localhost:8000/ > nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Backend server is not running!
    echo Please start the backend first:
    echo    py server/app.py
    echo.
    pause
    exit /b 1
)

echo Backend is running!
echo.
echo Starting test suite...
echo This will test 10 different queries with various locations
echo.

REM Run the test script
py test_queries.py

echo.
echo ========================================
echo Test Complete!
echo Check test_results.json for details
echo ========================================
pause
