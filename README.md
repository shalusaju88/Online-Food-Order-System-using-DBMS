# Online Food Order System using DBMS

This is an online food ordering system developed as a Database Management System (DBMS) laboratory project. It is built using Python, Flask, and an SQLite database. It allows users to register, log in, browse the food menu, add items to their cart, and place orders.

## Features
- **User Authentication:** Registration, login, and secure session management.
- **Menu System:** View available food items.
- **Cart Management:** Add products to a cart and check out.
- **Order Tracking:** Track past orders.
- **Admin Functionality:** Manage database records (if configured).

## Technology Stack
- **Backend:** Python 3, Flask
- **Database:** SQLite3
- **Frontend:** HTML, CSS, Jinja2 Templates

## Getting Started

### Prerequisites
Make sure you have Python 3.8+ installed.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/shalusaju88/Online-Food-Order-System-using-DBMS.git
   cd Online-Food-Order-System-using-DBMS
   ```

2. **Set up a virtual environment (Recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install flask
   ```

4. **Initialize the Database:**
   ```bash
   python init_db.py
   ```
   *(This uses `database.sql` to create the required tables in an SQLite db file.)*

5. **Run the Application:**
   ```bash
   python app.py
   ```

6. **View the website:**
   Open your browser and navigate to `http://127.0.0.1:5000`

## Project Structure
- `app.py`: The main Flask server code handling routes and backend logic.
- `init_db.py`: Database table initialization script.
- `database.sql`: SQL schema structure.
- `templates/`: HTML structures and layouts.
- `static/`: Contains the styling `style.css` and food images.
- `test_app.py`: Contains unit tests for the application.
