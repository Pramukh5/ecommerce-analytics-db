# E-Commerce Analytics Database

A synthetic e-commerce data generation and analytics project built with Python and SQLite.

## 📊 Project Overview

This project demonstrates:
- Synthetic e-commerce data generation
- Database design and normalization
- Multi-table SQL queries and analytics
- Data ingestion pipeline

## 🗂️ Data Files

The project includes 5 JSON files with synthetic data:

1. **products.json** - 10 products across multiple categories
2. **customers.json** - 8 customer profiles with complete information
3. **orders.json** - 10 orders with various statuses
4. **reviews.json** - 15 product reviews with ratings
5. **inventory_transactions.json** - 25 inventory movement records

## 🗄️ Database Schema

The SQLite database includes 6 normalized tables:
- `products` - Product catalog
- `customers` - Customer information
- `orders` - Order headers
- `order_items` - Order line items
- `reviews` - Product reviews
- `inventory_transactions` - Stock movements

## 🚀 Usage

### 1. Set up Python environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install pandas
```

### 2. Create and populate the database

```bash
python ingest_to_database.py
```

This will create `ecommerce.db` and load all JSON data.

### 3. Run analytics queries

```bash
python analytics_queries.py
```

This executes 5 comprehensive multi-table join queries:
- Customer order summary with product details
- Product performance analysis
- Detailed order breakdown
- Customer review analysis
- Inventory movement tracking

## 📈 Sample Analytics

The analytics queries provide insights into:
- Customer purchasing patterns
- Product popularity and revenue
- Order fulfillment status
- Review sentiment and timing
- Inventory turnover

## 🛠️ Technologies

- **Python 3.x**
- **SQLite3** - Database
- **Pandas** - Data analysis
- **JSON** - Data storage format

## 📝 License

This project is for educational purposes.
