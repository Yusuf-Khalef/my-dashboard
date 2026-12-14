import os
import secrets
from urllib.parse import urlencode

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session

from github_api import (
    exchange_code,
    get_github_data,
    get_github_repos,
    get_github_username,
    get_language_stats,
)
from weather_api import get_weather

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

DEMO_USERNAME = "Yusuf-Khalef"

def build_dashboard(username, demo=False):
    github = get_github_data(username)
    repos = get_github_repos(username)
    count = get_language_stats(repos)
    city = request.args.get("city", "").strip() or "brampton"
    weather = get_weather(city)
    return render_template(
        "index.html",
        github=github,
        repos=repos,
        count=count,
        weather=weather,
        demo=demo,
    )


# ROUTES
@app.route("/")
def home():
    token = session.get("access_token")
    if not token:
        return render_template("landing.html")

    username = get_github_username(token)
    if not username:
        session.clear()
        return render_template("landing.html")

    return build_dashboard(username)


@app.route("/demo")
def demo():
    return build_dashboard(DEMO_USERNAME, demo=True)


@app.route("/login")
def login():
    state = secrets.token_urlsafe(16)
    session["oauth_state"] = state
    params = {
        "client_id": os.getenv("GITHUB_CLIENT_ID"),
        "redirect_uri": os.getenv("GITHUB_REDIRECT_URI"),
        "scope": "read:user",
        "state": state,
    }
    return redirect("https://github.com/login/oauth/authorize?" + urlencode(params))


@app.route("/callback")
def callback():
    if request.args.get("error"):
        return "Authentication was denied.", 400

    returned_state = request.args.get("state")
    saved_state = session.pop("oauth_state", None)
    if not saved_state or returned_state != saved_state:
        return "State mismatch.", 400

    code = request.args.get("code")
    token = exchange_code(code)
    if token:
        session["access_token"] = token
        return redirect("/")
    return "Failed to obtain access token.", 400


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)