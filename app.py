from flask import Flask, render_template, request, redirect, url_for, session, g, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_dbms_project'
DATABASE = 'database.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM menu_items')
    items = cursor.fetchall()
    return render_template('menu.html', items=items)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = cursor.fetchone()
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            flash('Logged in successfully.', 'success')
            return redirect(url_for('menu'))
        else:
            flash('Invalid username or password.', 'error')
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form.get('email', '')
        
        db = get_db()
        cursor = db.cursor()
        
        # Check if username exists
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        if cursor.fetchone():
            flash('Username already exists. Please choose a different one.', 'error')
            return redirect(url_for('register'))
            
        cursor.execute("INSERT INTO users (username, password, email, role) VALUES (?, ?, ?, 'customer')", (username, password, email))
        db.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/db')
def show_db():
    db = get_db()
    cursor = db.cursor()
    
    # Get all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
    tables = [row['name'] for row in cursor.fetchall()]
    
    db_data = {}
    for table in tables:
        cursor.execute(f"SELECT * FROM {table}")
        rows = cursor.fetchall()
        if rows:
            db_data[table] = [dict(row) for row in rows]
        else:
            db_data[table] = []
            
    return render_template('db_view.html', db_data=db_data)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/cart', methods=['GET', 'POST'])
def cart():
    if 'cart' not in session:
        session['cart'] = {}
        
    if request.method == 'POST':
        item_id = request.form.get('item_id')
        action = request.form.get('action')
        
        if action == 'add':
            if item_id in session['cart']:
                session['cart'][item_id] += 1
            else:
                session['cart'][item_id] = 1
            session.modified = True
            flash('Item added to cart.', 'success')
        elif action == 'remove':
            if item_id in session['cart']:
                del session['cart'][item_id]
                session.modified = True
                flash('Item removed from cart.', 'info')
                
        elif action == 'checkout':
            if 'user_id' not in session:
                flash('Please log in to place an order.', 'warning')
                return redirect(url_for('login'))
                
            if not session['cart']:
                flash('Your cart is empty.', 'warning')
                return redirect(url_for('menu'))
                
            db = get_db()
            cursor = db.cursor()
            
            # Calculate total
            total_amount = 0
            order_items = []
            
            for i_id, qty in session['cart'].items():
                cursor.execute('SELECT price FROM menu_items WHERE id = ?', (i_id,))
                price = cursor.fetchone()['price']
                total_amount += price * qty
                order_items.append((i_id, qty, price))
                
            # Create Order
            cursor.execute('''
                INSERT INTO orders (user_id, total_amount, status) 
                VALUES (?, ?, 'Pending')
            ''', (session['user_id'], total_amount))
            
            order_id = cursor.lastrowid
            
            # Create Order Items
            for item in order_items:
                cursor.execute('''
                    INSERT INTO order_items (order_id, menu_item_id, quantity, price)
                    VALUES (?, ?, ?, ?)
                ''', (order_id, item[0], item[1], item[2]))
                
            db.commit()
            session['cart'] = {}
            flash('Order placed successfully!', 'success')
            return redirect(url_for('orders'))

        return redirect(url_for('cart'))
        
    # GET Request: Display Cart
    db = get_db()
    cursor = db.cursor()
    
    cart_items = []
    total = 0
    if 'cart' in session and session['cart']:
        placeholder = ', '.join(['?'] * len(session['cart']))
        query = f'SELECT * FROM menu_items WHERE id IN ({placeholder})'
        cursor.execute(query, list(session['cart'].keys()))
        items = cursor.fetchall()
        
        for item in items:
            str_id = str(item['id'])
            qty = session['cart'][str_id]
            cart_items.append({
                'item': item,
                'quantity': qty,
                'subtotal': item['price'] * qty
            })
            total += item['price'] * qty
            
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/orders')
def orders():
    if 'user_id' not in session:
        flash('Please log in to view orders.', 'warning')
        return redirect(url_for('login'))
        
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute('''
        SELECT * FROM orders 
        WHERE user_id = ? 
        ORDER BY order_date DESC
    ''', (session['user_id'],))
    user_orders = cursor.fetchall()
    
    return render_template('orders.html', orders=user_orders)

@app.route('/admin')
def admin():
    if session.get('role') != 'admin':
        flash('Access denied. Admin only.', 'error')
        return redirect(url_for('index'))
        
    db = get_db()
    cursor = db.cursor()
    
    # Complex query to get all orders with username
    cursor.execute('''
        SELECT o.id, u.username, o.order_date, o.total_amount, o.status 
        FROM orders o
        JOIN users u ON o.user_id = u.id
        ORDER BY o.order_date DESC
    ''')
    all_orders = cursor.fetchall()
    
    return render_template('admin.html', orders=all_orders)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
