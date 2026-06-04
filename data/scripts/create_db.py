import psycopg2

DB_CONFIG = {
    "dbname": "postgres",  # connect to default first
    "user": "postgres",
    "password": "postgres",
    "host": "localhost",
    "port": 5432
}

def create_database():
    conn = psycopg2.connect(**DB_CONFIG)
    conn.autocommit = True
    cur = conn.cursor()

    cur.execute("SELECT 1 FROM pg_database WHERE datname='hybrid_bot'")
    exists = cur.fetchone()

    if not exists:
        cur.execute("CREATE DATABASE hybrid_bot")
        print("✅ Database created")
    else:
        print("ℹ️ Database already exists")

    cur.close()
    conn.close()


if __name__ == "__main__":
    create_database()