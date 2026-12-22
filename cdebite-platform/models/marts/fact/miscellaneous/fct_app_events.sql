
SELECT
    event_id,
    session_id,
    user_id,
    restaurant_id,
    event_name,
    event_timestamp,
    ingestion_time,
    promo_code,
    device_platform,
    app_version,
    city,
    event_properties,
    src,
    load_time

FROM {{ ref('stg_app_events') }}
