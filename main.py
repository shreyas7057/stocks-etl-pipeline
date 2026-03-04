import psycopg2
from config.config import DB_CONFIG, STOCKS
from config.logger import logger
from extract.extract_stock import extract_stock_data
from transform.transform_stock import transform_data
from load.load_to_db import load_to_db, get_last_loaded_date

def run_pipeline():
    logger.info("ETL Pipeline Started")

    try:
        conn = psycopg2.connect(**DB_CONFIG)

        for stock in STOCKS:
            logger.info(f"Processing {stock}")

            last_date = get_last_loaded_date(conn, stock)

            if last_date:
                logger.info(f"Fetching data after {last_date}")
                raw_data = extract_stock_data(stock, start_date=last_date)
            else:
                logger.info("First time load - fetching 1 year data")
                raw_data = extract_stock_data(stock)

            if not raw_data.empty:
                transformed = transform_data(raw_data)
                load_to_db(transformed)
                logger.info(f"{stock} loaded successfully")
            else:
                logger.info("No new data found")

        conn.close()
        logger.info("ETL Pipeline Completed Successfully")

    except Exception as e:
        logger.error(f"Pipeline failed: {e}", exc_info=True)


if __name__ == "__main__":
    run_pipeline()