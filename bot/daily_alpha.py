#!/usr/bin/env python3
"""
NEXUS Daily Alpha Generator
Generates newsletter content automatically
"""

import requests
import json
from datetime import datetime

COINGECKO = "https://api.coingecko.com/api/v3"

def get_trending():
    """Get trending coins"""
    try:
        r = requests.get(f"{COINGECKO}/search/trending")
        return r.json().get("coins", [])[:7]
    except Exception as e:
        print(f"Error: {e}")
        return []

def get_top_coins():
    """Get top coins by market cap"""
    try:
        r = requests.get(f"{COINGECKO}/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=10&page=1&sparkline=false")
        return r.json()
    except:
        return []

def generate_newsletter():
    trending = get_trending()
    top_coins = get_top_coins()
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>NEXUS Daily Alpha - {datetime.now().strftime('%B %d, %Y')}</title>
        <style>
            body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; background: #0a0a0f; color: #fff; }}
            .header {{ text-align: center; padding: 30px 0; border-bottom: 1px solid #222; }}
            .logo {{ font-size: 2rem; font-weight: bold; background: linear-gradient(135deg, #00f0ff, #ff3366); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }}
            .date {{ color: #666; margin-top: 10px; }}
            .section {{ padding: 20px 0; border-bottom: 1px solid #222; }}
            .section h2 {{ color: #00f0ff; font-size: 1.2rem; margin-bottom: 15px; }}
            .coin {{ display: flex; justify-content: space-between; padding: 10px; background: #111; margin-bottom: 8px; border-radius: 8px; }}
            .coin-name {{ font-weight: bold; }}
            .coin-price {{ color: #888; }}
            .positive {{ color: #00ff88; }}
            .negative {{ color: #ff3366; }}
            .footer {{ text-align: center; padding: 30px; color: #444; font-size: 0.8rem; }}
            .cta {{ display: inline-block; padding: 12px 24px; background: linear-gradient(135deg, #00f0ff, #0088ff); color: #000; text-decoration: none; border-radius: 8px; margin-top: 10px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <div class="logo">NEXUS ALPHA</div>
            <div class="date">{datetime.now().strftime('%B %d, %Y')}</div>
        </div>
        
        <div class="section">
            <h2>🔥 Trending Now</h2>
    """
    
    for coin in trending:
        item = coin.get("item", {})
        html += f'''
        <div class="coin">
            <span class="coin-name">{item.get("name")} ({item.get("symbol")})</span>
            <span class="coin-price">#{item.get("market_cap_rank", "?")}</span>
        </div>
        '''
    
    html += '''
        </div>
        
        <div class="section">
            <h2>📊 Market Overview</h2>
    '''
    
    for coin in top_coins[:5]:
        change = coin.get("price_change_percentage_24h", 0)
        cls = "positive" if change > 0 else "negative"
        sign = "+" if change > 0 else ""
        html += f'''
        <div class="coin">
            <span class="coin-name">{coin.get("name")}</span>
            <span class="coin-price ${cls}">{sign}{change:.2f}%</span>
        </div>
        '''
    
    html += f"""
        </div>
        
        <div class="footer">
            <p>Subscribe at: <a href='https://ascclaw.github.io/NEXUS_ALPHA/' style='color: #00f0ff;'>NEXUS Alpha</a></p>
            <a href='https://jup.ag' class='cta'>Swap on Jupiter</a>
            <p style='margin-top: 20px;'>© 2026 NEXUS. Not financial advice.</p>
        </div>
    </body>
    </html>
    """
    
    return html

if __name__ == "__main__":
    print("Generating newsletter...")
    content = generate_newsletter()
    
    with open("daily_alpha.html", "w") as f:
        f.write(content)
    
    print("Done! Saved to daily_alpha.html")
