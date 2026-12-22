
WITH aggregated_order_items AS (
    SELECT
        DISTINCT
            order_id,
            COUNT(order_item_id) AS items_per_order,
            SUM(quantity) AS total_order_quantity,
            SUM(line_total) AS total_order_amount,
            STRING_AGG(item_name) AS order_contents,
            STRING_AGG(category) AS order_category
    FROM {{ ref('stg_order_items') }}
    GROUP BY order_id
),

orders AS (
    SELECT
        order_id,
        order_placed_time,
        preparation_time,
        delivery_time,
        user_id,
        restaurant_id,
        subtotal_amount,
        order_status
    FROM {{ ref('stg_orders') }}
),

users AS (
    SELECT *
    FROM {{ ref('stg_users') }}
),

restaurant AS (
    SELECT *
    FROM {{ ref('stg_restaurants') }}
),

payment_tries AS (
    SELECT 
        order_id,
        payment_method,
        COUNT(payment_id) AS number_of_payment_tries
    FROM {{ ref('stg_payments') }}
    GROUP BY order_id, payment_method 
),

payment_status AS (
    SELECT 
        order_id,
        payment_status,
        MAX(updated_at) AS recent_payment_time
    FROM {{ ref('stg_payments') }}
    GROUP BY order_id, payment_status 
)

SELECT 
    o.order_id,
    o.order_status,
    o.order_placed_time,
    o.preparation_time,
    o.delivery_time,
    TIMESTAMP_DIFF(o.preparation_time,o.order_placed_time, MINUTE) AS actual_prep_time_mins,
    o.user_id,
    u.full_name,
    u.email,
    u.city,
    o.restaurant_id,
    r.restaurant_name,
    r.avg_prep_time_mins,
    oi.order_contents,
    oi.order_category,
    oi.items_per_order,
    oi.total_order_quantity,
    oi.total_order_amount,
    o.subtotal_amount,
    pt.payment_method,
    pt.number_of_payment_tries,
    ps.payment_status
FROM orders o
LEFT JOIN aggregated_order_items oi
ON o.order_id = oi.order_id
LEFT JOIN users u
ON o.user_id = u.user_id
LEFT JOIN restaurant r
ON o.restaurant_id = r.restaurant_id
LEFT JOIN payment_tries pt
ON o.order_id = pt.order_id
LEFT JOIN payment_status ps
ON o.order_id = ps.order_id
