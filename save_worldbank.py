import os

import psycopg
from dotenv import load_dotenv

from worldbank import get_indicator

# World Bank code -> the name we use for it
INDICATORS = {
    "NY.GDP.MKTP.CD": "gdp_usd",
    "NY.GDP.MKTP.KD.ZG": "growth_pct",
    "FP.CPI.TOTL.ZG": "inflation_pct",
}

# One row = one country, one year, one indicator
CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS indicators (
    country   TEXT,
    year      INTEGER,
    indicator TEXT,
    value     DOUBLE PRECISION NOT NULL,
    PRIMARY KEY (country, year, indicator)
)
"""

# Add the row, or update the number if that row is already there
SAVE_ROW = """
INSERT INTO indicators (country, year, indicator, value)
VALUES (%s, %s, %s, %s)
ON CONFLICT (country, year, indicator) DO UPDATE SET value = EXCLUDED.value
"""

# 1. Download everything first
rows = []
for code, name in INDICATORS.items():
    df = get_indicator(code, name)
    print(name, len(df), "rows downloaded")
    for country, year, value in df.values.tolist():
        rows.append((country, year, name, value))

# 2. Read the secret database address from .env
load_dotenv()
database_url = os.environ["DATABASE_URL"]

# 3. Save everything to the database
with psycopg.connect(database_url) as conn:
    with conn.cursor() as cur:
        cur.execute(CREATE_TABLE)
        cur.executemany(SAVE_ROW, rows)

print(len(rows), "rows saved")
