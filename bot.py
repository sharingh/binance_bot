from binance.client import Client
from config import *
import time
import logging

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

client = Client(API_KEY, API_SECRET)
client.API_URL = "https://testnet.binance.vision/api"

def get_price():
    ticker = client.get_symbol_ticker(symbol=SYMBOL)
    return float(ticker["price"])

def market_buy():
    order = client.order_market_buy(
        symbol=SYMBOL,
        quantity=QUANTITY
    )
    logging.info(f"BUY ORDER: {order}")
    return order

def market_sell():
    order = client.order_market_sell(
        symbol=SYMBOL,
        quantity=QUANTITY
    )
    logging.info(f"SELL ORDER: {order}")
    return order

def run():
    base_price = get_price()
    buy_price = base_price * (1 - BUY_DROP_PERCENT / 100)
    sell_price = base_price * (1 + SELL_RISE_PERCENT / 100)

    logging.info(f"Bot started | Base price: {base_price}")

    bought = False

    while True:
        price = get_price()
        logging.info(f"Current price: {price}")

        if not bought and price <= buy_price:
            market_buy()
            bought = True

        if bought and price >= sell_price:
            market_sell()
            break

        time.sleep(10)

if __name__ == "__main__":
    run()
