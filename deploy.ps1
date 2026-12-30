param(
  [string]$Message = "Update Engineering Mysteries with Camber bio site"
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
  Write-Host "Waiting for GitHub Pages build to finish..."
  for ($i = 0; $i -lt 24; $i++) {
    Start-Sleep -Seconds 3
    $b = gh api repos/engmysterylab/engmysterylab.github.io/pages/builds/latest 2>$null | ConvertFrom-Json
    if ($b -and $b.status -eq "built" -and $b.commit -eq (git rev-parse HEAD)) {
      Write-Host "Deployed commit $($b.commit) cleanly!"
      exit 0
    }
  }
  Write-Host "Push succeeded; Pages build status: $($b.status) (commit $($b.commit))"
}
