param(
  [string]$Message = "Update Engineering Mystery Lab bio site"
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

python build_cases.py
if ($LASTEXITCODE -ne 0) { throw "build_cases.py failed" }

git add -A
$changes = git status --porcelain
if (-not $changes) {
  Write-Host "No changes to deploy."
  exit 0
}

git commit -m $Message
if ($LASTEXITCODE -ne 0) { throw "git commit failed" }

git push origin main
if ($LASTEXITCODE -ne 0) { throw "git push failed" }

if (Get-Command gh -ErrorAction SilentlyContinue) {
  gh run watch --exit-status
}
