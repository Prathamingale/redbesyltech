def summarize_orders(lines):
   totals = {}
   seen_line_ids = set()

   for line in lines:
       line_id = line["line_id"]

       if line_id in seen_line_ids:
           continue

       seen_line_ids.add(line_id)
       order_id = line["order_id"]
       line_total = line["qty"] * line["unit_cents"]

       if order_id not in totals:
           totals[order_id] = 0

       totals[order_id] += line_total

   return totals


lines = [
   {"line_id": "L1", "order_id": "O1", "qty": 2, "unit_cents": 150},
   {"line_id": "L2", "order_id": "O2", "qty": 1, "unit_cents": 400},
   {"line_id": "L1", "order_id": "O1", "qty": 2, "unit_cents": 150},
   {"line_id": "L3", "order_id": "O1", "qty": 3, "unit_cents": 100},
]

print(summarize_orders(lines))

#expected time is O(n) with average O(1) set/dictionary operations



#Q2 SQL
SELECT
    o.id AS order_id,
    COALESCE(SUM(ol.qty * ol.unit_cents), 0)::BIGINT AS total_cents
FROM orders AS o
LEFT JOIN order_lines AS ol
    ON ol.order_id = o.id
WHERE o.id = %s
  AND o.tenant_id = %s
GROUP BY o.id;

#`200 OK`: `{"order_id": "…", "total_cents": 0}` (or the calculated integer total).