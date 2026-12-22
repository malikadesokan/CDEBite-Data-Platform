
WITH orders AS (

    SELECT *
    FROM {{ ref('stg_orders') }}

),

gps AS (

    SELECT
        order_id,
        COUNT(ping_id) AS total_gps_pings,
        AVG(speed_kmh) AS average_courier_speed,
        AVG(accuracy_m) AS average_gps_accuracy

    FROM {{ ref('stg_drivers_gps_pings') }}

    WHERE order_id IS NOT NULL
    GROUP BY order_id

),

delivery AS (

    SELECT
        o.order_id,
        o.courier_id,
        o.order_status,
        o.order_placed_time,
        o.preparation_time,
        o.picked_time,
        o.delivery_time,

        TIMESTAMP_DIFF(
            o.delivery_time,
            o.order_placed_time,
            MINUTE
        ) AS total_delivery_minutes,

        TIMESTAMP_DIFF(
            o.picked_time,
            o.preparation_time,
            MINUTE
        ) AS preparation_to_pickup_minutes,

        TIMESTAMP_DIFF(
            o.delivery_time,
            o.picked_time,
            MINUTE
        ) AS courier_travel_minutes,

        g.total_gps_pings,
        g.average_courier_speed,
        g.average_gps_accuracy

    FROM orders o

    LEFT JOIN gps g
        ON o.order_id = g.order_id

)

SELECT *
FROM delivery
