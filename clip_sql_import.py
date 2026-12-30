import csv, io, sqlite3, sys

rows = list(csv.reader(io.StringIO(sys.stdin.read())))
if not rows:
    sys.exit(0)
db = sqlite3.connect(":memory:")
cols = ",".join(f'"{c}"' for c in rows[0])
db.execute(f"CREATE TABLE t ({cols})")
db.executemany(f"INSERT INTO t VALUES ({','.join('?' for _ in rows[0])})", rows[1:])
print("| " + " | ".join(rows[0]) + " |\n| " + " | ".join("---" for _ in rows[0]) + " |")
for r in db.execute("SELECT * FROM t"):
    print("| " + " | ".join(str(x) for x in r) + " |")