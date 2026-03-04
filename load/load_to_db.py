import psycopg2
from config.config import DB_CONFIG
from config.logger import logger
from psycopg2.extras import execute_values
import pandas as pd

def load_to_db(df):
    if df.empty:
        logger.info("No data to insert")
        return

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    df = df.where(pd.notnull(df), None)

    values = [tuple(x) for x in df.to_numpy()]

    insert_query = """
        INSERT INTO stock_prices (
            stock_symbol, trade_date, open_price,
            high_price, low_price, close_price,
            volume, ma7, ma30, ma20,
            bb_upper, bb_lower,
            macd, macd_signal, daily_return
        )
        VALUES %s
        ON CONFLICT (stock_symbol, trade_date)
        DO UPDATE SET
            ma7 = EXCLUDED.ma7,
            ma30 = EXCLUDED.ma30,
            ma20 = EXCLUDED.ma20,
            bb_upper = EXCLUDED.bb_upper,
            bb_lower = EXCLUDED.bb_lower,
            macd = EXCLUDED.macd,
            macd_signal = EXCLUDED.macd_signal,
            daily_return = EXCLUDED.daily_return;
    """

    logger.info(f"Bulk inserting {len(values)} records...")

    execute_values(cur, insert_query, values)

    conn.commit()
    cur.close()
    conn.close()

    logger.info("Bulk insert completed successfully")

def get_last_loaded_date(conn, symbol):
    cur = conn.cursor()
    cur.execute("""
        SELECT MAX(trade_date)
        FROM stock_prices
        WHERE stock_symbol = %s;
    """, (symbol,))
    
    result = cur.fetchone()[0]
    cur.close()
    return result