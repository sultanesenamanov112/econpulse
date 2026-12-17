import time

import requests
import pandas as pd


def get_indicator(code, name):
    """Download one World Bank indicator and return it as a clean table."""

    # 1. Ask the World Bank. If it fails, wait 30 seconds and try again, up to 5 times
    url = f"https://api.worldbank.org/v2/country/KGZ;KAZ;UZB/indicator/{code}?format=json&per_page=1000"
    for attempt in range(1, 6):
        try:
            r = requests.get(url, timeout=30)
            r.raise_for_status()
            break
        except requests.exceptions.RequestException:
            print(f"Try {attempt} failed")
            if attempt == 5:
                raise
            time.sleep(30)

    # 2. Turn the rows into a table
    df = pd.DataFrame(r.json()[1])

    # 3. Clean it: three columns, no empty rows, year as a number, clear names
    df = df[["countryiso3code", "date", "value"]].dropna()
    df["date"] = df["date"].astype(int)
    df = df.rename(columns={"countryiso3code": "country", "date": "year", "value": name})

    return df
