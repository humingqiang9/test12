# PowerShell скрипт для получения списка процессов и сохранения в файл со случайным именем

# Генерируем случайное имя файла
$RandomFileName = "process_list_" + (Get-Random).ToString() + ".txt"

# Получаем список процессов и сохраняем в файл
Get-Process | Out-File -FilePath $RandomFileName

Write-Host "Список процессов сохранен в файл: $RandomFileName"