# setup_db.py
import sqlite3

conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

# Create inventory table
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    item_name TEXT UNIQUE,
    stock_qty INTEGER,
    unit_price REAL
)
''')

# Insert sample business data
items = [
    ('TMT Steel Bar 12mm', 500, 650.00),
    ('Cement Bag 50kg', 200, 380.00),
    ('Binding Wire Roll', 50, 1200.00),
    ('Safety Helmet', 100, 250.00)
]

cursor.executemany('INSERT OR IGNORE INTO products (item_name, stock_qty, unit_price) VALUES (?, ?, ?)', items)
conn.commit()
conn.close()
print("SQL Inventory Database Created Successfully!")