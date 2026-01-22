# Скрипт для активации виртуального окружения в PowerShell
if (Test-Path "venv\Scripts\Activate.ps1") {
    & "venv\Scripts\Activate.ps1"
    Write-Host "Виртуальное окружение активировано!" -ForegroundColor Green
} else {
    Write-Host "Виртуальное окружение не найдено. Создайте его командой: python -m venv venv" -ForegroundColor Red
}
