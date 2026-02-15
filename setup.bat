@echo off
REM Script de inicialización para Transcriptor AI
REM Ejecutar como administrador

setlocal enabledelayedexpansion

echo.
echo ======================================
echo Inicializando Transcriptor AI
echo ======================================
echo.

REM Verificar si Python está instalado
echo [1/4] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python no está instalado o no está en el PATH
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✓ Python encontrado: %PYTHON_VERSION%
echo.

REM Crear entorno virtual
echo [2/4] Creando entorno virtual...
if exist venv (
    echo ✓ Entorno virtual ya existe
) else (
    python -m venv venv
    if errorlevel 1 (
        echo Error: No se pudo crear el entorno virtual
        pause
        exit /b 1
    )
    echo ✓ Entorno virtual creado
)
echo.

REM Activar entorno virtual
echo [3/4] Activando entorno virtual...
call venv\Scripts\activate.bat
echo ✓ Entorno virtual activado
echo.

REM Instalar dependencias
echo [4/4] Instalando dependencias...
python -m pip install --upgrade pip setuptools wheel >nul 2>&1
pip install -r requirements.txt

if errorlevel 1 (
    echo Error: No se pudieron instalar las dependencias
    pause
    exit /b 1
)
echo ✓ Dependencias instaladas correctamente
echo.

echo ======================================
echo ✓ Inicialización completada!
echo ======================================
echo.
echo Para usar el script:
echo   python main.py
echo.
pause
