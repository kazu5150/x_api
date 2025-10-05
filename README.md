# X API v2 ツイート取得スクリプト

requestsライブラリを使用したX API v2の実装例です。無料プランでツイートの検索と取得が可能です。

## 📋 目次

- [機能](#機能)
- [必要要件](#必要要件)
- [セットアップ](#セットアップ)
- [使い方](#使い方)
- [API制限](#api制限)
- [カスタマイズ](#カスタマイズ)
- [トラブルシューティング](#トラブルシューティング)

## 🚀 機能

このスクリプトは以下の機能を提供します：

- **キーワード検索**: 過去7日間のツイートをキーワードで検索
- **ユーザータイムライン**: 特定ユーザーの最新ツイートを取得
- **詳細な統計情報**: いいね数、リツイート数などのエンゲージメント指標を取得

## 📦 必要要件

- Python 3.7以上
- X (Twitter) Developer アカウント
- X API v2アクセス権限（無料プラン可）

## 🔧 セットアップ

### 1. リポジトリのクローンまたはダウンロード

```bash
cd /path/to/x_api
```

### 2. Python仮想環境の作成と有効化

```bash
# 仮想環境を作成
python3 -m venv myenv

# 仮想環境を有効化（Mac/Linux）
source myenv/bin/activate

# 仮想環境を有効化（Windows）
myenv\Scripts\activate
```

### 3. 必要なライブラリのインストール

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. X Developer Portalでの設定

1. [X Developer Portal](https://developer.twitter.com/en/portal/dashboard)にアクセス
2. Projectを作成（既存のProjectがあればそれを使用）
3. ProjectにAppを追加または作成
4. App設定画面で「Keys and tokens」タブを開く
5. 以下のキーとトークンを生成：
   - API Key and Secret
   - Bearer Token
   - Access Token and Secret（書き込み操作が必要な場合）

### 5. 環境変数の設定

```bash
# .env.exampleをコピー
cp .env.example .env

# .envファイルを編集して認証情報を設定
# テキストエディタで.envを開き、以下の値を設定
```

`.env`ファイルの内容：

```env
X_API_KEY=your_api_key_here
X_API_SECRET=your_api_secret_here
X_ACCESS_TOKEN=your_access_token_here
X_ACCESS_SECRET=your_access_token_secret_here
X_BEARER_TOKEN=your_bearer_token_here
```

**⚠️ 重要**: `.env`ファイルは機密情報を含むため、Gitにコミットしないでください（`.gitignore`に既に追加済み）。

## 💻 使い方

### 基本的な使用方法

```bash
python get_tweets.py
```

デフォルトでは、"Python"というキーワードで最新10件のツイートを検索します。

### コードをカスタマイズして使用

#### 1. キーワード検索

```python
from get_tweets import search_recent_tweets

# 特定のキーワードで検索
results = search_recent_tweets("AI", max_results=20)

# ハッシュタグで検索
results = search_recent_tweets("#機械学習", max_results=15)

# 複数条件での検索
results = search_recent_tweets("Python AND AI", max_results=50)
```

#### 2. 特定ユーザーのツイート取得

```python
from get_tweets import get_user_tweets

# ユーザーIDを指定してツイートを取得
user_id = "1234567890"  # 取得したいユーザーのID
results = get_user_tweets(user_id, max_results=30)
```

### 検索クエリの例

X APIは高度な検索クエリをサポートしています：

| クエリ例 | 説明 |
|---------|------|
| `Python` | "Python"を含むツイート |
| `#AI` | ハッシュタグ"AI"を含むツイート |
| `from:username` | 特定ユーザーのツイート |
| `Python -bot` | "Python"を含み"bot"を含まない |
| `Python OR AI` | "Python"または"AI"を含む |
| `Python lang:ja` | 日本語の"Python"ツイート |

詳細は[X API検索クエリドキュメント](https://developer.twitter.com/en/docs/twitter-api/tweets/search/integrate/build-a-query)を参照してください。

## 📊 API制限

### 無料プラン（Free tier）の制限

- **月間読み取り**: 10,000ツイート
- **月間書き込み**: 1,500ツイート
- **レート制限**: 15分あたり15リクエスト（検索エンドポイント）
- **検索期間**: 過去7日間のツイートのみ

### レート制限の確認

現在の使用状況はX Developer Portalのダッシュボードで確認できます。

## 🎨 カスタマイズ

### 取得するフィールドの変更

`get_tweets.py`の`params`セクションで`tweet.fields`を変更できます：

```python
params = {
    'max_results': max_results,
    'tweet.fields': 'created_at,public_metrics,text,author_id,lang,entities'
}
```

利用可能なフィールド：
- `created_at`: ツイート作成日時
- `public_metrics`: いいね数、リツイート数など
- `author_id`: 投稿者のユーザーID
- `lang`: ツイートの言語
- `entities`: メンション、ハッシュタグ、URLなど

### データの保存

取得したツイートをJSON形式で保存する例：

```python
import json
from get_tweets import search_recent_tweets

results = search_recent_tweets("Python", max_results=100)

# JSONファイルに保存
with open('tweets.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
```

### CSV形式で保存

```python
import csv
from get_tweets import search_recent_tweets

results = search_recent_tweets("Python", max_results=100)

with open('tweets.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', '作成日時', 'テキスト', 'いいね', 'リツイート'])

    for tweet in results.get('data', []):
        writer.writerow([
            tweet['id'],
            tweet['created_at'],
            tweet['text'],
            tweet['public_metrics']['like_count'],
            tweet['public_metrics']['retweet_count']
        ])
```

## 🔍 トラブルシューティング

### 403 Client Forbidden エラー

```
Error: 403 {"detail":"When authenticating requests to the Twitter API v2 endpoints..."}
```

**解決方法**: AppがProjectに紐付けられていることを確認してください。Developer PortalでProjectを開き、Appが関連付けられているか確認します。

### 401 Unauthorized エラー

**解決方法**: Bearer Tokenが正しく設定されているか確認してください。`.env`ファイルの`X_BEARER_TOKEN`を再確認し、必要に応じてトークンを再生成します。

### 429 Rate Limit エラー

**解決方法**: レート制限に達しています。15分待ってから再試行するか、リクエスト頻度を下げてください。

### モジュールが見つからないエラー

```bash
# 仮想環境が有効化されているか確認
which python  # myenv/bin/pythonを指しているはず

# ライブラリを再インストール
pip install -r requirements.txt
```

## 📚 参考資料

- [X API v2 公式ドキュメント](https://developer.twitter.com/en/docs/twitter-api)
- [X Developer Portal](https://developer.twitter.com/en/portal/dashboard)
- [検索クエリの構築方法](https://developer.twitter.com/en/docs/twitter-api/tweets/search/integrate/build-a-query)
- [レート制限について](https://developer.twitter.com/en/docs/twitter-api/rate-limits)

## 📝 ライセンス

このプロジェクトは個人利用および学習目的で自由に使用できます。

## ⚠️ 注意事項

- X APIの利用規約を遵守してください
- 取得したデータの再配布には制限があります
- 大量のリクエストを短時間で送信しないでください
- 個人情報の取り扱いには十分注意してください
