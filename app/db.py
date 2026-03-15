# library imports
import sqlite3

# Path to the database file
DB_PATH = "assessment.db"


def get_connection():
    """Opens a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables(conn):
    """Creates the customers and orders tables if they don't exist yet."""
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name  TEXT NOT NULL,
            surname     TEXT NOT NULL,
            email       TEXT NOT NULL UNIQUE,
            status      TEXT NOT NULL,
            phone       TEXT,
            created_at  TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id  INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            quantity     INTEGER NOT NULL,
            unit_price   REAL NOT NULL,
            order_date   TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            UNIQUE(customer_id, product_name, order_date)
        )
    """)

    conn.commit()
    print("Tables created successfully.")


def load_customers(conn):
    """Inserts sample customer data. Skips any rows that already exist."""
    customers = [
        ("Arjun",   "Sharma",      "arjun.sharma@email.com",      "active",    "07712345601", "2023-01-15"),
        ("Priya",   "Patel",       "priya.patel@email.com",       "active",    "07712345602", "2023-02-20"),
        ("Rahul",   "Verma",       "rahul.verma@email.com",       "suspended", "07712345603", "2023-03-10"),
        ("Sneha",   "Reddy",       "sneha.reddy@email.com",       "active",    "07712345604", "2023-04-05"),
        ("Vikram",  "Nair",        "vikram.nair@email.com",       "archived",  "07712345605", "2023-05-18"),
        ("Ananya",  "Singh",       "ananya.singh@email.com",      "active",    "07712345606", "2023-06-22"),
        ("Rohan",   "Mehta",       "rohan.mehta@email.com",       "active",    "07712345607", "2023-07-30"),
        ("Kavya",   "Iyer",        "kavya.iyer@email.com",        "suspended", "07712345608", "2023-08-14"),
        ("Aditya",  "Krishnan",    "aditya.krishnan@email.com",   "active",    "07712345609", "2023-09-01"),
        ("Deepika", "Bhattacharya","deepika.bhattacharya@email.com","archived", "07712345610", "2023-10-07"),
    ]

    cursor = conn.cursor()

    # INSERT OR IGNORE means re-running the script won't create duplicates
    cursor.executemany("""
        INSERT OR IGNORE INTO customers
            (first_name, surname, email, status, phone, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, customers)

    conn.commit()
    print(f"Customers loaded: {cursor.rowcount} new rows inserted.")


def load_orders(conn):
    """Inserts sample order data linked to the customers above."""
    orders = [
        (1, "Laptop",         1, 899.99, "2024-01-10"),
        (1, "Laptop Bag",     1,  29.99, "2024-01-10"),
        (2, "Wireless Mouse", 2,  19.99, "2024-01-15"),
        (2, "USB Hub",        1,  34.99, "2024-02-03"),
        (3, "Keyboard",       1,  49.99, "2024-01-20"),
        (4, "Monitor",        1, 249.99, "2024-02-10"),
        (4, "HDMI Cable",     2,   9.99, "2024-02-10"),
        (6, "Webcam",         1,  69.99, "2024-02-18"),
        (6, "Desk Lamp",      1,  24.99, "2024-03-05"),
        (7, "Headphones",     1, 129.99, "2024-03-12"),
        (7, "Phone Stand",    2,  12.99, "2024-03-12"),
        (9, "SSD 500GB",      1,  79.99, "2024-03-20"),
        (9, "USB-C Cable",    3,   8.99, "2024-04-01"),
    ]

    cursor = conn.cursor()
    cursor.executemany("""
        INSERT OR IGNORE INTO orders
            (customer_id, product_name, quantity, unit_price, order_date)
        VALUES (?, ?, ?, ?, ?)
    """, orders)

    conn.commit()
    print(f"Orders loaded: {cursor.rowcount} new rows inserted.")


def main():
    """Sets up the database - creates tables and loads the sample data."""
    try:
        conn = get_connection()
        create_tables(conn)
        load_customers(conn)
        load_orders(conn)
        conn.close()
        print("Database setup complete.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")


if __name__ == '__main__':
    main()