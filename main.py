import json
import os
from functions import *

DATA_FILE = "users.json"    # FOR LOADING JSON FILE.

def load_users():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return[]


def save_users(users):
    with open(DATA_FILE, "w") as file:
        json.dump(users, file, indent=4)


         # MAIN FUNCTION....
def main():
    users = load_users()

    while True:
        print("\n"+"^"*40)
        print("    MULTI-USER AUTHENTICATION SYSTEM")
        print("^"*40)
        print("1. Register")
        print("2. Login")
        print("3. Delete Account") 
        print("4. Exit") 
        print("="*40)        

        choice = input("Enter your choice 1-3: ")
        if choice == "1":
            users = register(users)
            save_users(users)
        elif choice == "2":
            login(users)
        elif choice == "3":
            users = delete_account(users)
            save_users(users)
        elif choice == "4":
            print("\n....GOODBYE...")
            break
        else:
            print("invalid choice. please Enter 1-4.")

if __name__ == "__main__":
 main()                