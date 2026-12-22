
WITH aggregated_order_items AS (
    SELECT
        order_id,
        STRING_AGG(item_name) AS item_list,
        STRING_AGG(category) AS item_categories,
        COUNT(DISTINCT order_item_id) AS total_items,
        SUM(quantity) AS total_quantity,
        SUM(line_total) AS items_subtotal,
        AVG(unit_price) AS average_item_price
    FROM {{ ref('stg_order_items') }}
    GROUP BY order_id
)

SELECT *
FROM aggregated_order_items
