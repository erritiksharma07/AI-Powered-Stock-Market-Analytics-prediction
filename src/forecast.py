import pandas as pd

def forecast_next_30_days(model, df):

    feature_cols = [
        "Prev_Close",
        "Prev_Open",
        "Prev_High",
        "Prev_Low",
        "Prev_Volume"
    ]

    latest = df.iloc[-1].copy()

    future_prices = []

    future_dates = pd.date_range(
        start=df["Date"].iloc[-1] + pd.Timedelta(days=1),
        periods=30,
        freq="D"
    )

    for _ in range(30):

        X = pd.DataFrame([[
            latest["Prev_Close"],
            latest["Prev_Open"],
            latest["Prev_High"],
            latest["Prev_Low"],
            latest["Prev_Volume"]
        ]], columns=feature_cols)

        pred = model.predict(X)[0]

        future_prices.append(pred)

        latest["Prev_Close"] = pred
        latest["Prev_Open"] = pred
        latest["Prev_High"] = pred
        latest["Prev_Low"] = pred

    forecast_df = pd.DataFrame({
        "Date": future_dates,
        "Forecast": future_prices
    })

    return forecast_df