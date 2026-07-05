from flask import Flask, render_template, request, send_from_directory
import os
import secrets

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
file_links = {}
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

    file_links[file_id] = file.filename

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

    if file_id not in file_links:
        return "File not found."

    filename = file_links[file_id]

    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)