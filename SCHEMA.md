# AGRI MARKETPLACE SCHEMA (SIH26132)

## TABLE: farmers
- id (PK)
- name
- phone
- email
- location_lat
- location_lng
- address
- created_at

## TABLE: crops
- id (PK)
- farmer_id (FK)
- crop_name
- quantity_kg
- price_per_kg
- image_url
- available (true/false)
- created_at

## TABLE: consumers
- id (PK)
- name
- phone
- email
- location_lat
- location_lng
- address
- created_at

## TABLE: orders
- id (PK)
- consumer_id (FK)
- farmer_id (FK)
- crop_id (FK)
- quantity_kg
- total_price
- status (pending/confirmed/picked/on_way/delivered)
- delivery_address
- created_at
- updated_at

## TABLE: delivery_partners
- id (PK)
- name
- phone
- vehicle_type
- current_lat
- current_lng
- available (true/false)
- rating
- created_at

## TABLE: order_tracking
- id (PK)
- order_id (FK)
- delivery_partner_id (FK)
- current_lat
- current_lng
- status
- updated_at