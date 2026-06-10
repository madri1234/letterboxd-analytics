def get_total_movies(df):
    return len(df)


def get_monthly_movies(df):
    return (
        df.groupby(df["date"].dt.to_period("M"))
        .size()
        .reset_index(name="movies_watched")
    )