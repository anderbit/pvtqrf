# Скрипт для очистки кэша Python
Write-Host "Clearing Python cache..." -ForegroundColor Yellow

# Удаляем все __pycache__ папки
Get-ChildItem -Path . -Recurse -Filter "__pycache__" -Directory | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

# Удаляем все .pyc файлы
Get-ChildItem -Path . -Recurse -Filter "*.pyc" | Remove-Item -Force -ErrorAction SilentlyContinue

# Удаляем все .pyo файлы
Get-ChildItem -Path . -Recurse -Filter "*.pyo" | Remove-Item -Force -ErrorAction SilentlyContinue

Write-Host "Python cache cleared!" -ForegroundColor Green
Write-Host ""
Write-Host "Now try running: python main.py" -ForegroundColor Cyan
