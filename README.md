
# 🔗 VaultLink 

A URL Shortener built from scratch using **Pure Python** and **Raw SQL (SQLite3)**. No frameworks (like Flask/Django) and no ORM were used.

## ✨ Features
* **Custom Web Framework:** Built own routing system using Python Decorators.
* **Authentication:** User registration and login with secure Password Hashing (PBKDF2 + Salt).
* **Handmade JWT:** Custom token creation and verification without external libraries.
* **Raw SQL:** Direct SQLite3 queries with protection against SQL Injection.
* **Security:** URL validation to prevent Open Redirects and Malicious links.
* **WSGI:** Built on top of Python's `wsgiref` standard.

## 🏗️ Architecture
* `app.py` - Custom decorator and router.
* `request_handler.py` - WSGI application, handles HTTP requests.
* `routes.py` - Business logic (Register, Login, Shorten, Redirect).
* `database.py` - All raw SQL queries and connections.
* `auth.py` - Handmade JWT logic.
* `config.py` - App configuration (DB name, Secret Key).

## 🚀 How to Run
1. Clone the repository.
2. Run the server:
   ```bash
   python main.py
The server will start on http://127.0.0.1:8000.

📌 API Endpoints
POST /register - Create a new user.

POST /login - Login and get a JWT token.

POST /shorten - Create a short link (Requires Token).

GET /{short_code} - Redirect to the original URL."# VaultLink" 
