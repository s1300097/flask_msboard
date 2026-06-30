from flask import Flask, render_template, request, redirect, flash
from models import db, Post, Reply
from datetime import datetime
from faker import Faker
import locale
import uuid

locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')

app = Flask(__name__)
app.secret_key = 'hoge'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bulletin.db'
db.init_app(app)

# アプリ起動時にテーブル作成
with app.app_context():
    db.create_all()


# Get時とPost時の分岐
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        page = request.args.get('page', type=int)
        per_page = 10

        if page is None:
            temp_pagination = Post.query.paginate(page=1, per_page=per_page, error_out=False)
            page = temp_pagination.pages
        
        pagination = Post.query.order_by(Post.date).paginate(
            page=page, per_page=per_page, error_out=False
        )
        posts = pagination.items
        return render_template('index.html', posts=posts, pagination=pagination, per_page=per_page)
    
    else:
        user = request.form.get('user') or '匿名'
        title = request.form.get('title')
        detail = request.form.get('detail')

        if title and detail:
            new_post = Post(user=user, title=title, detail=detail)
            db.session.add(new_post)
            db.session.commit()
            flash('投稿しました。')
            return redirect('/')


@app.route('/input')
def input():
    return render_template('input.html')
    
    
@app.route("/post/<int:post_id>", methods=['GET', 'POST'])
def detail(post_id):
    post = Post.query.get_or_404(post_id)
    
    if request.method == 'GET':
        return render_template("detail.html", post=post)
    else:
        name = request.form.get("name") or '匿名'
        body = request.form.get("body")

        if body:
            new_reply = Reply(post_id=post.id, name=name, body=body)
            db.session.add(new_reply)
            db.session.commit()
            flash('返信を投稿しました。')
            return redirect(f"/post/{post_id}")


@app.route("/post/<int:post_id>/delete", methods=['POST'])
def delete(post_id):
    post = Post.query.get_or_404(post_id)

    db.session.delete(post)
    db.session.commit()
    flash('投稿を削除しました。')

    return redirect('/')


@app.route("/edit/<int:post_id>", methods=['GET', 'POST'])
def edit(post_id):
    post = Post.query.get_or_404(post_id)

    if request.method == 'GET':
        return render_template('edit.html', post=post)
    else:
        post.user = request.form.get('user') or '匿名'
        title = request.form.get('title')
        detail = request.form.get('detail')

        if title and detail:
            post.title = title
            post.detail = detail
            db.session.commit()
            flash('投稿を編集しました。')
            return redirect(f"/post/{post_id}")


@app.route("/post/<int:post_id>/reply/<int:reply_id>/edit", methods=['GET', 'POST'])
def edit_reply(post_id, reply_id):
    # post_id と reply_id を両方使い、整合性をチェックする
    reply = Reply.query.filter_by(id=reply_id, post_id=post_id).first_or_404()       

    if request.method == 'GET':
        return render_template("reply_method.html", post_id=post_id, reply=reply)
    else:
        reply.name = request.form.get('name') or '匿名'
        body = request.form.get('body')

        if body:
            reply.body = body
            db.session.commit()
            flash('返信を編集しました。')
            return redirect(f"/post/{post_id}")


@app.route("/post/<int:post_id>/reply/<int:reply_id>/delete", methods=['POST'])
def delete_reply(post_id, reply_id):
    reply = Reply.query.filter_by(id=reply_id, post_id=post_id).first_or_404()
    
    db.session.delete(reply)
    db.session.commit()
    flash('返信を削除しました。')

    return redirect(f"/post/{post_id}")


# 404エラーが発生したときにこの関数が呼ばれる
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.context_processor
def inject_uuid():
    return dict(uuid=uuid)

# コマンドにて flask db-seed とすることで db の操作が可能
@app.cli.command("db-seed")
def seed_db():
    fake = Faker('ja_JP')
    for _ in range(20):
        p = Post(user=fake.user_name(), title=fake.sentence(), detail=fake.text(), date=fake.date_time())
        db.session.add(p)
        
    fake = Faker()
    for _ in range(20):
        p = Post(user=fake.user_name(), title=fake.sentence(), detail=fake.text(), date=fake.date_time())
        db.session.add(p)
    db.session.commit()
    print("ダミーデータの登録が完了しました。")


@app.cli.command("db-reset")
def reset_db():
    """データベースを全削除して初期化する"""
    db.drop_all()
    db.create_all()
    print("データベースを初期化しました。")


if __name__ == "__main__":
    app.run()