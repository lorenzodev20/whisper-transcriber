# Script de inicialización para Transcriptor AI
# Ejecutar en PowerShell como administrador o con permisos de usuario

Write-Host "======================================" -ForegroundColor Cyan
Write-Host "Inicializando Transcriptor AI" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si Python está instalado
Write-Host "[1/4] Verificando Python..." -ForegroundColor Yellow
$python = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Python no está instalado o no está en el PATH" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Python encontrado: $python" -ForegroundColor Green
Write-Host ""

# Crear entorno virtual
Write-Host "[2/4] Creando entorno virtual..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "✓ Entorno virtual ya existe" -ForegroundColor Green
} else {
    python -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Entorno virtual creado" -ForegroundColor Green
    } else {
        Write-Host "Error: No se pudo crear el entorno virtual" -ForegroundColor Red
        exit 1
    }
}
Write-Host ""

# Activar entorno virtual
Write-Host "[3/4] Activando entorno virtual..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
Write-Host "✓ Entorno virtual activado" -ForegroundColor Green
Write-Host ""

# Instalar dependencias
Write-Host "[4/4] Instalando dependencias..." -ForegroundColor Yellow
pip install --upgrade pip setuptools wheel 2>&1 | Out-Null
pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dependencias instaladas correctamente" -ForegroundColor Green
} else {
    Write-Host "Error: No se pudieron instalar las dependencias" -ForegroundColor Red
    exit 1
}
Write-Host ""

Write-Host "======================================" -ForegroundColor Green
Write-Host "✓ Inicialización completada!" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Green
Write-Host ""
Write-Host "Para usar el script:" -ForegroundColor Cyan
Write-Host "  python main.py" -ForegroundColor White
Write-Host ""
