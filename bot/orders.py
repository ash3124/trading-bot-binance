from bot.client import BinanceClient
from bot.validators import validate_order_input
from bot.logger import logger
from rich.console import Console

console = Console()

class OrderManager:
    def __init__(self, client: BinanceClient):
        self.client = client

    def execute_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        errors = validate_order_input(symbol, side, order_type, quantity, price, stop_price)
        if errors:
            logger.error(f"Validation errors: {errors}")
            console.print("[red]Validation Errors:[/red]")
            for err in errors:
                console.print(f"- {err}")
            return {"error": errors}

        result = self.client.place_order(symbol, side, order_type, quantity, price, stop_price)
        if "error" in result:
            console.print(f"[red]Order Failed:[/red] {result['error']}")
        else:
            console.print("[green]Order Placed Successfully![/green]")

            order_id = result.get('orderId')
            status = result.get('status')
            exec_qty = result.get('executedQty')
            
            avg_p = result.get('avgPrice') or result.get('price') or "0.0"

            console.print(f"OrderId: {order_id}")
            console.print(f"Status: {status}")
            console.print(f"Executed Qty: {exec_qty}")
            console.print(f"Average/Limit Price: {avg_p}")
        return result