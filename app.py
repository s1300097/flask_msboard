from flask import Flask

app = Flask(__name__)
    
@app.route("/post/<int:post_id>", methods=['GET', 'POST'])
def detail(post_id):
    post = None
    for p in posts:
        if p["id"] == post_id:
            post = p
            break
    if post is None:
        return redirect('/')
    
    if request.method == 'GET':
        return render_template("detail.html", post=post)
    else:
        name = request.form.get("name")
        body = request.form.get("body")

        post["replies"].append({"name": name, "body": body})
        return redirect("/post/" + str(p["id"]))


if __name__ == "__main__":
    app.run()