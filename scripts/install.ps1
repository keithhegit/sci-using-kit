param(
  [string]$Target = "$env:USERPROFILE\.codex\skills"
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$skillsRoot = Join-Path $repoRoot "skills"

if (!(Test-Path $skillsRoot)) {
  throw "Cannot find skills directory: $skillsRoot"
}

New-Item -ItemType Directory -Force -Path $Target | Out-Null

Get-ChildItem -LiteralPath $skillsRoot -Directory | ForEach-Object {
  $destination = Join-Path $Target $_.Name
  if (Test-Path $destination) {
    Remove-Item -LiteralPath $destination -Recurse -Force
  }
  Copy-Item -LiteralPath $_.FullName -Destination $destination -Recurse -Force
  Write-Host "Installed $($_.Name) -> $destination"
}

Write-Host "SCI skills installed to $Target"
