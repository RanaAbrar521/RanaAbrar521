# Read-only Windows diagnostics. No hostnames, usernames or IP addresses in output.
param(
    [Parameter(Mandatory=$true)][string]$DnsTarget,
    [Parameter(Mandatory=$true)][string]$TcpTarget,
    [ValidateRange(1,65535)][int]$Port = 443,
    [string]$OutputPath = '.\snapshot.json',
    [switch]$VpnRequired,
    [string]$VpnConnectionName
)
$ErrorActionPreference = 'Stop'
function Try-Check([scriptblock]$Check) {
    try { & $Check } catch { $null }
}
$result = [ordered]@{
    disk_free_pct = Try-Check { $d = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='$env:SystemDrive'"; if ($d.Size -gt 0) { [math]::Round(100 * $d.FreeSpace / $d.Size, 2) } }
    memory_used_pct = Try-Check { $m = Get-CimInstance Win32_OperatingSystem; if ($m.TotalVisibleMemorySize -gt 0) { [math]::Round(100 * (1 - $m.FreePhysicalMemory / $m.TotalVisibleMemorySize), 2) } }
    dns_ok = Try-Check { try { Resolve-DnsName -Name $DnsTarget -DnsOnly -ErrorAction Stop | Out-Null; $true } catch { $false } }
    tcp_ok = Try-Check { Test-NetConnection -ComputerName $TcpTarget -Port $Port -InformationLevel Quiet -WarningAction SilentlyContinue }
    spooler_running = Try-Check { (Get-Service -Name Spooler).Status -eq 'Running' }
    vpn_required = [bool]$VpnRequired
    vpn_connected = $null
}
if ($VpnRequired -and $VpnConnectionName) {
    $result.vpn_connected = Try-Check { (Get-VpnConnection -Name $VpnConnectionName).ConnectionStatus -eq 'Connected' }
}
$result | ConvertTo-Json | Set-Content -LiteralPath $OutputPath -Encoding UTF8
