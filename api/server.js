// NEXUS API Server
// Run on Raspberry Pi or VPS
// npm install express axios cors dotenv

require('dotenv').config();
const express = require('express');
const axios = require('axios');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

const COINGECKO = 'https://api.coingecko.com/api/v3';

// Routes
app.get('/api/trending', async (req, res) => {
    try {
        const { data } = await axios.get(`${COINGECKO}/search/trending`);
        res.json(data.coins.slice(0, 10));
    } catch (e) {
        res.status(500).json({ error: e.message });
    }
});

app.get('/api/prices', async (req, res) => {
    try {
        const ids = 'bitcoin,ethereum,solana,bonk,popcat,wif,pepe';
        const { data } = await axios.get(`${COINGECKO}/simple/price?ids=${ids}&vs_currencies=usd&include_24hr_change=true`);
        res.json(data);
    } catch (e) {
        res.status(500).json({ error: e.message });
    }
});

app.get('/api/alpha', async (req, res) => {
    // Generate alpha signal
    const trending = await axios.get(`${COINGECKO}/search/trending`);
    const coins = trending.data.coins.slice(0, 5);
    
    const signals = coins.map(c => ({
        symbol: c.item.symbol.toUpperCase(),
        name: c.item.name,
        action: Math.random() > 0.5 ? 'BUY' : 'WATCH',
        reason: 'Trending on CoinGecko'
    }));
    
    res.json({ signals, timestamp: new Date() });
});

// Newsletter HTML generator
app.get('/api/newsletter', async (req, res) => {
    const trending = await axios.get(`${COINGECKO}/search/trending`);
    const prices = await axios.get(`${COINGECKO}/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd`);
    
    res.send(generateNewsletterHTML(trending.data.coins, prices.data));
});

function generateNewsletterHTML(trending, prices) {
    return `
    <html>
    <body>
        <h1>NEXUS Daily Alpha</h1>
        <h2>Trending: ${trending.map(c => c.item.symbol).join(', ')}</h2>
        <p>BTC: $${prices.bitcoin.usd} | ETH: $${prices.ethereum.usd} | SOL: $${prices.solana.usd}</p>
    </body>
    </html>
    `;
}

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`NEXUS API running on port ${PORT}`));
