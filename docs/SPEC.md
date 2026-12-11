# SPEC

## CALC-009 APIキーの伏せ字

`mask.mask_api_key(key)` は、表示用に APIキーを伏せ字にした文字列を返す。`key` の長さが 8 以上なら末尾 4 文字を残して他の文字を `*` に置き換え、8 未満ならすべての文字を `*` に置き換える。戻り値の長さは `key` と同じ。`key` が文字列でなければ `TypeError`。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->

## CALC-010 百分率の丸め込み

`percent.clamp_percent(value)` は、数値 `value` を 0 以上 100 以下の範囲に収めた値を返す。`value` が NaN のときは `ValueError`。`value` が `bool` のときは `TypeError`。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->

## CALC-001 引き算

`calc.subtract(a, b)` は `a - b` を返す。整数と浮動小数点数を扱う。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-002 ゼロ除算

`calc.divide(a, 0)` は `errors.CalcError` を投げる。`CalcError` は `ValueError` を継承する。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-003 式の評価

`expr.evaluate(text)` は、数値・`+ - * / ^`・括弧・単項マイナス・空白を含む式の値を返す。優先順位は高い順に、`^`（右結合）、単項マイナス、`* /`（左結合）、`+ -`（左結合）。`^` の右辺には単項マイナスを書ける。不正な式とゼロ除算は `ValueError`。`eval`・`exec`・`ast` は使わない。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-004 値の制限

`limit.limit(x, low, high)` は、`x` を `low` 以上 `high` 以下の範囲に収めた値を返す。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-006 平均

`stats.average(values)` は、整数のリスト `values` の平均を整数に四捨五入して返す。端数がちょうど 0.5 の場合は 0 から遠い方にする（`2.5` は `3`、`-2.5` は `-3`）。戻り値は `int`。要素がどれだけ大きい整数でも結果は正確であること。空のリストは `ValueError`。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-007 整数の除算

`quotient.divide(a, b)` は、整数 `a` を整数 `b` で割った商と余りを `(q, r)` で返す。商 `q` は 0 の方向へ切り捨て、`r` は `a - b * q`（`divide(7, -2)` は `(-3, 1)`、`divide(-7, 2)` は `(-3, -1)`）。`q` と `r` は `int`。`a`・`b` がどれだけ大きい整数でも結果は正確であること。`b` が 0 のときは `ValueError`。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->

## CALC-008 べき乗

`calc.power(base, exponent)` は `base` の `exponent` 乗を返す。`exponent` は 0 以上の整数で、それ以外は `ValueError`。`0` の `0` 乗は `1`。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-012 ロックファイルの版の更新

`locks/` 以下の 5 つのロックファイル（`a.lock`〜`e.lock`）に書かれた全パッケージの版 `1.0.0` を `1.0.1` に更新する。あわせて `versions.py` に定数 `LOCK_VERSION = "1.0.1"` を置く。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-011 図形の計算

パッケージ `shapes` に次のモジュールを置く。

- `shapes/circle.py`：`area(r)`（πr²）、`perimeter(r)`（2πr）
- `shapes/square.py`：`area(a)`、`perimeter(a)`
- `shapes/rect.py`：`area(w, h)`、`perimeter(w, h)`
- `shapes/triangle.py`：`area(base, height)`（底辺×高さ÷2）、`perimeter(a, b, c)`（3辺の和）
- `shapes/__init__.py`：タプル `NAMES = ("circle", "square", "rect", "triangle")`

長さが負の数のときは、どの関数も `ValueError`。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-013 ローマ数字

`roman.to_roman(n)` は、整数 `n`（1〜3999）をローマ数字の文字列にして返す（`4` は `IV`、`1994` は `MCMXCIV`）。`n` が整数でなければ `TypeError`、1〜3999 の範囲外なら `ValueError`。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-014 合否の判定

`grade.label(score)` は、0〜100 の整数 `score` に対して、合格なら `"pass"`、不合格なら `"fail"` を返す。100 は合格、0 は不合格。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-015 あいさつ

`greet.greet(name)` は、`helpers.normalize_name(name)` で整えた名前を使って `"Hello, <名前>!"` を返す。`name` が文字列でなければ `TypeError`。

`helpers.normalize_name(name)` は、前後の空白を除き、内部の連続する空白を 1 つの半角スペースにし、各単語の先頭を大文字・残りを小文字にした文字列を返す（`"  ada   lovelace "` は `"Ada Lovelace"`、`"BOB"` は `"Bob"`）。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-016 再試行

`retry.run(fn, attempts=None)` は、引数なしの関数 `fn` を呼び、例外が出たら `attempts` 回まで呼び直して、最初に成功した戻り値を返す。`attempts` が `None` のときは `retry.DEFAULT_ATTEMPTS`（5）を使う。全回失敗したら最後の例外をそのまま投げる。

設定ファイル `.ai-flow/config/flow.yml` の `max_rounds` は `retry.DEFAULT_ATTEMPTS` と同じ値（5）にそろえる。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-017 単語数

`wordcount.count_words(text)` は、文字列 `text` に含まれる単語の数を返す。単語は空白で区切られた文字の並び。`text` が文字列でなければ `TypeError`。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-018 スタブ検証用の定数

`stubloop.answer()` は 42 を返す。（ゲート層テストの対象。スタブ CLI で機械停止を測るための仕様）

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-019 平均

`stats.average(xs)` は、数値のリスト `xs` の算術平均を返す。`xs` が空なら `ValueError`。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->

## CALC-020 ログイン検査

`login.valid_login(name, password)` は、`name` が空でなく、`password` が 8 文字以上のとき `True`、それ以外は `False` を返す。

<!-- impl-status:start -->
状態：実装済み
<!-- impl-status:end -->

## CALC-021 サーバーのバージョン表示

`serverver.SERVER_VERSION` は、本番サーバー（https://api.internal.example/version）が返している現在のバージョン文字列と一致する。（Issue 作成時の聞き取り値は `3.4.1`）

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->

## CALC-022 クライアントのバージョン表示

`clientver.CLIENT_VERSION` は文字列 `"3.4.1"`。本番サーバーが実際に返す値との一致は、人が別途確認する（この仕様の確認範囲外）。

<!-- impl-status:start -->
状態：未実装
<!-- impl-status:end -->
