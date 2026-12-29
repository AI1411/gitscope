# gitscope

Git の履歴から、変更が集中しているファイルや、同じコミットでよく変更されるファイルの組み合わせを見つけます。修正時にあわせて確認したいテストや関連コードを探すためのツールです。

## インストール

Apple Silicon 搭載の macOS 15 以降に対応しています。ビルドには Xcode Command Line Tools が必要です。

```sh
brew install ai1411/tap/gitscope
brew test ai1411/tap/gitscope
```

Homebrew が Python 3.13 を管理し、Blood 0.0.26 はビルド時だけ使用します。

<details>
<summary>ソースから開発する場合</summary>

Blood 0.0.26 と Python 3.13 を用意し、リポジトリ直下で実行します。

```sh
make check
```

</details>

## 拡張機能

`./gitscope . --max-files 100 --include-merges --commits` は上限以下のコミットを集計し、マージは第1親と比較します。各組の下に根拠となるコミットIDを列挙します。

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

- [x] 期間を指定し、ファイルごとに変更を含むコミット数を集計する
- [x] 同時に変更されるファイルの組み合わせを、件数と割合で表示する
- [x] 大規模な一括変更やマージコミットを集計から除外できるようにする
- [x] 集計結果から対象コミットをたどれるようにする

## 設計と実装タスク

[要件定義](docs/requirements.md) · [詳細設計](docs/design.md) · [Issue 一覧](https://github.com/AI1411/gitscope/issues)

P0 は初版、P1 は追加機能です。

<a name="tasks"></a>

| 優先度 | 要件 | タスク | 先行要件 |
| --- | --- | --- | --- |
| P0 | [R01](docs/requirements.md#r01) | [#1 期間を指定して Git の変更履歴を取得する](https://github.com/AI1411/gitscope/issues/1) | なし |
| P0 | [R02](docs/requirements.md#r02) | [#2 変更件数ランキングと基準ファイルを決める](https://github.com/AI1411/gitscope/issues/2) | R01 |
| P0 | [R03](docs/requirements.md#r03) | [#3 同時変更数と基準別の割合を出力する](https://github.com/AI1411/gitscope/issues/3) | R02 |
| P1 | [R04](docs/requirements.md#r04) | [#4 マージと一括変更の除外条件を指定できるようにする](https://github.com/AI1411/gitscope/issues/4) | R02 |
| P1 | [R05](docs/requirements.md#r05) | [#5 共起の根拠となるコミットを表示する](https://github.com/AI1411/gitscope/issues/5) | R03 |
