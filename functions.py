import hashlib
import re

def hash_password(password):
     #Convert password to SHA-256
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed):
     #Check if the entered password matches hashed password
    return hash_password(password) == hashed

def is_valid_email(email):
       #Check if email format is valid
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def is_strong_password(password):
    if len(password) < 6:
        print("Password must be at least 6 characters.")
        return False
    return True

def email_exists(users, email):
    for user in users:
        if user["email"].lower() == email.lower():
            return True
    return False

                      #FUNCTION FOR REGISTERING USERS...
def register(users):
    print("\n--- REGISTRATION ---")

    while True:
        username = input("Username: ").strip()
        if not username:
            print("Username cannot be empty")
            continue
        break

    while True:
        email = input("Enter your email: ")
        if not is_valid_email(email):
            print("Invalid email format! Example: name@domain.com")
            continue

        if email_exists(users, email):
            print("Email already registered!")
            choice = input("Try another email? (y/n): ").lower()
            if choice == "n":
                print("Registration cancelled.")
                return users
            continue
        break

    while True:
        password = input("Password (min 6 characters): ").strip()
        if not password:
            print("Password cannot be empty!")
            continue
        if not is_strong_password(password):
            continue
        break

    while True:
        confirm_password = input("Confirm password: ").strip()
        if password == confirm_password:
            break
        print("Passwords do not match! Try again.")

    new_user = {
        "username": username,
        "email": email,
        "password": hash_password(password)
    }

    users.append(new_user)
    print(f"\n[OK] Registration successful! Welcome {username}")
    return users


                     #FUNCTION FOR LOGING IN EXISTING USERS....

def login(users):
    print("\n--- LOGIN ---")

    if not users:
        print("[!] No users registered yet. Please register first.")
        return

    identifier = input("Username or Email: ").strip()
    password = input("Password: ").strip()

    user_found = None
    for user in users:
        if user["username"].lower() == identifier.lower() or user["email"].lower() == identifier.lower():
            user_found = user
            break

    if not user_found:
        print("[!] Login failed! User not found.")
        return

    if verify_password(password, user_found["password"]):
        print(f"\n[OK] Login successful! Welcome back {user_found['username']}!")
    else:
        print("[!] Login failed! Incorrect password.")


                   #FUNCTION FOR DELETION OF AN ACCOUNT...

def delete_account(users):
    print("\n--- DELETE ACCOUNT ---")

    if not users:
        print("[!] No users registered yet.")
        return users

    identifier = input("Username or Email: ").strip()
    password = input("Password: ").strip()

    user_found = None
    for user in users:
        if user["username"].lower() == identifier.lower() or user["email"].lower() == identifier.lower():
            user_found = user
            break

    if not user_found:
        print("[!] Account not found.")
        return users

    if not verify_password(password, user_found["password"]):
        print("[!] Incorrect password!")
        return users

    print(f"\n[!] WARNING: You are about to delete account: {user_found['username']}")
    confirm = input("Enter 'yes' to delete: ").lower()

    if confirm == "yes":
        users.remove(user_found)
        print(f"\n[OK] Account '{user_found['username']}' has been deleted successfully!")
        input("\nPress Enter to continue...")
    else:
        print("\n[!] Account deletion cancelled.")
        input("\nPress Enter to continue...")

    return users
