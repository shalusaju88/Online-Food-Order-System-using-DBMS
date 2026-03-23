import sqlite3
import os

def init_db():
    db_path = 'database.db'
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create Users Table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT,
            role TEXT DEFAULT 'customer'
        )
    ''')

    # Create Menu Items Table
    cursor.execute('''
        CREATE TABLE menu_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image_url TEXT,
            category TEXT
        )
    ''')

    # Create Orders Table
    cursor.execute('''
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
            total_amount REAL NOT NULL,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    # Create Order Items Table
    cursor.execute('''
        CREATE TABLE order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            menu_item_id INTEGER,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders (id),
            FOREIGN KEY (menu_item_id) REFERENCES menu_items (id)
        )
    ''')

    # Insert Sample Data
    
    # 1. Users
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('johndoe', 'password', 'customer')")
    
    # 2. Menu Items
    sample_menu = [
        ('Margherita Pizza', 'Classic cheese and tomato pizza with basil.', 12.99, '/static/images/item_1.jpg', 'Pizza'),
        ('Pepperoni Pizza', 'Spicy pepperoni slices on mozzarella cheese.', 14.99, '/static/images/item_2.jpg', 'Pizza'),
        ('Cheeseburger', 'Juicy beef patty with sharp cheddar cheese and lettuce.', 9.99, '/static/images/item_3.jpg', 'Burger'),
        ('Caesar Salad', 'Crisp romaine lettuce with parmesan and croutons.', 7.99, '/static/images/item_4.jpg', 'Salad'),
        ('Spaghetti Carbonara', 'Creamy pasta with bacon and egg yolk.', 13.99, '/static/images/item_5.jpg', 'Pasta'),
        ('Chocolate Lava Cake', 'Warm chocolate cake with a gooey center.', 6.99, '/static/images/item_6.jpg', 'Dessert'),
    ]
    
    cursor.executemany('''
        INSERT INTO menu_items (name, description, price, image_url, category) 
        VALUES (?, ?, ?, ?, ?)
    ''', sample_menu)

    conn.commit()
    conn.close()
    print("Database initialized successfully with sample data.")

if __name__ == '__main__':
    init_db()
