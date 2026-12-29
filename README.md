# gitscope

Git の履歴から、変更が集中しているファイルや、同じコミットでよく変更されるファイルの組み合わせを見つけます。修正時にあわせて確認したいテストや関連コードを探すためのツールです。

> **開発状況**　[Blood](https://github.com/anomalyco/blood) で実装予定の CLI です。現在は設計段階で、以下のコマンドと出力は完成時のイメージです。

## 直近 90 日の変更を調べる

```sh
gitscope . --since 90d
```

```text
Most changed files                 Commits
src/auth/session.ts                     24
tests/auth/session.test.ts              19
src/auth/cookies.ts                     12

Changed with src/auth/session.ts
tests/auth/session.test.ts        18/24  75%
src/auth/cookies.ts                6/24  25%
```

`session.ts` に変更が入った 24 件のうち、18 件で `session.test.ts` も更新されています。残りの 6 件を調べると、テストの追加が必要な変更を見つけられるかもしれません。

同時に変更された回数には、一括整形や機械的な置換も影響します。実際の依存関係を確かめるときは、該当コミットの差分を確認してください。

## 開発計画

- [ ] 期間を指定し、ファイルごとに変更を含むコミット数を集計する
- [ ] 同時に変更されるファイルの組み合わせを、件数と割合で表示する
- [ ] 大規模な一括変更やマージコミットを集計から除外できるようにする
- [ ] 集計結果から対象コミットをたどれるようにする
