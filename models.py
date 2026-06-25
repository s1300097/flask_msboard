from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Post(db.Model):
    __tablename__ = 'posts'
    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(50), nullable=False, default='匿名')
    title = db.Column(db.String(100), nullable=False)
    detail = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.now)
    # リレーション設定: この投稿に紐づく返信を取得可能にする
    replies = db.relationship('Reply', backref='parent_post', lazy=True, cascade="all, delete-orphan")

class Reply(db.Model):
    __tablename__ = 'replies'
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)
    name = db.Column(db.String(50), nullable=False, default='匿名')
    body = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.now)