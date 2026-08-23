const express = require('express');
const router = express.Router();

// POST /api/orders/create
router.post('/create', (req, res) => {
  const { crop_id, quantity_kg, delivery_address, consumer_id } = req.body;

  res.json({
    success: true,
    order_id: 'order_' + Date.now(),
    crop_id,
    quantity_kg,
    delivery_address,
    consumer_id: consumer_id || 'temp_consumer',
    status: 'pending',
    message: 'Order created'
  });
});

// GET /api/orders/:order_id
router.get('/:order_id', (req, res) => {
  res.json({
    order_id: req.params.order_id,
    status: 'confirmed',
    crop_name: 'Wheat',
    quantity_kg: 10,
    total_price: 250,
    delivery_address: 'City Y',
    delivery_partner: {
      partner_id: 'partner_demo',
      name: 'Delivery Partner',
      current_lat: 31.55,
      current_lng: 74.35
    }
  });
});

// PATCH /api/orders/:order_id/accept
router.patch('/:order_id/accept', (req, res) => {
  res.json({
    success: true,
    order_id: req.params.order_id,
    status: 'confirmed',
    message: 'Order accepted by farmer'
  });
});

module.exports = router;
