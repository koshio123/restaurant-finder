# Restaurant Finder App
個人向けのレストラン検索・まとめアプリです。  
位置情報やジャンルに基づくおすすめ機能、特定ジャンルのまとめレポート作成（例：大阪のカフェまとめ）、レビューのまとめ機能（例：選択したレストランの人気メニュー）、訪問履歴管理などをサポートします。  
AWSのサーバレス構成を使ってコストを抑えつつ運用します。

## 🚀 機能一覧
- 定期的なレストラン情報取得（食べログ、Google Maps、etc.）
- おすすめレストラン提案
- 高評価レストランを定期的に通知
- まとめレポート作成（例：愛知県のカフェまとめ）
- レビューまとめ（例：人気メニュー）
- 訪問履歴管理、レビュー記録
- レストラン情報のシェア機能

## 🏗 使用技術
### フロントエンド
- Next.js (Reactベース)
- TypeScript
- Tailwind CSS（スタイリング）
- Map API（Google Maps APIを予定）

### バックエンド
- AWS Lambda（API実装）
- AWS API Gateway
- AWS DynamoDB（レストラン情報/履歴保存）
- AWS S3（画像や静的ファイルのホスティング）

### インフラ構成
- AWS CDK（Infrastructure as Code）
- Serverless構成
- GitHub Actions（CI/CD 自動デプロイ予定）

## 🔧 セットアップ手順（ローカル開発）
1. リポジトリをクローン
    ```bash
    git clone https://github.com/yourname/restaurant-app.git
    cd restaurant-app
    ```
2. フロントエンドセットアップ
    ```bash
    cd frontend
    npm install
    npm run dev
    ```
3. バックエンドセットアップ（ローカルLambdaエミュレートする場合）
    ```bash
    cd ../infrastructure
    npm install
    cdk deploy
    ```

## 📌 注意事項
- フロントエンド、バックエンドともに .env ファイルで環境変数を管理します（例：APIキー、DynamoDBテーブル名など）。  
- 現在、レストラン情報収集は仮データを使って開発中です。本番環境用クローラは後日追加予定です。  
- 個人開発のため、月額コストをできる限り抑える方針です（AWS無料枠活用）。  

## 📅 ロードマップ
- [x] 企画
- [x] 要件定義
- [ ] レストランデータ収集機能の仮実装
- [ ] 画面設計（ワイヤーフレーム）
- [ ] おすすめ機能の開発
- [ ] 履歴管理機能
- [ ] シェア機能
- [ ] 本番デプロイ（V1リリース）

## 🗺 ️アーキテクチャ
### C4 Model

![alt text](docs/c4_context.drawio.svg)

![alt text](docs/c4_container.drawio.svg)

## 💻 データベース設計
