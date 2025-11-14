import sqlite3
import json
import os

# Database file path
DB_PATH = 'ecommerce.db'

# Connect to SQLite database (creates if doesn't exist)
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create tables
print("Creating tables...")

# Products table
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT,
    subcategory TEXT,
    brand TEXT,
    price REAL,
    cost REAL,
    stock_quantity INTEGER,
    sku TEXT,
    description TEXT,
    weight_kg REAL,
    dimensions TEXT,
    color TEXT,
    rating REAL,
    reviews_count INTEGER,
    is_featured BOOLEAN,
    created_at TEXT,
    updated_at TEXT
)
''')

# Customers table
cursor.execute('''
CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT UNIQUE,
    phone TEXT,
    date_of_birth TEXT,
    gender TEXT,
    registration_date TEXT,
    last_login TEXT,
    street TEXT,
    city TEXT,
    state TEXT,
    zip_code TEXT,
    country TEXT,
    loyalty_tier TEXT,
    total_orders INTEGER,
    total_spent REAL,
    email_verified BOOLEAN,
    marketing_opt_in BOOLEAN
)
''')

# Orders table
cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT,
    order_date TEXT,
    status TEXT,
    payment_method TEXT,
    payment_status TEXT,
    subtotal REAL,
    tax REAL,
    shipping_cost REAL,
    discount REAL,
    total_amount REAL,
    shipping_street TEXT,
    shipping_city TEXT,
    shipping_state TEXT,
    shipping_zip_code TEXT,
    shipping_country TEXT,
    delivery_date TEXT,
    tracking_number TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
''')

# Order items table
cursor.execute('''
CREATE TABLE IF NOT EXISTS order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT,
    product_id TEXT,
    product_name TEXT,
    quantity INTEGER,
    unit_price REAL,
    total_price REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
''')

# Reviews table
cursor.execute('''
CREATE TABLE IF NOT EXISTS reviews (
    review_id TEXT PRIMARY KEY,
    product_id TEXT,
    customer_id TEXT,
    order_id TEXT,
    rating INTEGER,
    title TEXT,
    review_text TEXT,
    helpful_count INTEGER,
    verified_purchase BOOLEAN,
    review_date TEXT,
    response_responder TEXT,
    response_text TEXT,
    response_date TEXT,
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
)
''')

# Inventory transactions table
cursor.execute('''
CREATE TABLE IF NOT EXISTS inventory_transactions (
    transaction_id TEXT PRIMARY KEY,
    product_id TEXT,
    transaction_type TEXT,
    quantity INTEGER,
    transaction_date TEXT,
    reference_id TEXT,
    previous_stock INTEGER,
    new_stock INTEGER,
    warehouse_location TEXT,
    notes TEXT,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
''')

conn.commit()
print("Tables created successfully!")

# Load and insert data
print("\nLoading data from JSON files...")

# Insert products
with open('products.json', 'r') as f:
    products = json.load(f)
    for product in products:
        cursor.execute('''
            INSERT OR REPLACE INTO products VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            product['product_id'], product['name'], product['category'], product['subcategory'],
            product['brand'], product['price'], product['cost'], product['stock_quantity'],
            product['sku'], product['description'], product['weight_kg'], product['dimensions'],
            product['color'], product['rating'], product['reviews_count'], product['is_featured'],
            product['created_at'], product['updated_at']
        ))
print(f"Inserted {len(products)} products")

# Insert customers
with open('customers.json', 'r') as f:
    customers = json.load(f)
    for customer in customers:
        cursor.execute('''
            INSERT OR REPLACE INTO customers VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            customer['customer_id'], customer['first_name'], customer['last_name'], customer['email'],
            customer['phone'], customer['date_of_birth'], customer['gender'], customer['registration_date'],
            customer['last_login'], customer['address']['street'], customer['address']['city'],
            customer['address']['state'], customer['address']['zip_code'], customer['address']['country'],
            customer['loyalty_tier'], customer['total_orders'], customer['total_spent'],
            customer['email_verified'], customer['marketing_opt_in']
        ))
print(f"Inserted {len(customers)} customers")

# Insert orders and order items
with open('orders.json', 'r') as f:
    orders = json.load(f)
    for order in orders:
        cursor.execute('''
            INSERT OR REPLACE INTO orders VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            order['order_id'], order['customer_id'], order['order_date'], order['status'],
            order['payment_method'], order['payment_status'], order['subtotal'], order['tax'],
            order['shipping_cost'], order['discount'], order['total_amount'],
            order['shipping_address']['street'], order['shipping_address']['city'],
            order['shipping_address']['state'], order['shipping_address']['zip_code'],
            order['shipping_address']['country'], order['delivery_date'], order['tracking_number']
        ))
        
        # Insert order items
        for item in order['items']:
            cursor.execute('''
                INSERT INTO order_items (order_id, product_id, product_name, quantity, unit_price, total_price)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                order['order_id'], item['product_id'], item['product_name'],
                item['quantity'], item['unit_price'], item['total_price']
            ))
print(f"Inserted {len(orders)} orders with their items")

# Insert reviews
with open('reviews.json', 'r') as f:
    reviews = json.load(f)
    for review in reviews:
        response_responder = None
        response_text = None
        response_date = None
        
        if review['response']:
            response_responder = review['response']['responder']
            response_text = review['response']['response_text']
            response_date = review['response']['response_date']
        
        cursor.execute('''
            INSERT OR REPLACE INTO reviews VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            review['review_id'], review['product_id'], review['customer_id'], review['order_id'],
            review['rating'], review['title'], review['review_text'], review['helpful_count'],
            review['verified_purchase'], review['review_date'], response_responder,
            response_text, response_date
        ))
print(f"Inserted {len(reviews)} reviews")

# Insert inventory transactions
with open('inventory_transactions.json', 'r') as f:
    transactions = json.load(f)
    for transaction in transactions:
        cursor.execute('''
            INSERT OR REPLACE INTO inventory_transactions VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            transaction['transaction_id'], transaction['product_id'], transaction['transaction_type'],
            transaction['quantity'], transaction['transaction_date'], transaction['reference_id'],
            transaction['previous_stock'], transaction['new_stock'], transaction['warehouse_location'],
            transaction['notes']
        ))
print(f"Inserted {len(transactions)} inventory transactions")

# Commit and close
conn.commit()
conn.close()

print(f"\n✅ Database '{DB_PATH}' created and populated successfully!")
print("\nDatabase contains:")
print("- Products table")
print("- Customers table")
print("- Orders table")
print("- Order_items table")
print("- Reviews table")
print("- Inventory_transactions table")
