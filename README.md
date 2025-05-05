# Restaurant Finder App
個人向けのレストラン検索・まとめアプリです。  
位置情報やジャンルに基づくおすすめ機能、特定ジャンルのまとめレポート作成（例：大阪のカフェをジャンル別にまとめ）、レビューのまとめ機能（例：選択したレストランの人気メニュー）、訪問履歴管理などをサポートします。  
複数のレビュー情報などをまとめるのは、主に生成AIを利用して行います。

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

### Restaurantsテーブル

Primary Key:
- Partition Key: restaurantId (String)

Attributes:
- restaurantId: String - レストラン固有ID
- name: String - 店名
- genre: String - ジャンル (例: "cafe", "ramen")
- area: String - エリア (例: "Nagoya", "Shibuya")
- address: String - 住所
- latitude: Number - 緯度
- longitude: Number - 経度
- phoneNumber: String - 電話番号 (ハイフン無し)
- operatingHours: String - 営業時間 (例: "09:00-18:00")
- holidays: List<String> - 定休日一覧 (例: ["Monday", "Wednesday"]、不定休の場合は空リスト)
- rating: Number - 平均評価
- source: String - 取得元 (例: "Tabelog", "Google")
- imageUrl: String - 画像URL
- updatedAt: String - 最終更新日時 (ISO8601)
- summary
    - famousMenu: String - 人気メニュー
    - reviewSummary: String - レビュー要約

Global Secondary Indexes:
- GenreIndex (ジャンルごとの高評価順クエリ用)
    - PK: genre  
    - SK: rating  

- AreaIndex (エリアごとの高評価順クエリ用)
    - PK: area  
    - SK: rating  

### Reviewsテーブル

Primary Key:
- Partition Key: restaurantId (String)
- Sort Key: createdAt#userId (String) (例: “2025-04-29T12:34:56Z#user-123”)

Attributes:
- restaurantId: String - レストラン固有ID
- userId: String - ユーザ固有ID
- text: String - レビュー本文
- rating: Number - 個別評価
- createdAt: String - 投稿日時 (ISO8601)