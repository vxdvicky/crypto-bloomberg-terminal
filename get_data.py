from binance.client import Client
import pandas as pd
from datetime import datetime

# Binance se connect (public data ke liye API key nahi chahiye)
client = Client()

# Kaunse coins ka data chahiye
symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"]

# Kitne din ka data chahiye
days = 90

all_data = []

for symbol in symbols:
    print(f"Downloading {symbol}...")
    
    # Historical klines (candlestick) data
    klines = client.get_historical_klines(
        symbol,
        Client.KLINE_INTERVAL_1DAY,
        f"{days} day ago UTC"
    )
    
    for k in klines:
        all_data.append({
            "symbol": symbol,
            "date": datetime.fromtimestamp(k[0] / 1000).strftime("%Y-%m-%d"),
            "open": float(k[1]),
            "high": float(k[2]),
            "low": float(k[3]),
            "close": float(k[4]),
            "volume": float(k[5])
        })

# DataFrame bana
df = pd.DataFrame(all_data)

# CSV mein save
df.to_csv("binance_data.csv", index=False)
print(f"Done! {len(df)} rows saved to binance_data.csv")