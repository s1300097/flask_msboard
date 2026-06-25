from flask import Flask, render_template, request, redirect
from datetime import datetime
import locale

locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')

app = Flask(__name__)

# 入力してもらう列４つ定義（名前、題名、内容、入力があった時点の日付）、リスト型
class Post:
    def __init__(self, id:int, user:str, title:str, detail:str):
        self.id = id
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
posts = []

next_id = 1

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
            global next_id
            new_post = Post(id=next_id, user=user, title=title, detail=detail)
            posts.append(new_post)
            next_id += 1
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

        post.replies.append({"name": name, "body": body, "date": date})
        return redirect("/post/" + str(p.id))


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
            return redirect(f'/post/{post_id}')


if __name__ == "__main__":
    app.run()