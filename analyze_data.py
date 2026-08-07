import pandas as pd
import matplotlib.pyplot as plt

# CSV Read
df = pd.read_csv("data/raw/Reliance.csv")

# Extra header rows remove
df = df.iloc[2:].reset_index(drop=True)

# Rename first column
df.rename(columns={"Price": "Date"}, inplace=True)

# Date convert
df["Date"] = pd.to_datetime(df["Date"])

# Numeric columns
for col in ["Open", "High", "Low", "Close", "Volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print(df.head())

plt.figure(figsize=(14,6))
plt.plot(df["Date"], df["Close"], color="blue")

plt.title("Reliance Closing Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid(True)
# 20-Day Moving Average
df["MA20"] = df["Close"].rolling(window=20).mean()

# 50-Day Moving Average
df["MA50"] = df["Close"].rolling(window=50).mean()

plt.figure(figsize=(15,6))

plt.plot(df["Date"], df["Close"], label="Close Price", linewidth=1.5)
plt.plot(df["Date"], df["MA20"], label="20-Day MA")
plt.plot(df["Date"], df["MA50"], label="50-Day MA")

plt.title("Reliance Stock Price with Moving Averages")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.grid(True)

plt.show()
