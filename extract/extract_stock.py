import yfinance as yf
import pandas as pd

def extract_stock_data(symbol, start_date=None):
    if start_date:
        data = yf.download(symbol, start=start_date, interval="1d")
    else:
        data = yf.download(symbol, period="1y", interval="1d")

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data.reset_index(inplace=True)
    data["stock_symbol"] = symbol

    return data