import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from src.data_loader import load_stock
from src.recommendation import get_recommendation
from src.forecast import forecast_next_30_days


def predict_stock(stock_name):

    # ===============================
    # LOAD DATA
    # ===============================

    df = load_stock(stock_name)

    # ===============================
    # FEATURE ENGINEERING
    # ===============================

    df["Prev_Close"] = df["Close"].shift(1)
    df["Prev_Open"] = df["Open"].shift(1)
    df["Prev_High"] = df["High"].shift(1)
    df["Prev_Low"] = df["Low"].shift(1)
    df["Prev_Volume"] = df["Volume"].shift(1)

    df["Target"] = df["Close"].shift(-1)

    df.dropna(inplace=True)

    # ===============================
    # FEATURES
    # ===============================

    feature_columns = [
        "Prev_Close",
        "Prev_Open",
        "Prev_High",
        "Prev_Low",
        "Prev_Volume"
    ]

    X = df[feature_columns]

    y = df["Target"]

    # ===============================
    # TRAIN TEST SPLIT
    # ===============================

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    # ===============================
    # MODEL
    # ===============================

    model = RandomForestRegressor(
        n_estimators=300,
        random_state=42
    )

    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    # ===============================
    # MODEL PERFORMANCE
    # ===============================

    mae = mean_absolute_error(y_test, prediction)
    mse = mean_squared_error(y_test, prediction)
    rmse = mse ** 0.5
    r2 = r2_score(y_test, prediction)

    # ===============================
    # NEXT DAY PREDICTION
    # ===============================

    latest = X.iloc[[-1]]

    next_day_prediction = model.predict(latest)[0]

    # ===============================
    # 30 DAYS FORECAST
    # ===============================

    forecast_df = forecast_next_30_days(
        model,
        df
    )

    # ===============================
    # AI RECOMMENDATION
    # ===============================

    recommendation, score, reasons = get_recommendation(
        df,
        next_day_prediction
    )

    # ===============================
    # RETURN RESULT
    # ===============================

    return {

        "stock": stock_name,

        "df": df,

        "forecast": forecast_df,

        "current_price": float(df.iloc[-1]["Close"]),

        "predicted_price": float(next_day_prediction),

        "recommendation": recommendation,

        "score": score,

        "reasons": reasons,

        "mae": float(mae),

        "mse": float(mse),

        "rmse": float(rmse),

        "r2": float(r2),

        "prediction": prediction,

        "actual": y_test.values

    }