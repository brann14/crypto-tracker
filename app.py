# app.py, used for displaying charts and data for the crypto tracker app (engine.py)

# imports

import os
import streamlit as st

from engine import get_crypto_data, ask_input, organize_data

# variables

organized_data = {}

# fetch the organized data from engine.py

organized_data = ask_input()
print(organized_data) # comment if you do not want to print the organized data to the terminal

# main app logic

if organized_data is not None:
    st.line_chart(organized_data["current_price"])  