# Contract check — Django 2.2 -> Django 5.2 (safe port)

Generated 2026-12-25 12:00 UTC by the [OmniMigrate free contract gate](https://github.com/Mardon-programm/OmniMigrate_Contract_check).
Floor: `min_line_ratio ≥ 0.75` (hard floor 0.75), symbol deletion protection on.
Free tier: up to 100 Python files, 262144 bytes/file. single-file AST only; no cross-file context, no self-heal, no signed audit chain.

## Verdict: PASS

**12/12 files accepted; 0 blocked.**

| File | Verdict | Public symbols | Logic lines | Ratio | Findings |
| --- | --- | --- | --- | --- | --- |
| `blog/__init__.py` | PASS | 0 → 0 | 0 → 0 | 1.0 | — |
| `blog/admin.py` | PASS | 1 → 1 | 6 → 6 | 1.0 | — |
| `blog/forms.py` | PASS | 1 → 1 | 9 → 9 | 1.0 | — |
| `blog/models.py` | PASS | 1 → 1 | 23 → 23 | 1.0 | — |
| `blog/urls.py` | PASS | 0 → 0 | 1 → 1 | 1.0 | — |
| `blog/utils.py` | PASS | 3 → 3 | 20 → 20 | 1.0 | — |
| `blog/views.py` | PASS | 3 → 3 | 16 → 16 | 1.0 | — |
| `blogproj/__init__.py` | PASS | 0 → 0 | 0 → 0 | 1.0 | — |
| `blogproj/settings.py` | PASS | 0 → 0 | 15 → 15 | 1.0 | — |
| `blogproj/urls.py` | PASS | 0 → 0 | 1 → 1 | 1.0 | — |
| `blogproj/wsgi.py` | PASS | 0 → 0 | 2 → 2 | 1.0 | — |
| `manage.py` | PASS | 1 → 1 | 5 → 5 | 1.0 | — |

Exit codes: `0` accepted, `1` shrinkage, `2` policy violation or free-tier limit. For cross-file analysis, self-healing and signed audit evidence: https://omnimigrate-landing.vercel.app/demand/
