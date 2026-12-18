import os
import time
import psycopg
from dotenv import load_dotenv
from flask import Flask, redirect, render_template_string, request

load_dotenv()

app = Flask(__name__)

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/de03",
).replace("postgres://", "postgresql://", 1)

HTML = """
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>DE03 - Users</title></head>
<body>
    <h1>Danh sach User (table user(id, name))</h1>
    <form method="POST" action="/add">
        <input type="text" name="name" placeholder="Nhap ten user" required>
        <button type="submit">Them</button>
    </form>
    <br>
    <table border="1" cellpadding="6">
        <tr>
            <th>id</th>
            <th>name</th>
        </tr>
        {% for id, name in users %}
        <tr>
            <td>{{ id }}</td>
            <td>{{ name }}</td>
        </tr>
        {% endfor %}
    </table>
    <h1>Ca 2 bfkahk</h1>
</body>
</html>
"""


def get_conn():
    return psycopg.connect(DATABASE_URL)


def init_db():
    for i in range(10):
        try:
            with get_conn() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        'CREATE TABLE IF NOT EXISTS "user" ('
                        "id SERIAL PRIMARY KEY, "
                        "name VARCHAR(255) NOT NULL)"
                    )
                    cur.execute('SELECT COUNT(*) FROM "user"')
                    if cur.fetchone()[0] == 0:
                        cur.executemany(
                            'INSERT INTO "user" (name) VALUES (%s)',
                            [("Nguyen Van A",), ("Tran Thi B",), ("Le Van C",)],
                        )
                conn.commit()
            return
        except Exception:
            if i == 9:
                raise
            time.sleep(1)


@app.route("/")
def index():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute('SELECT id, name FROM "user" ORDER BY id ASC')
            users = cur.fetchall()
    return render_template_string(HTML, users=users)


@app.route("/add", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    if name:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute('INSERT INTO "user" (name) VALUES (%s)', (name,))
            conn.commit()
    return redirect("/")


if os.environ.get("SKIP_DB_INIT") != "1":
    try:
        init_db()
    except Exception as e:
        print("DB init skipped:", e)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
