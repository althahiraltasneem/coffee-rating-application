from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "coffee.db"


# Connect to SQLite database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database and add initial coffees
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM items"
    ).fetchone()[0]

    if count == 0:
        coffees = [
            ("Cappuccino", 0),
            ("Latte", 1),
            ("Espresso", 0),
            ("Mocha", 0),
            ("Americano", 0),
            ("Macchiato", 0)
        ]

        conn.executemany(
            "INSERT INTO items (name, votes) VALUES (?, ?)",
            coffees
        )

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# GET route - List all coffees
@app.route("/items", methods=["GET"])
def get_items():
    conn = get_db()

    items = conn.execute("""
        SELECT * FROM items
        ORDER BY votes DESC, name ASC
    """).fetchall()

    conn.close()

    return jsonify([dict(item) for item in items])


# POST route - Add one vote
@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    conn = get_db()

    cursor = conn.execute("""
        UPDATE items
        SET votes = votes + 1
        WHERE id = ?
    """, (item_id,))

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Coffee item not found"}), 404

    item = conn.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(item))


# Initialize database when the application starts
init_db()


if __name__ == "__main__":
    app.run(debug=True)