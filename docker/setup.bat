@echo off
REM Aurora Shield Docker Demo Setup Script for Windows
REM INFOTHON 5.0 - Complete Local Environment

echo 🛡️  Aurora Shield - INFOTHON 5.0 Docker Demo Setup
echo ==================================================

setlocal EnableDelayedExpansion

REM Change to the root directory where docker-compose.yml is located
cd /d "%~dp0.."

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed. Please install Docker Desktop first.
    echo    Download from: https://www.docker.com/get-started
    pause
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    pause
    exit /b 1
)

echo ✅ Docker and Docker Compose are installed

REM Create logs directory
if not exist logs mkdir logs

REM Ensure the external network exists for docker-compose
echo Checking for required external network 'as_aurora-net'...
docker network inspect as_aurora-net >nul 2>&1
if %errorlevel% neq 0 (
    echo Creating external network 'as_aurora-net'...
    docker network create --driver bridge as_aurora-net >nul 2>&1
    if %errorlevel% neq 0 (
        echo ❌ Failed to create 'as_aurora-net'. Please check Docker network settings.
        pause
        exit /b 1
    )
    echo ✅ External network 'as_aurora-net' created successfully
) else (
    echo ✅ External network 'as_aurora-net' already exists
)

REM Stop and remove any existing containers (images will NOT be deleted)
echo 🧹 Stopping running containers (will stop and remove containers, not images)...
docker-compose stop
docker-compose rm -f

echo ✅ Containers stopped and removed. Recreating environment now...

REM Build the Aurora Shield image
echo 🔨 Building Aurora Shield Docker image (pulling newer base images when available)...
docker-compose build --pull

REM Start the complete environment
echo 🚀 Starting Aurora Shield Demo Environment...
docker-compose up -d --remove-orphans

REM Wait for services to be ready with skip option
echo ⏳ Waiting 30 seconds for services to start...
echo Press any key to skip waiting...
timeout /t 30

REM Simple verification
echo.
echo 🔎 Verifying services...
echo -- Running containers:
docker-compose ps

echo.
echo ✅ Setup complete! All services have been started.

echo.
echo 🎉 Aurora Shield Demo Environment is ready!
echo.
echo 📊 Main Access Points:
echo    🛡️  Aurora Shield Dashboard: http://localhost:8080
echo    🌐  Service Management Dashboard: python service_dashboard.py (then http://localhost:5000)
echo    🔐  Login: admin/admin123 or user/user123
echo.
echo    🏠  Protected Web App: http://localhost:80
echo    ⚖️  Load Balancer: http://localhost:8090
echo.
echo 📈 Monitoring Stack:
echo    📊  Kibana (Logs): http://localhost:5601
echo    📈  Grafana (Metrics): http://localhost:3000 (admin/admin)
echo    🎯  Prometheus: http://localhost:9090
echo.
echo ⚔️  Attack Simulation:
echo    🌐  Attack Simulator Web Interface: http://localhost:5001
echo    💥  Configure attacks, set request rates, target selection
echo    📊  Real-time attack statistics and monitoring
echo.
echo 🛑 Management Commands:
echo    Stop everything: docker-compose down
echo    View logs: docker-compose logs -f [service-name]
echo    Service dashboard: python service_dashboard.py
echo.
pause