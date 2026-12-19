<#
.SYNOPSIS
  Installs what is needed to write Quarto documents and slides with Claude Code on Windows.

.DESCRIPTION
  Installs (only if missing): Git, Python, Quarto, Visual Studio Code.
  Then installs the Python package Pillow, and clones the QuartoTools repo.
  Safe to run again: anything already installed is skipped.

  Run from PowerShell:
    powershell -ExecutionPolicy Bypass -File .\setup.ps1
#>
param(
  [string]$DevDir = (Join-Path $HOME 'dev'),
  [switch]$SkipVSCode
)

$ErrorActionPreference = 'Stop'

function Test-Tool($name) { [bool](Get-Command $name -ErrorAction SilentlyContinue) }

function Update-SessionPath {
  # Pick up PATH changes made by installers, without opening a new window.
  $machine = [Environment]::GetEnvironmentVariable('Path', 'Machine')
  $user    = [Environment]::GetEnvironmentVariable('Path', 'User')
  $env:Path = "$machine;$user"
}

function Install-Tool($label, $command, $wingetId) {
  if (Test-Tool $command) {
    Write-Host "[ok]      $label already installed" -ForegroundColor Green
    return
  }
  Write-Host "[install] $label ..." -ForegroundColor Cyan
  winget install --id $wingetId -e --accept-package-agreements --accept-source-agreements
  Update-SessionPath
  if (Test-Tool $command) {
    Write-Host "[ok]      $label installed" -ForegroundColor Green
  } else {
    Write-Host "[warn]    $label installed, but '$command' is not found yet. Close and reopen the terminal, then run this script again." -ForegroundColor Yellow
  }
}

if (-not (Test-Tool 'winget')) {
  throw "winget was not found. Update 'App Installer' from the Microsoft Store, then run this again."
}

Install-Tool 'Git'    'git'    'Git.Git'
Install-Tool 'Python' 'python' 'Python.Python.3.13'
Install-Tool 'Quarto' 'quarto' 'Posit.Quarto'
if (-not $SkipVSCode) {
  Install-Tool 'Visual Studio Code' 'code' 'Microsoft.VisualStudioCode'
}

# Pillow: used by the SVG-to-PNG step for Word output
if (Test-Tool 'python') {
  Write-Host '[install] Python package: pillow ...' -ForegroundColor Cyan
  python -m pip install --quiet --upgrade pip pillow
}

# The QuartoTools repo
if (Test-Tool 'git') {
  New-Item -ItemType Directory -Force $DevDir | Out-Null
  $repo = Join-Path $DevDir 'QuartoTools'
  if (Test-Path (Join-Path $repo '.git')) {
    Write-Host "[ok]      QuartoTools already cloned at $repo" -ForegroundColor Green
  } else {
    Write-Host "[clone]   QuartoTools into $repo ..." -ForegroundColor Cyan
    git clone https://github.com/NadavAharoni/QuartoTools.git $repo
  }
}

# Summary
Write-Host "`n--- Versions ---"
foreach ($t in 'git', 'python', 'quarto', 'code', 'claude') {
  if (Test-Tool $t) {
    $v = (& $t --version 2>&1 | Select-Object -First 1)
    Write-Host ("{0,-8} {1}" -f $t, $v)
  } else {
    Write-Host ("{0,-8} NOT FOUND (open a new terminal and check again)" -f $t) -ForegroundColor Yellow
  }
}
Write-Host "`nDone. Close this window and open a new terminal before using the tools."
