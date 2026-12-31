from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash
import sqlite3

app = Flask(__name__)
DATABASE = "recipes.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}

    username = data.get("username")
    password = data.get("password")

    # validate input
    if (
        not isinstance(username, str)
        or not isinstance(password, str)
        or username.strip() == ""
        or password.strip() == ""
    ):
        return jsonify({"error": "username and password are required"}), 400

    password_hash = generate_password_hash(password)

    db = get_db()
    try:
        cur = db.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username.strip(), password_hash),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return jsonify({"error": "username already exists"}), 409

    new_id = cur.lastrowid
    return jsonify({"id": new_id, "username": username.strip()}), 201


if __name__ == "__main__":
    app.run(debug=True, port=5002)


