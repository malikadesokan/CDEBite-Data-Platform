
SELECT
    order_id,
    courier_id,
    order_status,

    order_placed_time,
    preparation_time,
    picked_time,
    delivery_time,

    total_delivery_minutes,
    preparation_to_pickup_minutes,
    courier_travel_minutes,

    total_gps_pings,
    average_courier_speed,
    average_gps_accuracy

FROM {{ ref('int_delivery_summary') }}
