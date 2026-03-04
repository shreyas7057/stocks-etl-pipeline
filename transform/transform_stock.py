import pandas as pd

def transform_data(df):
    df = df.dropna()

    df["ma7"] = df["Close"].rolling(window=7).mean()
    df["ma30"] = df["Close"].rolling(window=30).mean()

    df["daily_return"] = df["Close"].pct_change() * 100

    df["ma20"] = df["Close"].rolling(window=20).mean()
    rolling_std = df["Close"].rolling(window=20).std()

    df["bb_upper"] = df["ma20"] + (rolling_std * 2)
    df["bb_lower"] = df["ma20"] - (rolling_std * 2)

    ema12 = df["Close"].ewm(span=12, adjust=False).mean()
    ema26 = df["Close"].ewm(span=26, adjust=False).mean()

    df["macd"] = ema12 - ema26
    df["macd_signal"] = df["macd"].ewm(span=9, adjust=False).mean()

    df = df.rename(columns={
    "Date": "trade_date",
    "Open": "open_price",
    "High": "high_price",
    "Low": "low_price",
    "Close": "close_price",
    "Volume": "volume"
    })

    df["trade_date"] = pd.to_datetime(df["trade_date"]).dt.date

    return df[[
        "stock_symbol",
        "trade_date",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "volume",
        "ma7",
        "ma30",
        "ma20",
        "bb_upper",
        "bb_lower",
        "macd",
        "macd_signal",
        "daily_return"
    ]]