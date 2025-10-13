import streamlit as st
import hashlib
import sqlite3
import os
from datetime import datetime

with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

class DatabaseAuthManager:
    """
    Manages user authentication using SQLite database
    Supports user registration, login, and profile management
    """
    
    def __init__(self, db_path=None):
        """Initialize database connection and create tables if needed"""
        if db_path is None:
            # Use absolute path to avoid Windows drive issues
            db_path = os.path.join(os.getcwd(), "auth", "teachup_users.db")
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self):
        """Create users table if it doesn't exist"""
        # Ensure the auth directory exists
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create users table (NO role column)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                school TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    @staticmethod
    def _hash_password(password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, password, name, email, school=""):
        """
        Register a new user
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Check if username or email already exists
            cursor.execute('SELECT username, email FROM users WHERE username = ? OR email = ?', 
                         (username, email))
            existing = cursor.fetchone()
            
            if existing:
                conn.close()
                if existing[0] == username:
                    return False, "Username already exists"
                else:
                    return False, "Email already registered"
            
            # Insert new user (NO role)
            hashed_pw = self._hash_password(password)
            cursor.execute('''
                INSERT INTO users (username, password, name, email, school)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, hashed_pw, name, email, school))
            
            conn.commit()
            conn.close()
            return True, "Registration successful! Please log in."
            
        except Exception as e:
            return False, f"Registration error: {str(e)}"
    
    def verify_credentials(self, username, password):
        """
        Verify if username and password are correct
        
        Returns:
            bool: True if credentials are valid, False otherwise
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            hashed_pw = self._hash_password(password)
            cursor.execute('SELECT id FROM users WHERE username = ? AND password = ?', 
                         (username, hashed_pw))
            result = cursor.fetchone()
            
            # Update last login time
            if result:
                cursor.execute('UPDATE users SET last_login = ? WHERE username = ?',
                             (datetime.now(), username))
                conn.commit()
            
            conn.close()
            return result is not None
            
        except Exception as e:
            print(f"Login error: {e}")
            return False
    
    def get_user_info(self, username):
        """Get user information (without password)"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT username, name, email, school, created_at, last_login
                FROM users WHERE username = ?
            ''', (username,))
            
            result = cursor.fetchone()
            conn.close()
            
            if result:
                return {
                    "username": result[0],
                    "name": result[1],
                    "email": result[2],
                    "school": result[3],
                    "created_at": result[4],
                    "last_login": result[5]
                }
            return None
            
        except Exception as e:
            print(f"Error fetching user: {e}")
            return None
    
    def get_user_count(self):
        """Get total number of registered users"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM users')
            count = cursor.fetchone()[0]
            conn.close()
            return count
        except Exception as e:
            print(f"Error counting users: {e}")
            return 0


def show_login_page():
    """Display login/registration page"""
    
    # Initialize auth manager
    if "auth_manager" not in st.session_state:
        st.session_state.auth_manager = DatabaseAuthManager()
    
    # Check if already authenticated
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    
    if st.session_state["authenticated"]:
        return True
    
    # Header
    st.markdown("""
        <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200&icon_names=download,school" />
        <div style='text-align: center; padding-bottom: 10px; padding-top: 0px; font-size: 36px; display: flex; align-items: center; justify-content: center; gap: 4px'>
            <span class="material-symbols-outlined" style='font-size: 36px'>school</span> TeachPal
        </div>
        <p style='color: #6b7280; font-size: 16px; text-align: center'>Your AI Teaching Assistant</p>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Toggle between login and registration
        if "show_register" not in st.session_state:
            st.session_state.show_register = False
        
        if st.session_state.show_register:
            show_registration_form()
        else:
            show_login_form()
    
    return False


def show_login_form():
    """Display login form"""
    col1, col2, col3 = st.columns([2, 3, 1])
    with col1:
        st.markdown("### Login")
    with col2:
        st.markdown("<div style='display: flex; align-items: center; justify-content: flex-end; color: #cb785c; padding-top: 14px;'>Don't have an account?</div>", 
                   unsafe_allow_html=True)
    with col3:
        if st.button("Sign Up", key="signup_header", width="stretch"):
            st.session_state.show_register = True
            st.rerun()

    
    with st.form("login_form"):
        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submit = st.form_submit_button("Login", use_container_width=True, type="primary")
        
        if submit:
            if not username or not password:
                st.error("Please enter both username and password")
            elif st.session_state.auth_manager.verify_credentials(username, password):
                # Successful login
                st.session_state["authenticated"] = True
                st.session_state["username"] = username
                st.session_state["user_info"] = st.session_state.auth_manager.get_user_info(username)
                st.success(f"Welcome back, {st.session_state['user_info']['name']}!")
                st.rerun()
            else:
                st.error("Invalid username or password")



def show_registration_form():
    """Display registration form"""
    col1, col2, col3 = st.columns([2, 2, 1])
    with col1:
        st.markdown("### Create Account")
    with col2:
        st.markdown("<div style='display: flex; align-items: center; justify-content: flex-end; color: #cb785c; padding-top: 14px;'>Already have?</</div>", 
                   unsafe_allow_html=True)
    with col3:
        if st.button("Login", key="login_header", width="content"):
            st.session_state.show_register = False
            st.rerun()

    
    with st.form("register_form"):
        col_a, col_b = st.columns(2)
        with col_a:
            name = st.text_input("Full Name*", placeholder="John Doe")
            username = st.text_input("Username*", placeholder="johndoe")
        with col_b:
            email = st.text_input("Email*", placeholder="john@school.com")
            school = st.text_input("School/Institution*", placeholder="Grange High")
        
        password = st.text_input("Password*", type="password", placeholder="Minimum 6 characters")
        password_confirm = st.text_input("Confirm Password*", type="password", placeholder="Re-enter password")
        
        submit = st.form_submit_button("Create Account", use_container_width=True, type="primary")
        
        if submit:
            # Validation
            if not all([name, username, email, school, password, password_confirm]):
                st.error("Please fill in all required fields (*)")
            elif len(password) < 6:
                st.error("Password must be at least 6 characters long")
            elif password != password_confirm:
                st.error("Passwords do not match")
            elif "@" not in email:
                st.error("Please enter a valid email address")
            else:
                # Attempt registration
                success, message = st.session_state.auth_manager.register_user(
                    username, password, name, email, school
                )
                
                if success:
                    st.success(message)
                    st.balloons()
                    st.session_state.show_register = False
                    st.rerun()
                else:
                    st.error(message)
    
  

   


def logout():
    """Logout current user"""
    st.session_state["authenticated"] = False
    st.session_state.pop("username", None)
    st.session_state.pop("user_info", None)
    st.rerun()


def require_auth():
    """
    Require authentication - call at start of main app
    
    Returns:
        bool: True if authenticated, False otherwise
    """
    return show_login_page()


def get_current_user():
    """
    Get current logged in user information
    
    Returns:
        dict: User information or None if not authenticated
    """
    if st.session_state.get("authenticated"):
        return st.session_state.get("user_info")
    return None