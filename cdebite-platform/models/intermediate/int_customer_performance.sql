
WITH customer_orders AS (

    SELECT *
    FROM {{ ref('enriched_orders') }}

),

customer_performance AS (

    SELECT
        user_id,
        customer_name,
        customer_city,
        account_status,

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
        ) AS total_customer_spend,

        ROUND(
            AVG(
                CASE
                    WHEN LOWER(order_status) = 'delivered'
                    THEN total_amount
                END
        ) 
        ,2) AS average_order_value,

        DATE_TRUNC(MIN(order_placed_time),DAY) AS first_order_date,
        DATE_TRUNC(MAX(order_placed_time),DAY) AS latest_order_date

    FROM customer_orders
    GROUP BY
        user_id,
        customer_name,
        customer_city,
        account_status

)

SELECT *
FROM customer_performance
