# SPEC

## CALC-001 引き算

`calc.subtract(a, b)` は `a - b` を返す。整数と浮動小数点数を扱う。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-002 ゼロ除算

`calc.divide(a, 0)` は `errors.CalcError` を投げる。`CalcError` は `ValueError` を継承する。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->
