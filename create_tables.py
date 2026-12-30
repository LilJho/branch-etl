import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS branches (
    branch_id   INTEGER PRIMARY KEY,
    branch_name TEXT NOT NULL,
    region      TEXT NOT NULL
) STRICT;

CREATE TABLE IF NOT EXISTS transactions (
    txn_id INTEGER PRIMARY KEY,
    branch_id INTEGER NOT NULL REFERENCES branches(branch_id),
    txn_type TEXT NOT NULL,
    amount_centavos INTEGER NOT NULL CHECK (amount_centavos > 0),
    status TEXT NOT NULL CHECK (status in ('completed', 'pending', 'failed')),
    txn_date TEXT NOT NULL
) STRICT;
"""

def get_connection(path="branch.db"):
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA foreign_keys = ON")  # SQLite leaves this off by default
    return conn

if __name__ == "__main__":
    conn = get_connection()
    conn.executescript(SCHEMA)
    conn.close()