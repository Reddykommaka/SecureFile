
from flask import Flask, request, send_file, render_template
from encryption.encrypt import encrypt_data
from encryption.decrypt import decrypt_data
from database.models import init_db, log_activity, get_activities
from werkzeug.utils import secure_filename
from io import BytesIO

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

init_db()


@app.route("/")
def home():
    return render_template(
        "index.html",
        activities=get_activities()
    )


@app.route("/encrypt", methods=["POST"])
def encrypt_file():
    file = request.files.get("file")
    password = request.form.get("password", "")

    if not file or not file.filename or not password:
        return "File and password are required", 400

    filename = secure_filename(file.filename) or "file"
    data = file.read()

    encrypted = encrypt_data(data, password)

    log_activity(
        "Encrypt", filename, len(data), "Success"
    )

    response = send_file(
        BytesIO(encrypted),
        mimetype="application/octet-stream",
        as_attachment=True,
        download_name=filename + ".enc",
        max_age=0
    )

    response.cache_control.no_store = True
    return response


@app.route("/decrypt", methods=["POST"])
def decrypt_file():
    file = request.files.get("file")
    password = request.form.get("password", "")

    if not file or not file.filename or not password:
        return "File and password are required", 400

    filename = secure_filename(file.filename) or "file"
    data = file.read()

    try:
        decrypted = decrypt_data(data, password)

    except ValueError:
        log_activity(
            "Decrypt", filename, len(data), "Failed"
        )
        return "Incorrect password or corrupted data", 400

    log_activity(
        "Decrypt", filename, len(data), "Success"
    )

    if filename.endswith(".enc"):
        filename = filename[:-4]

    response = send_file(
        BytesIO(decrypted),
        mimetype="application/octet-stream",
        as_attachment=True,
        download_name=filename or "decrypted_file",
        max_age=0
    )

    response.cache_control.no_store = True
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
