              :MULTI-USERS AUTHENTICATION SYSTEM:
A secure CLI-based authentication system with password hashing and role-based access.

Features:
- User registration with unique username/email
- Strong password validation (min 8 chars, uppercase, lowercase, number, special char)
- Password confirmation during registration
- Secure login with SHA-256 password hashing
- Login attempt limit (3 attempts, 15 minutes lock)
- Role-based access (Admin / User)
- Forgot password / Password reset
- Change own password
- View profile
- Admin panel:
  - View all users
  - Delete any user
  - Change user role (Admin/User)
  - Lock/Unlock user accounts
- JSON data persistence
- Exit option available at every step
- Error handling for edge cases

 Requirements:
- Python 3.x
- No external libraries required

How to Run:
py main.py
