WITH couriers AS (
    SELECT * FROM {{source('cdebite_platform', 'couriers')}}
),

cleaned AS (
    SELECT
        CAST(courier_id AS STRING) AS courier_id,
        CAST(LOWER(TRIM(full_name)) AS STRING) AS fullname,
        CAST(TRIM(phone_number) AS STRING) AS phone_number,
        CAST(city AS STRING) AS city,
        CAST(vehicle_type AS STRING) AS vehicle,
        CAST(created_at AS TIMESTAMP) AS created_at,
        CAST(source AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM couriers
)

SELECT * FROM cleaned