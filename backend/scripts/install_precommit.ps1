# Powershell helper to install a git pre-commit hook that blocks committing .env
# Run this from the repo root (where .git folder exists):
#   .\backend\scripts\install_precommit.ps1

$repoRoot = Resolve-Path "..\.." -Relative | ForEach-Object { (Get-Location).Path }
# Better to compute relative to this script location
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$repoRoot = Resolve-Path "$scriptDir\..\..\"
$hookPath = Join-Path $repoRoot '.git\hooks\pre-commit'

$hookContent = @'
#!/bin/sh
# pre-commit hook: prevent committing .env or files named .env.*
FILES=$(git diff --cached --name-only --no-renames)
for f in $FILES; do
  case "$f" in
    .env|.env.*)
      echo "Error: Attempt to commit .env or other env file ('$f'). Aborting commit."
      exit 1
      ;;
  esac
done
exit 0
'@

# Write the hook
Set-Content -Path $hookPath -Value $hookContent -NoNewline -Encoding UTF8

# Try to make it executable (if git bash is available)
try {
    bash -c "chmod +x '$hookPath'" | Out-Null
} catch {
    Write-Host "Note: couldn't run chmod (bash may not be on PATH). The hook is still written to $hookPath"
}

Write-Host "Installed pre-commit hook at $hookPath"
Write-Host "It will prevent committing .env or .env.* files. To remove, delete the hook file."}```