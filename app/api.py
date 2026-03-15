# library imports
import sqlite3
from fastapi import FastAPI, HTTPException

DB_PATH = "assessment.db"

app = FastAPI(title="Customer Orders API")


def get_connection():
    """Opens a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def fetch_customer(conn, customer_id):
    """Looks up a single customer by their ID."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers WHERE customer_id = ?", (customer_id,))
    return cursor.fetchone()


def fetch_orders(conn, customer_id):
    """Gets all orders that belong to a given customer."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders WHERE customer_id = ?", (customer_id,))
    return cursor.fetchall()


@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    """Returns a customer and their orders. Gives a 404 if the customer doesn't exist."""
    try:
        conn = get_connection()
        customer = fetch_customer(conn, customer_id)

        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")

        orders = fetch_orders(conn, customer_id)
        conn.close()

        return {
            "customer": dict(customer),
            "orders": [dict(order) for order in orders]
        }

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Database error: {e}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)