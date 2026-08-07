import ta

def get_recommendation(df, predicted_price):

    # -------------------------
    # Indicators
    # -------------------------

    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()

    df["RSI"] = ta.momentum.RSIIndicator(df["Close"]).rsi()

    macd = ta.trend.MACD(df["Close"])
    df["MACD"] = macd.macd()
    df["Signal"] = macd.macd_signal()

    latest = df.iloc[-1]

    score = 0

    reasons = []

    # -------------------------
    # AI Prediction
    # -------------------------

    if predicted_price > latest["Close"]:
        score += 2
        reasons.append("Predicted price is higher than current price.")

    else:
        score -= 2
        reasons.append("Predicted price is lower than current price.")

    # -------------------------
    # RSI
    # -------------------------

    if latest["RSI"] < 30:
        score += 1
        reasons.append("RSI indicates Oversold.")

    elif latest["RSI"] > 70:
        score -= 1
        reasons.append("RSI indicates Overbought.")

    else:
        reasons.append("RSI is Neutral.")

    # -------------------------
    # Moving Average
    # -------------------------

    if latest["Close"] > latest["MA20"]:
        score += 1
        reasons.append("Price is above MA20.")

    else:
        score -= 1
        reasons.append("Price is below MA20.")

    # -------------------------
    # MACD
    # -------------------------

    if latest["MACD"] > latest["Signal"]:
        score += 1
        reasons.append("MACD is Bullish.")

    else:
        score -= 1
        reasons.append("MACD is Bearish.")

    # -------------------------
    # Final Decision
    # -------------------------

    if score >= 4:
        recommendation = "🟢 STRONG BUY"

    elif score >= 2:
        recommendation = "🟢 BUY"

    elif score >= 0:
        recommendation = "🟡 HOLD"

    elif score >= -2:
        recommendation = "🔴 SELL"

    else:
        recommendation = "🔴 STRONG SELL"

    return recommendation, score, reasons