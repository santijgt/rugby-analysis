@echo off
cd /d "%~dp0"

echo Revisando que Docker Desktop este abierto.
docker info >nul 2>&1
if errorlevel 1 (
    echo Docker Desktop no esta abierto. Abrelo, espera a que arranque y vuelve a ejecutar este archivo.
    pause
    exit /b 1
)

echo Descargando la ultima version.
docker compose pull
if errorlevel 1 (
    echo Ha habido un error descargando la ultima version.
    pause
    exit /b 1
)

echo Arrancando...
docker compose up -d
if errorlevel 1 (
    echo Ha habido un error al arrancar la aplicacion.
    pause
    exit /b 1
)

start "" http://localhost:8080
echo Exito. La aplicacion se ha abierto en su navegador.
timeout /t 5