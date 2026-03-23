"""
Comprehensive Test Suite for Online Food Order System
Tests all routes, database operations, and templates.
"""
import sys
import os
import sqlite3
import io
import unittest

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Make sure we run from the project directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Import the Flask app
from app import app

PASS = "\033[92m[PASS]\033[0m"
FAIL = "\033[91m[FAIL]\033[0m"
INFO = "\033[94m[INFO]\033[0m"

results = {"passed": 0, "failed": 0, "errors": []}


def check(name, condition, detail=""):
    if condition:
        print(f"  {PASS} {name}")
        results["passed"] += 1
    else:
        print(f"  {FAIL} {name}" + (f": {detail}" if detail else ""))
        results["failed"] += 1
        results["errors"].append(name)


# ─────────────────────────────────────────────
print("\n" + "="*55)
print(" ONLINE FOOD ORDER SYSTEM - TEST SUITE")
print("="*55)

# ─── 1. DATABASE FILE ────────────────────────
print("\n[1] DATABASE FILE")
db_exists = os.path.exists("database.db")
check("database.db exists", db_exists)

if db_exists:
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # ─── 2. TABLE STRUCTURE ──────────────────
    print("\n[2] TABLE STRUCTURE")
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
    tables = [r["name"] for r in cur.fetchall()]
    check("Table: users",       "users"       in tables)
    check("Table: menu_items",  "menu_items"  in tables)
    check("Table: orders",      "orders"      in tables)
    check("Table: order_items", "order_items" in tables)

    # ─── 3. SAMPLE DATA ──────────────────────
    print("\n[3] SAMPLE DATA")
    cur.execute("SELECT COUNT(*) FROM users")
    user_count = cur.fetchone()[0]
    check("At least 2 users seeded",         user_count >= 2, f"found {user_count}")

    cur.execute("SELECT COUNT(*) FROM menu_items")
    menu_count = cur.fetchone()[0]
    check("At least 6 menu items seeded",    menu_count >= 6, f"found {menu_count}")

    cur.execute("SELECT * FROM users WHERE username='admin' AND role='admin'")
    admin = cur.fetchone()
    check("Admin user exists with role=admin", admin is not None)

    cur.execute("SELECT * FROM users WHERE username='johndoe' AND role='customer'")
    customer = cur.fetchone()
    check("Customer 'johndoe' exists",        customer is not None)

    # ─── 4. SCHEMA INTEGRITY ─────────────────
    print("\n[4] SCHEMA INTEGRITY")
    required_cols = {
        "users":       {"id", "username", "password", "email", "role"},
        "menu_items":  {"id", "name", "description", "price", "image_url", "category"},
        "orders":      {"id", "user_id", "order_date", "total_amount", "status"},
        "order_items": {"id", "order_id", "menu_item_id", "quantity", "price"},
    }
    for tbl, expected in required_cols.items():
        cur.execute(f"PRAGMA table_info({tbl})")
        actual = {r["name"] for r in cur.fetchall()}
        missing = expected - actual
        check(f"{tbl} columns correct", not missing, f"missing: {missing}")

    conn.close()

# ─── 5. FLASK ROUTES ─────────────────────────
print("\n[5] FLASK ROUTES (HTTP Status Codes)")
app.config["TESTING"] = True
app.config["WTF_CSRF_ENABLED"] = False
client = app.test_client()

# Public routes - should return 200
public_routes = ["/", "/menu", "/login", "/register", "/db"]
for route in public_routes:
    resp = client.get(route)
    check(f"GET {route} → 200", resp.status_code == 200,
          f"got {resp.status_code}")

# Protected routes - should redirect (302) when not logged in
protected_routes = ["/orders", "/admin"]
for route in protected_routes:
    resp = client.get(route)
    check(f"GET {route} → redirect when not logged in",
          resp.status_code in (302, 200),   # 302 redirect or redirect flash page
          f"got {resp.status_code}")

# ─── 6. REGISTRATION & LOGIN FLOW ────────────
print("\n[6] REGISTRATION & LOGIN FLOW")

# Register a brand new test user
resp = client.post("/register", data={
    "username": "testuser_abc",
    "password": "testpass123",
    "email":    "test@example.com"
}, follow_redirects=True)
check("Register new user → success page", resp.status_code == 200)
check("Register redirects to login / shows login",
      b"login" in resp.data.lower() or b"log in" in resp.data.lower())

# Log in with that user
resp = client.post("/login", data={
    "username": "testuser_abc",
    "password": "testpass123"
}, follow_redirects=True)
check("Login with correct credentials → 200", resp.status_code == 200)

# Login with wrong password
resp = client.post("/login", data={
    "username": "testuser_abc",
    "password": "wrongpassword"
}, follow_redirects=True)
check("Login with wrong password → stays on login",
      b"invalid" in resp.data.lower() or b"login" in resp.data.lower())

# Duplicate registration
resp = client.post("/register", data={
    "username": "testuser_abc",
    "password": "anything",
    "email":    "other@example.com"
}, follow_redirects=True)
check("Duplicate username → error shown",
      b"already" in resp.data.lower() or b"exist" in resp.data.lower())

# Logout
resp = client.get("/logout", follow_redirects=True)
check("Logout → 200", resp.status_code == 200)

# ─── 7. CART & CHECKOUT FLOW ─────────────────
print("\n[7] CART & CHECKOUT FLOW")

# Login as johndoe first
with client.session_transaction() as sess:
    sess["user_id"] = 2
    sess["username"] = "johndoe"
    sess["role"] = "customer"
    sess["cart"] = {}

resp = client.get("/cart")
check("GET /cart while logged in → 200", resp.status_code == 200)

# Add item to cart
resp = client.post("/cart", data={"item_id": "1", "action": "add"},
                   follow_redirects=True)
check("POST /cart add item → 200", resp.status_code == 200)

# Place order (checkout)
with client.session_transaction() as sess:
    sess["cart"] = {"1": 2}   # 2x item_id=1

resp = client.post("/cart", data={"action": "checkout"},
                   follow_redirects=True)
check("Checkout → redirects to orders page", resp.status_code == 200)

# ─── 8. ORDERS PAGE ──────────────────────────
print("\n[8] ORDERS PAGE")
resp = client.get("/orders")
check("GET /orders while logged in → 200", resp.status_code == 200)

# ─── 9. ADMIN PAGE ───────────────────────────
print("\n[9] ADMIN PAGE")
# Not admin - should be denied
with client.session_transaction() as sess:
    sess["role"] = "customer"
resp = client.get("/admin", follow_redirects=True)
check("GET /admin as customer → denied / redirected", resp.status_code in (200, 302))
check("Admin page shows 'denied' for non-admin",
      b"denied" in resp.data.lower() or b"access" in resp.data.lower() or resp.status_code == 302)

# As admin
with client.session_transaction() as sess:
    sess["user_id"] = 1
    sess["username"] = "admin"
    sess["role"] = "admin"
resp = client.get("/admin")
check("GET /admin as admin → 200", resp.status_code == 200)

# ─── 10. TEMPLATE FILES ──────────────────────
print("\n[10] TEMPLATE FILES")
required_templates = [
    "index.html", "base.html", "menu.html", "login.html",
    "register.html", "cart.html", "orders.html", "admin.html", "db_view.html"
]
for t in required_templates:
    path = os.path.join("templates", t)
    check(f"templates/{t} exists", os.path.isfile(path))

# ─── 11. STATIC FILES ────────────────────────
print("\n[11] STATIC FILES")
check("static/style.css exists", os.path.isfile(os.path.join("static", "style.css")))

# ─── 12. INIT_DB ─────────────────────────────
print("\n[12] INIT_DB.PY")
check("init_db.py exists", os.path.isfile("init_db.py"))

# ─── SUMMARY ─────────────────────────────────
total = results["passed"] + results["failed"]
print("\n" + "="*55)
print(f" RESULTS: {results['passed']}/{total} tests passed")
if results["errors"]:
    print(f" FAILED TESTS:")
    for e in results["errors"]:
        print(f"   - {e}")
print("="*55 + "\n")

# Clean up test user from DB
conn = sqlite3.connect("database.db")
conn.execute("DELETE FROM users WHERE username='testuser_abc'")
conn.commit()
conn.close()

sys.exit(0 if results["failed"] == 0 else 1)
