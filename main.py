import json
import os
import time
from functions import *

DATA_FILE = "users.json"

def load_users():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    return []

def save_users(users):
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(users, file, indent=4)
    except Exception as e:
        print(f" Error saving: {e}")

def main():
    users = load_users()
    
    while True:
        print("\n" + "="*50)
        print("     MULTI-USER AUTH SYSTEM")
        print("="*50)
        print("1. Register")
        print("2. Login")
        print("3. Forgot Password")
        print("4. Admin Panel")
        print("5. Exit")
        print("-"*50)
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            users = register(users)
            save_users(users)
        elif choice == "2":
            user = login(users)
            if user:
                user_menu(users, user)
                save_users(users)
        elif choice == "3":
            users = forgot_password(users)
            save_users(users)
        elif choice == "4":
            users = admin_panel(users)
            save_users(users)
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print(" Invalid choice. Enter 1-5.")

def user_menu(users, current_user):
    """Menu after successful login"""
    while True:
        print(f"\n{'='*40}")
        print(f"   Welcome {current_user['username']}!")
        print(f"   Role: {current_user['role']}")
        print(f"{'='*40}")
        print("1. My Profile")
        print("2. Change Password")
        print("3. Logout")
        print("-"*40)
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            show_profile(current_user)
        elif choice == "2":
            users = change_password(users, current_user)
        elif choice == "3":
            print("\n Logged out successfully!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()