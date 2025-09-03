import pandas as pd
from datetime import datetime
import re

def parse_lab1_data():
    """Parse the lab1.txt data and return structured data for each table"""
    
    # Raw data from lab1.txt (cleaned and structured)
    raw_data = [
        [1001, '2023-10-26', 'Alice Chen', 'alice.chen@email.com', 'Wireless Keyboard', 'Electronics', 1, 59.99, 0.1],
        [1001, '2023-10-26', 'Alice Chen', 'alice.chen@email.com', 'Ergonomic Mouse', 'Electronics', 1, 39.99, 0.1],
        [1002, '2023-10-27', 'Bob Johnson', 'bobby.j@mail.com', 'Coffee Maker', 'Appliances', 1, 89.99, 0],
        [1003, '2023-10-28', 'Alice Chen', 'alice.chen@email.com', 'Desk Lamp', 'Home', 2, 34.5, 0.15],
        [1004, '2023-10-28', 'Carla Diaz', 'carla.diaz@work.com', 'Wireless Keyboard', 'Electronics', 1, 59.99, 0.05],
        [1005, '2023-10-29', 'David Smith', 'david.smith@mail.com', 'Coffee Maker', 'Appliances', 1, 89.99, 0],
        [1005, '2023-10-29', 'David Smith', 'david.smith@mail.com', 'Desk Lamp', 'Home', 1, 34.5, 0],
        [1006, '2023-10-30', 'Eva Gonzalez', 'eva.g@mail.com', 'Running Shoes', 'Apparel', 1, 129.99, 0.2],
        [1007, '2023-10-30', 'Bob Johnson', 'bobby.j@mail.com', 'Running Shoes', 'Apparel', 2, 129.99, 0.25],
        [1008, '2023-10-30', 'Frank Miller', 'frank.miller@mail.com', 'Yoga Mat', 'Fitness', 1, 24.99, 0],
        [1009, '2023-11-05', 'Grace Lee', 'grace.lee@email.com', 'Bluetooth Headphones', 'Electronics', 1, 99.99, 0.15],
        [1010, '2023-11-05', 'Henry Wilson', 'h.wilson@mail.com', 'Stainless Steel Water Bottle', 'Kitchen', 3, 19.99, 0.1],
        [1011, '2023-11-12', 'Alice Chen', 'alice.chen@email.com', 'Bluetooth Headphones', 'Electronics', 1, 99.99, 0],
        [1012, '2023-11-12', 'Carla Diaz', 'carla.diaz@work.com', 'Yoga Mat', 'Fitness', 2, 24.99, 0],
        [1013, '2023-11-18', 'David Smith', 'david.smith@mail.com', 'French Press', 'Kitchen', 1, 32.5, 0],
        [1014, '2023-11-18', 'Isabella Martinez', 'isa.m@mail.com', 'Smart Watch', 'Electronics', 1, 249.99, 0.05],
        [1015, '2023-11-25', 'Bob Johnson', 'bobby.j@mail.com', 'Desk Lamp', 'Home', 1, 34.5, 0.2],
        [1016, '2023-11-25', 'Frank Miller', 'frank.miller@mail.com', 'Coffee Maker', 'Appliances', 1, 89.99, 0],
        [1017, '2023-12-01', 'Grace Lee', 'grace.lee@email.com', 'Winter Jacket', 'Apparel', 1, 179.99, 0.3],
        [1018, '2023-12-01', 'Henry Wilson', 'h.wilson@mail.com', 'Wool Socks (3-Pack)', 'Apparel', 2, 29.99, 0.1],
        [1019, '2023-12-01', 'Eva Gonzalez', 'eva.g@mail.com', 'Smart Watch', 'Electronics', 1, 249.99, 0.1],
        [1020, '2023-12-08', 'Isabella Martinez', 'isa.m@mail.com', 'Novel - "The Sunset"', 'Books', 1, 14.99, 0]
    ]
    
    # Create DataFrames for normalized tables
    
    # 1. Customers Table
    customers_data = {}
    customer_id = 1
    for row in raw_data:
        email = row[3]
        if email not in customers_data:
            customers_data[email] = {
                'customer_id': customer_id,
                'customer_name': row[2],
                'email': email
            }
            customer_id += 1
    
    customers_df = pd.DataFrame(list(customers_data.values()))
    
    # 2. Products Table
    products_data = {}
    product_id = 1
    for row in raw_data:
        product_name = row[4]
        if product_name not in products_data:
            products_data[product_name] = {
                'product_id': product_id,
                'product_name': product_name,
                'category': row[5],
                'price': row[7]
            }
            product_id += 1
    
    products_df = pd.DataFrame(list(products_data.values()))
    
    # 3. Orders Table
    orders_data = {}
    for row in raw_data:
        order_id = row[0]
        if order_id not in orders_data:
            customer_email = row[3]
            customer_record = customers_data[customer_email]
            orders_data[order_id] = {
                'order_id': order_id,
                'order_date': row[1],
                'customer_id': customer_record['customer_id']
            }
    
    orders_df = pd.DataFrame(list(orders_data.values()))
    
    # 4. Order Details Table
    order_details = []
    detail_id = 1
    for row in raw_data:
        order_id = row[0]
        product_name = row[4]
        product_record = products_data[product_name]
        
        order_details.append({
            'order_detail_id': detail_id,
            'order_id': order_id,
            'product_id': product_record['product_id'],
            'quantity': row[6],
            'discount': row[8]
        })
        detail_id += 1
    
    order_details_df = pd.DataFrame(order_details)
    
    return customers_df, products_df, orders_df, order_details_df

def generate_html_preview():
    """Generate HTML preview of all database tables"""
    
    customers_df, products_df, orders_df, order_details_df = parse_lab1_data()
    
    html = """ ... (HTML/CSS layout for tables preview) ... """
    
    # (The function builds the HTML tables with styling and joins DataFrames)
    
    return html

if __name__ == "__main__":
    # Generate the HTML preview
    html_content = generate_html_preview()
    
    # Save to file
    with open('database_preview.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ Database preview generated successfully!")
    print("📄 Open 'database_preview.html' in your browser to see the preview")
    print("\n🎯 This shows exactly what your MySQL tables should look like after running your PHP scripts.")
    print("\n📊 Key Features:")
    print("   • Primary Keys (PK) highlighted in yellow")
    print("   • Foreign Keys (FK) highlighted in blue") 
    print("   • Proper data types and formatting")
    print("   • Relationship indicators")
    print("   • Record counts for verification")
