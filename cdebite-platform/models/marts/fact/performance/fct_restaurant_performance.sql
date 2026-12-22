
SELECT
    restaurant_id,
    restaurant_name,
    cuisine_type,
    restaurant_city,
    total_orders,
    completed_orders,
    cancelled_orders,
    total_sales,
    average_order_value,
    average_preparation_to_pickup_minutes

FROM {{ ref('int_restaurant_performance') }}
