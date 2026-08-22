# API ENDPOINTS (SIH26132)

## FARMER ENDPOINTS

POST /api/farmers/register
- Input: name, phone, email, lat, lng, address
- Output: farmer_id, auth_token

GET /api/farmers/me
- Auth required: yes
- Output: farmer details

POST /api/crops/add
- Auth required: yes (farmer)
- Input: crop_name, quantity_kg, price_per_kg, image_url
- Output: crop_id

GET /api/farmers/:farmer_id/crops
- Output: all crops of farmer

PATCH /api/crops/:crop_id/update
- Auth required: yes
- Input: quantity_kg, price_per_kg

GET /api/farmers/orders
- Auth required: yes
- Output: [orders farmer needs to fulfill]

PATCH /api/orders/:order_id/accept
- Auth required: yes (farmer)
- Logic: Farmer accepts order

---

## CONSUMER ENDPOINTS

POST /api/consumers/register
- Input: name, phone, email, lat, lng, address
- Output: consumer_id, auth_token

GET /api/crops/search
- Query: lat, lng, radius_km, crop_name (optional)
- Output: [crops near location]

GET /api/crops/:crop_id
- Output: crop details + farmer + price

POST /api/orders/create
- Auth required: yes
- Input: crop_id, quantity_kg, delivery_address
- Output: order_id

GET /api/orders/:order_id
- Auth required: yes
- Output: order details + delivery partner location

---

## DELIVERY PARTNER ENDPOINTS

POST /api/delivery/register
- Input: name, phone, vehicle_type
- Output: partner_id

GET /api/delivery/available-orders
- Auth required: yes
- Input: my_lat, my_lng
- Output: [nearby orders]

PATCH /api/delivery/accept-order/:order_id
- Auth required: yes

PATCH /api/delivery/update-location
- Auth required: yes
- Input: current_lat, current_lng

PATCH /api/delivery/mark-delivered/:order_id
- Auth required: yes