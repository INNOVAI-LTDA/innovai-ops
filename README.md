# GitHub Work Management Template

Template repository para gerenciar clientes, empresas, clínica, faculdade, pesquisa e projetos de desenvolvimento no mesmo ecossistema do GitHub.

## Incluído

- 10 Issue Forms essenciais;
- operação para projetos com ou sem código;
- blueprint de um Project central;
- catálogo de labels;
- scripts de bootstrap para Bash e PowerShell;
- validação automática dos YAMLs;
- documentação web-first;
- módulos reservados para especializações futuras.

## Comece aqui

1. Leia [`docs/01-quick-start.md`](docs/01-quick-start.md).
2. Marque este repositório como **Template repository**.
3. Crie um repositório operacional com **Use this template**.
4. Siga [`TEMPLATE_SETUP_CHECKLIST.md`](TEMPLATE_SETUP_CHECKLIST.md).

```text
Template repository
    ├── diego-operations
    ├── clinica-operations
    ├── faculdade-2026
    ├── pesquisa
    └── cliente-x
            └── Project central: Work OS
```

## Validação local

```bash
python -m pip install PyYAML
python scripts/validate_forms.py
```

Versão: `0.1.0`
