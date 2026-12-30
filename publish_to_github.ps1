<#
.SYNOPSIS
  M53 Studio OS — 3-Step Safe GitHub Publish Script (m53-studio-os-public)
.DESCRIPTION
  Runs verify_zero_secrets.py as a hard gate before initializing git, committing,
  and pushing to https://github.com/ma5t3rj/m53-studio-os-public.
.EXAMPLE
  .\publish_to_github.ps1 -GitHubUser ma5t3rj -RepoName m53-studio-os-public
#>
param(
    [string]$GitHubUser = "ma5t3rj",
    [string]$RepoName = "m53-studio-os-public",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "`n[STEP 1/3] Running hard zero-secret & brand-hygiene verification gate..." -ForegroundColor Cyan
python .\verify_zero_secrets.py
if ($LASTEXITCODE -ne 0) {
    Write-Error "ABORTED: verify_zero_secrets.py found leaks. Fix them before publishing!"
    exit 1
}

if ($DryRun) {
    Write-Host "`nDRY RUN COMPLETE — zero git mutations or pushes executed." -ForegroundColor Yellow
    Write-Host "Exact 3 commands to publish m53-studio-os-public:" -ForegroundColor Green
    Write-Host "  1) git init -b main; git add .; git commit -m 'Initial public release: M53 Studio OS'"
    Write-Host "  2) Create empty public repo '$RepoName' at https://github.com/new (uncheck README/license)"
    Write-Host "  3) git remote add origin https://github.com/$GitHubUser/$RepoName.git; git push -u origin main"
    exit 0
}

Write-Host "`n[STEP 2/3] Initializing clean local Git repository & initial commit..." -ForegroundColor Cyan
if (-not (Test-Path ".git")) {
    git init -b main
}
git add .
git status --short

$hasCommit = git rev-parse --verify HEAD 2>$null
if (-not $hasCommit) {
    git commit -m "Initial public release: M53 Studio OS (zero-subscription autonomous studio stack)"
} else {
    git diff --cached --quiet
    if ($LASTEXITCODE -ne 0) {
        git commit -m "Update M53 Studio OS public workflow templates"
    }
}

Write-Host "`n[STEP 3/3] Pushing to GitHub (https://github.com/$GitHubUser/$RepoName.git)..." -ForegroundColor Cyan
$remoteUrl = "https://github.com/$GitHubUser/$RepoName.git"
$hasGh = Get-Command gh -ErrorAction SilentlyContinue
if ($hasGh) {
    gh repo create "$GitHubUser/$RepoName" --public --source=. --remote=origin --push
} else {
    $existingRemote = git remote get-url origin 2>$null
    if (-not $existingRemote) {
        git remote add origin $remoteUrl
    }
    Write-Host "NOTE: Ensure empty public repo '$GitHubUser/$RepoName' exists at https://github.com/new first." -ForegroundColor Yellow
    git push -u origin main
}
Write-Host "`nDONE: Published cleanly to https://github.com/$GitHubUser/$RepoName" -ForegroundColor Green
