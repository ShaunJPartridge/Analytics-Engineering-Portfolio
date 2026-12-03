import sys
import duckdb

con = duckdb.connect("saas_metrics.duckdb", read_only=True)
print(con.sql(sys.argv[1]))