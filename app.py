import os
import secrets
from pathlib import Path

from flask import (
    Flask,
    request,
    render_template,
    redirect,
    url_for,
    flash,
    send_from_directory,
)
from werkzeug.utils import secure_filename
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256


app = Flask(__name__)

# Use an environment variable in production.
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "development-secret-change-in-production",
)

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_FOLDER = BASE_DIR / "static" / "original"
ENCRYPTED_FOLDER = BASE_DIR / "static" / "encrypted"
DECRYPTED_FOLDER = BASE_DIR / "static" / "decrypted"

for folder in [UPLOAD_FOLDER, ENCRYPTED_FOLDER, DECRYPTED_FOLDER]:
    folder.mkdir(parents=True, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

# AES-256-GCM settings
SALT_SIZE = 16
NONCE_SIZE = 12
TAG_SIZE = 16
KEY_SIZE = 32
PBKDF2_ITERATIONS = 600_000


def derive_key(password, salt):
    """Convert the user's password into a 256-bit AES key."""
    return PBKDF2(
        password.encode("utf-8"),
        salt,
        dkLen=KEY_SIZE,
        count=PBKDF2_ITERATIONS,
        hmac_hash_module=SHA256,
    )


def encrypt_file(file_path, password):
    """Encrypt any file using AES-256-GCM."""

    with open(file_path, "rb") as file:
        data = file.read()

    salt = secrets.token_bytes(SALT_SIZE)
    nonce = secrets.token_bytes(NONCE_SIZE)

    key = derive_key(password, salt)

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    ciphertext, tag = cipher.encrypt_and_digest(data)

    # File format:
    # ENC1 + SALT + NONCE + TAG + CIPHERTEXT
    encrypted_data = (
        b"ENC1"
        + salt
        + nonce
        + tag
        + ciphertext
    )

    encrypted_filename = file_path.name + ".enc"
    encrypted_path = ENCRYPTED_FOLDER / encrypted_filename

    with open(encrypted_path, "wb") as file:
        file.write(encrypted_data)

    return encrypted_filename


def decrypt_file(filename, password):
    """Decrypt an AES-256-GCM encrypted file."""

    encrypted_path = ENCRYPTED_FOLDER / filename

    if not encrypted_path.exists():
        return None, "Encrypted file not found."

    try:
        with open(encrypted_path, "rb") as file:
            encrypted_data = file.read()

        minimum_size = (
            4
            + SALT_SIZE
            + NONCE_SIZE
            + TAG_SIZE
        )

        if len(encrypted_data) < minimum_size:
            return None, "Invalid encrypted file."

        position = 0

        magic = encrypted_data[position:position + 4]
        position += 4

        if magic != b"ENC1":
            return None, (
                "This file was created using an older "
                "encryption format."
            )

        salt = encrypted_data[
            position:position + SALT_SIZE
        ]
        position += SALT_SIZE

        nonce = encrypted_data[
            position:position + NONCE_SIZE
        ]
        position += NONCE_SIZE

        tag = encrypted_data[
            position:position + TAG_SIZE
        ]
        position += TAG_SIZE

        ciphertext = encrypted_data[position:]

        key = derive_key(password, salt)

        cipher = AES.new(
            key,
            AES.MODE_GCM,
            nonce=nonce
        )

        decrypted_data = cipher.decrypt_and_verify(
            ciphertext,
            tag
        )

        original_filename = filename[:-4]

        decrypted_path = (
            DECRYPTED_FOLDER / original_filename
        )

        with open(decrypted_path, "wb") as file:
            file.write(decrypted_data)

        return original_filename, None

    except ValueError:
        return None, (
            "Decryption failed. "
            "Wrong password or corrupted file."
        )

    except OSError:
        return None, "Unable to read or write the file."


def get_files(folder):
    """Return files from a folder."""
    return sorted(
        file.name
        for file in folder.iterdir()
        if file.is_file()
    )


@app.route("/")
def home():
    return redirect(url_for("index"))


@app.route("/index")
def index():

    encrypted_files = get_files(ENCRYPTED_FOLDER)
    decrypted_files = get_files(DECRYPTED_FOLDER)

    latest_encrypted = request.args.get("encrypted")
    latest_decrypted = request.args.get("decrypted")

    return render_template(
        "index.html",
        encrypted=encrypted_files,
        decrypted=decrypted_files,
        latest_encrypted=latest_encrypted,
        latest_decrypted=latest_decrypted,
    )


@app.route("/upload-and-encrypt", methods=["POST"])
def upload_and_encrypt():

    uploaded_file = request.files.get("image")
    password = request.form.get("key", "")

    if not uploaded_file or not uploaded_file.filename:
        flash(
            "Please select a file.",
            "danger"
        )
        return redirect(url_for("index"))

    if not password:
        flash(
            "Please enter an encryption password.",
            "danger"
        )
        return redirect(url_for("index"))

    if len(password) < 8:
        flash(
            "Password must contain at least 8 characters.",
            "danger"
        )
        return redirect(url_for("index"))

    filename = secure_filename(uploaded_file.filename)

    if not filename:
        flash(
            "Invalid filename.",
            "danger"
        )
        return redirect(url_for("index"))

    original_path = UPLOAD_FOLDER / filename

    try:
        uploaded_file.save(original_path)

        encrypted_filename = encrypt_file(
            original_path,
            password
        )

        flash(
            f"'{filename}' encrypted successfully.",
            "success"
        )

        return redirect(
            url_for(
                "index",
                encrypted=encrypted_filename
            )
        )

    except Exception as error:
        print("Encryption error:", error)

        flash(
            "Encryption failed. Please try again.",
            "danger"
        )

        return redirect(url_for("index"))


@app.route("/decrypt", methods=["POST"])
def decrypt():

    filename = request.form.get("filename", "")
    password = request.form.get("key", "")

    if not filename:
        flash(
            "Please select an encrypted file.",
            "danger"
        )
        return redirect(url_for("index"))

    if not password:
        flash(
            "Please enter the decryption password.",
            "danger"
        )
        return redirect(url_for("index"))

    safe_filename = secure_filename(filename)

    if safe_filename != filename:
        flash(
            "Invalid filename.",
            "danger"
        )
        return redirect(url_for("index"))

    if not filename.endswith(".enc"):
        flash(
            "Only .enc files can be decrypted.",
            "danger"
        )
        return redirect(url_for("index"))

    decrypted_filename, error = decrypt_file(
        filename,
        password
    )

    if error:
        flash(error, "danger")
        return redirect(url_for("index"))

    flash(
        f"'{decrypted_filename}' decrypted successfully.",
        "success"
    )

    return redirect(
        url_for(
            "index",
            decrypted=decrypted_filename
        )
    )


@app.route("/open/<folder>/<path:filename>")
def open_file(folder, filename):

    folders = {
        "original": UPLOAD_FOLDER,
        "encrypted": ENCRYPTED_FOLDER,
        "decrypted": DECRYPTED_FOLDER,
    }

    if folder not in folders:
        return "Invalid folder", 404

    return send_from_directory(
        folders[folder],
        filename,
        as_attachment=False
    )


@app.route("/download/<folder>/<path:filename>")
def download_file(folder, filename):

    folders = {
        "original": UPLOAD_FOLDER,
        "encrypted": ENCRYPTED_FOLDER,
        "decrypted": DECRYPTED_FOLDER,
    }

    if folder not in folders:
        return "Invalid folder", 404

    return send_from_directory(
        folders[folder],
        filename,
        as_attachment=True
    )


@app.errorhandler(413)
def file_too_large(error):

    flash(
        "File is too large. Maximum size is 16 MB.",
        "danger"
    )

    return redirect(url_for("index"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )