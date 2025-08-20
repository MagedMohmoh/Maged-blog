from flask import Flask, render_template,request,redirect,url_for
import sqlite3

app = Flask(__name__)

@app.route("/delete/<id>")
def delete(id):
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    conn.execute("DELETE FROM posts WHERE ID= ? ",[id])
    conn.commit()
    conn.close()
    return redirect(url_for('home'))



@app.route("/edit/<id>",methods=['GET','POST'])
def edit(id):
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    post = conn.execute("SELECT * FROM posts WHERE ID=?",[id]).fetchone()
    if request.method == 'POST':
        title= request.form['title']
        content= request.form['content']
        conn.execute("UPDATE posts SET title=? , content= ? WHERE id = ?",(title,content,id))
        conn.commit()
        conn.close()
        return redirect(url_for('home'))
    return render_template("edit.html",post=post)


@app.route("/create",methods=['GET','POST'])
def create():
    if request.method == "POST":
        title= request.form['title']
        content = request.form['content']
        conn = sqlite3.connect('database.db')
        conn.row_factory = sqlite3.Row
        conn.execute("INSERT INTO posts (title,content) VALUES(?,?)" ,(title,content))
        conn.commit()
        conn.close()
        return redirect(url_for('home'))
    return render_template("create.html")

@app.route("/")
def home():    
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row 
    posts_b = conn.execute("SELECT * FROM posts").fetchall()
    return render_template("index.html", posts_f=posts_b)

@app.route("/post/<int:post_id>")
def post(post_id):
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    post_data = conn.execute("SELECT * FROM posts WHERE id = ?", (post_id,)).fetchone()
    return render_template("post.html", post=post_data)

if __name__ == "__main__":
    app.run(debug=True)                                    







































    