import streamlit as st
from utils.auth import authenticate_user, login_session

def show_login():
    """
    Renders the login page with glassmorphism layout, password show/hide, 
    and mock forgot password triggers.
    """
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
        
        # Display registration success message if redirected
        if "reg_message" in st.session_state and st.session_state.reg_message:
            st.success(st.session_state.reg_message)
            # Clear it so it doesn't show again on manual refresh
            st.session_state.reg_message = None

        # Glassmorphic Login Header
        st.markdown(
            """
            <div class="glass-card" style="text-align: center; margin-bottom: 20px;">
                <h1 style="margin: 0; font-size: 32px; font-weight: 800;">
                    Welcome <span class="text-gradient">Back</span>
                </h1>
                <p style="color: #94a3b8; font-size: 14px; margin: 8px 0 0 0;">
                    Sign in to access your smart campus workspace.
                </p>
            </div>
            """, 
            unsafe_allow_html=True
        )

        with st.form("login_form", clear_on_submit=False):
            email = st.text_input("Email Address", placeholder="e.g. email@campus.edu")
            
            # Show/Hide Password Checkbox
            show_password = st.checkbox("Show Password", value=False)
            password_type = "text" if show_password else "password"
            
            password = st.text_input("Password", type=password_type, placeholder="Enter your password")
            
            # Remember session checkbox
            remember_me = st.checkbox("Remember Session", value=True)
            
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
            
            # Form submission
            submit_button = st.form_submit_button("Log In")

        if submit_button:
            success, user_data, message = authenticate_user(email, password)
            if success and user_data:
                # Set remember me in session state if needed
                st.session_state.remember_me = remember_me
                login_session(user_data)
                st.success("Login Successful! Redirecting...")
                st.switch_page("pages/dashboard.py")
            else:
                st.error(message)

        # Forgot Password (UI only)
        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
        _, reset_col, _ = st.columns([1, 2, 1])
        with reset_col:
            if st.button("Forgot Password?", key="forgot_pwd_btn", use_container_width=True):
                st.info("💡 A simulated password reset link has been dispatched to your email address.")

        # Registration page redirection
        st.markdown("<hr style='border-color: rgba(255,255,255,0.05); margin: 20px 0;'>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="text-align: center; color: #94a3b8; font-size: 14px; margin-bottom: 10px;">
                Don't have an account yet?
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        _, register_col, _ = st.columns([1, 2, 1])
        with register_col:
            if st.button("Create Account", key="goto_register", use_container_width=True):
                st.switch_page("pages/register.py")

        st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)

# Direct page execution support
from utils.auth import init_session_state
from utils.styles import apply_global_css

init_session_state()
apply_global_css()

if st.session_state.get("authenticated", False):
    st.switch_page("pages/dashboard.py")
else:
    show_login()
