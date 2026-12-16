import requests
import pandas as pd


def get_indicator(code, name):
    """Download one World Bank indicator and return it as a clean table."""

    # 1. Ask the World Bank, and stop with an error if it did not work
    url = f"https://api.worldbank.org/v2/country/KGZ;KAZ;UZB/indicator/{code}?format=json&per_page=1000"
    r = requests.get(url, timeout=30)
    r.raise_for_status()

    # 2. Turn the rows into a table
    df = pd.DataFrame(r.json()[1])

    # 3. Clean it: three columns, no empty rows, year as a number, clear names
    df = df[["countryiso3code", "date", "value"]].dropna()
    df["date"] = df["date"].astype(int)
    df = df.rename(columns={"countryiso3code": "country", "date": "year", "value": name})

    return df
