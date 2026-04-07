@echo off
REM ============================================================
REM  Run.bat — OpenCart Admin Test Framework
REM  One-click test runner for Windows
REM  Usage: Double-click OR run from CMD: Run.bat [options]
REM ============================================================

TITLE OpenCart Admin Automation Suite

echo.
echo  =====================================================
echo   OpenCart Admin - Selenium Python Hybrid Framework
echo  =====================================================
echo.

REM ── Step 1: Activate virtual environment if it exists ──
IF EXIST "venv\Scripts\activate.bat" (
    echo [INFO] Activating virtual environment...
    CALL venv\Scripts\activate.bat
) ELSE (
    echo [WARN] No venv found. Using system Python.
)

REM ── Step 2: Create output folders ──
IF NOT EXIST "Reports"     mkdir Reports
IF NOT EXIST "Screenshots" mkdir Screenshots
IF NOT EXIST "Logs"        mkdir Logs

REM ── Step 3: Parse optional argument ──
SET SUITE=%1

REM ── Step 4: Run tests ──
IF "%SUITE%"=="" (
    echo [INFO] Running ALL tests...
    pytest testcases/ -v --html=Reports/test_report.html --self-contained-html
)
IF "%SUITE%"=="smoke" (
    echo [INFO] Running SMOKE tests only...
    pytest testcases/ -v -m smoke --html=Reports/smoke_report.html --self-contained-html
)
IF "%SUITE%"=="regression" (
    echo [INFO] Running REGRESSION suite...
    pytest testcases/ -v -m regression --html=Reports/regression_report.html --self-contained-html
)
IF "%SUITE%"=="login" (
    echo [INFO] Running LOGIN tests only...
    pytest testcases/test_login.py -v --html=Reports/login_report.html --self-contained-html
)
IF "%SUITE%"=="orders" (
    echo [INFO] Running ORDERS tests only...
    pytest testcases/test_orders_list.py testcases/test_order_detail.py -v --html=Reports/orders_report.html --self-contained-html
)
IF "%SUITE%"=="allure" (
    echo [INFO] Running tests with Allure report...
    pytest testcases/ -v --alluredir=Reports/allure-results
    echo [INFO] Generating Allure HTML report...
    allure generate Reports/allure-results --clean -o Reports/allure-report
    echo [INFO] Opening Allure report...
    allure open Reports/allure-report
)
IF "%SUITE%"=="parallel" (
    echo [INFO] Running tests in PARALLEL (4 workers)...
    pytest testcases/ -v -n 4 --html=Reports/parallel_report.html --self-contained-html
)
IF "%SUITE%"=="headless" (
    echo [INFO] Running ALL tests in HEADLESS mode...
    pytest testcases/ -v --headless=true --html=Reports/headless_report.html --self-contained-html
)

REM ── Step 5: Result summary ──
echo.
IF %ERRORLEVEL% EQU 0 (
    echo  [RESULT] ===  ALL TESTS PASSED  ===
) ELSE (
    echo  [RESULT] === SOME TESTS FAILED — check Reports/ folder ===
)
echo.
echo  Report saved to: Reports\test_report.html
echo  Screenshots at:  Screenshots\
echo  Logs at:         Logs\
echo.

REM ── Keep window open ──
pause
