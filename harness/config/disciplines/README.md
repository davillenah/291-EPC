# `config/disciplines`

Status: **implemented**

One contract per discipline (`<name>.json`): scope, lead agent, derived backlog view, extension points, isolation rules (REC-03). Checked by `tests/disciplines/<name>/test_<name>_contract.py`. Kept out of `src/disciplines`, which holds only code and READMEs.
