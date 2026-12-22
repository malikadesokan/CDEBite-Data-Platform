


WITH payments AS (

    SELECT *
    FROM {{ ref('stg_payments') }}

),

payment_summary AS (

    SELECT
        order_id,

        COUNT(payment_id) AS total_payment_attempts,

        COUNTIF(
            LOWER(payment_status) = 'successful'
        ) AS successful_attempts,

        SUM(
            CASE
                WHEN LOWER(payment_status) = 'successful'
                THEN amount
                ELSE 0
            END
        ) AS successful_payment_amount,

        COUNTIF(
            LOWER(payment_status) = 'failed'
        ) AS failed_attempts

    FROM payments
    GROUP BY order_id

)

SELECT *
FROM payment_summary
