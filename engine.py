# engine.py is used for calculating metrics like RSI and SMA using CoinGeko and pandas-ta

# imports

import os
import time
import pandas as pd
import requests
from dotenv import load_dotenv

from crypto_currencies import get_symbol

load_dotenv()

# variables

API_KEY = os.getenv("COINGECKO_CRYPTO_API_KEY")
BASE_URL = "https://api.coingecko.com/api/v3/"

# functions

def ping_coingeko_api():
    # pings the coingeko API using authenthication
    # mainly used to test and to determine if the API key is valid and working
    url = f"{BASE_URL}ping"
    headers = {"x-cg-demo-api-key": API_KEY}

    response = requests.get(url, headers=headers)

    print(response.status_code)
    print(response.json())

# ping_coingeko_api() uncomment this line to test
# run python engine.py to test if the API is working correctly. If it is, you should see "200" sttus code printed in your terminal

def manual_ratelimit():
    # manually rate limit the API calls to avoid hitting the rate limit
    # this is a simple implementation and can be improved
    time.sleep(10) # sleep for 10 seconds between API calls

def get_crypto_data(crypto_id, vs_currency, days, symbol):
    # url of the crypto currency wanted to track
    url = f"{BASE_URL}simple/price"
    headers = {"x-cg-demo-api-key": API_KEY}
    params = {
        "vs_currencies": vs_currency,
        "ids": crypto_id,
        "symbols": symbol,
        "include_last_updated_at": "true",
        "include_24hr_vol": "true",
        "include_24hr_change": "true",
        "include_market_cap": "true"
    } 

    response = requests.get(url, params=params, headers=headers)
    # print(response.json()) include if you want to print

    raw_data = response.json()

    return organize_data(raw_data, crypto_id, vs_currency, days, symbol)

def get_price_history(crypto_id, vs_currency, days):
    manual_ratelimit()
    # simple/price only gives one price for right now, which is a single number and cant be charted
    url = f"{BASE_URL}coins/{crypto_id}/market_chart"
    headers = {"x-cg-demo-api-key": API_KEY}
    params = {
        "vs_currency": vs_currency,
        "days": days
    }

    response = requests.get(url, params=params, headers=headers)
    raw_data = response.json()

    # each entry is [unix timestamp in milliseconds, price]
    history = pd.DataFrame(raw_data["prices"], columns=["time", "price"])
    history["time"] = pd.to_datetime(history["time"], unit="ms")

    # returns the history indexed by time so streamlit puts dates on the x axis
    return history.set_index("time")

def ask_input():
    # ask the user for the crypto currency info that they want to check
    crypto_id = input("enter the crypto currency id: ")
    vs_currency = input("enter the currency you want to compare the crypto currency to: ")
    days = input("enter the number of days you want to check the crypto currency for: ")
    
    # a match on every coin id would be ~18000 string comparisons, a dict lookup is one
    symbol = get_symbol(crypto_id)

    if symbol is None:
        print("invalid crypto currency id or we do not support that crypto currency yet, please run the program again")
        return None

    return get_crypto_data(crypto_id, vs_currency, days, symbol)
            
def organize_data(raw_data, crypto_id, vs_currency, days, symbol):
    # organize the raw dat into JSON format for easier access and display
    organized_data = {
        "crypto_id": crypto_id,
        "vs_currency": vs_currency,
        "days": days,
        "symbol": symbol,
        "current_price": raw_data[crypto_id][vs_currency],
        "last_updated_at": raw_data[crypto_id]["last_updated_at"],
        #"24h_vol": raw_data[crypto_id]["24h_vol"]
    }
    print(organized_data) # comment if you do not want to print the organized data to the terminal
    # returns the data organized
    return organized_data