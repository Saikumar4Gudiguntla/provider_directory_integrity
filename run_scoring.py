import duckdb

con = duckdb.connect("outputs/provider_directory.duckdb")

# 1) sanity: make sure issue_counts exists
try:
    con.execute("SELECT COUNT(*) FROM issue_counts;")
except Exception as e:
    print("ERROR: issue_counts table/view not found.")
    print("Fix: create issue_counts first, then rerun.")
    raise

# 2) create score table
con.execute("""
CREATE OR REPLACE TABLE provider_integrity_score AS
WITH scored AS (
  SELECT
    npi,
    high_issues,
    med_issues,
    total_issues,
    GREATEST(
      0,
      100
      - (high_issues * 30)
      - (med_issues  * 10)
    ) AS integrity_score
  FROM issue_counts
)
SELECT
  *,
  CASE
    WHEN integrity_score >= 90 THEN 'GREEN'
    WHEN integrity_score >= 70 THEN 'YELLOW'
    ELSE 'RED'
  END AS integrity_status
FROM scored;
""")

# 3) confirm row count
rows = con.execute("SELECT COUNT(*) FROM provider_integrity_score;").fetchone()[0]
print("Rows in provider_integrity_score:", rows)

# 4) show a sample
sample = con.execute("""
SELECT *
FROM provider_integrity_score
ORDER BY integrity_score ASC
LIMIT 10;
""").fetchdf()
print(sample)

con.close()

