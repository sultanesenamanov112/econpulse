import os

import pandas as pd
import plotly.express as px
import psycopg
import streamlit as st
from dotenv import load_dotenv

st.title("Is the economy shrinking, or is it just the currency?")
st.write("Kyrgyzstan, Kazakhstan and Uzbekistan")

load_dotenv()
database_url = os.environ["DATABASE_URL"]

# 1. GDP in dollars: what it seems to show
with psycopg.connect(database_url) as conn:
    gdp = conn.execute("SELECT country, year, value from indicators WHERE indicator = 'gdp_usd' ORDER BY country, year").fetchall()

gdp = pd.DataFrame(gdp, columns=["country", "year", "gdp_usd"])

st.write("In dollars, Kazakhstan's GDP fell sharply in 2015 and 2016. It looks like the economy collapsed.")
fig = px.line(gdp, x="year", y="gdp_usd", color="country",
                title="Nominal GDP (USD)",
                log_y = True,
                color_discrete_map={"KAZ": "#1f77b4", "KGZ": "#d62728", "UZB": "#2ca02c"},
                labels={"gdp_usd": "GDP (USD)", "year": "Year", "country": "Country"})
st.plotly_chart(fig)

# 2. Real growth: why that's not the whole story
with psycopg.connect(database_url) as conn:
    rows = conn.execute("SELECT country, year, value from indicators WHERE indicator = 'growth_pct' ORDER BY country, year").fetchall()

growth = pd.DataFrame(rows, columns=["country", "year", "growth_pct"])

st.write("But real growth, which ignores currency changes, stayed positive: Kazakhstan's economy still grew 1.2% in 2015.")
fig = px.line(growth, x="year", y="growth_pct", color="country",
              title="Real GDP growth (%)",
              color_discrete_map={"KAZ": "#1f77b4", "KGZ": "#d62728", "UZB": "#2ca02c"},
              labels={"growth_pct": "Growth (%)", "year": "Year", "country": "Country"})
st.plotly_chart(fig)

# 3. The tenge: what explains the difference
with psycopg.connect(database_url) as conn:
    tenge = conn.execute("SELECT date, rate FROM exchange_rates WHERE currency = 'KZT' ORDER BY date").fetchall()

tenge = pd.DataFrame(tenge, columns=["date", "rate"])

st.write("The reason is the currency. In August 2015 the tenge lost a quarter of its value in two days, so the same economy was worth fewer dollars.")
fig = px.line(tenge, x="date", y="rate",
              title="Exchange rate (USD/KZT)",
              color_discrete_sequence=["#1f77b4"],
              labels={"rate": "Exchange rate (USD/KZT)", "date": "Date"})
st.plotly_chart(fig)
