<#
Offline portfolio demonstration. Reads portfolio.egress.v1, not a raw vendor API response.
Does not authenticate to or call a network service. New compilation artifact.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$InputPath,
    [Parameter(Mandatory=$true)][string]$OutputPath
)
$ErrorActionPreference = 'Stop'
$document = Get-Content -LiteralPath $InputPath -Raw | ConvertFrom-Json
if ($document.schema -ne 'portfolio.egress.v1') { throw 'Unexpected normalized input schema.' }
if (-not $document.locations) { throw 'No locations in input.' }
$addresses = foreach ($location in $document.locations) {
    if (-not $location.active_egress) { throw 'Location has no active egress entries.' }
    foreach ($value in $location.active_egress) {
        $parsed = $null
        if (-not [System.Net.IPAddress]::TryParse($value, [ref]$parsed)) { throw 'Invalid address.' }
        if ($parsed.AddressFamily -ne [System.Net.Sockets.AddressFamily]::InterNetwork) {
            throw 'This fixture expects IPv4 addresses.'
        }
        if ($value -notmatch '^203\.0\.113\.(?:[1-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-4])$') {
            throw 'Offline lab exporter only permits its documented test subnet.'
        }
        $value
    }
}
$addresses | Sort-Object -Unique | Set-Content -LiteralPath $OutputPath -Encoding utf8
Write-Output ('Exported {0} synthetic active egress addresses.' -f @($addresses | Sort-Object -Unique).Count)
