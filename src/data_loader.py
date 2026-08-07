import os
import pandas as pd

# =====================================
# STOCK FILE MAPPING
# =====================================

stock_files = {

    "Reliance": "Reliance.csv",

    "TCS": "TCS.csv",

    "Infosys": "Infosys.csv",

    "HDFC Bank": "HDFC_Bank.csv",

    "SBI": "SBI.csv",

    "ICICI Bank": "ICICI_Bank.csv",

    "Axis Bank": "Axis_Bank.csv",

    "Wipro": "Wipro.csv",

    "HCL Tech": "HCL_Tech.csv",

    "Tech Mahindra": "Tech_Mahindra.csv",

    "Tata Motors": "Tata_Motors.csv",

    "Maruti Suzuki": "Maruti_Suzuki.csv",

    "ITC": "ITC.csv",

    "HUL": "HUL.csv",

    "L&T": "L_and_T.csv"

}


# =====================================
# LOAD STOCK DATA
# =====================================

def load_stock(stock_name):

    # Check stock exists
    if stock_name not in stock_files:
        raise ValueError(f"Stock '{stock_name}' not found.")

    # Project Root
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Data Folder
    DATA_FOLDER = os.path.join(BASE_DIR, "data", "raw")

    # CSV File Path
    file_path = os.path.join(
        DATA_FOLDER,
        stock_files[stock_name]
    )

    # Check file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"\nCSV File Not Found:\n{file_path}"
        )

    # Read CSV
    df = pd.read_csv(file_path)

    # =====================================
    # CLEAN DATA
    # =====================================

    # Remove Yahoo Finance Extra Rows
    df = df.iloc[2:].reset_index(drop=True)

    # Rename Date Column
    if "Price" in df.columns:
        df.rename(columns={"Price": "Date"}, inplace=True)

    # Convert Date
    df["Date"] = pd.to_datetime(df["Date"])

    # Numeric Columns
    numeric_cols = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

    # Remove Missing Values
    df.dropna(inplace=True)

    # Reset Index
    df.reset_index(drop=True, inplace=True)

    return df