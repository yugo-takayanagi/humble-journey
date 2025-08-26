# src/config.py

import os
from sqlalchemy.orm import DeclarativeBase
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from pathlib import Path  # 👈 この行を追加

# .envファイルのパスを明示的に指定して読み込む
# このファイルの親ディレクトリ(src)の、さらに親がプロジェクトルート
project_root = Path(__file__).parent.parent
dotenv_path = project_root / '.devcontainer/app.env'
load_dotenv(dotenv_path=dotenv_path)  # 👈 このように変更


class Base(DeclarativeBase):
    pass


# 環境変数からデータベース接続情報を取得
POSTGRES_USER = os.environ.get("POSTGRES_USER")
POSTGRES_PASSWORD = os.environ.get("POSTGRES_PASSWORD")
POSTGRES_HOSTNAME = os.environ.get("PGHOST")
POSTGRES_DB = os.environ.get("POSTGRES_DB")

# データベース接続URIを構築
DATABASE_URI = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOSTNAME}/{POSTGRES_DB}"

db = SQLAlchemy(model_class=Base)


def init_sql_alchemy(app):
    app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
    db.init_app(app)
