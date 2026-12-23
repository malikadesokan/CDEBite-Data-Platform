WITH campaign_promos AS (
    SELECT *
    FROM {{ source('cdebite_platform', 'marketing_campaigns_promos')}}
),

cleaned AS (
    SELECT
        CAST(campaign_promo_id AS STRING) AS campaign_promo_id,
        ROW_NUMBER() OVER(PARTITION BY campaign_promo_id ORDER BY start_date DESC) AS num,
        CAST(LOWER(campaign_name) AS STRING) AS campaign_name,
        CAST(LOWER(promo_code) AS STRING) AS promo_code,
        CAST(discount_type AS STRING) AS discount_type,
        CAST(discount_value AS INT64) AS discount_value,
        CAST(min_order_subtotal AS INT64) AS min_order_subtotal,
        CAST(start_date AS TIMESTAMP) AS start_time,
        CAST(end_date AS TIMESTAMP) AS end_time,
        CAST(target_city AS STRING) AS target_city,
        CAST(source_system AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM campaign_promos
)

SELECT * FROM cleaned
WHERE num = 1