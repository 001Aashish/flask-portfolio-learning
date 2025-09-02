from flask import Flask, render_template
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", page="home")


@app.route("/projects")
def projects():
    return render_template("projects.html", page="projects")


@app.route("/skills")
def skills():
    return render_template("skills.html", page="skills")


@app.route("/contact")
def contact():
    return render_template("contact.html", page="contact")


if __name__ == "__main__":
    # Read PORT and FLASK_ENV
    port = int(os.getenv("PORT", "5000"))
    flask_env = os.getenv("FLASK_ENV", "development")
    debug = flask_env == "development"
    app.run(host="0.0.0.0", port=port, debug=debug)
