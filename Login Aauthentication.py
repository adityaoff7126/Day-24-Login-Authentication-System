users = {
    "admin": "Admin@123",
    "adi": "Pass@123"
}

login_attempts = {}
login_history = []

def password_strength(password):
    if (len(password) >= 8 and
        any(c.isupper() for c in password) and
        any(c.islower() for c in password) and
        any(c.isdigit() for c in password) and
        any(c in "@#$%&!" for c in password)):
        return "Strong"
    return "Weak"

def register():
    username = input("Enter username: ").lower()
    
    if username in users:
        print("Username already exists")
        return
    
    while True:
        password = input("Enter password: ")
        strength = password_strength(password)
        print("Password Strength:", strength)
        
        if strength == "Strong":
            break
        else:
            print("Choose stronger password")
    
    users[username] = password
    print("User Registered")

def login():
    username = input("Enter username: ").lower()
    
    if username not in users:
        print("User not found")
        return
    
    if login_attempts.get(username, 0) >= 3:
        print("Account Blocked")
        return
    
    password = input("Enter password: ")
    
    if users[username] == password:
        print("Login Successful")
        login_attempts[username] = 0
        login_history.append(f"{username} logged in successfully")
        
        if username == "admin":
            admin_panel()
    else:
        login_attempts[username] = login_attempts.get(username, 0) + 1
        print("Wrong password")
        print("Attempts:", login_attempts[username])
        
        if login_attempts[username] >= 3:
            print("Account Blocked")

def admin_panel():
    print("\n--- Admin Panel ---")
    print("1. View Users")
    print("2. View Login History")
    choice = input("Enter choice: ")
    
    if choice == "1":
        print("Registered Users:", list(users.keys()))
    elif choice == "2":
        for log in login_history:
            print(log)

def menu():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Exiting 👋")
            break
        else:
            print("Invalid choice ❌")

menu()