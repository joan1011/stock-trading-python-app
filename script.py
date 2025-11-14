import requests
import os
import csv
from dotenv import load_dotenv
load_dotenv()
LIMIT = 1000

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
url = f'https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'
response = requests.get(url)
tickers = []
data = response.json()
print(data.keys())
for ticker in data['results']:
    tickers.append(ticker)

example_ticker = {
  "ticker": "BANX",
  "name": "ArrowMark Financial Corp. Common Stock",
  "market": "stocks",
  "locale": "us",
  "primary_exchange": "XNAS",
  "type": "CS",
  "active": "true",
  "currency_name": "usd",
  "cik": "0001578987",
  "composite_figi": "BBG004PP4922",
  "share_class_figi": "BBG004PP4931",
  "last_updated_utc": "2025-11-14T07:05:53.878636571Z"
}
# while 'next_url' in data:
#     print('requesting next page', data['next_url'])
#     response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
#     data = response.json()
#     print(data)
#     for ticker in data['results']:
#         tickers.append(ticker)
print(len(tickers))
print(data)