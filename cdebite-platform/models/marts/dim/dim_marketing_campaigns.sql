
SELECT
    campaign_promo_id,
    campaign_name,
    promo_code,
    discount_type,
    discount_value,
    min_order_subtotal,
    start_time,
    end_time,
    target_city

FROM {{ ref('stg_marketing_campaigns') }}
