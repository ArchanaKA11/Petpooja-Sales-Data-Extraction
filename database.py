
import sqlite3

DB_NAME = "sales_data.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receipt_number TEXT,
            sale_date TEXT,
            transaction_time TEXT,
            sale_amount REAL,
            tax_amount REAL,
            discount_amount REAL,
            round_off REAL,
            net_sale REAL,
            payment_mode TEXT,
            order_type TEXT,
            transaction_status TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_sales(records):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    query = """
        INSERT INTO sales_data (
            receipt_number, sale_date, transaction_time,
            sale_amount, tax_amount, discount_amount,
            round_off, net_sale, payment_mode,
            order_type, transaction_status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    try:
        cursor.executemany(query, records)
        conn.commit()
        print(f"{cursor.rowcount} sales records inserted successfully.")

    except sqlite3.Error as e:
        conn.rollback()
        print("Database insertion error:", e)
        raise

    finally:
        conn.close()
