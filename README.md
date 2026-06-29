# 🔐 Secure Authentication System

A secure web-based authentication system built using **Flask** that provides modern authentication and security features such as password hashing, QR Code based Two-Factor Authentication (2FA), CSRF protection, secure session management, and brute-force attack prevention.

---

## 📌 Project Overview

This project demonstrates the implementation of a secure user authentication system following modern cybersecurity best practices. It allows users to register, log in securely, verify their identity using Google Authenticator, and protects user accounts against common attacks.

---

## ✨ Features

* 👤 User Registration
* 🔑 Secure User Login
* 🔒 Password Hashing
* 📱 QR Code Based Two-Factor Authentication (Google Authenticator)
* 🛡️ CSRF Protection
* 🍪 Secure Session Management
* 💾 SQLite Database
* 🔐 Password Strength Validation
* 🚫 Brute Force Attack Protection
* 🔒 Account Lock After Multiple Failed Login Attempts
* 📊 Login Activity Logging
* 🛡️ Security Headers (XSS & Clickjacking Protection)
* 🎨 Responsive Bootstrap User Interface

---

## 🛠️ Technologies Used

* Python 3
* Flask
* Flask-Login
* Flask-WTF
* Flask-Bcrypt
* SQLite
* PyOTP
* QRCode
* Bootstrap 5
* HTML5
* CSS3

---

## 📂 Project Structure

```text
SecureAuthenticationSystem/
│
├── app.py
├── auth.py
├── database.py
├── config.py
├── forms.py
├── models.py
├── requirements.txt
├── PROJECT_REPORT.md
├── README.md
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── setup_2fa.html
│   └── verify_2fa.html
│
├── static/
│   ├── style.css
│   └── qrcodes/
│
└── instance/
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/SecureAuthenticationSystem.git
```

### Navigate to the Project Folder

```bash
cd SecureAuthenticationSystem
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🔒 Security Features

### Password Hashing

User passwords are securely hashed before being stored in the database.

### QR Code Based 2FA

Users scan a QR code using Google Authenticator to generate secure one-time passwords.

### CSRF Protection

All forms are protected against Cross-Site Request Forgery attacks.

### Brute Force Protection

The system tracks failed login attempts and locks the account after multiple unsuccessful attempts.

### Secure Sessions

Authentication sessions are securely managed using Flask-Login.

### Security Headers

The application includes HTTP security headers to reduce common web security risks.

---

## 📸 Screenshots

* User Registration
* Login Page
* QR Code Setup
* OTP Verification
* User Dashboard

---

## 📋 Future Improvements

* Email Verification
* Password Reset via Email
* User Profile Management
* Admin Dashboard
* OAuth Login (Google/GitHub)
* JWT Authentication
* Rate Limiting

---

## 👨‍💻 Author

**Sai Bisht**

---

## 📄 License

This project is created for educational and internship purposes.
