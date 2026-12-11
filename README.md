# crypto tracker app

[![License: MIT](https://shields.io)](https://opensource.org) [![Version](https://shields.io)](https://github.com)

this is a simple, but powerful crypto tracker. it contains ~20k crypto currencies, meaning you'll most likely find any crypto currency you wish and it's stock market.

to get started with this you must have python with v3.10 or higher. after you've confirmed you have >=3.10, you can proceed to the next step.

## step 1: cloning the repo

in your IDE, open a terminal and execute this command to clone this entire repo

```bash
git clone https://github.com/brann14/crypto-tracker.git
```

## step 2: requirements
you will need to download all the requirements using

```python
python -m pip -r requirements.txt
```

after you've downloaded the requirements, proceed to the next step

## step 3: .env
there is .env.example already made in the repo you've cloned.

create a new file (or rename it), and call it .env, in it, you should put everything inside .env.example.

to get the coingeko API key, go to coingeko.com and sign up for a free demo token, then put it it the .env

## step 4: running the app

to run this app, we use streamlit as it's pretty simple and shouldn't require and more-advanced framework.

in your terminal, execute this command
```
python -m pip -r requirements.txt
```python
python -m streamlit run app.py
```

## you have set crypto tracker successfully!

you have successfully set up th crypto tracker

thank you for using the crypto tracker app, if you want, star the repo, thanks!
