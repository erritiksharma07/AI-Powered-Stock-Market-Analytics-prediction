import yfinance as yf
import os

# Folder create
os.makedirs("data/raw", exist_ok=True)

stocks = {
    "Reliance": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC_Bank": "HDFCBANK.NS",
    "SBI": "SBIN.NS"
}

for name, ticker in stocks.items():

    print(f"Downloading {name}...")

    df = yf.download(
        ticker,
        start="2020-01-01",
        progress=False
    )

    path = f"data/raw/{name}.csv"

    df.to_csv(path)

    print(f"Saved -> {path}")

print("\nAll Stocks Downloaded Successfully!")