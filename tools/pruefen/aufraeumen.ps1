param([string]$port)
# beendet nur kopflose Edge-Prozesse dieses einen Pruef-Ports
Get-CimInstance Win32_Process -Filter "Name='msedge.exe'" | Where-Object { $_.CommandLine -match 'headless' -and $_.CommandLine -match "f1qc-$port-" } | ForEach-Object { & taskkill.exe /F /T /PID $_.ProcessId 2>$null | Out-Null }

# Profil dieses Ports loeschen und liegen gebliebene Profile aller Pruef-Ports, die seit 20 Minuten niemand benutzt
$lauf = Get-CimInstance Win32_Process -Filter "Name='msedge.exe'" | ForEach-Object { if ($_.CommandLine -match '(f1qc-\d+-[a-z0-9_]+)') { $matches[1] } } | Sort-Object -Unique
Get-ChildItem $env:TEMP -Directory -Filter 'f1qc-*' | Where-Object { $lauf -notcontains $_.Name -and ($_.Name -like "f1qc-$port-*" -or $_.LastWriteTime -lt (Get-Date).AddMinutes(-20)) } | ForEach-Object { try { [System.IO.Directory]::Delete($_.FullName, $true) } catch {} }
