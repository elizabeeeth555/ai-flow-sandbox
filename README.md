# ai-flow-sandbox
AI開発フローの検証用repo（フェーズ1-0実証）

## calc

`calc.py` に四則演算の関数を置く。テストは `python3 -m unittest discover -s tests`。

ゼロ除算：`divide(a, 0)` は `errors.CalcError`（`ValueError` を継承）を投げる。
