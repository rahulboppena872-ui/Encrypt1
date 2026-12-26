# File encryption and decryption with Flask

This educational web app demonstrates password-based file encryption with PyCryptodome. It saves an encrypted copy of an uploaded file and checks its authentication tag before writing the restored file.

[Implementation](app.py) · [Web interface](templates/index.html) · [Railway demo](https://encrypt1-production.up.railway.app) · [Alternate demo](https://encrypt1-production-5c4c.up.railway.app)

> **Use dummy files and a unique test passphrase.** The server processes the file and password. Original uploads and decrypted files can remain in the app's static directories. Use a private local environment for testing. Do not use the hosted demo for personal or confidential files.

## Run locally

From the repository root, create a Python virtual environment with `python -m venv .venv`. Activate it using `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS and Linux.

Set `FLASK_SECRET_KEY` to a fresh random value in your local environment. Keep it out of version control.

```bash
python -m pip install -r requirements.txt
python -m flask --app app run --host 127.0.0.1
```

Open [the local app](http://127.0.0.1:5000). The Flask request limit is 16 MiB, including upload overhead.

## Try a round trip

1. Create a small file called `sample.txt` with a short sentence.
2. Upload the file and enter a test passphrase of at least eight characters. The app creates `sample.txt.enc`.
3. Select that encrypted file, enter the same passphrase and compare the restored contents with the original.
4. Repeat with an incorrect passphrase. Verify that authentication fails and no new plaintext is written.
5. Remove your local test copies when finished. Keep the original until you have verified the recovered file.

## How the file is processed

| Step | Implementation in [app.py](app.py) |
| --- | --- |
| Key derivation | PBKDF2-HMAC-SHA256 derives a 32-byte key using a random 16-byte salt and 600,000 iterations. |
| Encryption | AES-256-GCM uses a fresh 12-byte nonce and produces ciphertext and a 16-byte authentication tag. |
| Storage | The file contains the `ENC1` marker, salt, nonce, tag and ciphertext in that order. |
| Decryption | The application derives the key again and verifies the tag before saving the recovered bytes. |

## Scope and limitations

The app reads files into memory. It stores uploads, encrypted copies and restored copies on the server. A deployment for real users would need private storage, per-user access controls, a retention policy and a review of how passwords and files are handled.

**Author** · Rahul Boppena
