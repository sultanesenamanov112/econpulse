import requests

# GDP in current US dollars for Kyrgyzstan, Kazakhstan and Uzbekistan
url = "https://api.worldbank.org/v2/country/KGZ;KAZ;UZB/indicator/NY.GDP.MKTP.CD?format=json&per_page=1000"

# 1. Send the request, but give up if there is no answer for 30 seconds
try:
    r = requests.get(url, timeout=30)
except requests.exceptions.RequestException as error:
    raise SystemExit(f"Could not reach the World Bank: {error}")

# 2. Stop if the server did not say OK
if r.status_code != 200:
    raise SystemExit(f"World Bank returned {r.status_code}, try again later")

# 3. Turn the reply into Python data and look at it
data = r.json()
rows = data[1]

print("Rows:", len(rows))
for row in rows[:70]:
    print(row["countryiso3code"], row["date"], row["value"])
print(rows[0]["value"])