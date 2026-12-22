
SELECT
    oi.order_item_id,
    oi.order_id,
    o.user_id,
    o.restaurant_id,
    oi.item_name,
    oi.category,
    oi.quantity,
    oi.unit_price,
    oi.line_total,
    oi.created_at,
    oi.src,
    oi.load_time

FROM {{ ref('stg_order_items') }} oi

LEFT JOIN {{ ref('stg_orders') }} o
    ON oi.order_id = o.order_id
