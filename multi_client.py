import threading
from transactions import run_transaction
from csv_import import import_csv

def client_insert(client_id, name, email):
    run_transaction([
        ("INSERT INTO users (name, email) VALUES (%s, %s) ON CONFLICT (email) DO NOTHING", (name, email))
    ], isolation_level="read_committed")
    print(f"Client {client_id} inserted {name}")

def client_query(client_id):
    from db import get_connection
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users;")
    print(f"Client {client_id} sees: {cur.fetchall()}")
    cur.close()
    conn.close()

if __name__ == "__main__":
    # Bulk load initial data via CSV
    import_csv("data/users.csv", "users", ["name", "email"])

    # Simulate concurrent clients inserting and querying
    threads = [
        threading.Thread(target=client_insert, args=(1, "Friedrich", "friedrich@example.com")),
        threading.Thread(target=client_insert, args=(2, "Leah", "leah@example.com")),
        threading.Thread(target=client_query, args=(3,)),
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()