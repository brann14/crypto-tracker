# app.py, used for displaying charts and data for the crypto tracker app (engine.py)

# imports

import os
import streamlit as st

from engine import get_crypto_data, ask_input, organize_data, get_price_history

# variables

organized_data = {}

st.title("crypto tracker")

# functions

def take_input():
    # takes the input from the user but on the web 
    crypto_id = st.text_input("enter the crypto currency id: ", placeholder="bitcoin")
    vs_currency = st.text_input("enter the currency you want to compare the crypto currency to: ", placeholder="usd")
    symbol = st.text_input("enter the symbol of the crypto currency: ", placeholder="btc")
    days = st.number_input("enter the number of days you want to check crypto currency for (1-90): ", min_value=1, max_value=90, placeholder=1)

    # space stripping safe guards

    crypto_id = crypto_id.strip()
    vs_currency = vs_currency.strip()
    symbol = symbol.strip()

    # streamlit reruns this script on every interaction, so on the first run
    # the text inputs are still empty don't call the API until they're filled
    if not crypto_id or not vs_currency:
        st.info("enter a crypto id and a currency to get started")
        return None

    return get_crypto_data(crypto_id, vs_currency, days, symbol)

# runs that input function and stores the data in a list
organized_data = take_input()

def show_analytics(data):
    # shows the analytics of the crypto currency data
    if data is None:
        return

    st.metric(
        f"{data['symbol'].upper()} price now",
        f"{data['current_price']} {data['vs_currency'].upper()}"
    )

    st.subheader(f"{data['crypto_id'].upper()} to {data['vs_currency'].upper()} price chart for the last {data['days']} days")

    # current_price is a single number, so it can't be charted on its own --
    # pull the whole price history for the chart instead
    history = get_price_history(data["crypto_id"], data["vs_currency"], data["days"])
    st.line_chart(history, y="price", use_container_width=True)

show_analytics(organized_data) # show the vs_currency value in a chart from the data we gathered