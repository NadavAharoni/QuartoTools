# Installs what is needed to write Quarto documents and slides with Claude Code on Windows.
#
# Run the whole file:   powershell -ExecutionPolicy Bypass -File .\setup.ps1
# Or paste one section into PowerShell. Each section stands alone, and skips its tool if it is already installed.
# When it is done, close PowerShell and open a new window, so that it sees the new PATH.

# --- Git ---
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  winget install --id Git.Git -e
}

# --- Python ---
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
  winget install --id Python.Python.3.13 -e
}

# --- Quarto ---
if (-not (Get-Command quarto -ErrorAction SilentlyContinue)) {
  winget install --id Posit.Quarto -e
}

# --- Visual Studio Code (optional: delete this section if you do not want it) ---
if (-not (Get-Command code -ErrorAction SilentlyContinue)) {
  winget install --id Microsoft.VisualStudioCode -e
}

# --- Pillow, a Python package the tools use (needs Python, so it picks up the new PATH first) ---
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
python -m pip install pillow

# --- This repository, in $HOME\dev\QuartoTools ---
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
if (-not (Test-Path "$HOME\dev\QuartoTools")) {
  mkdir "$HOME\dev" -Force | Out-Null
  git clone https://github.com/NadavAharoni/QuartoTools.git "$HOME\dev\QuartoTools"
}
