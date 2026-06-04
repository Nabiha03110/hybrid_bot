import psycopg2
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

DB_CONFIG = {
    "dbname": "hybrid_bot",
    "user": "postgres",
    "password": "postgres",
    "host": "localhost",
    "port": 5432
}

countries = ["USA", "UK", "Germany", "Canada", "Pakistan"]
products = [
    ("Laptop Pro X", "Electronics", 1200),
    ("Smart Watch S", "Electronics", 300),
    ("Wireless Earbuds", "Audio", 150),
    ("Gaming Mouse", "Accessories", 80),
    ("4K Monitor", "Electronics", 500),
]

def seed():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # Insert products
    cur.executemany(
        "INSERT INTO products (name, category, price) VALUES (%s, %s, %s)",
        products
    )

    # Insert customers
    customer_ids = []
    for _ in range(100):
        cur.execute(
            "INSERT INTO customers (name, email, country) VALUES (%s, %s, %s) RETURNING id",
            (fake.name(), fake.email(), random.choice(countries))
        )
        customer_ids.append(cur.fetchone()[0])

    # Insert orders
    for _ in range(1000):
        customer_id = random.choice(customer_ids)
        product = random.choice(products)

        days_ago = random.randint(0, 500)
        order_date = datetime.now() - timedelta(days=days_ago)

        cur.execute("""
            INSERT INTO orders (customer_id, product_name, amount, order_date)
            VALUES (%s, %s, %s, %s)
        """, (
            customer_id,
            product[0],
            product[2],
            order_date
        ))

    conn.commit()
    cur.close()
    conn.close()

    print("✅ Seed data inserted successfully")


if __name__ == "__main__":
    seed()