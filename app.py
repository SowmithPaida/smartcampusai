import streamlit as st
from utils.auth import init_session_state
from utils.styles import apply_global_css

# Page Configuration MUST be the first Streamlit command
st.set_page_config(
    page_title="SmartCampusAI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply the custom glassmorphism theme and styles
apply_global_css()

# Initialize session state variables
init_session_state()

def main():
    # Route natively using st.switch_page to keep URLs in sync
    if st.session_state.get("authenticated", False):
        st.switch_page("pages/dashboard.py")
    else:
        st.switch_page("pages/login.py")

if __name__ == "__main__":
    main()
