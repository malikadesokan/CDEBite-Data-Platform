
WITH orders AS (

    SELECT *
    FROM {{ ref('stg_orders') }}

),

customers AS (

    SELECT
        user_id,
        full_name,
        city AS customer_city,
        signup_at,
        account_status
    FROM {{ ref('stg_users') }}

),

restaurants AS (

    SELECT
        restaurant_id,
        restaurant_name,
        cuisine_type,
        city AS restaurant_city,
        avg_prep_time_mins,
        is_active
    FROM {{ ref('stg_restaurants') }}

),

couriers AS (

    SELECT
        courier_id,
        fullname AS courier_name,
        vehicle
    FROM {{ ref('stg_couriers') }}

),

order_items AS (

    SELECT *
    FROM {{ ref('int_order_items') }}

),

payments AS (

    SELECT *
    FROM {{ ref('int_payment_summary') }}

),

deliveries AS (

    SELECT *
    FROM {{ ref('int_delivery_summary') }}

),

support AS (

    SELECT
        order_id,
        COUNT(ticket_id) AS support_ticket_count,
        SUM(refund_amount) AS total_refund_amount

    FROM {{ ref('stg_customer_support') }}
    GROUP BY order_id

)

SELECT
    o.order_id,
    o.user_id,
    c.full_name AS customer_name,
    c.customer_city,
    c.account_status,

    o.restaurant_id,
    r.restaurant_name,
    r.cuisine_type,
    r.restaurant_city,
    r.is_active AS restaurant_is_active,

    o.courier_id,
    cr.courier_name,
    cr.vehicle AS courier_vehicle,

    oi.item_list,
    oi.item_categories,

    o.promo_code,
    o.order_status,

    o.subtotal_amount,
    o.delivery_fee,
    o.discount_amount,
    o.total_amount,

    oi.total_items,
    oi.total_quantity,
    oi.items_subtotal,

    p.total_payment_attempts,
    p.successful_attempts,
    p.successful_payment_amount,
    p.failed_attempts,

    d.total_delivery_minutes,
    d.preparation_to_pickup_minutes,
    d.courier_travel_minutes,
    d.total_gps_pings,
    d.average_courier_speed,

    s.support_ticket_count,
    s.total_refund_amount,

    o.order_placed_time,
    o.preparation_time,
    o.picked_time,
    o.delivery_time,
    o.cancellation_time,

    o.src,
    o.load_time

FROM orders o

LEFT JOIN customers c
    ON o.user_id = c.user_id

LEFT JOIN restaurants r
    ON o.restaurant_id = r.restaurant_id

LEFT JOIN couriers cr
    ON o.courier_id = cr.courier_id

LEFT JOIN order_items oi
    ON o.order_id = oi.order_id

LEFT JOIN payments p
    ON o.order_id = p.order_id

LEFT JOIN deliveries d
    ON o.order_id = d.order_id

LEFT JOIN support s
    ON o.order_id = s.order_id
