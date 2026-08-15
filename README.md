# 🔐 Secure File Encryption & Decryption System

**Developed by Rahul Boppena**

A secure, web-based file encryption and decryption system built using **Python, Flask, and PyCryptodome**. The application uses **AES-256-GCM authenticated encryption** and **PBKDF2-HMAC-SHA256** for secure password-based key derivation.

---

## 🚀 Live Demo

### 🌐 Primary Demo

🔗 **[Open Encrypt1 Live Demo](https://encrypt1-production.up.railway.app)**

### 🔗 Alternate Demo

🔗 **[Open Alternate Demo](https://encrypt1-production-5c4c.up.railway.app)**

### 💻 Source Code

🔗 **[View Encrypt1 on GitHub](https://github.com/rahulboppena872-ui/Encrypt1)**

> 🔐 Encrypt and decrypt your files securely through a web browser.

---

## 📌 Project Overview

The **Secure File Encryption & Decryption System** is a Flask-based web application designed to protect files from unauthorized access.

The system allows users to:

- Upload files
- Encrypt files using a password
- Generate encrypted `.enc` files
- Download encrypted files
- Select encrypted files
- Decrypt files using the correct password
- Verify file integrity
- Detect incorrect passwords
- Detect modified or corrupted encrypted files
- Preview the decrypted file immediately

The application combines modern cryptographic techniques with a simple and user-friendly web interface.

---

# ⭐ Project Highlights

- 🔐 AES-256-GCM authenticated encryption
- 🔑 Password-based 256-bit encryption keys
- 🧂 Random salt generation
- 🔢 PBKDF2-HMAC-SHA256 key derivation
- 🛡️ Authentication tag for integrity verification
- 📤 Secure file upload
- 📥 Encrypted file download
- 🔓 Secure file decryption
- 👁️ Immediate decrypted-file preview
- ❌ Incorrect-password detection
- 🌐 Browser-based application
- 📱 Responsive interface
- ☁️ Railway cloud deployment
- 🔒 Environment-based Flask secret key

---

# ✨ Features

### 🔐 Encryption

- AES-256-GCM encryption
- Random salt generation
- Secure nonce generation
- Authentication tag generation
- Password-based key derivation
- `.enc` encrypted file generation

### 🔓 Decryption

- Encrypted file selection
- Password verification
- Authentication tag verification
- File integrity verification
- Original file restoration
- Immediate file preview

### 🌐 Web Application

- Flask backend
- HTML/CSS frontend
- Bootstrap responsive interface
- File upload support
- File download support
- Browser-based interaction
- Flash messages for success and errors

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python** | Backend programming |
| **Flask** | Web application framework |
| **PyCryptodome** | Cryptographic operations |
| **AES-256-GCM** | Authenticated file encryption |
| **PBKDF2-HMAC-SHA256** | Password-based key derivation |
| **HTML5** | Frontend structure |
| **CSS3** | Styling |
| **Bootstrap** | Responsive user interface |
| **Git** | Version control |
| **GitHub** | Source code hosting |
| **Railway** | Cloud deployment |

---

# 🔐 Security

## AES-256-GCM

The application uses **AES-256-GCM** for authenticated encryption.

AES-256-GCM provides:

- **Confidentiality** — prevents unauthorized users from reading files.
- **Integrity** — detects modifications to encrypted data.
- **Authentication** — verifies that encrypted data is valid.

---

## 🔢 PBKDF2-HMAC-SHA256

The user's password is processed using **PBKDF2-HMAC-SHA256** to derive a strong 256-bit cryptographic key.

A unique random salt is generated during key derivation.

---

## 🧂 Random Salt

A random salt is generated for each encryption operation.

The salt helps ensure that the same password does not always produce the same derived encryption key.

---

## 🛡️ Authentication Tag

AES-GCM generates an authentication tag that helps detect:

- Incorrect passwords
- Modified encrypted files
- Corrupted encrypted files
- Invalid encrypted data

---

# 🔄 Encryption Process

```text
                    USER
                      │
                      ▼
                 Select File
                      │
                      ▼
                Enter Password
                      │
                      ▼
            Generate Random Salt
                      │
                      ▼
             PBKDF2-HMAC-SHA256
                      │
                      ▼
                Generate Key
                      │
                      ▼
                AES-256-GCM
                      │
                      ▼
          Generate Authentication
                 Tag / Nonce
                      │
                      ▼
             Encrypted File (.enc)
```

---

# 🔓 Decryption Process

```text
              Encrypted File
                     │
                     ▼
              Enter Password
                     │
                     ▼
                 Read Salt
                     │
                     ▼
            PBKDF2-HMAC-SHA256
                     │
                     ▼
                Generate Key
                     │
                     ▼
                AES-256-GCM
                     │
                     ▼
         Verify Authentication Tag
                     │
              ┌──────┴──────┐
              │             │
            Valid         Invalid
              │             │
              ▼             ▼
        Decrypt File     Reject File
              │
              ▼
         Original File
              │
              ▼
        Open / Download
```

---

# 🏗️ System Architecture

```text
                         USER
                           │
                           ▼
                  Flask Web Interface
                           │
              ┌────────────┴────────────┐
              │                         │
              ▼                         ▼
          ENCRYPT                    DECRYPT
              │                         │
              ▼                         ▼
           Password                  Password
              │                         │
              ▼                         ▼
            PBKDF2                    PBKDF2
              │                         │
              ▼                         ▼
         256-bit Key               256-bit Key
              │                         │
              ▼                         ▼
         AES-256-GCM               AES-256-GCM
              │                         │
              ▼                         ▼
       Encrypted File             Authentication
          (.enc)                     Check
              │                         │
              │                    ┌────┴────┐
              │                    │         │
              │                  Valid     Invalid
              │                    │         │
              │                    ▼         ▼
              │              Original    Reject
              │                 File       File
              │                    │
              └────────────────────┤
                                   ▼
                              User Access
```

---

# 📂 Project Structure

```text
Encrypt1/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── login.html
│
└── static/
    └── encrypted/
        ├── lenovo.jpg.enc
        ├── lord-hanuman-black-3840x2160-14679.png.enc
        ├── sad6.jpg.enc
        └── tweet2.jpg.enc
```

### Important

Temporary and user-generated files should not be committed to GitHub.

The following directories are excluded using `.gitignore`:

```text
static/original/
static/decrypted/
uploads/
```

This helps prevent personal, uploaded, or temporary files from being published to GitHub.

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/rahulboppena872-ui/Encrypt1.git
```

## 2. Open the Project

```bash
cd Encrypt1
```

## 3. Create a Virtual Environment

For Python 3.12:

```powershell
py -3.12 -m venv venv
```

## 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

## 5. Install Dependencies

```powershell
pip install -r requirements.txt
```

---

# ▶️ Run Locally

Start the Flask application:

```powershell
python app.py
```

The application will run on:

```text
http://127.0.0.1:5000
```

Open the address in your browser.

---

# 🧪 How to Use

## 🔐 Encrypt a File

1. Open the application.
2. Select a file.
3. Enter a secure password.
4. Click **Encrypt**.
5. The application encrypts the file.
6. An encrypted `.enc` file is generated.
7. Download or safely store the encrypted file.

### Example

```text
photo.jpg
    ↓
AES-256-GCM
    ↓
photo.jpg.enc
```

---

## 🔓 Decrypt a File

1. Select an encrypted `.enc` file.
2. Enter the same password.
3. Click **Decrypt**.
4. The application verifies the authentication tag.
5. The file is decrypted.
6. The original file is restored.
7. The decrypted file can be opened immediately.

### Example

```text
photo.jpg.enc
      ↓
Correct Password
      ↓
AES-256-GCM
      ↓
photo.jpg
```

---

# 🔑 Password Security

The password used during encryption is required during decryption.

### Important

If the password is lost, the encrypted file cannot be recovered through this application.

Always use a strong and unique password.

### Example of a strong password

```text
MySecurePassword@2026
```

Avoid simple passwords such as:

```text
123456
password
000000
```

---

# 🌐 Deployment

The application is deployed using **Railway**.

The Flask application uses Railway's dynamically assigned `PORT`:

```python
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
```

This allows the application to accept external requests from Railway.

### Live Deployment

🌐 **https://encrypt1-production.up.railway.app**

---

# 🔒 Environment Variables

The Flask secret key is stored using an environment variable.

### Variable

```text
FLASK_SECRET_KEY
```

The application reads the value using:

```python
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "development-secret-change-in-production"
)
```

Sensitive values should not be stored directly in the GitHub repository.

---

# 🧪 Testing

The application has been tested using the following workflow:

```text
Select File
     ↓
Enter Password
     ↓
Encrypt
     ↓
Encrypted .enc File
     ↓
Select Encrypted File
     ↓
Enter Password
     ↓
Decrypt
     ↓
Verify Authentication
     ↓
Open Decrypted File
```

## Test Results

| Test | Result |
|---|---|
| File Upload | ✅ Passed |
| File Encryption | ✅ Passed |
| AES-256-GCM | ✅ Passed |
| Encrypted File Generation | ✅ Passed |
| File Decryption | ✅ Passed |
| Correct Password | ✅ Passed |
| Incorrect Password | ✅ Rejected |
| Decrypted File Preview | ✅ Passed |
| Local Flask Testing | ✅ Passed |
| GitHub Repository | ✅ Published |
| Railway Deployment | ✅ Passed |
| Live Demo | ✅ Available |

---

# 📊 Project Status

## 🟢 Completed & Deployed

- ✅ Project development completed
- ✅ AES-256-GCM implemented
- ✅ Password-based key derivation implemented
- ✅ File encryption implemented
- ✅ File decryption implemented
- ✅ Authentication tag verification implemented
- ✅ File upload implemented
- ✅ File download implemented
- ✅ Decrypted file preview implemented
- ✅ Incorrect-password handling implemented
- ✅ Environment variables configured
- ✅ GitHub repository published
- ✅ Clean Git history maintained
- ✅ Railway deployment completed
- ✅ Live demo available

---

# 🎯 Project Objectives

The main objectives of this project are:

1. Provide secure file encryption.
2. Prevent unauthorized access to files.
3. Implement AES-256-GCM authenticated encryption.
4. Demonstrate password-based cryptography.
5. Implement secure key derivation using PBKDF2.
6. Verify encrypted file integrity.
7. Provide a simple and user-friendly web interface.
8. Deploy a functional security application online.

---

# 📚 Learning Outcomes

This project provides practical experience in:

- Python programming
- Flask web development
- HTML and CSS
- File handling
- Cryptography
- AES encryption
- AES-GCM authentication
- PBKDF2
- Password-based key derivation
- Random salt generation
- Authentication tags
- Git and GitHub
- Environment variables
- Cloud deployment
- Railway

---

# ⚠️ Limitations

- Users must remember their encryption password.
- Lost passwords cannot be recovered through the application.
- The project is primarily designed as an educational and portfolio project.
- Production deployments should use a dedicated WSGI server such as Gunicorn.
- File size limits may apply depending on deployment configuration.
- Temporary files should be managed carefully in a production environment.

---

# 🚀 Future Improvements

- [ ] User registration and authentication
- [ ] Password strength indicator
- [ ] Drag-and-drop file upload
- [ ] File encryption history
- [ ] User-specific file storage
- [ ] Cloud storage integration
- [ ] Docker deployment
- [ ] Dedicated production WSGI server
- [ ] Advanced access control
- [ ] Automatic temporary-file cleanup
- [ ] Secure file-sharing links
- [ ] Two-factor authentication
- [ ] Improved monitoring and logging

---

# 💡 Use Cases

This system can be used for:

- 🔒 Protecting personal files
- 📁 Secure document storage
- 🖼️ Protecting private images
- 📄 Securing confidential documents
- 🎓 Educational cryptography projects
- 💻 Demonstrating secure web application development

---

# 🏆 Resume Project Description

### Secure File Encryption & Decryption System

**Technologies:** Python, Flask, PyCryptodome, AES-256-GCM, PBKDF2-HMAC-SHA256, HTML, CSS, Bootstrap, Git, GitHub, Railway

> Developed and deployed a web-based secure file encryption and decryption system using AES-256-GCM authenticated encryption and PBKDF2-HMAC-SHA256 password-based key derivation, with file integrity verification and immediate decrypted-file preview.

---

# 👨‍💻 Author

## Rahul Boppena

**B.Tech Student | Python Developer | Data & AI Enthusiast**

### GitHub

🔗 https://github.com/rahulboppena872-ui

### Project Repository

🔗 https://github.com/rahulboppena872-ui/Encrypt1

### Live Demo

🌐 https://encrypt1-production.up.railway.app

---

# 📄 License

This project is developed for **educational and portfolio purposes**.

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.