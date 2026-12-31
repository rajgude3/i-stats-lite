import os
from dotenv import load_dotenv
from psycopg import sql
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

load_dotenv(override=True)

admin = create_engine(os.environ["DATABASE_URL_ADMIN"])
reader_url = make_url(os.environ["DATABASE_URL_READONLY"])
user = sql.Identifier(reader_url.username)

raw = admin.raw_connection()
with raw.cursor() as cur:
    cur.execute("SELECT 1 FROM pg_roles WHERE rolname = %s", (reader_url.username,))
    command = "ALTER" if cur.fetchone() else "CREATE"
    cur.execute(sql.SQL(command + " ROLE {} WITH LOGIN PASSWORD {}").format(user, sql.Literal(reader_url.password)))
    cur.execute(sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(user))
    # tables that exist now
    cur.execute(sql.SQL("GRANT SELECT ON ALL TABLES IN SCHEMA public TO {}").format(user))
    # tables the admin creates or replaces later
    cur.execute(sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO {}").format(user))
raw.commit()
raw.close()
print(f"{reader_url.username} is ready")

reader = create_engine(reader_url)
with reader.connect() as conn:
    print("Read-only user sees", conn.execute(text("SELECT count(*) FROM patients")).scalar(), "rows")
try:
    with reader.begin() as conn:
        conn.execute(text("DELETE FROM patients"))
    print("PROBLEM: the read-only user was able to delete")
except Exception:
    print("Good: the read-only user cannot delete")