
WITH orders AS (

    SELECT *
    FROM {{ ref('enriched_orders') }}

),

restaurant_performance AS (

    SELECT
        restaurant_id,
        restaurant_name,
        cuisine_type,
        restaurant_city,

        COUNT(DISTINCT order_id) AS total_orders,

        COUNTIF(
            LOWER(order_status) = 'delivered'
        ) AS completed_orders,

        COUNTIF(
            LOWER(order_status) = 'cancelled'
        ) AS cancelled_orders,

        SUM(
            CASE
                WHEN LOWER(order_status) = 'delivered'
                THEN total_amount
                ELSE 0
            END
        ) AS total_sales,

        AVG(
            CASE
                WHEN LOWER(order_status) = 'delivered'
                THEN total_amount
            END
        ) AS average_order_value,

        AVG(preparation_to_pickup_minutes)
            AS average_preparation_to_pickup_minutes

    FROM orders

    GROUP BY
        restaurant_id,
        restaurant_name,
        cuisine_type,
        restaurant_city

)

SELECT *
FROM restaurant_performance
