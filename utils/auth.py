import re
import uuid
from datetime import datetime
import bcrypt
import streamlit as st
from typing import Tuple, Optional, Dict
from utils.database import insert_user, get_user_by_email, check_duplicate_email

def hash_password(password: str) -> str:
    """
    Hashes a password using bcrypt.
    Args:
        password (str): Plaintext password.
    Returns:
        str: Securely hashed password.
    """
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    """
    Verifies a password against a hash using bcrypt.
    Args:
        password (str): Plaintext password to verify.
        hashed_password (str): Hashed password from database.
    Returns:
        bool: True if passwords match, False otherwise.
    """
    try:
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
    except Exception:
        return False

def validate_email(email: str) -> bool:
    """
    Validates if an email string is formatted correctly.
    Args:
        email (str): Email to validate.
    Returns:
        bool: True if valid, False otherwise.
    """
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(email_regex, email.strip()))

def register_user(fullname: str, email: str, password: str, confirm_password: str) -> Tuple[bool, str]:
    """
    Registers a new user into the system after performing validation checks.
    Args:
        fullname (str): User's full name.
        email (str): User's email.
        password (str): Chosen password.
        confirm_password (str): Retyped password.
    Returns:
        Tuple[bool, str]: (Success status, Error/success message)
    """
    fullname = fullname.strip()
    email = email.strip()

    # Required field checks
    if not fullname or not email or not password or not confirm_password:
        return False, "All fields are required."

    # Email format validation
    if not validate_email(email):
        return False, "Invalid email address format."

    # Password length validation
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."

    # Password match validation
    if password != confirm_password:
        return False, "Passwords do not match."

    # Duplicate email check
    if check_duplicate_email(email):
        return False, f"An account with email '{email}' already exists."

    # Hash password and prepare user structure
    hashed_pwd = hash_password(password)
    user_id = str(uuid.uuid4())
    created_at = datetime.utcnow().isoformat() + "Z"

    user_data = {
        "id": user_id,
        "fullname": fullname,
        "email": email,
        "password": hashed_pwd,
        "created_at": created_at
    }

    # Save user to DB
    success = insert_user(user_data)
    if success:
        return True, "Registration successful! You can now log in."
    else:
        return False, "An error occurred while saving the registration. Please try again."

def authenticate_user(email: str, password: str) -> Tuple[bool, Optional[Dict], str]:
    """
    Authenticates a user against stored credentials.
    Args:
        email (str): User's email.
        password (str): User's password.
    Returns:
        Tuple[bool, Optional[Dict], str]: (Success status, User record or None, Log message)
    """
    email = email.strip()
    
    if not email or not password:
        return False, None, "Email and password cannot be empty."

    user = get_user_by_email(email)
    if not user:
        return False, None, "Email address not found."

    if not verify_password(password, user.get("password", "")):
        return False, None, "Incorrect password."

    return True, user, "Login successful."

def init_session_state() -> None:
    """Initializes standard streamlit session variables if they are not already set."""
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if "user" not in st.session_state:
        st.session_state.user = None
    if "current_page" not in st.session_state:
        st.session_state.current_page = "login"

def login_session(user: Dict) -> None:
    """
    Starts an authenticated session in Streamlit for the user.
    Args:
        user (Dict): The user record from the database.
    """
    st.session_state.authenticated = True
    st.session_state.user = {
        "id": user.get("id"),
        "fullname": user.get("fullname"),
        "email": user.get("email"),
        "created_at": user.get("created_at")
    }
    st.session_state.current_page = "dashboard"

def logout_session() -> None:
    """Clears the active session and redirects to the login screen."""
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.current_page = "login"
    st.rerun()
