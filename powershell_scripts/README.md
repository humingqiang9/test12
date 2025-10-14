# Этот скрипт PowerShell получает список процессов и сохраняет его в файл со случайным именем.
# Он не может быть выполнен в текущей среде, так как PowerShell (pwsh) не установлен.

# Содержимое скрипта:
# $randomFileName = [System.IO.Path]::GetRandomFileName() + '.txt'
# Get-Process | Out-File -FilePath $randomFileName -Encoding UTF8
# Write-Output "Список процессов сохранен в файл: $randomFileName"