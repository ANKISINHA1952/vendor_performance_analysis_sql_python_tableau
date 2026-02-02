
# ===============================
# 1. Imports
# ===============================
import pandas as pd
import os
import time
import logging
from sqlalchemy import create_engine


# ===============================
# 2. Paths & folders
# ===============================
DATA_DIR = "data"
LOG_DIR = "logs"
DB_NAME = "inventory.db"

os.makedirs(LOG_DIR, exist_ok=True)


# ===============================
# 3. Logging configuration
# ===============================
logging.basicConfig(
    filename=f"{LOG_DIR}/ingestion_db.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)


# ===============================
# 4. Database engine
# ===============================
engine = create_engine(f"sqlite:///{DB_NAME}")


# ===============================
# 5. Helper function to ingest data
# ===============================
def ingest_db(df, table_name, engine):
    df.to_sql(
        table_name,
        con=engine,
        if_exists="replace",
        index=False
    )


# ===============================
# 6. Main ingestion function
# ===============================
def load_raw_data():
    start_time = time.time()

    for file in os.listdir(DATA_DIR):
        if file.endswith(".csv"):
            file_path = os.path.join(DATA_DIR, file)

            logging.info(f"Reading file: {file}")
            df = pd.read_csv(file_path)

            logging.info(
                f"Ingesting file: {file} | Shape: {df.shape}"
            )
            ingest_db(df, file[:-4], engine)

    end_time = time.time()
    total_time = (end_time - start_time) / 60

    logging.info("Successfully ingested all CSV files into database")
    logging.info(
        f"Total time taken to ingest data: {total_time:.2f} minutes"
    )

    print(f"✅ Data ingestion completed in {total_time:.2f} minutes")


# ===============================
# 7. Run ingestion
# ===============================
if __name__ == "__main__":
    load_raw_data()