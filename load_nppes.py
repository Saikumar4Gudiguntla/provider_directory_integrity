import duckdb
from pathlib import Path
import time

# Paths
ROOT = Path(__file__).resolve().parent
RAW  = ROOT / "data" / "raw" / "nppes"
OUT  = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

DB = OUT / "provider_directory.duckdb"

NPPES_DATA = RAW / "npidata_pfile_20050523-20260111.csv"

print("Loading NPPES file:")
print(NPPES_DATA)

if not NPPES_DATA.exists():
    raise SystemExit(f"File not found: {NPPES_DATA}")

con = duckdb.connect(str(DB))

# Speed + stability settings
con.execute("PRAGMA threads=4;")
con.execute("PRAGMA enable_progress_bar=true;")

# Drop table if exists
con.execute("DROP TABLE IF EXISTS nppes_raw;")

start = time.time()

# Load CSV directly (headers already included)
con.execute("""
CREATE TABLE nppes_raw AS
SELECT *
FROM read_csv(
    ?,
    header=True,
    delim=',',
    quote='"',
    escape='"',
    ignore_errors=True
);
""", [str(NPPES_DATA)])

elapsed = time.time() - start

row_count = con.execute("SELECT COUNT(*) FROM nppes_raw;").fetchone()[0]

print("Rows loaded:", row_count)
print("Elapsed minutes:", round(elapsed / 60, 2))
print("DuckDB file created at:", DB)

con.close()
import duckdb
from pathlib import Path
import time

# Paths
ROOT = Path(__file__).resolve().parent
RAW  = ROOT / "data" / "raw" / "nppes"
OUT  = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

DB = OUT / "provider_directory.duckdb"

NPPES_DATA = RAW / "npidata_pfile_20050523-20260111.csv"

print("Loading NPPES file:")
print(NPPES_DATA)

if not NPPES_DATA.exists():
    raise SystemExit(f"File not found: {NPPES_DATA}")

con = duckdb.connect(str(DB))

# Speed + stability settings
con.execute("PRAGMA threads=4;")
con.execute("PRAGMA enable_progress_bar=true;")

# Drop table if exists
con.execute("DROP TABLE IF EXISTS nppes_raw;")

start = time.time()

# Load CSV directly (headers already included)
con.execute("""
CREATE TABLE nppes_raw AS
SELECT *
FROM read_csv(
    ?,
    header=True,
    delim=',',
    quote='"',
    escape='"',
    ignore_errors=True
);
""", [str(NPPES_DATA)])

elapsed = time.time() - start

row_count = con.execute("SELECT COUNT(*) FROM nppes_raw;").fetchone()[0]

print("Rows loaded:", row_count)
print("Elapsed minutes:", round(elapsed / 60, 2))
print("DuckDB file created at:", DB)

con.close()

