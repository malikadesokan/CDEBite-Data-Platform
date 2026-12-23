WITH restaurant_commission_contracts AS (
    SELECT *
    FROM {{ source('cdebite_platform','restuarant_commission_contracts')}}
),

cleaned AS (
    SELECT 
        CAST(contract_id AS STRING) AS contract_id,
        ROW_NUMBER() OVER(PARTITION BY contract_id ORDER BY effective_from DESC) AS num,
        CAST(restaurant_id AS STRING) AS restaurant_id,
        CAST(restaurant_name AS STRING) AS restaurant_name,
        CAST(commission_pct AS NUMERIC) AS commission_pct,
        CAST(onboarding_fee AS INT64) AS onboarding_fee,
        CAST(effective_from AS DATE) AS contract_start_date,
        CAST(effective_to AS DATE) AS contract_end_date,
        CAST(source_system AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM restaurant_commission_contracts
)

SELECT * FROM cleaned
WHERE num = 1