# app.py

from flask import Flask, jsonify  # jsonifyを追加
from src import config
from src.models import User, Title  # Userモデル、Titleモデルをインポート
from flask import request, render_template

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

# 初期画面、タイトル一覧、初期


@app.route('/')
def itirann1():
    context = {
        'insert_something1': '映画１',
        'insert_something2': '映画２'
    }
    return render_template('testapp/index.html', context=context)

# 初期画面、タイトル一覧、繰り返しを用いて


@app.route('/r')
def itirann1():
    context = {
        'insert_something1': '映画１',
        'insert_something2': '映画２'
    }
    return render_template('testapp/index.html', context=context)

# タイトル追加


@app.route('/titleadd')
def titleadd():
    new_title = Title(titlename='title1')
    config.db.session.add(new_title)
    config.db.session.commit()
    return "<p>Hello! A new title has been added.</p>"


# タイトル羅列
@app.route("/titlestest")
def get_titles():
    # データベースから全てのタイトルを取得
    titles = Title.query.all()

    # タイトル情報を辞書のリストに変換
    title_list = [
        {"id": title.id, "titlename": title.username}
        for title in titles
    ]

    # JSON形式でレスポンスを返す
    return jsonify(title_list)


# 参考用
@app.route("/test1")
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
@app.route("/userstest")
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
