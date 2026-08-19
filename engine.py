# engine.py is used for calculating metrics like RSI and SMA using CoinGeko and pandas-ta

# imports

import os
import requests
from dotenv import load_dotenv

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

def ask_input():
    # ask the user for the crypto currency info that they want to check
    crypto_id = input("enter the crypto currency id: ")
    vs_currency = input("enter the currency you want to compare the crypto currency to: ")
    days = input("enter the number of days you want to check the crypto currency for: ")
    
    match crypto_id:
        case "bitcoin":
            symbol = "btc"
        case "ethereum":
            symbol = "eth"
        case "dogecoin":
            symbol = "doge"
        case _:
            print("invalid crypto currency id or we do not support that crypto currency yet, please run the program again")
            return None, None, None, None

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