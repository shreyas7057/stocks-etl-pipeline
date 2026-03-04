# Stock Market ETL Pipeline

## 📌 Overview

This project implements an end-to-end ETL (Extract–Transform–Load) pipeline that collects historical stock market data, performs feature engineering, and stores the processed data into a PostgreSQL database for further analysis.

The pipeline is designed with production-style practices such as incremental data loading, logging, and optimized bulk inserts.

---

## 🏗 Architecture

API → Extract → Transform → Load → PostgreSQL
↓
Logging System

The pipeline fetches stock market data from Yahoo Finance, processes indicators, and loads them efficiently into a relational database.

---

## ⚙️ Technologies Used

* Python
* Pandas
* PostgreSQL
* psycopg2
* Logging module
* Git & GitHub

Libraries:

* yfinance
* psycopg2-binary
* pandas

---

## 📊 Features

### Data Extraction

* Fetches historical stock data using Yahoo Finance API.
* Supports multiple stock symbols.

### Data Transformation

The pipeline computes several technical indicators including:

* 7-Day Moving Average
* 30-Day Moving Average
* 20-Day Moving Average
* Bollinger Bands
* MACD
* MACD Signal
* Daily Returns

### Incremental Loading

Instead of loading the full dataset every time, the pipeline:

* Checks the latest date available in the database
* Fetches only new data

This significantly reduces processing time.

### Bulk Insert Optimization

Data is inserted using optimized bulk operations to reduce database round-trips and improve performance.

### Logging

A centralized logging system records:

* Pipeline start/end
* Data extraction status
* Insert operations
* Errors and failures

Logs are stored in the `logs/` directory.

---

## 🗂 Project Structure

```
stock_etl_project/
│
├── config/
│   ├── config.py
│   └── logger.py
│
├── extract/
│   └── extract_stock.py
│
├── transform/
│   └── transform_stock.py
│
├── load/
│   └── load_to_db.py
│
├── logs/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🗄 Database Schema

Table: `stock_prices`

Columns include:

* stock_symbol
* trade_date
* open_price
* high_price
* low_price
* close_price
* volume
* moving averages
* Bollinger bands
* MACD indicators
* daily_return

The table uses a unique constraint on `(stock_symbol, trade_date)` to prevent duplicate records.

---

## ▶️ How to Run the Project

### 1️⃣ Clone Repository

```
git clone https://github.com/yourusername/stock-etl-pipeline.git
cd stock-etl-pipeline
```

### 2️⃣ Create Virtual Environment

```
python -m venv venv
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Configure Database

Update database credentials in:

```
config/config.py
```

### 5️⃣ Run ETL Pipeline

```
python main.py
```

---

## 📈 Future Improvements

Planned enhancements:

* Workflow orchestration using Apache Airflow
* Data quality validation checks
* Docker containerization
* Cloud deployment
* Real-time streaming ingestion
