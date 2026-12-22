
WITH courier_orders AS (

    SELECT *
    FROM {{ ref('enriched_orders') }}

),

courier_shifts AS (

    SELECT
        courier_id,

        COUNT(DISTINCT shift_id) AS total_shifts,

        SUM(
            TIMESTAMP_DIFF(
                shift_endtime,
                shift_starttime,
                MINUTE
            ) / 60.0
        ) AS total_working_hours,

        SUM(
            base_hourly_rate *
            TIMESTAMP_DIFF(
                shift_endtime,
                shift_starttime,
                MINUTE
            ) / 60.0
        ) AS estimated_base_pay

    FROM {{ ref('stg_courier_shifts_incentives') }}

    WHERE shift_endtime IS NOT NULL
      AND shift_starttime IS NOT NULL

    GROUP BY courier_id

),

delivery_performance AS (

    SELECT
        courier_id,
        courier_name,
        courier_vehicle,

        COUNT(DISTINCT order_id) AS total_assigned_orders,

        COUNTIF(
            LOWER(order_status) = 'delivered'
        ) AS completed_deliveries,

        AVG(total_delivery_minutes) AS average_delivery_minutes,

        AVG(average_courier_speed) AS average_courier_speed

    FROM courier_orders

    WHERE courier_id IS NOT NULL

    GROUP BY
        courier_id,
        courier_name,
        courier_vehicle

)

SELECT
    d.courier_id,
    d.courier_name,
    d.courier_vehicle,

    d.total_assigned_orders,
    d.completed_deliveries,
    d.average_delivery_minutes,
    d.average_courier_speed,

    s.total_shifts,
    s.total_working_hours,
    s.estimated_base_pay,

    SAFE_DIVIDE(
        d.completed_deliveries,
        s.total_working_hours
    ) AS deliveries_per_working_hour

FROM delivery_performance d

LEFT JOIN courier_shifts s
    ON d.courier_id = s.courier_id
