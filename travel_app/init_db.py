import psycopg2

conn = psycopg2.connect("postgresql://postgres:1112005@localhost/russia_travel_routes")
cur = conn.cursor()

with open("sql/schema.sql", "r", encoding="utf-8") as f:
    cur.execute(f.read())

conn.commit()
cur.close()
conn.close()

print("DB created")