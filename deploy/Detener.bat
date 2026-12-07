@echo off
cd /d "%~dp0"

echo Revisando que Docker Desktop este abierto.
docker info >nul 2>&1
if errorlevel 1 (
    echo Docker Desktop no esta abierto, por lo que la aplicacion ya esta detenida.
    pause
    exit /b 1
)

echo Cerrando la aplicacion...
docker compose down
if errorlevel 1 (
    echo No se ha podido cerrar la aplicacion.
    pause
    exit /b 0
)

echo Aplicacion cerrada
timeout /t 5