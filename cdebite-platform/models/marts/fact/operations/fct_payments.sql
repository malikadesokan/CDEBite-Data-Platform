
SELECT
    payment_id,
    order_id,
    payment_method,
    payment_status,
    amount,
    currency,
    provider_txn_ref,
    attempt_number,
    created_at,
    updated_at

FROM {{ ref('stg_payments') }}
