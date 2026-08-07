import sys
import os

# ==========================
# Fix Module Import
# ==========================
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

import streamlit as st
import plotly.graph_objects as go

from src.predictor import predict_stock
from src.compare import compare_stocks
from src.news import get_stock_news

# ==========================
# PAGE CONFIG
# ==========================

st.set_page_config(
    page_title="AI Stock Market Analytics",
    page_icon="📈",
    layout="wide"
)

st.title("📈 AI-Powered Stock Market Analytics & Prediction")
st.markdown("---")

# ==========================
# SIDEBAR
# ==========================

st.sidebar.title("📊 Stock Selection")
mode = st.sidebar.radio(
    "Select Mode",
    [
        "Single Stock",
        "Compare Stocks"
    ]
)

stock = st.sidebar.selectbox(
    "Choose Stock",
    [
        "Reliance",
        "TCS",
        "Infosys",
        "HDFC Bank",
        "SBI",
        "ICICI Bank",
        "Axis Bank",
        "Wipro",
        "HCL Tech",
        "Tech Mahindra",
        "Tata Motors",
        "Maruti Suzuki",
        "ITC",
        "HUL",
        "L&T"
    ]
)
company_info = {

    "Reliance": {
        "Company": "Reliance Industries Ltd.",
        "Sector": "Oil & Gas",
        "Industry": "Energy",
        "Founded": "1973",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "TCS": {
        "Company": "Tata Consultancy Services",
        "Sector": "IT",
        "Industry": "Software Services",
        "Founded": "1968",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "Infosys": {
        "Company": "Infosys Ltd.",
        "Sector": "IT",
        "Industry": "Software",
        "Founded": "1981",
        "Headquarter": "Bengaluru",
        "Exchange": "NSE"
    },

    "HDFC Bank": {
        "Company": "HDFC Bank Ltd.",
        "Sector": "Banking",
        "Industry": "Financial Services",
        "Founded": "1994",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "SBI": {
        "Company": "State Bank of India",
        "Sector": "Banking",
        "Industry": "Financial Services",
        "Founded": "1955",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "ICICI Bank": {
        "Company": "ICICI Bank Ltd.",
        "Sector": "Banking",
        "Industry": "Financial Services",
        "Founded": "1994",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "Axis Bank": {
        "Company": "Axis Bank Ltd.",
        "Sector": "Banking",
        "Industry": "Financial Services",
        "Founded": "1993",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "Wipro": {
        "Company": "Wipro Ltd.",
        "Sector": "IT",
        "Industry": "Software",
        "Founded": "1945",
        "Headquarter": "Bengaluru",
        "Exchange": "NSE"
    },

    "HCL Tech": {
        "Company": "HCL Technologies Ltd.",
        "Sector": "IT",
        "Industry": "Software",
        "Founded": "1976",
        "Headquarter": "Noida",
        "Exchange": "NSE"
    },

    "Tech Mahindra": {
        "Company": "Tech Mahindra Ltd.",
        "Sector": "IT",
        "Industry": "Software",
        "Founded": "1986",
        "Headquarter": "Pune",
        "Exchange": "NSE"
    },

    "Tata Motors": {
        "Company": "Tata Motors Ltd.",
        "Sector": "Automobile",
        "Industry": "Automobile",
        "Founded": "1945",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "Maruti Suzuki": {
        "Company": "Maruti Suzuki India Ltd.",
        "Sector": "Automobile",
        "Industry": "Automobile",
        "Founded": "1981",
        "Headquarter": "New Delhi",
        "Exchange": "NSE"
    },

    "ITC": {
        "Company": "ITC Ltd.",
        "Sector": "FMCG",
        "Industry": "Consumer Goods",
        "Founded": "1910",
        "Headquarter": "Kolkata",
        "Exchange": "NSE"
    },

    "HUL": {
        "Company": "Hindustan Unilever Ltd.",
        "Sector": "FMCG",
        "Industry": "Consumer Goods",
        "Founded": "1933",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    },

    "L&T": {
        "Company": "Larsen & Toubro Ltd.",
        "Sector": "Engineering",
        "Industry": "Construction",
        "Founded": "1938",
        "Headquarter": "Mumbai",
        "Exchange": "NSE"
    }

}
if mode == "Compare Stocks":

    selected = st.sidebar.multiselect(
    "Select Stocks",
    [
        "Reliance",
        "TCS",
        "Infosys",
        "HDFC Bank",
        "SBI",
        "ICICI Bank",
        "Axis Bank",
        "Wipro",
        "HCL Tech",
        "Tech Mahindra",
        "Tata Motors",
        "Maruti Suzuki",
        "ITC",
        "HUL",
        "L&T"
    ],
    default=[
        "Reliance",
        "TCS"
    ]
)
else:

    selected = []
# ==================================
# ABOUT
# ==================================

st.sidebar.markdown("---")

with st.sidebar.expander("ℹ️ About", expanded=False):

    # ==========================
    # Developer Info
    # ==========================

    with st.expander("👨‍💻 Developer Information"):

        st.write("**Name:** Ritik Sharma")
        st.write(" B.Tech (Computer Science)")
        

        
    # ==========================
    # Project Info
    # ==========================

    with st.expander("📈 Project Information"):

        st.write("**Project Name:** AI Stock Market Analytics & Prediction")
        st.write("**Version:** 1.0")

        st.write("### Technology Stack")
        st.write("""
- Python
- Streamlit
- Pandas
- Plotly
- Scikit-Learn
- Machine Learning
        """)

        st.write("### Features")
        st.write("""
✅ Stock Prediction

✅ Company Information

✅ Candlestick Chart

✅ Technical Indicators

✅ Portfolio Tracker

✅ Compare Stocks

✅ AI Model Insights

✅ Download Dataset
        """)
       
# ==========================
# LOAD DATA
# ==========================
if mode == "Compare Stocks":

    st.header("📊 Stock Comparison")

    data = compare_stocks(selected)

    import pandas as pd
    import plotly.express as px

    df_compare = pd.DataFrame(data)

    st.dataframe(df_compare, use_container_width=True)

    # Current Price Chart

    fig = px.bar(
        df_compare,
        x="Stock",
        y="Current Price",
        color="Stock"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Predicted Price Chart

    fig = px.bar(
        df_compare,
        x="Stock",
        y="Predicted Price",
        color="Stock"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Recommendation Pie

    fig = px.pie(
        df_compare,
        names="Recommendation"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.stop()
try:
    result = predict_stock(stock)
except Exception as e:
    st.error(e)
    st.stop()

df = result["df"]
news = get_stock_news(stock)

current_price = result["current_price"]
predicted_price = result["predicted_price"]

recommendation = result["recommendation"]
score = result["score"]
reasons = result["reasons"]

mae = result["mae"]
rmse = result["rmse"]
r2 = result["r2"]

# ==========================
# PRICE CARDS
# ==========================

st.header(f"Selected Stock : {stock}")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Current Price",
        f"₹{current_price:.2f}"
    )

with col2:
    delta = predicted_price - current_price

    st.metric(
        "🤖 Predicted Price",
        f"₹{predicted_price:.2f}",
        delta=f"{delta:.2f}"
    )

with col3:

    if "BUY" in recommendation:
        st.success("🟢 BUY")

    elif "SELL" in recommendation:
        st.error("🔴 SELL")

    else:
        st.warning("🟡 HOLD")
        st.markdown("---")

# ==========================
# COMPANY INFORMATION
# ==========================

st.subheader("🏢 Company Information")

info = company_info[stock]

col1, col2 = st.columns(2)

with col1:
    st.write(f"**Company :** {info['Company']}")
    st.write(f"**Sector :** {info['Sector']}")
    st.write(f"**Industry :** {info['Industry']}")

with col2:
    st.write(f"**Founded :** {info['Founded']}")
    st.write(f"**Headquarter :** {info['Headquarter']}")
    st.write(f"**Exchange :** {info['Exchange']}")

st.markdown("---")

# ==========================
# CLOSING PRICE CHART
# ==========================

st.subheader("📈 Closing Price")

fig1 = go.Figure()

fig1.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["Close"],
        mode="lines",
        name="Close Price",
        line=dict(color="blue")
    )
)

fig1.update_layout(
    height=450,
    template="plotly_white"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# ==========================
# CANDLESTICK
# ==========================

st.subheader("🕯️ Candlestick Chart")

fig2 = go.Figure()

fig2.add_trace(
    go.Candlestick(
        x=df["Date"],
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        increasing_line_color="green",
        decreasing_line_color="red"
    )
)

fig2.update_layout(
    height=600,
    xaxis_rangeslider_visible=False,
    template="plotly_white"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ==========================
# VOLUME CHART
# ==========================

st.subheader("📊 Trading Volume")

fig_volume = go.Figure()

fig_volume.add_trace(
    go.Bar(
        x=df["Date"],
        y=df["Volume"],
        name="Volume"
    )
)

fig_volume.update_layout(
    height=350,
    template="plotly_white",
    xaxis_title="Date",
    yaxis_title="Volume"
)

st.plotly_chart(
    fig_volume,
    use_container_width=True
)

# ==========================
# MOVING AVERAGE
# ==========================

st.subheader("📊 Moving Average")

fig3 = go.Figure()

fig3.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["Close"],
        name="Close"
    )
)

fig3.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["MA20"],
        name="MA20"
    )
)

fig3.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["MA50"],
        name="MA50"
    )
)

fig3.update_layout(
    height=450,
    template="plotly_white"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ==========================
# RSI
# ==========================

st.subheader("📉 RSI")

fig4 = go.Figure()

fig4.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["RSI"],
        name="RSI"
    )
)

fig4.add_hline(
    y=70,
    line_dash="dash",
    line_color="red"
)

fig4.add_hline(
    y=30,
    line_dash="dash",
    line_color="green"
)

fig4.update_layout(
    height=350,
    template="plotly_white"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# ==========================
# MACD
# ==========================

st.subheader("📈 MACD")

fig5 = go.Figure()

fig5.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["MACD"],
        name="MACD"
    )
)

fig5.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["Signal"],
        name="Signal"
    )
)

fig5.update_layout(
    height=350,
    template="plotly_white"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

# ==========================
# TECHNICAL VALUES
# ==========================

st.subheader("📊 Technical Indicators")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "RSI",
        f"{df.iloc[-1]['RSI']:.2f}"
    )

with c2:
    st.metric(
        "MACD",
        f"{df.iloc[-1]['MACD']:.2f}"
    )

with c3:
    st.metric(
        "MA20",
        f"₹{df.iloc[-1]['MA20']:.2f}"
    )

st.markdown("---")

# ==========================
# AI Recommendation
# ==========================

st.subheader("🤖 AI Recommendation")

st.write(f"### AI Score : {score}")

for r in reasons:
    st.write("✅", r)

st.markdown("---")

# ==========================
# MODEL PERFORMANCE
# ==========================

st.subheader("📋 Model Performance")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "MAE",
        f"{mae:.2f}"
    )

with c2:
    st.metric(
        "RMSE",
        f"{rmse:.2f}"
    )

with c3:
    st.metric(
        "R² Score",
        f"{r2:.4f}"
    )

st.markdown("---")

# ==========================
# PORTFOLIO TRACKER
# ==========================

st.markdown("---")
st.subheader("💼 Portfolio Tracker")

col1, col2 = st.columns(2)

with col1:
    buy_price = st.number_input(
        "Buy Price (₹)",
        min_value=1.0,
        value=float(current_price)
    )

with col2:
    quantity = st.number_input(
        "Quantity",
        min_value=1,
        value=10
    )

invested = buy_price * quantity

current_value = current_price * quantity

profit = current_value - invested

profit_percent = (profit / invested) * 100

st.markdown("### 📊 Portfolio Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Invested",
    f"₹{invested:,.2f}"
)

c2.metric(
    "Current Value",
    f"₹{current_value:,.2f}"
)

c3.metric(
    "Profit / Loss",
    f"₹{profit:,.2f}",
    delta=f"{profit_percent:.2f}%"
)

if profit >= 0:
    c4.success("🟢 PROFIT")
else:
    c4.error("🔴 LOSS")
    # ==========================
# ==========================
# DOWNLOAD
# ==========================

st.download_button(
    "📥 Download Dataset",
    data=df.to_csv(index=False),
    file_name=f"{stock}.csv",
    mime="text/csv"
)
# ==================================
# FOOTER
# ==================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:gray;">

    <h4>📈 AI Stock Market Analytics & Prediction</h4>

    <p>Developed by <b>Ritik Sharma</b></p>

    <p>B.Tech (Computer Science) 

    <p>Version 1.0 | © 2026 All Rights Reserved</p>

    </div>
    """,
    unsafe_allow_html=True
)