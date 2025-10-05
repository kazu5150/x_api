"""
X API v2を使用してツイートを取得するスクリプト

このスクリプトは以下の機能を提供します：
1. キーワード検索による最近のツイート取得（過去7日間）
2. 特定ユーザーのツイート取得

使用方法：
    python get_tweets.py
"""

import os
import requests
from dotenv import load_dotenv

# .envファイルから環境変数を読み込み
load_dotenv()

# X API認証情報を環境変数から取得
X_API_KEY = os.getenv('X_API_KEY')
X_API_SECRET = os.getenv('X_API_SECRET')
X_ACCESS_TOKEN = os.getenv('X_ACCESS_TOKEN')
X_ACCESS_SECRET = os.getenv('X_ACCESS_SECRET')
X_BEARER_TOKEN = os.getenv('X_BEARER_TOKEN')  # API v2ではBearer Tokenを使用


def create_headers():
    """
    X API v2用の認証ヘッダーを作成

    Returns:
        dict: Bearer Token認証を含むHTTPヘッダー
    """
    headers = {
        "Authorization": f"Bearer {X_BEARER_TOKEN}",
        "User-Agent": "v2UserTweetsPython"
    }
    return headers


def get_user_tweets(user_id, max_results=10):
    """
    指定されたユーザーのツイートを取得

    X API v2のユーザータイムラインエンドポイントを使用して、
    特定ユーザーの最新ツイートを取得します。

    Args:
        user_id (str): TwitterユーザーID（数値IDの文字列）
        max_results (int): 取得するツイート数（10-100、デフォルト10）

    Returns:
        dict: APIレスポンスJSON
            - data: ツイートデータのリスト
            - meta: メタデータ（結果数など）

    Raises:
        Exception: APIリクエストが失敗した場合
    """
    # エンドポイントURL
    url = f"https://api.twitter.com/2/users/{user_id}/tweets"

    # リクエストパラメータ
    params = {
        'max_results': max_results,
        'tweet.fields': 'created_at,public_metrics,text'  # 取得するフィールド
    }

    # APIリクエスト実行
    response = requests.get(url, headers=create_headers(), params=params)

    # エラーハンドリング
    if response.status_code != 200:
        raise Exception(f"Request returned an error: {response.status_code} {response.text}")

    return response.json()


def search_recent_tweets(query, max_results=10):
    """
    キーワードで最近のツイートを検索（過去7日間）

    X API v2の検索エンドポイントを使用して、
    指定されたキーワードに一致するツイートを検索します。
    無料プランでは過去7日間のツイートのみ検索可能です。

    Args:
        query (str): 検索クエリ（キーワード、ハッシュタグなど）
            例: "Python", "#AI", "from:username"
        max_results (int): 取得するツイート数（10-100、デフォルト10）

    Returns:
        dict: API レスポンスJSON
            - data: ツイートデータのリスト
            - meta: メタデータ（結果数、next_tokenなど）

    Raises:
        Exception: APIリクエストが失敗した場合
    """
    # 検索エンドポイントURL
    url = "https://api.twitter.com/2/tweets/search/recent"

    # リクエストパラメータ
    params = {
        'query': query,  # 検索クエリ
        'max_results': max_results,  # 取得件数
        'tweet.fields': 'created_at,public_metrics,author_id'  # 取得するフィールド
    }

    # APIリクエスト実行
    response = requests.get(url, headers=create_headers(), params=params)

    # エラーハンドリング
    if response.status_code != 200:
        raise Exception(f"Request returned an error: {response.status_code} {response.text}")

    return response.json()


if __name__ == "__main__":
    """
    メイン処理

    キーワード検索の使用例を実行します。
    このブロックはスクリプトが直接実行された場合のみ実行されます。
    """
    # 使用例：キーワード検索
    try:
        print("キーワード検索を実行中...")

        # "Python"というキーワードで最新10件のツイートを検索
        results = search_recent_tweets("Python", max_results=10)

        # レスポンスにツイートデータが含まれているか確認
        if 'data' in results:
            print(f"\n{len(results['data'])}件のツイートを取得しました\n")

            # 各ツイートの情報を表示
            for tweet in results['data']:
                print(f"ID: {tweet['id']}")
                print(f"作成日時: {tweet['created_at']}")
                print(f"テキスト: {tweet['text']}")
                print(f"いいね: {tweet['public_metrics']['like_count']}")
                print(f"リツイート: {tweet['public_metrics']['retweet_count']}")
                print("-" * 80)
        else:
            print("ツイートが見つかりませんでした")

    except Exception as e:
        # エラーが発生した場合の処理
        print(f"エラーが発生しました: {e}")
