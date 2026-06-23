from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


app = Flask(__name__)


# 入力してもらう列４つ定義（名前、題名、内容、入力があった時点の日付）、リスト型
class Post:
    def __init__(self, id:int, user:str, title:str, detail:str):
        self.id = id
        self.user = user.strip()
        self.title = title.strip()
        self.detail = detail.strip()
        self.date = datetime.now()

    def to_dict(self):
        return {
            'id': self.id,
            'user': self.user,
            'title': self.title,
            'detail': self.detail,
            'date': self.date.strftime('%Y-%m-%d %H:%M')
        }
posts = []

next_id = 1

# Get時とPost時の分岐
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        post_list = [post.to_dict() for post in reversed(posts)]
        return post_list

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

if __name__ == "__main__":
    app.run()