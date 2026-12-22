WITH payments AS (
    SELECT *
    FROM {{ source('cdebite_platform', 'payments')}}
),

cleaned AS (
    SELECT
        CAST(payment_id AS STRING) AS payment_id,
        CAST(order_id AS STRING) AS order_id,
        CAST(payment_method AS STRING) AS payment_method,
        CAST(payment_status AS STRING) AS payment_status,
        CAST(amount AS NUMERIC) AS amount,
        CAST(currency AS STRING) AS currency,
        CAST(provider_txn_ref AS STRING) AS provider_txn_ref,
        CAST(attempt_number AS INT64) AS attempt_number,
        CAST(created_at AS TIMESTAMP) AS created_at,
        CAST(updated_at AS TIMESTAMP) AS updated_at,
        CAST(source AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM payments
)

SELECT * FROM cleaned