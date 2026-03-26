# Binance Futures Trading Bot CLI

A modular Python CLI application for placing orders on the Binance Futures Testnet (USDT-M).


##  Features
- **Order Types:** Full support for `MARKET`, `LIMIT`, and `STOP_MARKET` orders.
- **Side Support:** Toggle easily between `BUY` and `SELL` positions.
- **Interactive CLI:** Built with `Typer` and `Rich` for a polished user experience with real-time validation.
- **Robust Logging:** Every API request and response is captured in `trading_bot.log` for auditing.
- **Error Handling:** Comprehensive handling for network failures, invalid inputs, and Binance API-specific errors (e.g., Minimum Notional requirements).


## Setup Instructions

1. Prerequisites:
- Python 3.8 or higher.
- A Binance Futures Testnet account (API Key and Secret).

2. Installation:
- Clone the repository and install the required dependencies using `pip install -r requirements.txt`

3. To generate Binance Futures Testnet Keys:
- Go to the site [Binance Futures Testnet API Keys](https://testnet.binancefuture.com)
- Navigate to `API Management` or a similar option in the Account section.
- Create a `System Generated API`
- Mandatory Permissions:  `Enable Reading` and `Enable Futures` 

4. Environment Configuration:
- In the root directory, create a new file named `.env` based on the `.env.example` file
- Update the values of the `.env` with your generated API Key and Secret Key

5. Run the bot:
- In the root directory run `python cli.py`
- Follow the interactive prompts to select your symbol (e.g., BTCUSDT), order type, and quantity.

The bot uses a dual-stream logger that captures every API request and response into trading_bot.log for auditing, while simultaneously streaming high-level status updates to the console.


## ⚠️ Important Notes
- **Precision:** Ensure your quantity and price follow Binance's step-size rules for the specific symbol (e.g., BTCUSDT typically allows 3 decimal places for quantity).
- **Asset Balance:** Ensure your Testnet USDT balance is topped up via the "Faucet" on the Binance Testnet dashboard to cover the 100 USDT minimum notional requirement.