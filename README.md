# JSE Stock Analysis Dashboard

An interactive dashboard for analyzing JSE-listed stocks — price trends, return distributions, volatility, risk-adjusted returns, and cross-stock correlation.

Built with Python and Streamlit.

## Features

- **Key metrics** — current price, annualized return, volatility, Sharpe ratio, best/worst single-day return
- **Price chart** — interactive line chart of closing price over the past year
- **Returns distribution** — histogram of daily returns
- **Correlation matrix** — heatmap showing how selected stocks move relative to each other
- **Sharpe ratio comparison** — bar chart comparing risk-adjusted returns across all tracked stocks

## Stocks Covered

| Company | Ticker |
|---|---|
| Naspers | NPN.JO |
| Shoprite | SHP.JO |
| Sasol | SOL.JO |
| MTN Group | MTN.JO |
| Anglo American | AGL.JO |

## Tech Stack

- **Python**
- **Streamlit** — dashboard framework
- **yfinance** — JSE stock data
- **pandas / numpy** — data processing and statistics
- **Plotly** — interactive charts

## Setup

```bash
git clone https://github.com/LatitaNoholoza/JSE-stock-dashboard.git
cd JSE-stock-dashboard

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

The app opens automatically in your browser at `localhost:8501`.

## Usage

1. Select a stock from the dropdown to view its current price, key metrics, price chart, and returns distribution.
2. Use the multiselect under **Correlation Matrix** to compare two or more stocks at once.
3. The **Sharpe Ratio Comparison** chart at the bottom benchmarks risk-adjusted return across all tracked stocks.

## Author

Latita Noholoza
