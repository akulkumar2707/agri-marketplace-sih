const express = require('express');
const router = express.Router();

// POST /api/consumers/register
router.post('/register', (req, res) => {
  const { name, phone, email, location_lat, location_lng, address } = req.body;

  res.json({
    success: true,
    consumer_id: 'consumer_' + Date.now(),
    auth_token: 'token_' + Date.now(),
    name,
    phone,
    email,
    location_lat,
    location_lng,
    address,
    message: 'Consumer registered'
  });
});

module.exports = router;
