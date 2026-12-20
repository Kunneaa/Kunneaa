-- Invented, non-overlapping score bands. Each row adds to the higher scores.
WITH capacity(limit_calls) AS (VALUES (3200)),
bands(threshold, customers, churners) AS (
  VALUES (0.80,1200,860), (0.60,1800,950), (0.40,2400,840)
),
lists AS (
  SELECT threshold, SUM(customers) OVER w AS calls, SUM(churners) OVER w AS flagged
  FROM bands WINDOW w AS (ORDER BY threshold DESC ROWS UNBOUNDED PRECEDING)
),
ranked AS (
  SELECT *, ROW_NUMBER() OVER (
    ORDER BY (calls <= limit_calls) DESC, flagged DESC, calls ASC
  ) AS priority FROM lists CROSS JOIN capacity
)
SELECT threshold, calls, flagged, limit_calls - calls AS capacity_left,
       CASE WHEN calls > limit_calls THEN 'Over capacity'
            WHEN priority = 1 THEN 'Pilot' ELSE 'Fits' END AS decision
FROM ranked ORDER BY threshold DESC;
