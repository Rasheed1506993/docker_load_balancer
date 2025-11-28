@echo off
REM Quick Start Script for Load Balancer Project
REM This script helps you start all components easily

echo ========================================
echo Load Balancer Project - Quick Start
echo ========================================
echo.

:menu
echo Please select an option:
echo.
echo 1. Install Python dependencies
echo 2. Start Docker servers (3 containers)
echo 3. Start Load Balancer
echo 4. Run client test (100 requests)
echo 5. Stop all Docker containers
echo 6. View Docker logs
echo 7. Check server health
echo 8. Open login page in browser
echo 9. Exit
echo.

set /p choice="Enter your choice (1-9): "

if "%choice%"=="1" goto install
if "%choice%"=="2" goto docker_start
if "%choice%"=="3" goto load_balancer
if "%choice%"=="4" goto client
if "%choice%"=="5" goto docker_stop
if "%choice%"=="6" goto logs
if "%choice%"=="7" goto health
if "%choice%"=="8" goto browser
if "%choice%"=="9" goto end

echo Invalid choice. Please try again.
echo.
goto menu

:install
echo.
echo Installing Python dependencies...
pip install -r server/requirements.txt
pip install -r requirements.txt
echo.
echo Dependencies installed successfully!
echo.
pause
goto menu

:docker_start
echo.
echo Starting Docker containers...
docker-compose up -d --build
echo.
echo Waiting for containers to be ready...
timeout /t 10 /nobreak
echo.
echo Docker containers started!
echo - Server-1: http://localhost:5001
echo - Server-2: http://localhost:5002
echo - Server-3: http://localhost:5003
echo.
pause
goto menu

:load_balancer
echo.
echo Starting Load Balancer on port 8080...
echo Press Ctrl+C to stop
echo.
python load_balancer.py
pause
goto menu

:client
echo.
echo Running client test (100 requests)...
echo.
python client.py
echo.
pause
goto menu

:docker_stop
echo.
echo Stopping Docker containers...
docker-compose down
echo.
echo Containers stopped successfully!
echo.
pause
goto menu

:logs
echo.
echo Docker container logs:
echo.
docker-compose logs --tail=50
echo.
pause
goto menu

:health
echo.
echo Checking server health...
echo.
echo Load Balancer:
curl -s http://localhost:8080/health
echo.
echo.
echo Server-1:
curl -s http://localhost:5001/health
echo.
echo.
echo Server-2:
curl -s http://localhost:5002/health
echo.
echo.
echo Server-3:
curl -s http://localhost:5003/health
echo.
echo.
pause
goto menu

:browser
echo.
echo Opening login page in browser...
start http://localhost:8080
echo.
pause
goto menu

:end
echo.
echo Thank you for using Load Balancer Project!
echo.
exit
