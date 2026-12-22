
SELECT
    courier_id,
    courier_name,
    courier_vehicle,
    total_assigned_orders,
    completed_deliveries,
    average_delivery_minutes,
    average_courier_speed,
    total_shifts,
    total_working_hours,
    estimated_base_pay,
    deliveries_per_working_hour

FROM {{ ref('int_courier_performance') }}
