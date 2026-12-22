WITH app_events AS (
    SELECT * FROM {{source('cdebite_platform', 'app_events')}}
),

cleaned AS (
    SELECT 
        CAST(event_id AS STRING) AS event_id,
        CAST(session_id AS STRING) AS session_id,
        CAST(user_id AS STRING) AS user_id,
        CAST(restaurant_id AS STRING) AS restaurant_id,
        CAST(event_name AS STRING) AS event_name,
        CAST(event_timestamp AS DATETIME) AS event_timestamp ,
        CAST(ingested_at AS DATETIME) AS ingestion_time,
        CAST(LOWER(promo_code) AS STRING) AS promo_code,
        CAST(device_platform AS STRING) AS device_platform,
        CAST(app_version AS STRING) AS app_version,
        CAST(city AS STRING) AS city,
        CAST(event_properties AS STRING) AS event_properties,
        CAST(load_time AS DATETIME) AS load_time,
        CAST(source_system AS STRING) AS src
    FROM app_events

)

SELECT * FROM cleaned