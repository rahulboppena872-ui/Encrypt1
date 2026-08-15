# 🔐 Secure File Encryption & Decryption System

A web-based file encryption and decryption application built using **Python, Flask, and PyCryptodome**.

The system allows users to upload a file, encrypt it securely, and later decrypt it using the correct password. The application uses **AES-256-GCM** encryption to provide confidentiality and integrity.

---

## 🚀 Live Demo

**Live Application:**  
https://your-railway-url.up.railway.app

> Replace the URL above with your actual Railway deployment URL.

---

## 📌 Project Overview

The **Secure File Encryption & Decryption System** is designed to protect files from unauthorized access.

Users can:

- Upload files
- Encrypt files using a password
- Download encrypted files
- Select encrypted files
- Decrypt files using the correct password
- Open the decrypted file immediately
- Detect incorrect passwords or modified encrypted files

The project provides a simple and user-friendly web interface for secure file handling.

---

## ✨ Features

- 🔐 AES-256-GCM encryption
- 🔓 Secure file decryption
- 🔑 Password-based encryption
- 🛡️ Authentication tag for file integrity
- 🧂 Random salt generation
- 🔢 PBKDF2-HMAC-SHA256 key derivation
- 📤 File upload
- 📥 Encrypted file download
- 👁️ Decrypted file preview
- ⚡ Fast Flask web application
- 🌐 Browser-based interface
- ❌ Incorrect password detection
- 📱 Responsive user interface

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| PyCryptodome | Cryptographic operations |
| AES-256-GCM | File encryption |
| PBKDF2-HMAC-SHA256 | Password-based key derivation |
| HTML5 | Frontend |
| CSS3 | User interface |
| Bootstrap | Responsive design |
| Git | Version control |
| GitHub | Source code hosting |
| Railway | Cloud deployment |

---

## 🔐 Security

The application uses **AES-256-GCM**, a modern authenticated encryption algorithm.

### Encryption Process

```text
User Password
      ↓
Generate Random Salt
      ↓
PBKDF2-HMAC-SHA256
      ↓
256-bit Encryption Key
      ↓
AES-256-GCM
      ↓
Encrypted File