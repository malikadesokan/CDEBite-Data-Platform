WITH support AS (
    SELECT *
    FROM {{ source('cdebite_platform', 'support_refunds_disputes')}}
),

cleaned AS (
    SELECT
        CAST(ticket_id AS STRING) AS ticket_id,
        ROW_NUMBER() OVER(PARTITION BY ticket_id ORDER BY created_at DESC) AS num,
        CAST(order_id AS STRING) AS order_id,
        CAST(reason AS STRING) AS reason,
        CAST(refund_amount AS NUMERIC) AS refund_amount,
        CAST(status AS STRING) AS status,
        PARSE_TIMESTAMP("%Y-%m-%d %H:%M",created_at) AS created_at,
        CAST(source_system AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM support
)

SELECT * FROM cleaned
WHERE num = 1 