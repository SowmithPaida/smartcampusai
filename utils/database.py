import json
import os
import threading
from typing import List, Dict, Optional
from config import USER_DB_PATH, DATABASE_DIR

# File access lock to prevent concurrency issues
db_lock = threading.Lock()

def initialize_db() -> None:
    """Ensures the database directory and users.json file exist with a valid structure."""
    try:
        DATABASE_DIR.mkdir(parents=True, exist_ok=True)
        if not USER_DB_PATH.exists():
            with open(USER_DB_PATH, 'w', encoding='utf-8') as f:
                json.dump({"users": []}, f, indent=4)
    except Exception as e:
        print(f"Error initializing database: {e}")

def load_users() -> List[Dict]:
    """
    Loads all users from the JSON database.
    Returns:
        List[Dict]: List of user dictionaries.
    """
    initialize_db()
    with db_lock:
        try:
            if USER_DB_PATH.exists():
                with open(USER_DB_PATH, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get("users", [])
            return []
        except (json.JSONDecodeError, TypeError, KeyError):
            # Corrupted JSON handling - back up corrupted file and reset
            print(f"Database at {USER_DB_PATH} is corrupted. Re-initializing database.")
            backup_path = USER_DB_PATH.with_suffix('.corrupted.bak')
            try:
                if USER_DB_PATH.exists():
                    os.rename(USER_DB_PATH, backup_path)
            except Exception as backup_err:
                print(f"Failed to rename corrupted file: {backup_err}")
            
            # Reset DB
            with open(USER_DB_PATH, 'w', encoding='utf-8') as f:
                json.dump({"users": []}, f, indent=4)
            return []
        except Exception as e:
            print(f"Unexpected error loading users: {e}")
            return []

def save_users(users: List[Dict]) -> bool:
    """
    Saves the list of users to the JSON database.
    Args:
        users (List[Dict]): List of user dictionaries.
    Returns:
        bool: True if save succeeded, False otherwise.
    """
    initialize_db()
    with db_lock:
        try:
            with open(USER_DB_PATH, 'w', encoding='utf-8') as f:
                json.dump({"users": users}, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving users: {e}")
            return False

def get_user_by_email(email: str) -> Optional[Dict]:
    """
    Retrieves a user dictionary matching the specified email.
    Args:
        email (str): The email address to search for.
    Returns:
        Optional[Dict]: The user dictionary if found, otherwise None.
    """
    users = load_users()
    for user in users:
        if user.get("email", "").lower() == email.strip().lower():
            return user
    return None

def check_duplicate_email(email: str) -> bool:
    """
    Checks if an email already exists in the database.
    Args:
        email (str): The email address to check.
    Returns:
        bool: True if email exists, False otherwise.
    """
    return get_user_by_email(email) is not None

def insert_user(user: Dict) -> bool:
    """
    Appends a new user to the JSON database.
    Args:
        user (Dict): The user dictionary containing fullname, email, password, etc.
    Returns:
        bool: True if insert was successful and email not duplicate, False otherwise.
    """
    if check_duplicate_email(user["email"]):
        return False
    
    users = load_users()
    users.append(user)
    return save_users(users)
