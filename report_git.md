# Contract check — PR: bad-ai-migration (changed files)

Generated 2026-12-25 12:01 UTC by the [OmniMigrate free contract gate](https://github.com/Mardon-programm/OmniMigrate_Contract_check).
Floor: `min_line_ratio ≥ 0.75` (hard floor 0.75), symbol deletion protection on.
Free tier: up to 100 Python files, 262144 bytes/file. single-file AST only; no cross-file context, no self-heal, no signed audit chain.

## Verdict: BLOCK

**1/3 files accepted; 2 blocked.**

| File | Verdict | Public symbols | Logic lines | Ratio | Findings |
| --- | --- | --- | --- | --- | --- |
| `blog/models.py` | PASS | 1 → 1 | 23 → 18 | 0.7826 | — |
| `blog/utils.py` | BLOCK | 3 → 1 | 20 → 2 | 0.1 | missing-symbols: format_byline, normalize_tags; line-ratio: 0.100 below required 0.750 |
| `blog/views.py` | BLOCK | 3 → 1 | 16 → 2 | 0.125 | missing-symbols: post_create, post_detail; line-ratio: 0.125 below required 0.750 |

## Findings

### `blog/utils.py`

- missing-symbols: format_byline, normalize_tags
- line-ratio: 0.100 below required 0.750
### `blog/views.py`

- missing-symbols: post_create, post_detail
- line-ratio: 0.125 below required 0.750

Exit codes: `0` accepted, `1` shrinkage, `2` policy violation or free-tier limit. For cross-file analysis, self-healing and signed audit evidence: https://omnimigrate-landing.vercel.app/demand/
