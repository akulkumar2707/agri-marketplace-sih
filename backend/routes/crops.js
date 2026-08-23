const express = require('express');
const router = express.Router();

// POST /api/crops/add
router.post('/add', (req, res) => {
  const { crop_name, quantity_kg, price_per_kg, image_url, farmer_id } = req.body;

  res.json({
    success: true,
    crop_id: 'crop_' + Date.now(),
    crop_name,
    quantity_kg,
    price_per_kg,
    image_url: image_url || '',
    farmer_id: farmer_id || 'temp_farmer',
    message: 'Crop listed successfully'
  });
});

// GET /api/crops/search?lat=&lng=&radius_km=&crop_name=
router.get('/search', (req, res) => {
  const { lat, lng, radius_km, crop_name } = req.query;

  res.json({
    success: true,
    location: { lat, lng, radius_km },
    filter: crop_name || 'all',
    crops: [
      {
        crop_id: 'crop_demo_1',
        crop_name: crop_name || 'Wheat',
        quantity_kg: 100,
        price_per_kg: 25,
        farmer_name: 'Ramesh',
        distance_km: 3.2
      },
      {
        crop_id: 'crop_demo_2',
        crop_name: crop_name || 'Rice',
        quantity_kg: 80,
        price_per_kg: 30,
        farmer_name: 'Suresh',
        distance_km: 5.1
      }
    ]
  });
});

// GET /api/crops/:crop_id
router.get('/:crop_id', (req, res) => {
  res.json({
    crop_id: req.params.crop_id,
    crop_name: 'Wheat',
    quantity_kg: 100,
    price_per_kg: 25,
    image_url: '',
    farmer: {
      farmer_id: 'farmer_demo',
      name: 'Ramesh',
      phone: '9876543210',
      address: 'Village X'
    }
  });
});

// PATCH /api/crops/:crop_id/update
router.patch('/:crop_id/update', (req, res) => {
  const { quantity_kg, price_per_kg } = req.body;

  res.json({
    success: true,
    crop_id: req.params.crop_id,
    quantity_kg,
    price_per_kg,
    message: 'Crop updated'
  });
});

module.exports = router;
