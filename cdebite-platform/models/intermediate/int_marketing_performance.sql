
WITH campaigns AS (

    SELECT *
    FROM {{ ref('stg_marketing_campaigns') }}

),

orders AS (

    SELECT *
    FROM {{ ref('enriched_orders') }}

),

campaign_performance AS (

    SELECT
        c.campaign_promo_id,
        LOWER(c.campaign_name) AS campaign_name,
        LOWER(c.promo_code) AS promo_code,
        c.discount_type,
        c.discount_value,
        c.target_city,
        c.start_time,
        c.end_time,

        COUNT(DISTINCT o.order_id) AS total_promo_orders,

        COUNT(DISTINCT CASE
            WHEN LOWER(o.order_status) = 'delivered'
            THEN o.order_id
        END) AS completed_promo_orders,

        SUM(
            CASE
                WHEN LOWER(o.order_status) = 'delivered'
                THEN o.discount_amount
                ELSE 0
            END
        ) AS total_discount_given,

        SUM(
            CASE
                WHEN LOWER(o.order_status) = 'delivered'
                THEN o.total_amount
                ELSE 0
            END
        ) AS total_promo_sales

    FROM campaigns c

    LEFT JOIN orders o
        ON c.promo_code = o.promo_code
       AND o.order_placed_time >= c.start_time
       AND o.order_placed_time <= c.end_time

    GROUP BY
        c.campaign_promo_id,
        c.campaign_name,
        c.promo_code,
        c.discount_type,
        c.discount_value,
        c.target_city,
        c.start_time,
        c.end_time

)

SELECT *
FROM campaign_performance
 