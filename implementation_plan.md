# Online Food Order System

A simple, modern web application simulating a food delivery platform. This project serves as a comprehensive example of a Database Management System (DBMS) utilizing SQLite, Python (Flask), and dynamic HTML/CSS/JS.

## Technology Stack
- **Backend**: Python 3 code with Flask framework
- **Database**: SQLite (built-in Python `sqlite3` module)
- **Frontend**: HTML5, Vanilla CSS (Premium Glassmorphism Design), Vanilla JavaScript

## Database Design

The database schema (`database.db`) consists of the following core tables:

### 1. `users`
- `id` (INTEGER PRIMARY KEY)
- `username` (TEXT UNIQUE NOT NULL)
- `password` (TEXT NOT NULL)
- `email` (TEXT)
- `role` (TEXT) - 'customer' or 'admin'

### 2. `menu_items`
- `id` (INTEGER PRIMARY KEY)
- `name` (TEXT NOT NULL)
- `description` (TEXT)
- `price` (REAL NOT NULL)
- `image_url` (TEXT)
- `category` (TEXT)

### 3. `orders`
- `id` (INTEGER PRIMARY KEY)
- `user_id` (INTEGER FOREIGN KEY)
- `order_date` (DATETIME DEFAULT CURRENT_TIMESTAMP)
- `total_amount` (REAL NOT NULL)
- `status` (TEXT) - 'Pending', 'Preparing', 'Delivered'

### 4. `order_items`
- `id` (INTEGER PRIMARY KEY)
- `order_id` (INTEGER FOREIGN KEY)
- `menu_item_id` (INTEGER FOREIGN KEY)
- `quantity` (INTEGER NOT NULL)
- `price` (REAL NOT NULL)

## Proposed Architecture

### Backend App (`app.py`)
- Standard Flask routes (`/`, `/menu`, `/cart`, `/checkout`, `/orders`, `/admin`)
- Session management for basic user authentication (dummy login for demo purposes).

### Frontend UI (`templates/`, `static/`)
- `base.html`: Common layout with navigation bar and footer.
- `index.html`: Stunning landing page with vibrant colors and animations.
- `menu.html`: Interactive menu where users can add items to their session cart.
- `orders.html`: Dashboard showing user's past orders.
- `style.css`: Premium styling utilizing CSS variables, responsive grids, and modern UI paradigms.

## Verification
- Setup a virtual environment.
- Run `init_db.py` to construct tables and seed initial data.
- Run `app.py` and navigate through the application (simulating an end-to-end order).
