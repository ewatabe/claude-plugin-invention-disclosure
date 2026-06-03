# invention-disclosure (Claude Code plugin)

発明者（エンジニア）が **特許事務所へ渡す発明開示資料一式** を作成する Claude Code プラグイン。
発明アイデアを膨らませ、出願審議会・事務所打合せ用の **発明説明資料PPTX**、**請求項**、**図面PPTX**、**技術説明書DOCX** を、対象法域の実務に沿った形式で揃える。

> 「特許明細書を書く」ツールではなく、**発明者が事務所に依頼するための材料（invention disclosure）を整える**ツール。

## モノレポ構成（言語ではなく法域で分割）

```
shared/                          法域非依存の共有エンジン（図面・PPTX・レンダ基盤）
skills/jp-invention-writeup/     JPO（日本特許庁）パック
skills/us-invention-writeup/     USPTO パック（骨子のみ）
```

設計思想と切り分けの詳細は [ARCHITECTURE.md](ARCHITECTURE.md) を参照。

## インストール

### Claude Code の marketplace 経由（推奨）

```
/plugin marketplace add https://github.com/ewatabe/claude-plugin-invention-disclosure
/plugin install invention-disclosure@invention-disclosure
```

ローカルクローンを使う場合:

```
/plugin marketplace add ~/claude-plugin-invention-disclosure
/plugin install invention-disclosure@invention-disclosure
```

### 依存環境

プラグイン install 後、共有エンジンの Python / Node 依存を入れる:

```bash
cd ~/.claude/plugins/<...>/invention-disclosure/shared
pip install -r requirements.txt
cd render-tools && npm install
```

## 使い方

法域に応じてスキルが起動する:

- 日本特許出願 → `jp-invention-writeup` スキル（「特許のアイデアを膨らませたい」「請求項を書きたい」等）
- 米国特許出願 → `us-invention-writeup` スキル（骨子段階）

各スキルは4フェーズの対話的ワークフロー（アイデア膨らまし → 発明説明資料PPTX → 請求項 → 図面＋技術説明書）で資料を生成する。

## ライセンス

MIT
