import os
import pandas as pd
from sqlalchemy import create_engine

db_user = os.getenv("DATABASE_USER")
db_pass = os.getenv("DATABASE_PASSWORD")
db_host = os.getenv("DATABASE_HOST")
db_port = os.getenv("DATABASE_PORT")
db_name = os.getenv("DATABASE_NAME")

engine = create_engine(f"postgresql+psycopg2://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}")

# Example: load a DataFrame
def load_dataframe(df, table_name):
    df.to_sql(table_name, engine, if_exists="append", index=False)
    print(f"{table_name} loaded into Postgres successfully!")