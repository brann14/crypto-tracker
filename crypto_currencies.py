# crypto_currencies.py, used for looking up the crypto currencies we can gather data for.

# imports

import json
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()

# variables

API_KEY = os.getenv("COINGECKO_CRYPTO_API_KEY")
BASE_URL = "https://api.coingecko.com/api/v3/"

# coingecko knows about ~18k coins, which is way too much to paste into this file.
# instead we download the list once and keep it in a cache file next to this module,
# then refresh it a day later so newly listed coins show up.
CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "coins_cache.json")
CACHE_MAX_AGE = 60 * 60 * 24  # one day, in seconds

# the lookup table, built once per process and reused after that
_symbols_by_id = None

# functions

def _cache_is_fresh():
    # the cache counts as fresh if it exists and we downloaded it less than a day ago
    if not os.path.exists(CACHE_FILE):
        return False
    return (time.time() - os.path.getmtime(CACHE_FILE)) < CACHE_MAX_AGE

def _download_coin_list():
    # every coin the api can give us data for, as [{"id": .., "symbol": .., "name": ..}, ..]
    url = f"{BASE_URL}coins/list"
    headers = {"x-cg-demo-api-key": API_KEY}

    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()

    return response.json()

def load_currencies(refresh=False):
    # gives back {crypto_id: symbol}, e.g. {"bitcoin": "btc", ..}
    # the first call reads the cache file (or downloads it), every call after that
    # reuses what's already in memory, so streamlit reruns cost nothing
    global _symbols_by_id

    if _symbols_by_id is not None and not refresh:
        return _symbols_by_id

    if _cache_is_fresh() and not refresh:
        with open(CACHE_FILE, encoding="utf-8") as f:
            coins = json.load(f)
    else:
        try:
            coins = _download_coin_list()
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(coins, f)
        except (requests.RequestException, OSError):
            # the api is down or we're offline -- an old cache beats no cache at all
            if not os.path.exists(CACHE_FILE):
                raise
            with open(CACHE_FILE, encoding="utf-8") as f:
                coins = json.load(f)

    _symbols_by_id = {coin["id"]: coin["symbol"] for coin in coins}

    return _symbols_by_id

def get_symbol(crypto_id):
    # one dict lookup, so it costs the same whether we know 3 coins or 18000.
    # returns None when we don't know the id, which is how the caller spots a typo
    return load_currencies().get(crypto_id)

def is_supported(crypto_id):
    # true when coingecko has data for this id
    return get_symbol(crypto_id) is not None
