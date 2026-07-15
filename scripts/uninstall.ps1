$ErrorActionPreference = "Stop"
$Target = Join-Path $env:ProgramFiles "2655 AI\RemoteBridgeHub"
$desktop = [Environment]::GetFolderPath("Desktop")
$startMenu = Join-Path $env:ProgramData "Microsoft\Windows\Start Menu\Programs\2655 AI"
$startup = [Environment]::GetFolderPath("CommonStartup")
Get-CimInstance Win32_Process | Where-Object { $_.ExecutablePath -and $_.ExecutablePath.StartsWith($Target,[StringComparison]::OrdinalIgnoreCase) } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
foreach ($path in @((Join-Path $desktop "遥控器中心.lnk"),(Join-Path $startMenu "遥控器中心.lnk"),(Join-Path $startMenu "卸载遥控器中心.lnk"),(Join-Path $startup "遥控器中心.lnk"))) { Remove-Item -LiteralPath $path -Force -ErrorAction SilentlyContinue }
if (Test-Path -LiteralPath $Target) { Remove-Item -LiteralPath $Target -Recurse -Force }
Write-Host "遥控器中心已卸载。用户配置保留在本机，重新安装后可以继续使用。" -ForegroundColor Green
