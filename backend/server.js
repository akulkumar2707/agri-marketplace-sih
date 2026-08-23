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

// Health check
app.get('/api/health', (req, res) => {
  res.json({ status: '✅ Backend running' });
});

const PORT = process.env.PORT || 5001;
app.listen(PORT, () => console.log(`✅ Server running on port ${PORT}`));
