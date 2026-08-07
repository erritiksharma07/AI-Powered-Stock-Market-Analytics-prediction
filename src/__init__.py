import pandas as pd

STOCKS = {
    "Reliance": "data/raw/Reliance.csv",
    "TCS": "data/raw/TCS.csv",
    "Infosys": "data/raw/Infosys.csv",
    "HDFC Bank": "data/raw/HDFC_Bank.csv",
    "SBI": "data/raw/SBI.csv"
}


def load_stock(stock_name):
    if stock_name not in STOCKS:
        raise ValueError(f"{stock_name} not found!")

    df = pd.read_csv(STOCKS[stock_name])

    # Remove extra rows
    df = df.iloc[2:].reset_index(drop=True)

    # Rename first column
    df.rename(columns={"Price": "Date"}, inplace=True)

    # Date
    df["Date"] = pd.to_datetime(df["Date"])

    # Numeric
    for col in ["Open", "High", "Low", "Close", "Volume"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df.dropna(inplace=True)

    return df