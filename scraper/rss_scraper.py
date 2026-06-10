import feedparser
import pandas as pd

def get_user_data(username):

    url = f"https://letterboxd.com/{username}/rss/"

    feed = feedparser.parse(url)

    data = []

    for entry in feed.entries:

        data.append({
            "title": entry.title,
            "date": entry.published
        })

    df = pd.DataFrame(data)

    if len(df) == 0:
        return None

    df["date"] = pd.to_datetime(
        df["date"],
        utc=True
    )

    return df