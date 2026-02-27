from flask import Flask, request, jsonify, render_template
import sqlite3, os

app = Flask(__name__)
DB = "library.db"

def query(sql, args=(), fetch=False):
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    cur = con.execute(sql, args); con.commit()
    return [dict(r) for r in cur.fetchall()] if fetch else con.close()

# Create tables on first run
query("CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT,author TEXT,category TEXT,isbn TEXT,publisher TEXT,year TEXT,pages TEXT,total INTEGER,available INTEGER,shelf TEXT,description TEXT,cover_color TEXT)")
query("CREATE TABLE IF NOT EXISTS borrows(id INTEGER PRIMARY KEY AUTOINCREMENT,book_id INTEGER,student_name TEXT,student_id TEXT,email TEXT,phone TEXT,department TEXT,borrow_date TEXT,due_date TEXT,return_date TEXT,status TEXT DEFAULT 'pending',notes TEXT,fine REAL DEFAULT 0)")
query("CREATE TABLE IF NOT EXISTS members(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,student_id TEXT UNIQUE,email TEXT,phone TEXT,department TEXT,join_date TEXT,status TEXT DEFAULT 'active')")

@app.route("/")
def index(): return render_template("index.html")

@app.route("/api/books", methods=["GET","POST"])
def books():
    if request.method == "POST":
        d = request.json; query("INSERT INTO books VALUES(NULL,?,?,?,?,?,?,?,?,?,?,?,?)", (d["title"],d["author"],d["category"],d.get("isbn",""),d.get("publisher",""),d.get("year",""),d.get("pages",""),d["total"],d["total"],d.get("shelf",""),d.get("description",""),d.get("cover_color","#1a3a5c")))
        return jsonify(ok=True)
    return jsonify(query("SELECT * FROM books ORDER BY id DESC", fetch=True))

@app.route("/api/books/<int:i>", methods=["PUT","DELETE"])
def book(i):
    if request.method == "DELETE": query("DELETE FROM books WHERE id=?", (i,)); return jsonify(ok=True)
    d = request.json; query("UPDATE books SET title=?,author=?,category=?,isbn=?,publisher=?,year=?,pages=?,total=?,available=?,shelf=?,description=?,cover_color=? WHERE id=?", (d["title"],d["author"],d["category"],d.get("isbn",""),d.get("publisher",""),d.get("year",""),d.get("pages",""),d["total"],d["available"],d.get("shelf",""),d.get("description",""),d.get("cover_color","#1a3a5c"),i))
    return jsonify(ok=True)

@app.route("/api/borrows", methods=["GET","POST"])
def borrows():
    if request.method == "POST":
        d = request.json; query("INSERT INTO borrows VALUES(NULL,?,?,?,?,?,?,?,?,NULL,'pending',?,0)", (d["book_id"],d["student_name"],d["student_id"],d["email"],d.get("phone",""),d.get("department",""),d["borrow_date"],d["due_date"],d.get("notes","")))
        query("UPDATE books SET available=MAX(0,available-1) WHERE id=?", (d["book_id"],)); return jsonify(ok=True)
    return jsonify(query("SELECT br.*,b.title book_title,b.author book_author,b.shelf FROM borrows br LEFT JOIN books b ON br.book_id=b.id ORDER BY br.id DESC", fetch=True))

@app.route("/api/borrows/<int:i>", methods=["PUT","DELETE"])
def borrow(i):
    if request.method == "DELETE":
        r = query("SELECT book_id,status FROM borrows WHERE id=?", (i,), fetch=True)
        if r and r[0]["status"] not in ("returned","rejected"): query("UPDATE books SET available=MIN(total,available+1) WHERE id=?", (r[0]["book_id"],))
        query("DELETE FROM borrows WHERE id=?", (i,)); return jsonify(ok=True)
    d = request.json
    if d.get("status") == "returned":
        r = query("SELECT book_id,status FROM borrows WHERE id=?", (i,), fetch=True)
        if r and r[0]["status"] != "returned": query("UPDATE books SET available=MIN(total,available+1) WHERE id=?", (r[0]["book_id"],))
    query("UPDATE borrows SET status=?,return_date=?,fine=?,notes=? WHERE id=?", (d.get("status","pending"),d.get("return_date",""),d.get("fine",0),d.get("notes",""),i))
    return jsonify(ok=True)

@app.route("/api/members", methods=["GET","POST"])
def members():
    if request.method == "POST":
        d = request.json; query("INSERT OR IGNORE INTO members VALUES(NULL,?,?,?,?,?,?,?)", (d["name"],d["student_id"],d["email"],d.get("phone",""),d.get("department",""),d.get("join_date",""),d.get("status","active")))
        return jsonify(ok=True)
    return jsonify(query("SELECT * FROM members ORDER BY id DESC", fetch=True))

@app.route("/api/members/<int:i>", methods=["PUT","DELETE"])
def member(i):
    if request.method == "DELETE": query("DELETE FROM members WHERE id=?", (i,)); return jsonify(ok=True)
    d = request.json; query("UPDATE members SET name=?,email=?,phone=?,department=?,status=? WHERE id=?", (d["name"],d["email"],d.get("phone",""),d.get("department",""),d.get("status","active"),i))
    return jsonify(ok=True)

if __name__ == "__main__": app.run(debug=True)
