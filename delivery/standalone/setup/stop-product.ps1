[CmdletBinding()]
param([Parameter(Mandatory = $true)][string] $AppPath)
$ErrorActionPreference = "Stop"
$root = ($AppPath -replace '[\\/]+$', '') + '\'
Get-CimInstance Win32_Process | Where-Object {
  $_.ExecutablePath -and $_.ExecutablePath -like "$root*"
} | ForEach-Object {
  Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue
}
exit 0
