import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from src.data_loader import load_stock
from src.recommendation import get_recommendation

# =====================================
# STOCK SELECTION
# =====================================

print("Available Stocks")
print("-----------------------")
print("1. Reliance")
print("2. TCS")
print("3. Infosys")
print("4. HDFC Bank")
print("5. SBI")

choice = input("\nEnter Stock Number: ").strip()

stock_map = {
    "1": "Reliance",
    "2": "TCS",
    "3": "Infosys",
    "4": "HDFC Bank",
    "5": "SBI"
}

stock_name = stock_map.get(choice)

if stock_name is None:
    raise ValueError("Invalid Stock Selection")

# =====================================
# LOAD DATA
# =====================================

df = load_stock(stock_name)

# =====================================
# FEATURE ENGINEERING
# =====================================

df["Prev_Close"] = df["Close"].shift(1)
df["Prev_Open"] = df["Open"].shift(1)
df["Prev_High"] = df["High"].shift(1)
df["Prev_Low"] = df["Low"].shift(1)
df["Prev_Volume"] = df["Volume"].shift(1)

# Next Day Close Price
df["Target"] = df["Close"].shift(-1)

df.dropna(inplace=True)

# =====================================
# FEATURES
# =====================================

X = df[
    [
        "Prev_Close",
        "Prev_Open",
        "Prev_High",
        "Prev_Low",
        "Prev_Volume"
    ]
]

y = df["Target"]

# =====================================
# TRAIN TEST SPLIT
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# =====================================
# MODEL
# =====================================

model = RandomForestRegressor(
    n_estimators=300,
    random_state=42
)

model.fit(X_train, y_train)

# =====================================
# TEST PREDICTION
# =====================================

prediction = model.predict(X_test)

# =====================================
# MODEL ACCURACY
# =====================================

mae = mean_absolute_error(y_test, prediction)
mse = mean_squared_error(y_test, prediction)
rmse = mse ** 0.5
r2 = r2_score(y_test, prediction)

print("\n" + "=" * 50)
print("AI STOCK PRICE PREDICTION")
print("=" * 50)

print(f"Stock : {stock_name}")
print(f"Total Records : {len(df)}")
print(f"Training Data : {len(X_train)}")
print(f"Testing Data : {len(X_test)}")

print("\nMODEL PERFORMANCE")
print("-" * 30)

print(f"MAE : {mae:.2f}")
print(f"MSE : {mse:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R2 SCORE : {r2:.4f}")

# =====================================
# NEXT DAY PREDICTION
# =====================================

latest = X.iloc[[-1]]

next_day_prediction = model.predict(latest)

print("\n" + "=" * 50)
print("NEXT DAY PREDICTION")
print("=" * 50)

print(f"Current Close Price : ₹{df.iloc[-1]['Close']:.2f}")
print(f"Predicted Next Close : ₹{next_day_prediction[0]:.2f}")

# =====================================
# AI RECOMMENDATION
# =====================================

recommendation, score, reasons = get_recommendation(
    df,
    next_day_prediction[0]
)

print("\n" + "=" * 50)
print("AI RECOMMENDATION")
print("=" * 50)

print(f"Score : {score}")
print(f"Recommendation : {recommendation}")

print("\nReasons:")

for i, reason in enumerate(reasons, start=1):
    print(f"{i}. {reason}")

# =====================================
# GRAPH
# =====================================

plt.figure(figsize=(14,6))

plt.plot(
    y_test.values,
    label="Actual Price",
    linewidth=2
)

plt.plot(
    prediction,
    label="Predicted Price",
    linewidth=2
)

plt.title(f"{stock_name} - Actual vs Predicted Price")

plt.xlabel("Test Samples")
plt.ylabel("Closing Price")

plt.legend()

plt.grid(True)

plt.show()