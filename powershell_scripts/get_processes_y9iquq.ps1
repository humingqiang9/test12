# Get the list of processes and export to a text file
Get-Process | Out-File -FilePath "/workspace/powershell_scripts/processes_1zbcqr5w.txt" -Encoding UTF8
Write-Host "Process list saved to $env:PWD/processes_1zbcqr5w.txt"
