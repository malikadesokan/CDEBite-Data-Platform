WITH order_items AS (
    SELECT *
    FROM {{ source('cdebite_platform', 'order_items')}}
),

cleaned AS (
    SELECT
        CAST(order_item_id AS STRING) AS order_item_id,
        CAST(order_id AS STRING) AS order_id,
        CAST(item_name AS STRING) AS item_name,
        CAST(item_category AS STRING) AS category,
        CAST(quantity AS INT64) AS quantity,
        CAST(unit_price AS NUMERIC) AS unit_price,
        CAST(line_total AS NUMERIC) AS line_total,
        CAST(created_at AS TIMESTAMP) AS created_at,
        CAST(source AS STRING) AS src,
        CAST(load_time AS TIMESTAMP) AS load_time
    FROM order_items
)

SELECT * FROM cleaned