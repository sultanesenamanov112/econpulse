import streamlit as st

st.title("Is the economy shrinking, or is it just the currency?")
st.write("Kyrgyzstan, Kazakhstan and Uzbekistan")


import os
import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv()
database_url = os.environ["DATABASE_URL"]

with psycopg.connect(database_url) as conn:
    rows = conn.execute("SELECT country, year, value from indicators WHERE indicator = 'growth_pct' ORDER BY country, year").fetchall()

growth = pd.DataFrame(rows, columns=["country", "year", "growth_pct"])
import plotly.express as px

fig = px.line(growth, x="year", y="growth_pct", color="country",
              title="Real GDP growth (%)",
              color_discrete_map={"KAZ": "#1f77b4", "KGZ": "#d62728", "UZB": "#2ca02c"},
              labels={"growth_pct": "Growth (%)", "year": "Year", "country": "Country"})
st.plotly_chart(fig)

with psycopg.connect(database_url) as conn:
    gdp = conn.execute("SELECT country, year, value from indicators WHERE indicator = 'gdp_usd' ORDER BY country, year").fetchall()

gdp = pd.DataFrame(gdp, columns=["country", "year", "gdp_usd"])

fig = px.line(gdp, x="year", y="gdp_usd", color="country",
                title="Nominal GDP (USD)",
                color_discrete_map={"KAZ": "#1f77b4", "KGZ": "#d62728", "UZB": "#2ca02c"},
                labels={"gdp_usd": "GDP (USD)", "year": "Year", "country": "Country"})
st.plotly_chart(fig)

with psycopg.connect(database_url) as conn:
    tenge = conn.execute("SELECT date, rate FROM exchange_rates WHERE currency = 'KZT' ORDER BY date").fetchall()

tenge = pd.DataFrame(tenge, columns=["date", "rate"])

fig = px.line(tenge, x="date", y="rate",
              title="Exchange rate (USD/KZT)",
              labels={"rate": "Exchange rate (USD/KZT)", "date": "Date"})
st.plotly_chart(fig)