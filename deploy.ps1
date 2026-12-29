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
  Start-Sleep -Seconds 3
  $runId = gh run list --limit 1 --json databaseId --jq ".[0].databaseId"
  if ($runId) {
    gh run watch $runId --exit-status
  }
}
