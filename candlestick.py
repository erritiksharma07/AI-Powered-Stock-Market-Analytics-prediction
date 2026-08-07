import pandas as pd
import mplfinance as mpf

# Load Data
df = pd.read_csv("data/raw/Reliance.csv")

# Remove extra rows
df = df.iloc[2:].reset_index(drop=True)

# Rename column
df.rename(columns={"Price": "Date"}, inplace=True)

# Date format
df["Date"] = pd.to_datetime(df["Date"])

# Convert numeric columns
for col in ["Open", "High", "Low", "Close", "Volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Set Date as Index
df.set_index("Date", inplace=True)

# Remove missing values
df.dropna(inplace=True)

# Plot Candlestick Chart
mpf.plot(
    df,
    type="candle",
    style="yahoo",
    mav=(20, 50),
    volume=True,
    title="Reliance Candlestick Chart",
    figsize=(15,8)
)