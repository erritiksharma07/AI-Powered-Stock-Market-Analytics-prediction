import pandas as pd
import matplotlib.pyplot as plt
import ta

# -------------------------------
# Load Data
# -------------------------------

df = pd.read_csv("data/raw/Reliance.csv")

# Extra Header Remove
df = df.iloc[2:].reset_index(drop=True)

# Rename Column
df.rename(columns={"Price": "Date"}, inplace=True)

# Date Convert
df["Date"] = pd.to_datetime(df["Date"])

# Numeric Convert
for col in ["Open", "High", "Low", "Close", "Volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# -------------------------------
# Moving Average
# -------------------------------

df["MA20"] = df["Close"].rolling(20).mean()
df["MA50"] = df["Close"].rolling(50).mean()

# -------------------------------
# RSI
# -------------------------------

df["RSI"] = ta.momentum.RSIIndicator(df["Close"]).rsi()

# -------------------------------
# Graph 1
# -------------------------------

plt.figure(figsize=(15,6))

plt.plot(df["Date"], df["Close"], label="Close Price")
plt.plot(df["Date"], df["MA20"], label="MA20")
plt.plot(df["Date"], df["MA50"], label="MA50")

plt.title("Reliance Stock Analysis")
plt.xlabel("Date")
plt.ylabel("Price")

plt.legend()
plt.grid()

plt.show()

# -------------------------------
# Graph 2
# -------------------------------

plt.figure(figsize=(15,4))

plt.plot(df["Date"], df["RSI"], color="purple")

plt.axhline(70, color="red", linestyle="--")
plt.axhline(30, color="green", linestyle="--")

plt.title("RSI Indicator")

plt.grid()

plt.show()