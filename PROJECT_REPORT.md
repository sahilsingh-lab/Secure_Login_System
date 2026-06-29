# Secure Authentication System Project Report


## 1. Introduction

Authentication is one of the most important parts of modern applications.
This project implements a secure authentication system using Flask framework.


## 2. Objective

The objective of this project is to design and develop a secure login system that protects user credentials and prevents common security threats.


## 3. Technologies Used

- Python
- Flask Framework
- SQLite Database
- Bootstrap
- Flask-Bcrypt
- Flask-WTF
- PyOTP


## 4. System Features


### Registration Module

Users can create new accounts with username, email and password.


### Login Module

Users can securely login using registered credentials.


### Password Security

Passwords are encrypted before storing them in the database.


### Two Factor Authentication

An additional verification layer is implemented using OTP authentication.


### CSRF Protection

The application prevents unauthorized form submissions.


## 5. Database Design


Users Table:


| Field | Description |
|-|-|
| id | Primary Key |
| username | User Name |
| email | User Email |
| password | Hashed Password |
| secret_key | 2FA Secret |



## 6. Security Implementation


- Password hashing
- Secure sessions
- CSRF tokens
- Two factor authentication
- Database protection


## 7. Conclusion

The Secure Authentication System successfully demonstrates implementation of modern authentication and security practices using Flask.