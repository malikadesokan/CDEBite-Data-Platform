WITH orders AS(
    SELECT *
    FROM {{ source('cdebite_platform','orders')}}
),

cleaned AS (
    SELECT
        CAST(order_id AS STRING) AS order_id,
        CAST(user_id AS STRING) AS user_id,
        CAST(restaurant_id AS STRING) AS restaurant_id,
        CAST(delivery_latitude AS NUMERIC) AS delivery_latitude,
        CAST(delivery_longitude AS NUMERIC) AS delivery_longitude,
        CAST(courier_id AS STRING) AS courier_id,
        CAST(promo_code AS STRING) AS promo_code,
        CAST(order_status AS STRING) AS order_status,
        CAST(subtotal_amount AS NUMERIC) AS subtotal_amount,
        CAST(delivery_fee AS NUMERIC) AS delivery_fee,
        CAST(discount_amount AS NUMERIC) AS discount_amount,
        CAST(total_amount AS NUMERIC) AS total_amount,
        CAST(placed_at AS TIMESTAMP) AS order_placed_time,
        CAST(preparing_at AS TIMESTAMP) AS preparation_time,
        CAST(picked_up_at AS TIMESTAMP) AS picked_time,
        CAST(delivered_at AS TIMESTAMP) AS delivery_time,
        CAST(cancelled_at AS TIMESTAMP) AS cancellation_time,
        CAST(updated_at AS TIMESTAMP) AS updated_at,
        CAST(source AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM orders
)

SELECT * FROM cleaned