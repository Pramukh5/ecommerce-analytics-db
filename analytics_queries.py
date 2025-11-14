import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect('ecommerce.db')

print("=" * 80)
print("ECOMMERCE DATABASE ANALYTICS - MULTI-TABLE JOIN QUERY")
print("=" * 80)

# Query 1: Customer Order Summary with Product Details
print("\n📊 Query 1: Customer Order Summary with Top Products\n")
print("This query joins customers, orders, order_items, and products tables")
print("to show customer purchase patterns and their favorite products\n")

query1 = '''
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.email,
    c.city || ', ' || c.state AS location,
    c.loyalty_tier,
    c.total_orders,
    c.total_spent,
    COUNT(DISTINCT o.order_id) AS completed_orders,
    COUNT(oi.id) AS total_items_purchased,
    GROUP_CONCAT(DISTINCT p.category) AS categories_purchased,
    AVG(o.total_amount) AS avg_order_value,
    MAX(o.order_date) AS last_order_date
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
LEFT JOIN order_items oi ON o.order_id = oi.order_id
LEFT JOIN products p ON oi.product_id = p.product_id
WHERE o.status != 'Cancelled'
GROUP BY c.customer_id
ORDER BY c.total_spent DESC
'''

df1 = pd.read_sql_query(query1, conn)
print(df1.to_string(index=False))

# Query 2: Product Performance with Reviews and Sales
print("\n\n📊 Query 2: Product Performance Analysis\n")
print("Joins products, order_items, reviews, and inventory_transactions")
print("to analyze product popularity, ratings, and inventory movement\n")

query2 = '''
SELECT 
    p.product_id,
    p.name AS product_name,
    p.category,
    p.brand,
    p.price,
    p.stock_quantity,
    COUNT(DISTINCT oi.order_id) AS times_ordered,
    SUM(oi.quantity) AS total_units_sold,
    SUM(oi.total_price) AS total_revenue,
    p.rating AS avg_rating,
    p.reviews_count,
    COUNT(DISTINCT r.review_id) AS verified_reviews,
    AVG(r.rating) AS actual_avg_rating,
    SUM(CASE WHEN it.transaction_type = 'Sale' THEN ABS(it.quantity) ELSE 0 END) AS inventory_sold
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
LEFT JOIN reviews r ON p.product_id = r.product_id
LEFT JOIN inventory_transactions it ON p.product_id = it.product_id
GROUP BY p.product_id
ORDER BY total_revenue DESC
'''

df2 = pd.read_sql_query(query2, conn)
print(df2.to_string(index=False))

# Query 3: Order Details with Customer and Product Information
print("\n\n📊 Query 3: Detailed Order Analysis\n")
print("Complete order breakdown joining orders, customers, order_items, and products\n")

query3 = '''
SELECT 
    o.order_id,
    o.order_date,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.loyalty_tier,
    o.status,
    o.payment_method,
    GROUP_CONCAT(p.name, ', ') AS products_ordered,
    SUM(oi.quantity) AS total_items,
    o.subtotal,
    o.tax,
    o.shipping_cost,
    o.discount,
    o.total_amount,
    o.shipping_city || ', ' || o.shipping_state AS shipping_location
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
GROUP BY o.order_id
ORDER BY o.order_date DESC
'''

df3 = pd.read_sql_query(query3, conn)
print(df3.to_string(index=False))

# Query 4: Customer Reviews with Purchase and Product Details
print("\n\n📊 Query 4: Customer Review Analysis\n")
print("Reviews joined with customers, products, and orders for sentiment analysis\n")

query4 = '''
SELECT 
    r.review_id,
    c.first_name || ' ' || c.last_name AS reviewer_name,
    p.name AS product_name,
    p.category,
    r.rating,
    r.title AS review_title,
    r.verified_purchase,
    r.helpful_count,
    r.review_date,
    o.order_date,
    CAST((julianday(r.review_date) - julianday(o.order_date)) AS INTEGER) AS days_after_purchase,
    CASE WHEN r.response_text IS NOT NULL THEN 'Yes' ELSE 'No' END AS vendor_responded
FROM reviews r
JOIN customers c ON r.customer_id = c.customer_id
JOIN products p ON r.product_id = p.product_id
JOIN orders o ON r.order_id = o.order_id
ORDER BY r.review_date DESC
'''

df4 = pd.read_sql_query(query4, conn)
print(df4.to_string(index=False))

# Query 5: Inventory Movement Analysis
print("\n\n📊 Query 5: Inventory Movement by Product and Category\n")
print("Inventory transactions joined with products for stock analysis\n")

query5 = '''
SELECT 
    p.category,
    p.name AS product_name,
    p.stock_quantity AS current_stock,
    COUNT(it.transaction_id) AS total_transactions,
    SUM(CASE WHEN it.transaction_type = 'Sale' THEN ABS(it.quantity) ELSE 0 END) AS total_sold,
    SUM(CASE WHEN it.transaction_type = 'Restock' THEN it.quantity ELSE 0 END) AS total_restocked,
    SUM(CASE WHEN it.transaction_type = 'Return' THEN it.quantity ELSE 0 END) AS total_returned,
    SUM(CASE WHEN it.transaction_type = 'Adjustment' THEN it.quantity ELSE 0 END) AS adjustments,
    it.warehouse_location AS primary_warehouse
FROM products p
LEFT JOIN inventory_transactions it ON p.product_id = it.product_id
GROUP BY p.product_id
ORDER BY total_sold DESC
'''

df5 = pd.read_sql_query(query5, conn)
print(df5.to_string(index=False))

# Summary Statistics
print("\n\n" + "=" * 80)
print("📈 SUMMARY STATISTICS")
print("=" * 80)

summary_query = '''
SELECT 
    (SELECT COUNT(*) FROM customers) AS total_customers,
    (SELECT COUNT(*) FROM products) AS total_products,
    (SELECT COUNT(*) FROM orders WHERE status != 'Cancelled') AS completed_orders,
    (SELECT SUM(total_amount) FROM orders WHERE status != 'Cancelled') AS total_revenue,
    (SELECT AVG(rating) FROM reviews) AS avg_review_rating,
    (SELECT COUNT(*) FROM reviews WHERE verified_purchase = 1) AS verified_reviews
'''

summary = pd.read_sql_query(summary_query, conn)
print(summary.to_string(index=False))

conn.close()

print("\n" + "=" * 80)
print("✅ Query execution completed successfully!")
print("=" * 80)
