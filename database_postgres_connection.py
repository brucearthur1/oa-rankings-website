import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

connection = psycopg.connect(
    host=os.getenv("PG_HOST"),
    port=int(os.getenv("PG_PORT", "5432")),
    dbname=os.getenv("PG_DB"),
    user=os.getenv("PG_USER"),
    password=os.getenv("PG_PASSWORD"),
    connect_timeout=15,
    row_factory=dict_row,
    sslmode=os.getenv("PG_SSLMODE", "require"),
)