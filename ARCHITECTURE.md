# アーキテクチャ — invention-disclosure（モノレポ）

発明者（エンジニア）が特許事務所へ渡す **発明開示資料一式** を作る Claude Code プラグイン。
**言語ではなく法域（jurisdiction）を軸に分割する**のが本リポジトリの設計思想。

## なぜ「言語」でなく「法域」で分けるのか

請求項書式・明細書章立て・段落番号規約などは、単なる翻訳では済まない **制度そのもの**。

| 要素 | JPO | USPTO |
|---|---|---|
| 請求項ラベル | `(イ)(ロ)(ハ)`、`【請求項N】` | `1. A system comprising:` |
| 機能的記載 | 「〜する手段」 | means-plus-function（35 U.S.C. §112(f)） |
| 明細書章立て | `【技術分野】【背景技術】…` | Field / Background / Summary / Detailed Description |
| 段落番号 | 全角 `【００XX】` | `[0001]` |

そのため「英語に直訳して1つにまとめる」のは誤り（JPO式クレームを英語で書くツールになる）。
**共通エンジンは単一ソース、法域固有ルールはパックごとに分離**する。

## ディレクトリ構成

```
invention-disclosure/
├── .claude-plugin/
│   ├── marketplace.json     マーケットプレイス定義
│   └── plugin.json          プラグイン定義（複数スキル同梱）
├── shared/                  ★ 法域非依存の共有エンジン（単一ソース）
│   ├── scripts/             図面HTML→PNG→PPTX、PPTX組立、フォント基盤、画像生成
│   ├── render-tools/        Puppeteer レンダラ（render_html.js）
│   ├── references/          作図・スライド設計など中立リファレンス
│   ├── templates/           中立テンプレート（図面spec・スライド・UIモック・アイデア構造）
│   └── requirements.txt     Python 共有依存
└── skills/
    ├── jp-invention-writeup/   ★ JPOパック（日本特許庁実務）
    │   ├── SKILL.md
    │   ├── phases/             1-expand 〜 4-figures-and-spec
    │   ├── references/         claim-rules.md（イロハ）, jpo-style.md
    │   ├── scripts/            build_spec_docx.py（JPO明細書章立て・全角段落番号）
    │   └── templates/          claims.template.txt, term-definitions.template.md
    └── us-invention-writeup/   ★ USPTOパック（骨子のみ。未完成）
        ├── SKILL.md
        ├── references/         claim-rules.md（comprising / §112(f)）, uspto-style.md
        └── templates/
```

## パス規約

スキル内のドキュメント・コード例では2つの変数を使う:

- `${SHARED}` = `${CLAUDE_PLUGIN_ROOT}/shared` — 共有エンジン
- `${SKILL_DIR}` = `${CLAUDE_PLUGIN_ROOT}/skills/<skill-name>` — 法域固有資産

`${CLAUDE_PLUGIN_ROOT}` は Claude Code がプラグインルートに解決する環境変数。

## 何が共有で何が法域固有か

| 区分 | 内容 | 配置 |
|---|---|---|
| **共通エンジン** | 図面パイプライン、PPTX組立、レンダ基盤、画像生成、作図/スライド設計の指針、アイデア構造テンプレート | `shared/` |
| **法域固有** | 請求項書式、明細書スタイル、技術説明書DOCXビルダ、用語定義の入れ方、請求項テンプレート | `skills/<jur>-invention-writeup/` |
| **横断原則** | オールエレメント・ルール（独立項は最小コア、差別化軸は従属項）、造語の冒頭定義 | 各パックの claim-rules / style に記載（考え方は万国共通、書式は法域別） |

## 法域パックを追加する手順

1. `skills/<jur>-invention-writeup/` を作成
2. `references/claim-rules.md`（その法域のクレーム書式）と `<jur>-style.md`（明細書スタイル）を書く
3. 明細書ビルダ（`scripts/build_spec_*.py`）をその法域の章立てで用意。図面・PPTXは `${SHARED}` をそのまま使う
4. `SKILL.md` に4フェーズのワークフローを記述（`${SHARED}` のスクリプトを参照）
5. `plugin.json` の keywords に法域を追加

## 移行状態（2026-05-28 時点）

- ✅ 共有エンジン（scripts / render-tools / references / templates）を `shared/` に集約
- ✅ JPOパックを `skills/jp-invention-writeup/` に移植、パス参照を `${SHARED}` / `${SKILL_DIR}` に更新
- ✅ USPTOパックは **骨子のみ**（claim-rules / style の雛形）。フェーズ・ビルダは未実装
- ⬜ **今後の課題**: フェーズ1（アイデア膨らまし）・2（説明資料PPTX）は法域非依存度が高く、将来 `shared/phases/` へ昇格して法域間の重複を更に減らせる。現状は各パックが保持。

## 由来

JPOパックは単独リポジトリ `claude-plugin-jp-invention-writeup`（v0.2.0）から移植。
オリジナルは引き続き単独プラグインとしても利用可能。本モノレポは多法域展開用の発展形。
