import sys
import os

# ==========================
# Fix Module Import
# ==========================

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from src.predictor import predict_stock


def compare_stocks(stock_list):

    results = []

    for stock in stock_list:

        try:

            data = predict_stock(stock)

            results.append({
                "Stock": stock,
                "Current Price": round(data["current_price"], 2),
                "Predicted Price": round(data["predicted_price"], 2),
                "Recommendation": data["recommendation"],
                "MAE": round(data["mae"], 2),
                "RMSE": round(data["rmse"], 2),
                "R2 Score": round(data["r2"], 4)
            })

        except Exception as e:

            print(f"Error loading {stock}: {e}")

    return results


if __name__ == "__main__":

    stocks = [
        "Reliance",
        "TCS",
        "Infosys",
        "HDFC Bank",
        "SBI"
    ]

    result = compare_stocks(stocks)

    for r in result:
        print(r)