# schliesst Testbrowser (kopfloses Edge mit Profil f1qc-PORT-...), zu denen kein laufendes probe.py gehoert oder die aelter als dessen Start sind
$p = Get-CimInstance Win32_Process
$lauf = @{}; $p | ? { $_.Name -eq 'python.exe' -and $_.CommandLine -match 'probe\.py .*--port (\d+)' } | % { $m = [regex]::Match($_.CommandLine,'--port (\d+)').Groups[1].Value; if (-not $lauf[$m] -or $_.CreationDate -lt $lauf[$m]) { $lauf[$m] = $_.CreationDate } }
$p | ? { $_.Name -eq 'msedge.exe' -and $_.CommandLine -match 'headless' -and $_.CommandLine -match 'f1qc-(\d+)-' -and $_.CommandLine -notmatch '--type=' } | % { $port = [regex]::Match($_.CommandLine,'f1qc-(\d+)-').Groups[1].Value; if (-not $lauf[$port] -or $_.CreationDate -lt $lauf[$port]) { "Port $port PID $($_.ProcessId) seit $($_.CreationDate.ToString('HH:mm:ss')) geschlossen"; taskkill /F /T /PID $_.ProcessId 2>$null | Out-Null } }
'{0:N1} GB RAM frei' -f ((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB)
