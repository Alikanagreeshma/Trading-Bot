# =========================
import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceClient:
    def __init__(self):
        self.client = Client(
            os.getenv("API_KEY"),
            os.getenv("API_SECRET")
        )
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

    def create_order(self, **params):
        return self.client.futures_create_order(**params)