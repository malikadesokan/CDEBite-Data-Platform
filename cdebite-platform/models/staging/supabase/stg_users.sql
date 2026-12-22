WITH users AS (
    SELECT *
    FROM {{ source('cdebite_platform','users')}}
),

cleaned AS (
    SELECT
        CAST(user_id AS STRING) AS user_id,
        CAST(LOWER(TRIM(full_name)) AS STRING) AS full_name,
        CAST(LOWER(TRIM(email)) AS STRING) AS email,
        CAST(TRIM(phone_number) AS STRING) AS phone_number,
        CAST(city AS STRING) AS city,
        CAST(signup_at AS TIMESTAMP) AS signup_at,
        CAST(account_status AS STRING) AS account_status,
        CAST(updated_at AS TIMESTAMP) AS updated_at,
        CAST(source AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM users
)

SELECT * FROM cleaned