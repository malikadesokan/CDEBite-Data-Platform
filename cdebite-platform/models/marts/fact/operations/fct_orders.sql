
SELECT
    order_id,
    user_id,
    customer_name,
    customer_city,
    restaurant_id,
    restaurant_name,
    cuisine_type,
    courier_id,
    courier_name,
    promo_code,
    order_status,

    subtotal_amount,
    delivery_fee,
    discount_amount,
    total_amount,

    total_items,
    total_quantity,

    total_payment_attempts,
    successful_attempts,
    successful_payment_amount,

    support_ticket_count,
    total_refund_amount,

    order_placed_time,
    delivery_time,
    cancellation_time,

    src,
    load_time

FROM {{ ref('enriched_orders') }}
