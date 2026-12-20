-- Nguyen Tran Gia Bao
-- SQLite. Run with sqlite3 -header -column :memory: < capacity.sql
-- One row per threshold. Each row describes the same illustrative cohort.
-- Inputs from the published LightGBM holdout results and the always-positive baseline.
WITH scenario(customers, churn_share, contact_limit) AS (
    VALUES (10000, 0.4956, 6000)
),
operating_points(threshold, model_precision, recall) AS (
    VALUES (0.50, 0.6381, 0.6542),
           (0.47, 0.6218, 0.7180),
           (0.31, 0.5482, 0.9248)
),
expected AS (
    SELECT threshold, model_precision, recall, contact_limit,
           customers * churn_share * recall AS true_positives,
           customers * churn_share * recall / model_precision AS contacts
    FROM operating_points CROSS JOIN scenario
),
ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (
               ORDER BY CASE WHEN contacts <= contact_limit THEN 0 ELSE 1 END,
                        true_positives DESC, contacts ASC
           ) AS priority
    FROM expected
)
SELECT printf('%.2f', threshold) AS threshold,
       CAST(ROUND(contacts) AS INTEGER) AS calls,
       CAST(ROUND(true_positives) AS INTEGER) AS churners_flagged,
       CAST(ROUND(contacts - true_positives) AS INTEGER) AS false_positives,
       CAST(ROUND(contact_limit - contacts) AS INTEGER) AS capacity_left,
       CASE WHEN contacts > contact_limit THEN 'Over capacity'
            WHEN priority = 1 THEN 'Pilot'
            ELSE 'Fits' END AS decision
FROM ranked
ORDER BY threshold DESC;
