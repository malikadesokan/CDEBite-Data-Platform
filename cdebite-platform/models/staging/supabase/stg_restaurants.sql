WITH restaurants AS (
    SELECT *
    FROM {{source('cdebite_platform', 'restaurants')}}
),

cleaned AS (
    SELECT 
        CAST(restaurant_id AS STRING) AS restaurant_id,
        CAST(restaurant_name AS STRING) AS restaurant_name,
        CAST(cuisine_type AS STRING) AS cuisine_type,
        CAST(city AS STRING) AS city,
        CAST(street_address AS STRING) AS street_address,
        CAST(latitude AS NUMERIC) AS latitude,
        CAST(longitude AS NUMERIC) AS longitude,
        CAST(avg_prep_time_mins AS INT64) AS avg_prep_time_mins,
        CAST(is_active AS BOOLEAN) AS is_active,
        CAST(created_at AS TIMESTAMP) AS created_at,
        CAST(updated_at AS TIMESTAMP) AS updated_at,
        CAST(source AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM restaurants
)

SELECT * FROM cleaned