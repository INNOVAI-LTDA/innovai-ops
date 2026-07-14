#!/usr/bin/env bash
set -euo pipefail
command -v gh >/dev/null || { echo "Instale o GitHub CLI (gh)."; exit 1; }
repo="${1:-}"
args=()
[[ -n "$repo" ]] && args+=(--repo "$repo")
python3 -c "import json; [print(x['name'], x['color'], x['description'], sep='\t') for x in json.load(open('scripts/labels.json', encoding='utf-8'))]" | while IFS=$'\t' read -r name color description; do
  gh label create "$name" --color "$color" --description "$description" --force "${args[@]}"
done
