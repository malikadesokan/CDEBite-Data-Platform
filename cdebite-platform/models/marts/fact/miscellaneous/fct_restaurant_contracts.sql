
SELECT
    contract_id,
    restaurant_id,
    restaurant_name,
    commission_pct,
    onboarding_fee,
    contract_start_date,
    contract_end_date,
    src,
    load_time

FROM {{ ref('stg_restaurant_contracts') }}
