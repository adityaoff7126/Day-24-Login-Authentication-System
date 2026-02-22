
# 🔐 User Authentication System (Python)

## 📌 Overview
This is a simple command-line based **User Authentication System** built using Python.  
It allows users to register, login, and includes an admin panel with extra controls.

---

## 🚀 Features

### 👤 User Features
- Register new users
- Password strength checker
- Login system with attempt tracking
- Account blocking after 3 failed attempts

### 🔑 Admin Features
- View all registered users
- View login history

---

## 🧠 Concepts Used
- Dictionaries (`users`, `login_attempts`)
- Lists (`login_history`)
- Functions
- Conditional statements
- Loops
- String methods
- Built-in functions like `any()` and `len()`

---

## 📂 Data Structures

### Users Dictionary

users = {
    "admin": "Admin@123",
    "adi": "Pass@123"
}

Stores username and password.

### Login Attempts

login_attempts = {}


Tracks failed login attempts per user.

### Login History

login_history = []

Stores successful login logs.

---

## 🔐 Password Strength Rules

A password is considered **Strong** if:

* At least 8 characters long
* Contains uppercase letter
* Contains lowercase letter
* Contains digit
* Contains special character (@ # $ % & !)

---

## 🧩 Functions Breakdown

### `password_strength(password)`

Checks if the password is strong or weak.

---

### `register()`

* Takes username input
* Ensures uniqueness
* Enforces strong password
* Stores user in dictionary

---

### `login()`

* Validates username
* Checks if account is blocked
* Verifies password
* Tracks failed attempts
* Logs successful login
* Redirects admin to admin panel

---

### `admin_panel()`

* Option 1: View all users
* Option 2: View login history

---

### `menu()`

Main loop providing options:

1. Register
2. Login
3. Exit

---

## 🔄 Flow of Program

1. User selects option from menu
2. Performs register or login
3. System validates and responds
4. Admin gets special access

---

## ⚠️ Limitations

* No password hashing (plain text storage)
* No persistent storage (data resets after program ends)
* No GUI (CLI only)


## 🔥 Possible Upgrades

### Security Improvements

* Hash passwords using `hashlib`
* Add CAPTCHA system
* Add OTP verification

### System Enhancements

* Store data in JSON file
* Add password reset feature
* Add user roles (moderator, guest)

### UI Improvements

* Convert to GUI using Tkinter or PyQt
* Convert to web app using Flask/Django


## 🧪 Sample Run

1. Register
2. Login
3. Exit

Enter choice: 1
Enter username: john
Enter password: John@123
Password Strength: Strong
User Registered

Enter choice: 2
Enter username: john
Enter password: John@123
Login Successful

## 📌 Summary

This project is a foundational system that mimics real-world authentication logic.
It is useful for understanding how login systems, security checks, and user management work.

