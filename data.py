import yfinance as yf
import pandas as pd
import os

# Create folder if not exists
os.makedirs("data/raw", exist_ok=True)

# Indian Stocks
stocks = {
    "Reliance": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC_Bank": "HDFCBANK.NS",
    "SBI": "SBIN.NS",

    "ICICI_Bank": "ICICIBANK.NS",
    "Axis_Bank": "AXISBANK.NS",
    "Wipro": "WIPRO.NS",
    "HCL_Tech": "HCLTECH.NS",
    "Tech_Mahindra": "TECHM.NS",
    "Tata_Motors": "TATAMOTORS.NS",
    "Maruti_Suzuki": "MARUTI.NS",
    "ITC": "ITC.NS",
    "HUL": "HINDUNILVR.NS",
    "L_and_T": "LT.NS"
}

for company, ticker in stocks.items():
    print(f"Downloading {company}...")

    df = yf.download(
        ticker,
        start="2020-01-01",
        end="2025-12-31",
        progress=False
    )

    filename = f"data/raw/{company.replace(' ', '_')}.csv"
    df.reset_index(inplace=True)
    df.to_csv(filename, index=False)

    print(f"Saved -> {filename}")

print("\nAll Stock Data Downloaded Successfully!")