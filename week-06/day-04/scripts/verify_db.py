import sqlite3

conn = sqlite3.connect("data/sales.db")

tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print("Tables:", tables)

rows = conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
print("Sales rows:", rows)

conn.close()
