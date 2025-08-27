# app.py

from flask import Flask, jsonify  # jsonifyを追加
from src import config
from src.models import User, Title, Comment  # Userモデル、Titleモデル、Commentモデルをインポート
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


# 初期画面、タイトル一覧、繰り返しを用いて


@app.route('/')
def itirann():
    # データベースから全てのタイトルを取得
    titles = Title.query.all()
    message = "感想掲示板"

    return render_template('testapp/listshow.html', titles=titles, message=message)

# タイトル追加


@app.route('/titleadd')
def addtest():
    return render_template('testapp/listadd.html')


@app.route('/result', methods=["POST"])
def resulttest():
    article = request.form["article"]
    new_title = Title(titlename=article)
    config.db.session.add(new_title)
    config.db.session.commit()
    message = "を追加した"
    return render_template('testapp/listresult.html', article=article, message=message)


@app.route('/destroy/<int:id>', methods=["GET"])
def destroy(id):
    title = Title.query.get(id)
    if not title:
        return "指定されたタイトルが見つかりません", 404
    config.db.session.delete(title)
    config.db.session.commit()

    return render_template('testapp/listdestroy.html')


@app.route('/edit/<int:id>')
def edit(id):
    title = Title.query.get(id)
    if not title:
        return "指定されたタイトルが見つかりません", 404
    return render_template('testapp/listedit.html', title=title)


@app.route('/update/<int:id>', methods=["POST"])
def update(id):
    title = Title.query.get(id)
    if not title:
        return "指定されたタイトルが見つかりません", 404
    title.titlename = request.form['titlename']
    config.db.session.commit()
    message = "に編集した"
    return render_template('testapp/listresult.html', article=title.titlename, message=message)


@app.route('/context/<int:id>')
def use_table(id):
    title = Title.query.get(id)
    if not title:
        return "指定されたIDのデータが見つかりません", 404
    comments = Comment.query.all()
    if not comments:
        #        return "指定されたIDのデータが見つかりません", 404
        return render_template('testapp/indexadd.html', title=title)
    return render_template('testapp/indexadd.html', title=title, comments=comments)


@app.route('/context/<int:id>/addco', methods=['POST'])
def add_comment(id):
    title = Title.query.get(id)
    if not title:
        return "指定されたIDのデータが見つかりません", 404
    coarticle = request.form["coarticle"]
    new_comment = Comment(document=coarticle, titleid=title.id)
    config.db.session.add(new_comment)
    config.db.session.commit()
    comments = Comment.query.all()
    if not comments:
        return "指定されたタイトルが見つかりません", 404
    return render_template('testapp/indexadd.html', title=title, comments=comments)


@app.route('/editco/<int:id>')
def editco(id, idco):
    title = Title.query.get(id)
    comment = Comment.query.get(idco)
    if not comment:
        return "指定されたタイトルが見つかりません", 404
    if not comment:
        return "指定されたタイトルが見つかりません", 404
    return render_template('testapp/indexedit.html', title=title, comment=comment)


@app.route('/destroyco/<int:id>')
def destroyco(id, idco):
    title = Title.query.get(id)
    if not title:
        return "指定されたタイトルが見つかりません", 404
    comment = Comment.query.get(idco)
    if not comment:
        return "指定されたタイトルが見つかりません", 404
    config.db.session.delete(comment)
    config.db.session.commit()

    return render_template('testapp/listdestroy.html', title=title)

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
