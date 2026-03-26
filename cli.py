import typer
import os
from bot.client import BinanceClient
from bot.orders import OrderManager
from rich.prompt import Prompt, Confirm
from dotenv import load_dotenv

load_dotenv()  # loads .env file

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

app = typer.Typer()

client = BinanceClient(API_KEY, API_SECRET)
manager = OrderManager(client)

@app.command()
def start():
    console = manager.client
    typer.secho("Welcome to Trading Bot CLI ", fg=typer.colors.BLUE, bold=True)

    while True:
        symbol = Prompt.ask("Enter symbol (ex: BTCUSDT)")
        side = Prompt.ask("Side", choices=["BUY", "SELL"], default="BUY")
        order_type = Prompt.ask("Order type", choices=["MARKET", "LIMIT", "STOP_MARKET"], default="MARKET")
        quantity = float(Prompt.ask("Quantity"))

        price = None
        stop_price = None

        if order_type.upper() == "LIMIT":
            price = float(Prompt.ask("Price for LIMIT order"))
        if order_type.upper() == "STOP_MARKET":
            stop_price = float(Prompt.ask("Stop Price"))

        confirm = Confirm.ask(f"Place {order_type} {side} order for {quantity} {symbol}?")
        if confirm:
            manager.execute_order(symbol, side, order_type, quantity, price, stop_price)
        else:
            typer.secho("Order Cancelled", fg=typer.colors.YELLOW, bold=True)

        again = Confirm.ask("Do you want to place another order?")
        if not again:
            break

if __name__ == "__main__":
    app()