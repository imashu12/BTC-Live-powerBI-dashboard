import websocket
import json
import psycopg2
from datetime import datetime

conn = psycopg2.connect(
    dbname="crypto_dashboard",
    user="postgres",
    password="",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

def on_message(ws, message):
    data = json.loads(message)

    price = float(data['c'])
    ts = datetime.now()

    cur.execute(
        "INSERT INTO btc_prices (timestamp, price) VALUES (%s,%s)",
        (ts, price)
    )
    conn.commit()

    print(ts, price)

ws = websocket.WebSocketApp(
    "wss://stream.binance.com:9443/ws/btcusdt@ticker",
    on_message=on_message
)

ws.run_forever()