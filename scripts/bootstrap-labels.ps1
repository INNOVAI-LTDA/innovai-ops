param([string]$Repo = "")
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw "Instale o GitHub CLI (gh)." }
$labels = Get-Content "$PSScriptRoot/labels.json" -Raw | ConvertFrom-Json
foreach ($label in $labels) {
  $args = @("label", "create", $label.name, "--color", $label.color, "--description", $label.description, "--force")
  if ($Repo) { $args += @("--repo", $Repo) }
  & gh @args
  if ($LASTEXITCODE -ne 0) { throw "Falha ao criar label $($label.name)" }
}
