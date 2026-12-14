

@echo off
title Employee Attendance System - Verification

cd /d "%~dp0"

echo ==========================================
echo EMPLOYEE ATTENDANCE SYSTEM
echo TEST VERIFICATION
echo ==========================================

python verify_test_cases.py

if errorlevel 1 (
    echo.
    echo VERIFICATION FAILED!
) else (
    echo.
    echo ALL TESTS PASSED!
)

echo.
echo ==========================================
echo Verification Completed
echo ==========================================

pause
