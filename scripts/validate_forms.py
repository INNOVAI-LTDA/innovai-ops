#!/usr/bin/env python3
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
forms_dir = ROOT / '.github' / 'ISSUE_TEMPLATE'
errors = []
seen_ids = {}
required_top = {'name', 'description', 'body'}
allowed_types = {'markdown', 'textarea', 'input', 'dropdown', 'checkboxes'}

for path in sorted(forms_dir.glob('*.yml')):
    try:
        data = yaml.safe_load(path.read_text(encoding='utf-8'))
    except Exception as exc:
        errors.append(f'{path}: YAML inválido: {exc}')
        continue
    if path.name == 'config.yml':
        continue
    if not isinstance(data, dict):
        errors.append(f'{path}: conteúdo deve ser um objeto YAML')
        continue
    missing = required_top - set(data)
    if missing:
        errors.append(f'{path}: campos ausentes: {sorted(missing)}')
    if not isinstance(data.get('body'), list) or not data.get('body'):
        errors.append(f'{path}: body deve ser uma lista não vazia')
        continue
    local_ids = set()
    for i, block in enumerate(data['body'], 1):
        if not isinstance(block, dict):
            errors.append(f'{path}: bloco {i} inválido')
            continue
        typ = block.get('type')
        if typ not in allowed_types:
            errors.append(f'{path}: bloco {i} usa type inválido: {typ}')
        field_id = block.get('id')
        if typ != 'markdown':
            if not field_id:
                errors.append(f'{path}: bloco {i} precisa de id')
            elif field_id in local_ids:
                errors.append(f'{path}: id duplicado no formulário: {field_id}')
            else:
                local_ids.add(field_id)
                seen_ids.setdefault(field_id, []).append(path.name)

if errors:
    print('Falhas de validação:')
    for error in errors:
        print(f'- {error}')
    sys.exit(1)
print(f'OK: {len(list(forms_dir.glob("*.yml")))-1} Issue Forms validados.')
