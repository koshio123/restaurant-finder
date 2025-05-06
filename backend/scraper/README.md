# Scraper

外部サイト（例：食べログ、Google Maps）からレストラン情報をクローリング・スクレイピングします。  

## 使用方法

1. 必要な依存関係をインストールします。
    ```bash
    pip install -r requirements.txt
    ```

2. スクレイピングを実行します。
    ```bash
    scrapy crawl restaurants -o restaurants.jl
    ```

3. 結果は `-o`オプションで指定したファイルに保存されます。

## デバッグ方法
Spiderを開発する際に便利なscrapy shellの使い方をまとめる。

1. スクレイピングを行うページのURLを使って、scrapy shellを起動する。
    ```bash
    scrapy shell https://tabelog.com/aichi/A2301/A230112/23055953/
    ```

2. Spider内の処理を試行錯誤する。
    ```python
    >>> # 住所を取得する例
    >>> response.css('.rstinfo-table__address').xpath('string()').get()

    >>> # JSON-LD形式のデータを取得する例
    >>> import json
    >>> json_ld = response.css('script[type="application/ld+json"]::text').get()
    >>> data = json.loads(json_ld)
    ```

## 環境変数

以下の環境変数を `.env` ファイルで設定してください。

- `SCRAPER_API_KEY`: 必要に応じて外部APIを利用する場合のAPIキー
- `OUTPUT_DIR`: スクレイピング結果の保存先ディレクトリ

## 注意事項

- スクレイピング対象のサイトの利用規約を遵守してください。
- 過剰なリクエストを送信しないよう、適切なダウンロード間隔を設定してください（`settings.py` 内の `DOWNLOAD_DELAY` を参照）。

## 今後の予定

- [ ] ラムダからイベント駆動で実行できるようにする
- [ ] スクレイピング結果をDynamoDBに直接保存する機能の実装
- [ ] エラーハンドリングの強化
