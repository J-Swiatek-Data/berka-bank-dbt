import duckdb
from pathlib import Path
Path('../data/marts').mkdir(parents=True, exist_ok=True)
c = duckdb.connect('berka.duckdb')
for t in ['dim_districts','dim_clients','dim_accounts','dim_cards','fct_loans','fct_orders','fct_transactions']:
    c.execute(f"copy main.{t} to '../data/marts/{t}.csv' (header)")
print('done')
