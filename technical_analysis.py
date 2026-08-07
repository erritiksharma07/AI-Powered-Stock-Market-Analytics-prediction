import pandas as pd
import matplotlib.pyplot as plt
import ta

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("data/raw/Reliance.csv")

# Remove extra rows
df = df.iloc[2:].reset_index(drop=True)

# Rename first column
df.rename(columns={"Price": "Date"}, inplace=True)

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Convert numeric columns
for col in ["Open", "High", "Low", "Close", "Volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df.dropna(inplace=True)

# -----------------------------
# Indicators
# -----------------------------

# Moving Average
df["MA20"] = df["Close"].rolling(20).mean()
df["MA50"] = df["Close"].rolling(50).mean()

# RSI
df["RSI"] = ta.momentum.RSIIndicator(df["Close"]).rsi()

# MACD
macd = ta.trend.MACD(df["Close"])
df["MACD"] = macd.macd()
df["Signal"] = macd.macd_signal()

# Bollinger Bands
bb = ta.volatility.BollingerBands(df["Close"])

df["Upper"] = bb.bollinger_hband()
df["Lower"] = bb.bollinger_lband()

# -----------------------------
# Latest Values
# -----------------------------
latest = df.iloc[-1]

print("\n==============================")
print("LATEST TECHNICAL ANALYSIS")
print("==============================")

print(f"Date : {latest['Date']}")
print(f"Close Price : ₹{latest['Close']:.2f}")
print(f"RSI : {latest['RSI']:.2f}")
print(f"MACD : {latest['MACD']:.2f}")
print(f"Signal : {latest['Signal']:.2f}")

# -----------------------------
# Recommendation
# -----------------------------
print("\nRecommendation")

if latest["RSI"] < 30:
    print("BUY (Oversold)")

elif latest["RSI"] > 70:
    print("SELL (Overbought)")

else:
    print("HOLD")

# -----------------------------
# Price Chart
# -----------------------------
plt.figure(figsize=(15,6))

plt.plot(df["Date"], df["Close"], label="Close")
plt.plot(df["Date"], df["MA20"], label="MA20")
plt.plot(df["Date"], df["MA50"], label="MA50")

plt.legend()
plt.grid()

plt.title("Reliance Price Analysis")

plt.show()

# -----------------------------
# RSI Chart
# -----------------------------
plt.figure(figsize=(15,4))

plt.plot(df["Date"], df["RSI"])

plt.axhline(70,color="red",linestyle="--")
plt.axhline(30,color="green",linestyle="--")

plt.title("RSI")

plt.grid()

plt.show()

# -----------------------------
# MACD Chart
# -----------------------------
plt.figure(figsize=(15,4))

plt.plot(df["Date"], df["MACD"], label="MACD")
plt.plot(df["Date"], df["Signal"], label="Signal")

plt.legend()

plt.grid()

plt.title("MACD")

plt.show()