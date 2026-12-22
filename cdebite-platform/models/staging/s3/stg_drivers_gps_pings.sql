WITH drivers_gps_pings AS (
    SELECT *
    FROM {{source('cdebite_platform', 'driver_gps_pings')}}
),

cleaned AS (
    SELECT
        CAST(ping_id AS STRING) AS ping_id,
        ROW_NUMBER() OVER(PARTITION BY ping_id ORDER BY received_at DESC) AS row_number,
        CAST(courier_id AS STRING) AS courier_id,
        CAST(order_id AS STRING) AS order_id,
        CAST(ping_timestamp AS TIMESTAMP) AS ping_timestamp,
        CAST(received_at AS TIMESTAMP) AS received_at,
        CAST(latitude AS NUMERIC) AS latitude,
        CAST(longitude AS NUMERIC) AS longitude,
        CAST(speed_kmh AS NUMERIC) AS speed_kmh,
        CAST(heading_deg AS NUMERIC) AS heading_deg,
        CAST(accuracy_m AS NUMERIC) AS accuracy_m,
        CAST(courier_status AS STRING) AS courier_status,
        CAST(battery_pct AS INT64) AS battery_pct,
        CAST(load_time AS TIMESTAMP) AS load_time,
        CAST(source_system AS STRING) AS src
    FROM drivers_gps_pings
)

SELECT * FROM cleaned
WHERE row_number = 1