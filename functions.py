import hashlib
import re
import time

# ========== EXIT CHECK FUNCTION ==========

def check_exit(value):
    """Check if user wants to exit"""
    if value and value.lower() in ['exit', 'back']:
        return True
    return False

# ========== LOCKED ACCOUNTS TRACKING ==========
failed_attempts = {}

# ========== PASSWORD HASHING ==========

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed):
    return hash_password(password) == hashed

# ========== STRONG PASSWORD VALIDATION ==========

def is_strong_password(password):
    if len(password) < 8:
        return False, "at least 8 characters"
    if not re.search(r'[A-Z]', password):
        return False, "at least one uppercase letter (A-Z)"
    if not re.search(r'[a-z]', password):
        return False, "at least one lowercase letter (a-z)"
    if not re.search(r'[0-9]', password):
        return False, "at least one number (0-9)"
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "at least one special character (!@#$%^&* etc.)"
    return True, "Strong password"

# ========== CHECK IF USERNAME EXISTS ==========

def username_exists(users, username):
    for user in users:
        if user["username"].lower() == username.lower():
            return True
    return False

# ========== CHECK IF EMAIL EXISTS ==========

def email_exists(users, email):
    for user in users:
        if user["email"].lower() == email.lower():
            return True
    return False

# ========== VALID EMAIL FORMAT ==========

def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

# ========== CHECK ACCOUNT LOCKED ==========

def is_account_locked(username):
    if username in failed_attempts:
        if failed_attempts[username]["count"] >= 3:
            lock_time = failed_attempts[username]["lock_time"]
            if time.time() - lock_time < 900:
                remaining = int(900 - (time.time() - lock_time))
                return True, f"Account locked. Try again in {remaining//60} minutes"
            else:
                del failed_attempts[username]
                return False, None
    return False, None

# ========== REGISTER NEW USER ==========

def register(users):
    print("\n--- REGISTRATION ---")
    print("Password must have: 8+ chars, uppercase, lowercase, number, special char")
    print("Type 'exit' or 'back' anytime to cancel registration\n")
    
    # Username
    while True:
        username = input("Username: ").strip()
        if check_exit(username):
            print("   Registration cancelled.")
            return users
        if not username:
            print("   Username cannot be empty!")
            continue
        if username_exists(users, username):
            print("   Username already taken!")
            continue
        break
    
    # Email
    while True:
        email = input("Email: ").strip()
        if check_exit(email):
            print("   Registration cancelled.")
            return users
        if not is_valid_email(email):
            print("   Invalid email format! Example: name@domain.com")
            continue
        if email_exists(users, email):
            print("   Email already registered!")
            choice = input("Try another email? (y/n): ").lower()
            if check_exit(choice):
                print("   Registration cancelled.")
                return users
            if choice == 'n':
                print("   Registration cancelled.")
                return users
            continue
        break
    
    # Password
    while True:
        password = input("Password: ")
        if check_exit(password):
            print("   Registration cancelled.")
            return users
        if not password:
            print("   Password cannot be empty!")
            continue
        is_strong, message = is_strong_password(password)
        if not is_strong:
            print(f"   Password must have: {message}")
            continue
        break
    
    # Confirm Password
    while True:
        confirm = input("Confirm Password: ")
        if check_exit(confirm):
            print("   Registration cancelled.")
            return users
        if password == confirm:
            break
        print("   Passwords do not match!")
    
    # Assign role (first user becomes admin)
    role = "admin" if not users else "user"
    
    new_user = {
        "username": username,
        "email": email,
        "password": hash_password(password),
        "role": role,
        "created_at": time.time(),
        "is_locked": False
    }
    
    users.append(new_user)
    print(f"\n Registration successful! Welcome {username}!")
    print(f" Your role: {role}")
    return users

# ========== LOGIN USER ==========

def login(users):
    print("\n--- LOGIN ---")
    print("Type 'exit' or 'back' to cancel\n")
    
    if not users:
        print("   No users registered yet. Please register first.")
        return None
    
    identifier = input("Username or Email: ").strip()
    if check_exit(identifier):
        print("   Login cancelled.")
        return None
    
    password = input("Password: ")
    if check_exit(password):
        print("   Login cancelled.")
        return None
    
    # Check if account is locked
    locked, message = is_account_locked(identifier)
    if locked:
        print(f"   {message}")
        return None
    
    user_found = None
    for user in users:
        if user["username"].lower() == identifier.lower() or user["email"].lower() == identifier.lower():
            user_found = user
            break
    
    if not user_found:
        print("   Login failed! User not found.")
        return None
    
    if user_found.get("is_locked", False):
        print("   Account is locked. Contact admin.")
        return None
    
    if verify_password(password, user_found["password"]):
        if identifier in failed_attempts:
            del failed_attempts[identifier]
        print(f"\n Login successful! Welcome back {user_found['username']}!")
        return user_found
    else:
        if identifier not in failed_attempts:
            failed_attempts[identifier] = {"count": 0, "lock_time": 0}
        failed_attempts[identifier]["count"] += 1
        
        remaining = 3 - failed_attempts[identifier]["count"]
        print(f"   Login failed! Incorrect password. {remaining} attempts remaining.")
        
        if failed_attempts[identifier]["count"] >= 3:
            failed_attempts[identifier]["lock_time"] = time.time()
            print("   Account locked for 15 minutes due to too many failed attempts.")
        
        return None

# ========== SHOW PROFILE ==========

def show_profile(user):
    print("\n--- MY PROFILE ---")
    print(f"Username: {user['username']}")
    print(f"Email: {user['email']}")
    print(f"Role: {user['role']}")
    if 'created_at' in user:
        created = time.ctime(user['created_at'])
        print(f"Account created: {created}")
    input("\nPress Enter to continue...")

# ========== CHANGE PASSWORD ==========

def change_password(users, current_user):
    print("\n--- CHANGE PASSWORD ---")
    print("Type 'exit' or 'back' to cancel\n")
    
    old_password = input("Enter current password: ")
    if check_exit(old_password):
        print("   Password change cancelled.")
        return users
    
    if not verify_password(old_password, current_user["password"]):
        print("   Incorrect current password!")
        return users
    
    while True:
        new_password = input("New password: ")
        if check_exit(new_password):
            print("   Password change cancelled.")
            return users
        is_strong, message = is_strong_password(new_password)
        if not is_strong:
            print(f"   Password must have: {message}")
            continue
        break
    
    confirm = input("Confirm new password: ")
    if check_exit(confirm):
        print("   Password change cancelled.")
        return users
    
    if new_password != confirm:
        print("   Passwords do not match!")
        return users
    
    for user in users:
        if user["username"] == current_user["username"]:
            user["password"] = hash_password(new_password)
            break
    
    print("\n  Password changed successfully!")
    return users

# ========== FORGOT PASSWORD ==========

def forgot_password(users):
    print("\n--- FORGOT PASSWORD ---")
    print("Type 'exit' or 'back' to cancel\n")
    
    email = input("Enter your registered email: ").strip()
    if check_exit(email):
        print("   Password reset cancelled.")
        return users
    
    user_found = None
    for user in users:
        if user["email"].lower() == email.lower():
            user_found = user
            break
    
    if not user_found:
        print("   Email not found!")
        return users
    
    print("\n Email verified. Reset your password.")
    
    while True:
        new_password = input("New password: ")
        if check_exit(new_password):
            print("   Password reset cancelled.")
            return users
        is_strong, message = is_strong_password(new_password)
        if not is_strong:
            print(f"   Password must have: {message}")
            continue
        break
    
    confirm = input("Confirm new password: ")
    if check_exit(confirm):
        print("   Password reset cancelled.")
        return users
    
    if new_password != confirm:
        print("   Passwords do not match!")
        return users
    
    for user in users:
        if user["email"].lower() == email.lower():
            user["password"] = hash_password(new_password)
            break
    
    print("\n Password reset successfully! You can now login.")
    return users

# ========== ADMIN PANEL ==========

def admin_panel(users):
    print("\n--- ADMIN PANEL ---")
    print("Type 'exit' or 'back' to cancel\n")
    
    admin_username = input("Admin Username: ")
    if check_exit(admin_username):
        print("   Admin access cancelled.")
        return users
    
    admin_password = input("Admin Password: ")
    if check_exit(admin_password):
        print("   Admin access cancelled.")
        return users
    
    admin_found = None
    for user in users:
        if user["username"] == admin_username and user["role"] == "admin":
            admin_found = user
            break
    
    if not admin_found or not verify_password(admin_password, admin_found["password"]):
        print("   Invalid admin credentials!")
        return users
    
    print(f"\n Welcome Admin {admin_username}!")
    
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. View All Users")
        print("2. Delete User")
        print("3. Change User Role")
        print("4. Lock/Unlock User")
        print("5. Back to Main Menu")
        print("-"*40)
        print("[Tip: Type 'exit' or 'back' to go back]")
        
        choice = input("Enter choice: ")
        
        if check_exit(choice):
            print("   Exiting admin panel.")
            break
        
        if choice == "1":
            view_all_users(users)
        elif choice == "2":
            users = delete_user(users)
        elif choice == "3":
            users = change_user_role(users)
        elif choice == "4":
            users = toggle_user_lock(users)
        elif choice == "5":
            break
        else:
            print("   Invalid choice")
    
    return users

def view_all_users(users):
    print("\n--- ALL USERS ---")
    if not users:
        print("   No users found.")
        return
    
    print("\n" + "-"*70)
    print(f"{'Username':<15} {'Email':<25} {'Role':<10} {'Locked':<10}")
    print("-"*70)
    
    for user in users:
        locked = "Yes" if user.get("is_locked", False) else "No"
        print(f"{user['username']:<15} {user['email']:<25} {user['role']:<10} {locked:<10}")
    print("-"*70)
    print(f"Total users: {len(users)}")
    input("\nPress Enter to continue...")

def delete_user(users):
    print("\n--- DELETE USER ---")
    print("Type 'exit' or 'back' to cancel\n")
    
    username = input("Enter username to delete: ").strip()
    if check_exit(username):
        print("   Deletion cancelled.")
        return users
    
    for i, user in enumerate(users):
        if user["username"].lower() == username.lower():
            if user["role"] == "admin":
                admin_count = sum(1 for u in users if u["role"] == "admin")
                if admin_count <= 1:
                    print("   Cannot delete the only admin user!")
                    return users
            
            confirm = input(f"Delete user '{username}'? (y/n): ").lower()
            if check_exit(confirm):
                print("   Deletion cancelled.")
                return users
            if confirm == 'y':
                deleted = users.pop(i)
                print(f"  User '{deleted['username']}' deleted!")
            return users
    
    print(f"   User '{username}' not found!")
    return users

def change_user_role(users):
    print("\n--- CHANGE USER ROLE ---")
    print("Type 'exit' or 'back' to cancel\n")
    
    username = input("Enter username to change role: ").strip()
    if check_exit(username):
        print("   Role change cancelled.")
        return users
    
    for user in users:
        if user["username"].lower() == username.lower():
            current_role = user["role"]
            print(f"Current role: {current_role}")
            print("1. Make Admin")
            print("2. Make User")
            choice = input("Choose (1-2): ")
            
            if check_exit(choice):
                print("   Role change cancelled.")
                return users
            
            if choice == "1":
                user["role"] = "admin"
                print(f"  {username} is now an admin!")
            elif choice == "2":
                if current_role == "admin":
                    admin_count = sum(1 for u in users if u["role"] == "admin")
                    if admin_count <= 1:
                        print("   Cannot demote the only admin user!")
                        return users
                user["role"] = "user"
                print(f"  {username} is now a regular user!")
            else:
                print("   Invalid choice")
            return users
    
    print(f"   User '{username}' not found!")
    return users

def toggle_user_lock(users):
    print("\n--- LOCK/UNLOCK USER ---")
    print("Type 'exit' or 'back' to cancel\n")
    
    username = input("Enter username to lock/unlock: ").strip()
    if check_exit(username):
        print("   Operation cancelled.")
        return users
    
    for user in users:
        if user["username"].lower() == username.lower():
            if user["role"] == "admin":
                admin_count = sum(1 for u in users if u["role"] == "admin")
                if admin_count <= 1 and not user.get("is_locked", False):
                    print("   Cannot lock the only admin user!")
                    return users
            
            current = user.get("is_locked", False)
            if current:
                user["is_locked"] = False
                print(f" User '{username}' unlocked!")
            else:
                user["is_locked"] = True
                print(f" User '{username}' locked!")
            return users
    
    print(f"   User '{username}' not found!")
    return users