-- Why can net item sales differ from credit sales?
-- Self-contained example. All figures are fictional, in whole dollars.
-- Run the entire query in SQLite 3 or SQL Server. No tables are created.
-- One posting month. Each document has one payment type and one ledger entry.
-- Credit memos have negative amounts. Tax belongs to each line.
WITH
sales_lines (doc, line_type, net, tax) AS (
    SELECT 'INV-01', 'item',     1000, 100 UNION ALL
    SELECT 'INV-01', 'freight',    50,   5 UNION ALL
    SELECT 'INV-02', 'item',      300,  30 UNION ALL
    SELECT 'CM-01',  'item',     -100, -10
),
customer_ledger (doc, terms, original_amount) AS (
    SELECT 'INV-01', 'credit', 1155 UNION ALL
    SELECT 'INV-02', 'cash',    330 UNION ALL
    SELECT 'CM-01',  'credit', -110
),
-- Aggregate first so a document with two lines cannot double its ledger amount.
documents AS (
    SELECT doc,
           SUM(CASE WHEN line_type = 'item' THEN net ELSE 0 END) AS items,
           SUM(CASE WHEN line_type <> 'item' THEN net ELSE 0 END) AS other_lines,
           SUM(tax) AS tax
    FROM sales_lines
    GROUP BY doc
),
ledger AS (
    SELECT doc, COUNT(*) AS entries, MIN(terms) AS terms,
           SUM(original_amount) AS original_amount
    FROM customer_ledger
    GROUP BY doc
),
-- Keep unmatched documents on both sides of the reconciliation.
keys_to_check AS (
    SELECT doc FROM documents UNION SELECT doc FROM ledger
),
checked AS (
    SELECT k.doc, d.items, d.other_lines, d.tax,
           CASE WHEN l.terms IN ('cash', 'COD') THEN l.original_amount ELSE 0 END AS cash_gross,
           CASE WHEN l.terms = 'credit' THEN l.original_amount ELSE 0 END AS credit_sales,
           CASE WHEN d.doc IS NULL THEN 'missing lines'
                WHEN l.doc IS NULL THEN 'missing ledger entry'
                WHEN l.entries <> 1 THEN 'duplicate ledger entry'
                WHEN l.terms IS NULL OR l.terms NOT IN ('cash', 'COD', 'credit') THEN 'unknown terms'
                WHEN d.items + d.other_lines + d.tax <> l.original_amount THEN 'amount mismatch'
                ELSE 'ok' END AS check_result
    FROM keys_to_check AS k
    LEFT JOIN documents AS d ON d.doc = k.doc
    LEFT JOIN ledger AS l ON l.doc = k.doc
)
-- To inspect exceptions, replace the final SELECT with:
-- SELECT * FROM checked WHERE check_result <> 'ok';
SELECT SUM(items) AS net_item_sales,
       SUM(other_lines) AS non_item_lines,
       SUM(tax) AS sales_tax,
       SUM(cash_gross) AS cash_and_cod,
       SUM(items) + SUM(other_lines) + SUM(tax) - SUM(cash_gross) AS expected_credit_sales,
       SUM(credit_sales) AS ledger_credit_sales,
       SUM(items) + SUM(other_lines) + SUM(tax) - SUM(cash_gross) - SUM(credit_sales) AS residual,
       SUM(CASE WHEN check_result = 'ok' THEN 0 ELSE 1 END) AS exceptions
FROM checked;
-- Accept only when BOTH residual and exceptions are zero.
-- Expected: 1200 | 50 | 125 | 330 | 1045 | 1045 | 0 | 0
-- Try changing 1155 to 1154 and -110 to -109. The total will still tie,
-- but the document check will identify two offsetting errors.
