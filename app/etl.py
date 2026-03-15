# library imports
import sqlite3
import csv
import os
from datetime import datetime

DB_PATH = "assessment.db"
OUTPUT_DIR = "../output"


def get_connection():
    """Opens a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def extract_data(conn):
    """Queries the database for all active customers and their orders."""
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            c.first_name,
            c.surname,
            c.email,
            o.order_id,
            o.product_name,
            o.quantity,
            o.unit_price,
            o.order_date
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        WHERE c.status = 'active'
    """)
    return cursor.fetchall()


def transform_data(rows):
    """Combines first and surname into full_name and works out the total order value."""
    results = []
    for row in rows:
        full_name = f"{row['first_name']} {row['surname']}"
        total_value = round(row['quantity'] * row['unit_price'], 2)

        results.append({
            "full_name":    full_name,
            "email":        row['email'],
            "order_id":     row['order_id'],
            "product_name": row['product_name'],
            "quantity":     row['quantity'],
            "unit_price":   row['unit_price'],
            "total_value":  total_value,
            "order_date":   row['order_date']
        })
    return results


def export_to_csv(data):
    """Saves the results to a CSV file in the output folder."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Timestamp in the filename so old exports don't get overwritten
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"active_customers_orders_{timestamp}.csv"
    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

    print(f"Export saved to: {filepath}")


def main():
    """Runs the full ETL pipeline - extract, transform, export."""
    if not os.path.exists(DB_PATH):
        print(f"Database not found: {DB_PATH}. Run db.py first.")
        return
    try:
        conn = get_connection()

        print("Extracting data...")
        rows = extract_data(conn)
        conn.close()

        if not rows:
            print("No active customers with orders found.")
            return

        print("Transforming data...")
        data = transform_data(rows)

        print("Exporting to CSV...")
        export_to_csv(data)

        print("ETL complete.")

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()