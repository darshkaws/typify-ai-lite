import os
from flask import Flask, redirect, url_for, session, render_template
from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev_key")

oauth = OAuth(app)
discord = oauth.register(
    name="discord",
    client_id=os.getenv("DISCORD_CLIENT_ID"),
    client_secret=os.getenv("DISCORD_CLIENT_SECRET"),
    access_token_url="https://discord.com/api/oauth2/token",
    authorize_url="https://discord.com/oauth2/authorize",
    api_base_url="https://discord.com/api/",
    client_kwargs={"scope": "identify email"},
)


@app.route("/")
def index():
    return "Typify Dashboard (Lite) – Login via Discord to continue."


@app.route("/login")
def login():
    redirect_uri = url_for("authorized", _external=True)
    return discord.authorize_redirect(redirect_uri)


@app.route("/callback")
def authorized():
    token = discord.authorize_access_token()
    user = discord.get("users/@me").json()
    session["discord_user"] = user
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    user = session.get("discord_user")
    if not user:
        return redirect(url_for("login"))

    # In production: Fetch user stats/profile from DB here
    return render_template("index.html", user=user)


if __name__ == "__main__":
    app.run(debug=False, port=5000)
