const express = require('express');
const router = express.Router();

// POST /api/farmers/register
router.post('/register', (req, res) => {
  const { name, phone, email, location_lat, location_lng, address } = req.body;
  
  // TODO: Save to Firestore (Vishal will handle this)
  // For now, mock response
  const farmer_id = 'farmer_' + Date.now();
  
  res.json({
    success: true,
    farmer_id: farmer_id,
    message: 'Farmer registered'
  });
});

// GET /api/farmers/me
router.get('/me', (req, res) => {
  res.json({
    farmer_id: 'temp_id',
    name: 'John Farmer',
    phone: '9876543210'
  });
});

// GET /api/farmers/orders
router.get('/orders', (req, res) => {
  res.json({
    success: true,
    orders: [
      {
        order_id: 'order_demo_1',
        crop_name: 'Wheat',
        quantity_kg: 10,
        status: 'pending',
        delivery_address: 'City Y'
      }
    ]
  });
});

// GET /api/farmers/:farmer_id/crops
router.get('/:farmer_id/crops', (req, res) => {
  res.json({
    success: true,
    farmer_id: req.params.farmer_id,
    crops: [
      {
        crop_id: 'crop_demo_1',
        crop_name: 'Wheat',
        quantity_kg: 100,
        price_per_kg: 25,
        available: true
      }
    ]
  });
});

module.exports = router;
