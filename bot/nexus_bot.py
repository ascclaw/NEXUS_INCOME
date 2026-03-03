#!/usr/bin/env python3
"""
NEXUS Telegram Bot - Alpha Alerts
Runs on Raspberry Pi / VPS
"""

import os
import requests
import time
from datetime import datetime

# Config
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
COINGECKO_API = "https://api.coingecko.com/api/v3"

# Whales to watch (example addresses)
SOLANA_WHALES = [
    "7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU",  # Example
]

def send_message(text):
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Telegram not configured!")
        return
    
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": text, "parse_mode": "HTML"}
    requests.post(url, data=data)

def get_trending():
    try:
        r = requests.get(f"{COINGECKO_API}/search/trending")
        return r.json().get("coins", [])[:5]
    except:
        return []

def check_prices():
    try:
        ids = "bitcoin,ethereum,solana,bonk,popcat,wif"
        r = requests.get(f"{COINGECKO_API}/simple/price?ids={ids}&vs_currencies=usd&include_24hr_change=true")
        return r.json()
    except:
        return {}

def daily_alpha():
    trends = get_trending()
    prices = check_prices()
    
    msg = "📊 <b>NEXUS DAILY ALPHA</b>\n\n"
    msg += f"🕒 {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    
    msg += "<b>🔥 Trending:</b>\n"
    for coin in trends:
        item = coin.get("item", {})
        msg += f"• {item.get('name')} ({item.get('symbol')})\n"
    
    msg += "\n<b>💹 Prices:</b>\n"
    for id, data in prices.items():
        change = data.get("usd_24h_change", 0)
        emoji = "🟢" if change > 0 else "🔴"
        msg += f"{id}: ${data['usd']:,.2f} {emoji} {change:+.2f}%\n"
    
    send_message(msg)
    print("Alpha sent!")

if __name__ == "__main__":
    print("NEXUS Bot starting...")
    daily_alpha()
