WITH courier_shifts_incentives AS (
    SELECT * FROM {{source('cdebite_platform', 'courier_shifts_incentives')}}
),

cleaned AS (
    SELECT DISTINCT
        CAST(shift_id AS STRING) AS shift_id,
        ROW_NUMBER() OVER(PARTITION BY shift_id ORDER BY shift_start_ts DESC) AS num,
        CAST(courier_id AS STRING) AS courier_id,
        CAST(city AS STRING) AS city,
        CAST(vehicle_type AS STRING) AS vehicle,
        CAST(shift_start_ts AS TIMESTAMP) AS shift_starttime,
        CAST(shift_end_ts AS TIMESTAMP) AS shift_endtime,
        CAST(base_hourly_rate AS INT64) AS base_hourly_rate,
        CAST(peak_bonus_per_order AS NUMERIC) AS peak_bonus_per_order,
        CAST(source_system AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM courier_shifts_incentives
)

SELECT * FROM cleaned
WHERE num = 1
