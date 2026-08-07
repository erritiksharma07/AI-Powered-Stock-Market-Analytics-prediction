import pandas as pd

stocks = {
    "Reliance": "data/raw/Reliance.csv",
    "TCS": "data/raw/TCS.csv",
    "Infosys": "data/raw/Infosys.csv",
    "HDFC Bank": "data/raw/HDFC_Bank.csv",
    "SBI": "data/raw/SBI.csv"
}

print("=" * 50)
print("AVAILABLE STOCKS")
print("=" * 50)

for i, stock in enumerate(stocks.keys(), start=1):
    print(f"{i}. {stock}")

choice = int(input("\nSelect Stock : "))

company = list(stocks.keys())[choice - 1]

file = stocks[company]

print(f"\nLoading {company}...")

df = pd.read_csv(file)

df = df.iloc[2:].reset_index(drop=True)

df.rename(columns={"Price": "Date"}, inplace=True)

for col in ["Open", "High", "Low", "Close", "Volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print()

print(company)

print(df.head())