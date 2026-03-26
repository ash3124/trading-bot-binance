import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from bot.logger import logger


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        self.client = Client(api_key, api_secret, testnet=testnet)
        
        if testnet:
            # Spot Demo
            self.client.API_URL = "https://demo-api.binance.com/api"
            # Futures Demo 
            self.client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"
            
            logger.info("Connected to Binance DEMO Mode")
            logger.info(f"Futures Endpoint: {self.client.FUTURES_URL}")
    BASE_URL = "https://demo-fapi.binance.com"

    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret

    def _sign(self, params: dict):
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        return signature

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        try:
            endpoint = "/fapi/v1/order"

            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
                "timestamp": int(time.time() * 1000),
            }

            if order_type.upper() == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"

            if order_type.upper() == "STOP_MARKET":
                params["stopPrice"] = stop_price

            params["signature"] = self._sign(params)

            headers = {
                "X-MBX-APIKEY": self.api_key
            }

            logger.info(f"Sending order: {params}")

            response = requests.post(
                self.BASE_URL + endpoint,
                headers=headers,
                params=params
            )

            data = response.json()

            logger.info(f"Order response: {data}")

            return data

        except Exception as e:
            logger.error(f"Order failed: {e}")
            return {"error": str(e)}