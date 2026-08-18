# app.py, used for displaying charts and data for the crypto tracker app (engine.py)

# imports

import os
import plotly
import streamlit as st

from engine.py import get_crypto_data, display_btc_data_plain, BITCOIN_DATA
