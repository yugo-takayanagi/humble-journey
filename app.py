# app.py

from flask import Flask, jsonify  # jsonifyを追加
from src import config
from src.models import User  # Userモデルをインポート

app = Flask(__name__)

# SQLAlchemyの初期化処理を呼び出す
config.init_sql_alchemy(app)

# テーブルを初期化するためのFlaskコマンドを登録


@app.cli.command("init-db")
def init_db_command():
    """データベーステーブルをクリアし、再作成します。"""
    with app.app_context():
        config.db.drop_all()  # 既存のテーブルをすべて削除
        config.db.create_all()  # 新しくテーブルを作成
    print("Initialized the database.")


@app.route("/")
def hello_world():
    # 動作確認のため、新しいユーザーを一人追加してみる
    # 同じusernameは追加できないので、毎回違う名前にするか、
    # 例外処理を追加するのが実践的です。
    try:
        new_user = User(username='user1', email='user1@example.com')
        config.db.session.add(new_user)
        config.db.session.commit()
        return "<p>Hello! A new user has been added.</p>"
    except Exception:
        config.db.session.rollback()  # エラーが起きたら元に戻す
        return "<p>Hello! The user 'user1' already exists.</p>"


# ユーザー一覧を表示する新しいルートを追加
@app.route("/users")
def get_users():
    # データベースから全てのユーザーを取得
    users = User.query.all()

    # ユーザー情報を辞書のリストに変換
    user_list = [
        {"id": user.id, "username": user.username, "email": user.email}
        for user in users
    ]

    # JSON形式でレスポンスを返す
    return jsonify(user_list)
# app.py


app = Flask(__name__)

# SQLAlchemyの初期化処理を呼び出す
config.init_sql_alchemy(app)

# テーブルを初期化するためのFlaskコマンドを登録


@app.cli.command("init-db")
def init_db_command():
    """データベーステーブルをクリアし、再作成します。"""
    with app.app_context():
        config.db.drop_all()  # 既存のテーブルをすべて削除
        config.db.create_all()  # 新しくテーブルを作成
    print("Initialized the database.")


@app.route("/")
def hello_world():
    # 動作確認のため、新しいユーザーを一人追加してみる
    # 同じusernameは追加できないので、毎回違う名前にするか、
    # 例外処理を追加するのが実践的です。
    try:
        new_user = User(username='user1', email='user1@example.com')
        config.db.session.add(new_user)
        config.db.session.commit()
        return "<p>Hello! A new user has been added.</p>"
    except Exception:
        config.db.session.rollback()  # エラーが起きたら元に戻す
        return "<p>Hello! The user 'user1' already exists.</p>"


# ユーザー一覧を表示する新しいルートを追加
@app.route("/users")
def get_users():
    # データベースから全てのユーザーを取得
    users = User.query.all()

    # ユーザー情報を辞書のリストに変換
    user_list = [
        {"id": user.id, "username": user.username, "email": user.email}
        for user in users
    ]

    # JSON形式でレスポンスを返す
    return jsonify(user_list)
