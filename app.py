from flask import Flask, render_template, request, redirect, flash
from datetime import datetime
import locale

locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')

app = Flask(__name__)
app.secret_key = 'hoge'

class Post:
    __id_num = 0

    def __init__(self, user:str, title:str, detail:str):
        Post.__id_num += 1
        self.id = Post.__id_num
        self.user = user.strip() if user else '匿名'
        self.title = title.strip()
        self.detail = detail.strip()
        self.date = datetime.now().strftime('%Y-%m-%d %H:%M')
        self.replies = []

    def to_dict(self):
        return {
            'id': self.id,
            'user': self.user,
            'title': self.title,
            'detail': self.detail,
            'date': self.date,
            'replies': self.replies
        }
    
posts = [Post("Taro", "Bootstrap", "this course shows you how to create CSS classes from a beginner's level. It starts off with basic HTML declarations, properties, values, and how to include a CSS style sheet with your HTML code. For those of you who are new to CSS and HTML, we show you step-by-step how to create a CSS file and include it in your HTML code, even if you use a cloud server for your hosting.")]

# Get時とPost時の分岐
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        post_list = [post.to_dict() for post in posts]
        return render_template('index.html', posts=post_list, datetime=datetime)

    else:
        user = request.form.get('user')
        title = request.form.get('title')
        detail = request.form.get('detail')

        if title and detail:
            new_post = Post(user=user, title=title, detail=detail)
            posts.append(new_post)
            flash('投稿しました。')
            return redirect('/')

@app.route('/input')
def input():
    return render_template('input.html')
    
    
@app.route("/post/<int:post_id>", methods=['GET', 'POST'])
def detail(post_id):
    post = None
    for p in posts:
        if p.id == post_id:
            post = p
            break
    if post is None:
        return redirect('/')
    
    if request.method == 'GET':
        return render_template("detail.html", post=post)
    else:
        name = request.form.get("name")
        body = request.form.get("body")
        date = datetime.now().strftime('%Y-%m-%d %H:%M')

        if body:
            post.replies.append({"name": name if name else '匿名', "body": body, "date": date})
            return redirect(f"/post/{post_id}")


@app.route("/post/<int:post_id>/delete", methods=['POST'])
def delete(post_id):
    post = None
    for p in posts:
        if p.id == post_id:
            post = p
            break
    if post is None:
        return redirect('/')

    posts.remove(post)
    flash('投稿を削除しました。')

    return redirect('/')


@app.route("/edit/<int:post_id>", methods=['GET', 'POST'])
def edit(post_id):
    post = None
    for p in posts:
        if p.id == post_id:
            post = p
            break
    if post is None:
        return redirect('/')

    if request.method == 'GET':
        return render_template('edit.html', post=post)
    else:
        user = request.form.get('user')
        title = request.form.get('title')
        detail = request.form.get('detail')

        if title and detail:
            post.user = user.strip() if user else '匿名'
            post.title = title.strip()
            post.detail = detail.strip()
            flash('投稿を編集しました。')
            return redirect(f"/post/{post_id}")


if __name__ == "__main__":
    app.run()