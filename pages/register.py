import streamlit as st
from utils.auth import register_user

def show_register():
    """
    Renders the registration page with glassmorphism style and validation checks.
    """
    # Create centering columns for the registration card
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
        
        # Glassmorphic Form Card
        st.markdown(
            """
            <div class="glass-card" style="text-align: center; margin-bottom: 20px;">
                <h1 style="margin: 0; font-size: 32px; font-weight: 800;">
                    Create <span class="text-gradient">Account</span>
                </h1>
                <p style="color: #94a3b8; font-size: 14px; margin: 8px 0 0 0;">
                    Join SmartCampusAI and elevate your learning experience.
                </p>
            </div>
            """, 
            unsafe_allow_html=True
        )

        with st.form("register_form", clear_on_submit=False):
            # Input fields with modern overrides applied
            fullname = st.text_input("Full Name", placeholder="e.g. John Doe")
            email = st.text_input("Email Address", placeholder="e.g. john.doe@campus.edu")
            password = st.text_input("Password", type="password", placeholder="Minimum 8 characters")
            confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat your password")
            
            st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
            
            # Form submission button
            submit_button = st.form_submit_button("Register Account")

        if submit_button:
            # Perform registration and retrieve results
            success, message = register_user(fullname, email, password, confirm_password)
            
            if success:
                st.success(message)
                # Store message in session temp to display on login screen
                st.session_state.reg_message = message
                # Redirect to login page using native switch
                st.switch_page("pages/login.py")
            else:
                st.error(message)
                
        # Link back to login page
        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="text-align: center; color: #94a3b8; font-size: 14px;">
                Already have an account?
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        # Center the toggle button
        _, toggle_col, _ = st.columns([1, 2, 1])
        with toggle_col:
            if st.button("Log In Here", key="goto_login", use_container_width=True):
                st.switch_page("pages/login.py")
                
        st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)

# Direct page execution support
from utils.auth import init_session_state
from utils.styles import apply_global_css

init_session_state()
apply_global_css()

if st.session_state.get("authenticated", False):
    st.switch_page("pages/dashboard.py")
else:
    show_register()
