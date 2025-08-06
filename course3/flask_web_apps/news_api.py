import requests
from flask import Flask, render_template

api_key_news = "4807a119b46a4b60adce6fbe7f9d82b8"
url = f"https://newsapi.org/v2/top-headlines?apiKey={api_key_news}&q=business"

app = Flask(__name__)


@app.route("/")
def home_page():
    response = requests.get(url)
    articles = response.json()['articles']
    return render_template("files/index.html", html_articles=articles)


if __name__ == "__main__":
    app.run(debug=True)
