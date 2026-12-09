$ErrorActionPreference = "Stop"

# Run from the root of a cloned Git repository.
git rev-parse --show-toplevel | Out-Null
if ($LASTEXITCODE -ne 0) {
    throw "Run this script from the root of a Git repository."
}

if (-not (Get-Command gitleaks -ErrorAction SilentlyContinue)) {
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
        throw "Gitleaks is missing and winget is unavailable. Install Gitleaks from https://github.com/gitleaks/gitleaks/releases, then rerun this script."
    }

    Write-Host "Installing Gitleaks with Windows Package Manager..."
    winget install --exact --id Gitleaks.Gitleaks --accept-package-agreements --accept-source-agreements
    if ($LASTEXITCODE -ne 0) {
        throw "Gitleaks installation failed. Restart PowerShell if needed, then rerun this script."
    }
}

if (-not (Get-Command gitleaks -ErrorAction SilentlyContinue)) {
    throw "Gitleaks was installed but is not yet available in PATH. Close and reopen PowerShell, then rerun this script."
}

Write-Host "Detected Gitleaks:"
gitleaks version

New-Item -ItemType Directory -Force -Path ".githooks" | Out-Null
git config --local core.hooksPath .githooks
if ($LASTEXITCODE -ne 0) {
    throw "Could not configure Git hooksPath."
}

Write-Host ""
Write-Host "Protection installed for this local clone."
Write-Host "A Gitleaks scan will now run before every git push."
Write-Host "GitHub Actions also scans every push and pull request."
