$ErrorActionPreference = "Stop"
function Test-Admin {
  $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
  $principal = [Security.Principal.WindowsPrincipal]$identity
  return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

if (-not (Test-Admin)) {
  Start-Process powershell.exe -Verb RunAs -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`""
  exit
}

$Source = Join-Path $PSScriptRoot "RemoteBridgeHub"
$Exe = Join-Path $Source "RemoteBridgeHub.exe"
$UninstallScript = Join-Path $PSScriptRoot "uninstall.ps1"
$Target = Join-Path $env:ProgramFiles "2655 AI\RemoteBridgeHub"
$TargetParent = Split-Path -Parent $Target
$Staging = "$Target.new"
$Backup = "$Target.previous"
$DeliveryRoot = Join-Path $env:ProgramData "RemoteBridgeHubDelivery"
$LogRoot = Join-Path ([Environment]::GetFolderPath("Desktop")) "遥控器中心安装日志"
$Log = Join-Path $LogRoot ("install-{0}.log" -f (Get-Date -Format "yyyyMMdd-HHmmss"))

New-Item -ItemType Directory -Force -Path $TargetParent,$DeliveryRoot,$LogRoot | Out-Null
Start-Transcript -Path $Log -Force | Out-Null
try {
  if (-not (Test-Path -LiteralPath $Exe)) { throw "发行包缺少 RemoteBridgeHub.exe。" }
  if (-not (Test-Path -LiteralPath $UninstallScript)) { throw "发行包缺少 uninstall.ps1。" }
  $sourceLeaks = @(Get-ChildItem -LiteralPath $Source -Recurse -File | Where-Object { $_.Extension -in @('.py','.pyc','.pyo') })
  if ($sourceLeaks.Count -gt 0) { throw "发行包中不应包含 Python 源码文件。" }
  Get-CimInstance Win32_Process | Where-Object { $_.ExecutablePath -and $_.ExecutablePath.StartsWith($Target,[StringComparison]::OrdinalIgnoreCase) } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
  if (Test-Path -LiteralPath $Staging) { Remove-Item -LiteralPath $Staging -Recurse -Force }
  Copy-Item -LiteralPath $Source -Destination $Staging -Recurse -Force
  if (-not (Test-Path -LiteralPath (Join-Path $Staging "RemoteBridgeHub.exe"))) { throw "安装文件复制失败。" }
  if (Test-Path -LiteralPath $Backup) { Remove-Item -LiteralPath $Backup -Recurse -Force }
  if (Test-Path -LiteralPath $Target) { Move-Item -LiteralPath $Target -Destination $Backup }
  Move-Item -LiteralPath $Staging -Destination $Target
  Copy-Item -LiteralPath $UninstallScript -Destination (Join-Path $DeliveryRoot "uninstall.ps1") -Force
  $shell = New-Object -ComObject WScript.Shell
  $desktop = [Environment]::GetFolderPath("Desktop")
  $startMenu = Join-Path $env:ProgramData "Microsoft\Windows\Start Menu\Programs\2655 AI"
  $startup = [Environment]::GetFolderPath("CommonStartup")
  New-Item -ItemType Directory -Force -Path $startMenu | Out-Null
  foreach ($linkPath in @((Join-Path $desktop "遥控器中心.lnk"),(Join-Path $startMenu "遥控器中心.lnk"),(Join-Path $startup "遥控器中心.lnk"))) {
    $link=$shell.CreateShortcut($linkPath); $link.TargetPath=(Join-Path $Target "RemoteBridgeHub.exe"); $link.WorkingDirectory=$Target; $link.Description="2655 AI 遥控器中心"; $link.Save()
  }
  $uninstall = $shell.CreateShortcut((Join-Path $startMenu "卸载遥控器中心.lnk")); $uninstall.TargetPath="powershell.exe"; $uninstall.Arguments="-NoProfile -ExecutionPolicy Bypass -File `"$(Join-Path $DeliveryRoot 'uninstall.ps1')`""; $uninstall.Save()
  Start-Process -FilePath (Join-Path $Target "RemoteBridgeHub.exe") -WorkingDirectory $Target
  Start-Sleep -Seconds 4
  $running = Get-CimInstance Win32_Process | Where-Object { $_.ExecutablePath -and $_.ExecutablePath.Equals((Join-Path $Target "RemoteBridgeHub.exe"),[StringComparison]::OrdinalIgnoreCase) }
  if (-not $running) { throw "程序安装后未能启动，请查看桌面安装日志。" }
  if (Test-Path -LiteralPath $Backup) { Remove-Item -LiteralPath $Backup -Recurse -Force }
  Write-Host "遥控器中心安装完成。" -ForegroundColor Green
} catch {
  if (-not (Test-Path -LiteralPath $Target) -and (Test-Path -LiteralPath $Backup)) { Move-Item -LiteralPath $Backup -Destination $Target }
  Write-Host "安装失败：$($_.Exception.Message)" -ForegroundColor Red
  try { Stop-Transcript | Out-Null } catch {}; exit 1
}
Stop-Transcript | Out-Null
