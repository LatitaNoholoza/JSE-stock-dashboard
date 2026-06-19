import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px


st.set_page_config(page_title="Stock Price Dashboard", layout="wide")

STOCKS = {"Naspers": "NPN.JO", "Shoprite": "SHP.JO", "Sasol": "SOL.JO", "MTN": "MTN.JO", "Anglo American": "AGL.JO"}

# Function to fetch stock data with caching
@st.cache_data(ttl=3600)
def data_fetcher(ticker):
    df = yf.download(ticker, period="1y", interval="1d")
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)  # Flatten MultiIndex columns
    return df

# Metric function to calculate annualized return and volatility
def calculate_metrics(ticker):
    df = data_fetcher(ticker)
    returns = df["Close"].pct_change() #Daily returns
    annual_return = returns.mean() * 252 # Annualized returns
    volatility = returns.std() * np.sqrt(252)
    sharpe_ratio = annual_return / volatility
    current_price = df["Close"].iloc[-1]
    best_day = returns.max()
    worst_day = returns.min()

    return returns,annual_return, volatility, sharpe_ratio, current_price, best_day, worst_day

# Streamlit app layout
st.title("Stock Price Dashboard")
selected_stock = st.selectbox("Select a stock:", list(STOCKS.keys()))
stock_ticker = STOCKS[selected_stock]
returns, annual_return, volatility, sharpe_ratio, current_price, best_day, worst_day = calculate_metrics(stock_ticker)

col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric("Current Price", f"R{current_price:.2f}")
col2.metric("Annualized Return", f"{annual_return:.2%}")
col3.metric("Volatility", f"{volatility:.2%}")
col4.metric("Sharpe Ratio", f"{sharpe_ratio:.2f}")
col5.metric("Best Day", f"{best_day:.2%}")
col6.metric("Worst Day", f"{worst_day:.2%}")

# Annuallised return plot
df = data_fetcher(stock_ticker)

fig_price = go.Figure()
fig_price.add_trace(go.Scatter(x=df.index, y=df["Close"], mode="lines", name=selected_stock))
fig_price.update_layout(title=f"{selected_stock} Price Over the Last Year", xaxis_title ="Date", yaxis_title="Price (ZAR)", template="plotly_dark")

st.plotly_chart(fig_price, use_container_width=True)

fig_returns = px.histogram(returns, nbins=50, title=f"{selected_stock} Daily Returns Distribution", labels={"value": "Daily Returns"}, template="plotly_dark")
st.plotly_chart(fig_returns, use_container_width=True)

# Correlation Matrix

st.subheader("Correlation Matrix of Selected Stocks")
selected_stocks = st.multiselect("Select stocks for correlation analysis:", list(STOCKS.keys()), default=list(STOCKS.keys()))
if len(selected_stocks) > 1:
    selected_tickers = [STOCKS[stock] for stock in selected_stocks]
    combined_df = pd.DataFrame()
    for ticker in selected_tickers:
        df_temp = data_fetcher(ticker)
        combined_df[ticker] = df_temp["Close"]
    correlation_matrix = combined_df.corr()

    fig_corr = px.imshow(correlation_matrix, text_auto=True, title="Correlation Matrix", color_continuous_scale="Viridis", template="plotly_dark")
    st.plotly_chart(fig_corr, use_container_width=True)
else:
    st.warning("Please select at least two stocks to display the correlation matrix.")

# Sharpe Ratio Comparison
st.subheader("Sharpe Ratio Comparison")
sharpe_ratios = {}
for stock, ticker in STOCKS.items():
    _, annual_return, volatility, sharpe_ratio, _, _, _ = calculate_metrics(ticker)
    sharpe_ratios[stock] = sharpe_ratio
sharpe_df = pd.DataFrame(list(sharpe_ratios.items()), columns=["Stock", "Sharpe Ratio"])
fig_sharpe = px.bar(sharpe_df, x="Stock", y="Sharpe Ratio", title="Sharpe Ratio Comparison", template="plotly_dark")
st.plotly_chart(fig_sharpe, use_container_width=True)

