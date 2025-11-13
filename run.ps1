# Script de conveniência para Windows PowerShell
# - Cria um venv em .venv (se não existir)
# - Instala dependências a partir de requirements.txt
# - Executa a aplicação via Streamlit usando o python do venv
# Uso: .\run.ps1

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $projectRoot

# Caminho do python a usar para criar o venv (substitua se quiser outro)
$defaultPython = "C:/Users/cibel/AppData/Local/Microsoft/WindowsApps/python3.12.exe"
$python = if ($env:PYTHON) { $env:PYTHON } else { $defaultPython }

if (-not (Test-Path -Path ".venv")) {
    Write-Host "Criando venv em .venv com: $python"
    & $python -m venv .venv
}

$venvPython = Join-Path $projectRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -Path $venvPython)) {
    Write-Host "Aviso: python do venv não encontrado. Usando o interpretador detectado: $python"
    $venvPython = $python
}

Write-Host "Instalando dependências (requirements.txt)..."
& $venvPython -m pip install --upgrade pip
& $venvPython -m pip install -r .\requirements.txt

Write-Host "Iniciando Streamlit (pressione Ctrl+C no terminal para parar)..."
& $venvPython -m streamlit run "app-poo.py"
