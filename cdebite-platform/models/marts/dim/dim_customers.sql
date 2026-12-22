
SELECT
    user_id,
    full_name,
    email,
    phone_number,
    city,
    signup_at,
    account_status,
    updated_at

FROM {{ ref('stg_users') }}
