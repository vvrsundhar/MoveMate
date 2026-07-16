from flask import Flask, render_template, request, send_from_directory
import os
import secrets
import sqlite3

app = Flask(__name__)

DATABASE = "movemate.db"
UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ----------------------------
# Database Initialization
# ----------------------------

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


# ----------------------------
# Home Page
# ----------------------------

@app.route("/")
def home():

    return render_template("index.html")


# ----------------------------
# Upload Files
# ----------------------------

@app.route("/upload", methods=["POST"])
def upload():

    files = request.files.getlist("files")

    if len(files) == 0:
        return "No file selected."

    uploaded_files = []

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    for file in files:

        if file.filename == "":
            continue

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        file_id = secrets.token_urlsafe(6)

        cursor.execute(
            "INSERT INTO files(id, filename) VALUES (?, ?)",
            (file_id, file.filename)
        )

        uploaded_files.append({

            "filename": file.filename,

            "size": round(
                os.path.getsize(filepath) / (1024 * 1024),
                2
            ),

            "link": f"http://127.0.0.1:5000/download/{file_id}"

        })

    conn.commit()
    conn.close()

    return render_template(

        "success.html",

        uploaded_files=uploaded_files

    )


# ----------------------------
# Download File
# ----------------------------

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


# ----------------------------
# Run Application
# ----------------------------

init_db()

if __name__ == "__main__":

    app.run(debug=True)