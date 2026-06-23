from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__)
    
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
def delete():
    pass


@app.route("/edit/<int:post_id>", methods=['GET', 'POST'])
def edit():
    pass


if __name__ == "__main__":
    app.run()