const express = require('express');
const router = express.Router();

// POST /api/cooperatives/register
router.post('/register', (req, res) => {
  const { name, manager_name, manager_phone, location_lat, location_lng, address } = req.body;

  res.json({
    success: true,
    coop_id: 'coop_' + Date.now(),
    name,
    manager_name,
    manager_phone,
    location_lat,
    location_lng,
    address: address || '',
    message: 'Cooperative registered successfully'
  });
});

module.exports = router;
