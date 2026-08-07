from src.predictor import predict_stock

print("Available Stocks")
print("-----------------------")
print("1. Reliance")
print("2. TCS")
print("3. Infosys")
print("4. HDFC Bank")
print("5. SBI")

choice = input("\nEnter Stock Number: ")

stock_map = {
    "1": "Reliance",
    "2": "TCS",
    "3": "Infosys",
    "4": "HDFC Bank",
    "5": "SBI"
}

stock_name = stock_map.get(choice)

if stock_name is None:
    raise ValueError("Invalid Stock Selection")

result = predict_stock(stock_name)

print("\n" + "="*50)
print("AI STOCK PRICE PREDICTION")
print("="*50)

print(f"Stock : {result['stock']}")
print(f"Current Price : ₹{result['current_price']:.2f}")
print(f"Predicted Price : ₹{result['predicted_price']:.2f}")

print("\nModel Performance")
print("---------------------------")
print(f"MAE : {result['mae']:.2f}")
print(f"RMSE : {result['rmse']:.2f}")
print(f"R2 Score : {result['r2']:.4f}")

print("\nRecommendation")
print("---------------------------")
print(result["recommendation"])

print("\nReasons:")
for reason in result["reasons"]:
    print("•", reason)