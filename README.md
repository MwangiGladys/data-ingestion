# Data Ingestion Assignment

This project demonstrates practical data ingestion techniques using Python. It covers extracting, transforming, and loading (ETL) data from six major data sources, ranging from relational and No-SQL databases to various file formats.

## 📁 Project Structure

- `activity_1.py`: Ingestion from **MySQL** using `petl` and `mysql-connector`.
- `activity_2.py`: Ingestion from **CSV**, **Microsoft Excel**, **XML**, and **Apache Parquet**.
- `activity_3_mongodb.py`: Ingestion from **MongoDB** using `pymongo`.

## 🛠️ Technologies & Libraries Used

- **Language:** Python 3.13
- **Databases:** MySQL (Workbench), MongoDB (Compass)
- **Libraries:**
  - `pandas`: For data manipulation and file ingestion (CSV, Excel, XML, Parquet).
  - `petl`: For ETL processes with MySQL.
  - `mysql-connector-python`: To connect Python to the MySQL server.
  - `pymongo`: To interact with the NoSQL MongoDB database.
  - `openpyxl`: Engine for Excel files.
  - `pyarrow`: Engine for Apache Parquet files.

## 🚀 How to Run the Project

### 1. Prerequisites
Ensure you have MySQL and MongoDB servers running on your local machine.

### 2. Install Dependencies
Run the following command to install all necessary libraries:
```bash
pip install pandas openpyxl lxml pyarrow mysql-connector-python pymongo petl

Execution
Run each script individually in your terminal:
python activity_1.py
python activity_2.py
python activity_3_mongodb.py

📝 Observations
Apache Parquet: Used as a high-performance columnar storage format, ideal for large-scale data engineering.

NoSQL vs RDBMS: Demonstrated the difference between structured table storage (MySQL) and flexible document storage (MongoDB).