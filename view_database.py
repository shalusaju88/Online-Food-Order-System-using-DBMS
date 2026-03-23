import sqlite3

def display_database():
    print("=== DATABASE CONTENTS ===\n")
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Get all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
    tables = [row['name'] for row in cursor.fetchall()]

    for table in tables:
        print(f"--- Table: {table.upper()} ---")
        cursor.execute(f"SELECT * FROM {table}")
        rows = cursor.fetchall()
        
        if not rows:
            print("  (Empty Table)\n")
            continue
            
        # Print column headers
        keys = rows[0].keys()
        print(" | ".join(keys))
        print("-" * 50)
        
        # Print rows
        for row in rows:
            values = [str(row[key]) for key in keys]
            print(" | ".join(values))
            
        print("\n")

    conn.close()

if __name__ == "__main__":
    display_database()
