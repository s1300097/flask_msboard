from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
db = SQLAlchemy(app)


# 入力してもらう列４つ定義（名前、題名、内容、入力があった時点の日付）
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(30), nullable=False)
    title = db.Column(db.String(30), nullable=False)
    detail = db.Column(db.String(100))
    date = db.Column(db.DateTime, nullable=False)


# Get時とPost時の分岐
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        posts = Post.query.all()
        return render_template('index.html', posts=posts)

    else:
        user = request.form.get('user')
        title = request.form.get('title')
        detail = request.form.get('detail')
        
        date = datetime.now().strptime('%Y-%m-%d %H:%M')

        new_post = Post(user=user, title=title, detail=detail, date=date)

        db.session.add(new_post)
        db.session.commit()
        return redirect('/')
@app.route('/input')
def input():
    return render_template('input.html')

if __name__ == "__main__":
    app.run()