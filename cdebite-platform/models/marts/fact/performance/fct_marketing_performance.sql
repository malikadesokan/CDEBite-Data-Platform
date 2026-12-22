
SELECT
    campaign_promo_id,
    campaign_name,
    promo_code,
    discount_type,
    discount_value,
    target_city,
    start_time,
    end_time,
    total_promo_orders,
    completed_promo_orders,
    total_discount_given,
    total_promo_sales

FROM {{ ref('int_marketing_performance') }}
