const express = require('express');
const router = express.Router();

// POST /api/delivery/register
router.post('/register', (req, res) => {
  const { name, phone, vehicle_type } = req.body;

  res.json({
    success: true,
    partner_id: 'partner_' + Date.now(),
    name,
    phone,
    vehicle_type,
    message: 'Delivery partner registered'
  });
});

// GET /api/delivery/available-orders?my_lat=&my_lng=
router.get('/available-orders', (req, res) => {
  const { my_lat, my_lng } = req.query;

  res.json({
    success: true,
    location: { my_lat, my_lng },
    orders: [
      {
        order_id: 'order_demo_1',
        crop_name: 'Wheat',
        quantity_kg: 10,
        pickup_address: 'Village X',
        delivery_address: 'City Y',
        distance_km: 4.5
      }
    ]
  });
});

// PATCH /api/delivery/accept-order/:order_id
router.patch('/accept-order/:order_id', (req, res) => {
  res.json({
    success: true,
    order_id: req.params.order_id,
    status: 'picked',
    message: 'Order accepted by delivery partner'
  });
});

// PATCH /api/delivery/update-location
router.patch('/update-location', (req, res) => {
  const { current_lat, current_lng, partner_id } = req.body;

  res.json({
    success: true,
    partner_id: partner_id || 'temp_partner',
    current_lat,
    current_lng,
    message: 'Location updated'
  });
});

// PATCH /api/delivery/mark-delivered/:order_id
router.patch('/mark-delivered/:order_id', (req, res) => {
  res.json({
    success: true,
    order_id: req.params.order_id,
    status: 'delivered',
    message: 'Order marked as delivered'
  });
});

module.exports = router;
