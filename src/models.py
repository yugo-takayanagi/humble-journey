# src/models.py

from src.config import db


class User(db.Model):
    __tablename__ = 'users'  # テーブル名を指定

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f'<User {self.username}>'

#タイトル一覧のtable
class Title(db.Model):
    __tablename__ = 'titles'

    id = db.Column(db.Integer, primary_key=True)
    titlename = db.Column(db.String(80), unique=True, nullable=False)

    def __repr__(self):
        return f'<Title {self.titlename}>'

#コメント用のtable
class Comment(db.Model):
    __tablename__ = 'comment'

    idco = db.Column(db.Integer, primary_key=True)
    titleid = db.Column(db.String(80), unique=True, nullable=False)
    document = db.Column(db.String(1000), unique=True, nullable=False)

    def __repr__(self):
        return f'<Comment {self.document}>'
