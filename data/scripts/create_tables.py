import psycopg2

DB_CONFIG = {
    "dbname": "hybrid_bot",
    "user": "postgres",
    "password": "postgres",
    "host": "localhost",
    "port": 5432
}

def create_tables():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # Customers
    cur.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id SERIAL PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) UNIQUE,
        country VARCHAR(100)
    );
    """)

    # Products
    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id SERIAL PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        category VARCHAR(100),
        price NUMERIC(10,2)
    );
    """)

    # Orders
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id SERIAL PRIMARY KEY,
        customer_id INTEGER REFERENCES customers(id),
        product_name VARCHAR(255),
        amount NUMERIC(10,2),
        order_date TIMESTAMP
    );
    """)

    conn.commit()

    cur.close()
    conn.close()

    print("✅ Tables created successfully")

if __name__ == "__main__":
    create_tables()