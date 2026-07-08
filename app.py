from flask import Flask, render_template, request, send_from_directory
import os
import secrets
import sqlite3

app = Flask(__name__)

DATABASE = "movemate.db"

def init_db():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS files(

        id TEXT PRIMARY KEY,

        filename TEXT

    )
    """)

    conn.commit()

    conn.close()

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["file"]

    if file.filename == "":
        return "No file selected."

    file.save(os.path.join(app.config["UPLOAD_FOLDER"], file.filename))

    file_id = secrets.token_urlsafe(6)

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(
    "INSERT INTO files(id, filename) VALUES (?, ?)",
    (file_id, file.filename)
    )

    conn.commit()

    conn.close()

    return f"""
    <h2>Upload Successful!</h2>

    <p><b>File:</b> {file.filename}</p>

    <p>
    Share Link:
    <a href="/download/{file_id}">
    http://127.0.0.1:5000/download/{file_id}
    </a>
    </p>
    """

@app.route("/download/<file_id>")
def download(file_id):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(
    "SELECT filename FROM files WHERE id=?",
    (file_id,)
    )

    result = cursor.fetchone()

    conn.close()

    if result is None:
        return "File not found."

    filename = result[0]

    return send_from_directory(
    app.config["UPLOAD_FOLDER"],
    filename,
    as_attachment=True
    )

init_db()

if __name__ == "__main__":
    app.run(debug=True)