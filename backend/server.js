const express = require('express');
const cors = require('cors');
require('dotenv').config();

const app = express();
app.use(cors());
app.use(express.json());

// Import routes
const farmersRouter = require('./routes/farmers');
const cooperativesRouter = require('./routes/cooperatives');
const cropsRouter = require('./routes/crops');
const consumersRouter = require('./routes/consumers');
const ordersRouter = require('./routes/orders');
const deliveryRouter = require('./routes/delivery');

// Use routes
app.use('/api/farmers', farmersRouter);
app.use('/api/cooperatives', cooperativesRouter);
app.use('/api/crops', cropsRouter);
app.use('/api/consumers', consumersRouter);
app.use('/api/orders', ordersRouter);
app.use('/api/delivery', deliveryRouter);

// Home page — open http://localhost:5001 in browser
app.get('/', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>Agri Marketplace — SIH 26132</title>
      <style>
        body { font-family: Calibri, sans-serif; background: #f7f3e8; color: #1a1a1a; padding: 40px; max-width: 720px; margin: 0 auto; }
        h1 { color: #1b5e20; }
        .status { background: #e8f5e9; border: 2px solid #2e7d32; padding: 16px; border-radius: 8px; margin: 20px 0; }
        a { color: #1b5e20; font-size: 18px; display: block; margin: 10px 0; }
        a:hover { text-decoration: underline; }
        p { line-height: 1.6; }
      </style>
    </head>
    <body>
      <h1>🌾 Agri Marketplace Backend</h1>
      <div class="status">✅ Server is running on port ${PORT}</div>
      <p><strong>SIH 26132</strong> — Strengthening market linkages and price discovery for farmers</p>
      <h2>Click to test in browser:</h2>
      <a href="/api/health">→ Health check</a>
      <a href="/api/farmers/me">→ Farmer profile</a>
      <a href="/api/crops/search?lat=31.5&lng=74.3&radius_km=10">→ Crop search</a>
      <p style="margin-top: 30px; color: #666;">Register APIs (POST) — use terminal: <code>npm run demo</code></p>
    </body>
    </html>
  `);
});

// Health check
app.get('/api/health', (req, res) => {
  res.json({ status: '✅ Backend running' });
});

const PORT = process.env.PORT || 5001;
app.listen(PORT, () => console.log(`✅ Server running on port ${PORT}`));
