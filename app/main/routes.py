from flask import render_template, request
from . import main_bp
import data

@main_bp.route("/")
def home():
    return render_template("home.html")

@main_bp.route("/about")
def about():
    return render_template("about.html")

@main_bp.route("/resume")
def resume():
    return render_template("resume.html", resume=data.RESUME_DATA)

@main_bp.route("/contact", methods=["GET", "POST"])
def contact():
    success = False
    if request.method == "POST":
        success = True
    return render_template("contact.html", success=success)
