# Live integration test on an authorized Windows runner. No endpoint data is uploaded.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$path = Join-Path ([System.IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString() + '.json')
$listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, 0)
try {
    $listener.Start()
    $port = $listener.LocalEndpoint.Port
    & (Join-Path $root 'Collect-Endpoint.ps1') -DnsTarget localhost -TcpTarget 127.0.0.1 -Port $port -OutputPath $path
    $snapshot = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
    $expected = @('disk_free_pct','memory_used_pct','dns_ok','tcp_ok','spooler_running','vpn_required','vpn_connected')
    if (Compare-Object $expected @($snapshot.PSObject.Properties.Name)) { throw 'Unexpected snapshot fields' }
    foreach ($key in @('disk_free_pct','memory_used_pct')) {
        $value = $snapshot.$key
        if ($null -eq $value -or $value -lt 0 -or $value -gt 100) { throw "Invalid live reading: $key" }
    }
    if ($snapshot.tcp_ok -ne $true) { throw 'Loopback TCP check failed' }
    if ($snapshot.vpn_required -ne $false -or $null -ne $snapshot.vpn_connected) { throw 'Unexpected VPN state' }
    python (Join-Path $root 'triage.py') $path --format json | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Analyzer failed to read live snapshot' }
    Write-Output 'Live Windows collector and analyzer smoke test passed.'
} finally {
    $listener.Stop()
    Remove-Item -LiteralPath $path -ErrorAction SilentlyContinue
}
