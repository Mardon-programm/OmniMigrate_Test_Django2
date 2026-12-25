# Legacy Django 2.2 / Python 2.7 mini project

Small but realistic legacy codebase to test the free OmniMigrate contract gate.

    omnimigrate-check --source legacy --output modern --format markdown --out report.md
    omnimigrate-check --source legacy --output broken --format markdown --out report_block.md

`legacy/` is Python 2.7 + Django 2.2 (py2/py3-compatible syntax so Python 3
AST can read the before-side contract). `modern/` is the safe Python 3.12 +
Django 5.2 port; `broken/` simulates an AI migration that dropped a public
helper and shrank logic.
