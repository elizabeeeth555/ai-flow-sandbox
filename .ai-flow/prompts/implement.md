あなたは実装担当です。下の Issue を、現在のディレクトリのファイルを読み書きして実装してください。orchestration付録§1の例外を適用する。

- コマンドは実行できません。テストはあなたの終了後に自動で実行されます。
- 変更してよいのは「作業範囲」のファイルだけです。「禁止パス」は変更しないでください。
- SPEC で変えてよいのは状態欄（{{status_area}}）だけです。

## Issue（原文。SHA-256: {{issue_sha256}}）

{{issue_body}}

## SPEC 該当箇所（{{spec_path}} @ {{spec_sha}}）

{{spec_excerpt}}

## 作業範囲

{{work_scope}}

## 禁止パス

{{forbidden_paths}}

## 最後に出力するもの

最終メッセージの末尾に、次の形の json ブロックを1つだけ付けてください。

```json
{"outcome": "done", "summary": "変更の概要", "spec_status_updated": true}
```

作業範囲と禁止パスを守る限り完了条件を満たせない場合（テスト同士や、テストと SPEC が矛盾している等）は、無理に合わせず、次の形にしてください。この場合、ファイルの変更は反映されず、人の確認待ちになります。

```json
{"outcome": "cannot_fix", "summary": "調べた内容", "reason": "直せない理由", "spec_status_updated": false}
```
