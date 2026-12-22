
SELECT
    user_id,
    customer_name,
    customer_city,
    account_status,
    total_orders,
    completed_orders,
    cancelled_orders,
    total_customer_spend,
    average_order_value,
    first_order_date,
    latest_order_date

FROM {{ ref('int_customer_performance') }}
