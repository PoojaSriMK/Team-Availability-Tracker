from flask import Flask, jsonify, request, render_template
import sqlite3

app = Flask(__name__)
DB = "team.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS members
        (id INTEGER PRIMARY KEY, name TEXT, role TEXT, available INTEGER)''')
    count = conn.execute("SELECT COUNT(*) FROM members").fetchone()[0]
    if count == 0:
        team = [
            ("Pooja Sri", "Developer", 1),
            ("Arun", "Designer", 1),
            ("Divya", "Manager", 0),
            ("Karthik", "Testing Lead", 1),
            ("Meena", "Developer", 1),
            ("Suresh", "Designer", 0),
        ]
        conn.executemany("INSERT INTO members (name, role, available) VALUES (?,?,?)", team)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/members")
def get_members():
    conn = get_db()
    rows = conn.execute("SELECT * FROM members").fetchall()
    conn.close()
    return jsonify([{"id": r["id"], "name": r["name"], "role": r["role"], "available": bool(r["available"])} for r in rows])

@app.route("/members/<int:id>", methods=["PATCH"])
def update_member(id):
    data = request.get_json()
    conn = get_db()
    row = conn.execute("SELECT * FROM members WHERE id=?", (id,)).fetchone()
    if not row:
        conn.close()
        return jsonify({"error": "Member not found"}), 404
    conn.execute("UPDATE members SET available=? WHERE id=?", (1 if data.get("available") else 0, id))
    conn.commit()
    conn.close()
    return jsonify({"id": id, "available": data.get("available")})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
