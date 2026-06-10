from flask import Flask
from flask import render_template
from flask import request

from scraper.rss_scraper import get_user_data
from analytics.analytics import get_total_movies

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    total_movies = None

    if request.method == "POST":

        username = request.form["username"]

        df = get_user_data(username)

        if df is not None:

            total_movies = get_total_movies(df)

    return render_template(
        "index.html",
        total_movies=total_movies
    )


if __name__ == "__main__":
    app.run(debug=True)