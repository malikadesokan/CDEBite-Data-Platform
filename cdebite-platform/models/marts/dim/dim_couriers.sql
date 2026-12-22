
SELECT
    courier_id,
    fullname,
    phone_number,
    city,
    vehicle,
    created_at

FROM {{ ref('stg_couriers') }}
