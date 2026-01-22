# Скрипт для остановки всех процессов бота
Write-Host "Поиск процессов бота..." -ForegroundColor Yellow

$processes = Get-Process | Where-Object {
    $_.ProcessName -like "*python*" -and 
    $_.Path -like "*pvtqrf*"
}

if ($processes) {
    Write-Host "Найдено процессов: $($processes.Count)" -ForegroundColor Yellow
    foreach ($proc in $processes) {
        Write-Host "Останавливаю процесс: $($proc.Id) - $($proc.ProcessName)" -ForegroundColor Red
        Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
    }
    Write-Host "Все процессы бота остановлены!" -ForegroundColor Green
} else {
    Write-Host "Процессы бота не найдены" -ForegroundColor Green
}
