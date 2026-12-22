
SELECT
    shift_id,
    courier_id,
    city,
    vehicle,
    shift_starttime,
    shift_endtime,
    base_hourly_rate,
    peak_bonus_per_order,

    TIMESTAMP_DIFF(
        shift_endtime,
        shift_starttime,
        MINUTE
    ) / 60.0 AS shift_hours,

    base_hourly_rate *
    TIMESTAMP_DIFF(
        shift_endtime,
        shift_starttime,
        MINUTE
    ) / 60.0 AS estimated_base_pay

FROM {{ ref('stg_courier_shifts_incentives') }}

WHERE shift_starttime IS NOT NULL
  AND shift_endtime IS NOT NULL
