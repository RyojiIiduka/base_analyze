# base_analyze

プロ野球選手のアマチュア時代データ（身体情報・スカウト評価・試合成績）から、プロ入り後の成績を予測するプロジェクト。

まず、チュートリアルで2019〜2022年ドラフト本指名投手を対象に、年別の一軍登板確率・投球回・防御率を予測するモデルを作る。

## ドキュメント

- `AGENTS.md` — プロジェクト方針・データ収集ルール（エージェント向けだが人間にも有効）
- `docs/schema.md` — 収集データCSVの項目定義
- `templates/` — 収集用ひな型（`common/`・`pitcher/`・`batter/`）

## ディレクトリ構成

```
base_analyze/
  ├── AGENTS.md
  ├── docs/
  │   └── schema.md          # データスキーマ定義
  ├── templates/             # 収集用CSVひな型
  │   ├── common/            # 選手基本・身体・スカウト評価
  │   ├── pitcher/           # 投手用（アマ成績・能力・プロ成績）
  │   └── batter/            # 打者用
  ├── data/                  # 収集済みデータ
  ├── notebooks/             # Jupyterノートブック（分析用）
  ├── Dockerfile
  ├── docker-compose.yml
  └── requirements.txt
```

## 環境構築（Docker + Jupyter Lab）

Dockerコンテナ内で Jupyter Lab を使って分析を行う。

### 起動

```bash
docker-compose up --build
```

- `Dockerfile`：jupyter/base-notebook:python-3.11 をベースに requirements.txt のライブラリをインストール（Multi-Stage Build）
- `docker-compose.yml`：ホストの `./notebooks` をコンテナの `/home/jovyan/work/notebooks` にマウント、ポート8888を開放

### アクセス

ブラウザで `http://localhost:8888` を開く（ローカル開発用のため認証は無効化）。

### 主なライブラリ

numpy / pandas / scikit-learn / scipy / matplotlib / seaborn / japanize-matplotlib（`requirements.txt` 参照）

### ノートブックの保存

ホスト側の `./notebooks` に保存すればコンテナ内と同期される。
