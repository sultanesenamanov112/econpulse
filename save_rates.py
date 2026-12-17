import os
from datetime import date, timedelta

import psycopg
import requests
from dotenv import load_dotenv

FIRST_DAY = date(2010, 1, 1)

# One row = one currency on one day. rate = how much of it you need to buy $1
CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS exchange_rates (
    date     DATE,
    currency TEXT,
    rate     DOUBLE PRECISION NOT NULL,
    PRIMARY KEY (date, currency)
)
"""

# Add the row, or update the rate if that row is already there
SAVE_ROW = """
INSERT INTO exchange_rates (date, currency, rate)
VALUES (%s, %s, %s)
ON CONFLICT (date, currency) DO UPDATE SET rate = EXCLUDED.rate
"""

# Read the secret database address from .env
load_dotenv()
database_url = os.environ["DATABASE_URL"]

# 1. Find the last day we already have
with psycopg.connect(database_url) as conn:
    conn.execute(CREATE_TABLE)
    last_day = conn.execute("SELECT MAX(date) FROM exchange_rates").fetchone()[0]

# 2. First run: get everything. Later runs: only the last week and anything new
if last_day is None:
    start = FIRST_DAY
else:
    start = last_day - timedelta(days=7)

# 3. Download the rates
url = f"https://api.frankfurter.dev/v2/rates?base=USD&quotes=KGS,KZT,UZS&from={start}"
r = requests.get(url, timeout=120)
r.raise_for_status()
rows = [(row["date"], row["quote"], row["rate"]) for row in r.json()]
print(len(rows), "rates downloaded, starting from", start)

# 4. Save them
with psycopg.connect(database_url) as conn:
    with conn.cursor() as cur:
        cur.executemany(SAVE_ROW, rows)

print(len(rows), "rates saved")
