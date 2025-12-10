from flask import render_template
from . import blog_bp
import data

@blog_bp.route("/")
def blog_list():
    return render_template("blog_list.html", posts=data.BLOG_POSTS)

@blog_bp.route("/<int:id>")
def blog_post(id):
    post = next((p for p in data.BLOG_POSTS if p["id"] == id), None)
    if not post:
        return "Post not found", 404
    return render_template("blog_post.html", post=post)
