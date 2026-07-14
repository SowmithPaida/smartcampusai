import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from streamlit_option_menu import option_menu

from utils.styles import stat_card, welcome_banner, card
from utils.auth import logout_session
from utils.database import load_users, get_user_by_email, save_users
from utils.auth import hash_password
import config

def show_dashboard():
    """
    Main entry point for the SmartCampusAI dashboard view.
    Manages sidebar navigation and switches sub-tabs.
    """
    # Safeguard against unauthorized direct rendering
    if not st.session_state.get("authenticated", False) or not st.session_state.get("user", None):
        st.switch_page("pages/login.py")

    current_user = st.session_state.user
    
    # Initialize dashboard counters
    if "ai_requests" not in st.session_state:
        st.session_state.ai_requests = 1482
    if "ai_requests_today" not in st.session_state:
        st.session_state.ai_requests_today = 165
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant", "content": "Hello! I am your SmartCampus AI Assistant. Ask me anything about class schedules, homework, exam prep, or coding."}
        ]

    # Sidebar layout and styling
    with st.sidebar:
        st.markdown(
            f"""
            <div style="text-align: center; padding: 15px 0;">
                <h2 style="margin:0; font-size: 22px; font-weight: 800;">
                    <span class="text-gradient">SmartCampusAI</span>
                </h2>
                <p style="color: #64748b; font-size: 11px; margin-top: 5px;">v1.0.0 Production</p>
            </div>
            <hr style="border-color: rgba(255,255,255,0.05); margin-top: 0; margin-bottom: 15px;">
            """,
            unsafe_allow_html=True
        )

        # Render custom Sidebar Menu using streamlit-option-menu
        selected = option_menu(
            menu_title=None, # Hidden menu title
            options=["Dashboard", "Profile", "Analytics", "AI Assistant", "Settings", "Logout"],
            icons=["house", "person", "bar-chart", "robot", "gear", "box-arrow-right"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {
                    "padding": "5px", 
                    "background-color": "rgba(30, 41, 59, 0.45)",
                    "border": "1px solid rgba(255, 255, 255, 0.05)",
                    "border-radius": "12px"
                },
                "icon": {
                    "color": "#a78bfa", 
                    "font-size": "15px"
                }, 
                "nav-link": {
                    "font-size": "14px", 
                    "text-align": "left", 
                    "margin": "4px 0px", 
                    "color": "#cbd5e1",
                    "border-radius": "8px"
                },
                "nav-link-selected": {
                    "background": "linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%)", 
                    "font-weight": "600",
                    "color": "#ffffff"
                },
            }
        )

        st.markdown("<div style='height: 50px;'></div>", unsafe_allow_html=True)
        
        # User details at the bottom of the sidebar
        st.markdown(
            f"""
            <div style="background-color: rgba(30, 41, 59, 0.45); border: 1px solid rgba(255, 255, 255, 0.05); border-radius: 12px; padding: 12px; margin-top: auto;">
                <div style="font-size: 11px; color: #94a3b8; text-transform: uppercase; font-weight:700;">Active Account</div>
                <div style="font-size: 13px; font-weight:600; color:#f8fafc; margin-top:3px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">
                    {current_user.get("fullname")}
                </div>
                <div style="font-size: 11px; color:#64748b; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">
                    {current_user.get("email")}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Route sub-views based on sidebar choice
    if selected == "Dashboard" or not selected:
        show_dashboard_tab(current_user)
    elif selected == "Profile":
        show_profile_tab(current_user)
    elif selected == "Analytics":
        show_analytics_tab()
    elif selected == "AI Assistant":
        show_ai_assistant_tab()
    elif selected == "Settings":
        show_settings_tab()
    elif selected == "Logout":
        logout_session()


def show_dashboard_tab(user):
    """🏠 Dashboard Tab Home Page"""
    # Current Time and Date Formatting
    now = datetime.now()
    date_str = now.strftime("%A, %B %d, %Y")
    time_str = now.strftime("%I:%M %p")
    
    welcome_banner(user.get("fullname"), date_str, time_str)
    
    # 1. Quick Statistics Cards
    db_users = load_users()
    total_users_count = len(db_users)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        stat_card("Total Users", f"{total_users_count}", "Registered in campus", "blue")
    with col2:
        stat_card("AI Requests", f"{st.session_state.ai_requests}", "Requests handled total", "purple")
    with col3:
        stat_card("Active Alerts", "3 Unread", "Check updates below", "rose")
    with col4:
        stat_card("System Status", "99.9% Online", "Active & stable", "emerald")
        
    st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
    
    # 2. Charts Section
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        # Dummy AI Request Trends over the last week
        df_ai = pd.DataFrame({
            "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            "Requests": [115, 134, 122, 164, 185, 140, st.session_state.ai_requests_today]
        })
        fig_ai = px.area(df_ai, x="Day", y="Requests", title="Daily AI Queries (Current Week)")
        fig_ai.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#f8fafc",
            margin=dict(l=10, r=10, t=40, b=10),
            height=280
        )
        fig_ai.update_traces(line_color="#a78bfa", fillcolor="rgba(167, 139, 250, 0.15)", mode="lines+markers")
        
        with st.container(border=True):
            st.plotly_chart(fig_ai, use_container_width=True, config={"displayModeBar": False})
        
    with chart_col2:
        # Dummy Analytics on Campus Resources
        df_resources = pd.DataFrame({
            "Resource": ["Digital Library", "Study Hub", "AI Labs", "Dining Hall", "Fitness Ctr"],
            "Usage (%)": [85, 92, 78, 64, 52]
        })
        fig_res = px.bar(df_resources, x="Resource", y="Usage (%)", color="Usage (%)", 
                         title="Campus Resource Engagement Rate",
                         color_continuous_scale=["#3b82f6", "#8b5cf6"])
        fig_res.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#f8fafc",
            margin=dict(l=10, r=10, t=40, b=10),
            height=280
        )
        fig_res.update_coloraxes(showscale=False)
        
        with st.container(border=True):
            st.plotly_chart(fig_res, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)

    # 3. Recent Activity & Announcements Section
    lower_col1, lower_col2 = st.columns([3, 2])
    
    with lower_col1:
        st.markdown(
            """
            <div class="glass-card" style="min-height: 380px;">
                <h4 style="margin-top:0; margin-bottom:15px; color:#f8fafc; font-weight:600; font-size:16px;">
                    Recent System Actions
                </h4>
                <div class="table-container">
                    <table class="custom-table">
                        <thead>
                            <tr>
                                <th>User / Trigger</th>
                                <th>Action</th>
                                <th>Timestamp</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>System Core</td>
                                <td>API Key Status Verified</td>
                                <td>Just now</td>
                                <td><span class="badge badge-success">Verified</span></td>
                            </tr>
                            <tr>
                                <td>AI Assistant</td>
                                <td>Natural Language Query Output</td>
                                <td>3 mins ago</td>
                                <td><span class="badge badge-info">Processed</span></td>
                            </tr>
                            <tr>
                                <td>Admin Node</td>
                                <td>Database integrity audit</td>
                                <td>1 hour ago</td>
                                <td><span class="badge badge-success">Completed</span></td>
                            </tr>
                            <tr>
                                <td>Auth Manager</td>
                                <td>User account registration</td>
                                <td>2 hours ago</td>
                                <td><span class="badge badge-success">Completed</span></td>
                            </tr>
                            <tr>
                                <td>Campus Network</td>
                                <td>Digital Library API refresh</td>
                                <td>5 hours ago</td>
                                <td><span class="badge badge-warning">Delayed</span></td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
    with lower_col2:
        st.markdown(
            """
            <div class="glass-card" style="min-height: 380px;">
                <h4 style="margin-top:0; margin-bottom:15px; color:#f8fafc; font-weight:600; font-size:16px;">
                    Announcements & Upcoming Events
                </h4>
                <div style="display: flex; flex-direction: column; gap: 15px;">
                    <div style="border-left: 3px solid #8b5cf6; padding-left: 12px;">
                        <div style="font-size: 13px; font-weight: 700; color: #f1f5f9;">Midterm Research Submissions</div>
                        <div style="font-size: 11px; color: #94a3b8; margin-top: 2px;">Deadline: Friday, July 24 at 11:59 PM</div>
                        <div style="font-size: 12px; color: #cbd5e1; margin-top: 4px;">Submit all AI and machine learning portfolios through the new SmartCampus portal.</div>
                    </div>
                    <div style="border-left: 3px solid #3b82f6; padding-left: 12px;">
                        <div style="font-size: 13px; font-weight: 700; color: #f1f5f9;">Seminar: Future of GenAI on Campus</div>
                        <div style="font-size: 11px; color: #94a3b8; margin-top: 2px;">Date: Tomorrow, 2:00 PM | Hall A</div>
                        <div style="font-size: 12px; color: #cbd5e1; margin-top: 4px;">Join guest speakers discussing ethics, coding automation, and LLM implementations in classrooms.</div>
                    </div>
                    <div style="border-left: 3px solid #10b981; padding-left: 12px;">
                        <div style="font-size: 13px; font-weight: 700; color: #f1f5f9;">Campus Hackathon 2026</div>
                        <div style="font-size: 11px; color: #94a3b8; margin-top: 2px;">Registration is now open!</div>
                        <div style="font-size: 12px; color: #cbd5e1; margin-top: 4px;">Form teams of up to 4 to build AI solutions for campus sustainability. $5,000 top prize.</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


def show_profile_tab(user):
    """👤 Profile Tab Page"""
    st.markdown(
        """
        <div class="glass-card">
            <h2 style="margin: 0; font-size: 24px; font-weight: 800;">
                Profile <span class="text-gradient">Settings</span>
            </h2>
            <p style="color: #94a3b8; font-size: 14px; margin: 4px 0 0 0;">
                Manage your credentials and verify account information.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Display Account details
        created_at_dt = datetime.fromisoformat(user.get("created_at").replace("Z", ""))
        formatted_date = created_at_dt.strftime("%B %d, %Y at %I:%M %p")
        
        st.markdown(
            f"""
            <div class="glass-card" style="height: 380px;">
                <h4 style="margin-top:0; color:#f8fafc; font-weight:600; font-size:16px;">Account Details</h4>
                <div style="margin-top: 20px; display: flex; flex-direction: column; gap: 15px;">
                    <div>
                        <div style="font-size: 11px; color:#94a3b8; text-transform:uppercase; font-weight:700;">Account ID</div>
                        <div style="font-size: 14px; color:#e2e8f0; font-family: monospace; margin-top: 3px;">{user.get("id")}</div>
                    </div>
                    <div>
                        <div style="font-size: 11px; color:#94a3b8; text-transform:uppercase; font-weight:700;">Full Name</div>
                        <div style="font-size: 14px; color:#e2e8f0; margin-top: 3px;">{user.get("fullname")}</div>
                    </div>
                    <div>
                        <div style="font-size: 11px; color:#94a3b8; text-transform:uppercase; font-weight:700;">Email Address</div>
                        <div style="font-size: 14px; color:#e2e8f0; margin-top: 3px;">{user.get("email")}</div>
                    </div>
                    <div>
                        <div style="font-size: 11px; color:#94a3b8; text-transform:uppercase; font-weight:700;">Registration Date</div>
                        <div style="font-size: 14px; color:#e2e8f0; margin-top: 3px;">{formatted_date}</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
    with col2:
        # Update details form
        with st.container(border=True):
            st.markdown("<h4 style='margin-top:0; color:#f8fafc; font-weight:600; font-size:16px;'>Update Profile</h4>", unsafe_allow_html=True)
            
            with st.form("update_profile_form", clear_on_submit=False):
                new_fullname = st.text_input("Change Full Name", value=user.get("fullname"))
                new_password = st.text_input("New Password", type="password", placeholder="Leave blank to keep current")
                confirm_new_password = st.text_input("Confirm New Password", type="password", placeholder="Leave blank to keep current")
                
                st.markdown("<div style='height: 5px;'></div>", unsafe_allow_html=True)
                submit_update = st.form_submit_button("Update Credentials")
                
            if submit_update:
                users_list = load_users()
                user_to_update = None
                
                # Find the user record
                for u in users_list:
                    if u.get("id") == user.get("id"):
                        user_to_update = u
                        break
                        
                if user_to_update:
                    has_changed = False
                    
                    # Check for name change
                    if new_fullname.strip() and new_fullname.strip() != user.get("fullname"):
                        user_to_update["fullname"] = new_fullname.strip()
                        st.session_state.user["fullname"] = new_fullname.strip()
                        has_changed = True
                    
                    # Check for password update
                    if new_password:
                        if len(new_password) < 8:
                            st.error("New password must be at least 8 characters long.")
                        elif new_password != confirm_new_password:
                            st.error("Passwords do not match.")
                        else:
                            user_to_update["password"] = hash_password(new_password)
                            has_changed = True
                    
                    if has_changed:
                        if save_users(users_list):
                            st.success("Your profile has been updated successfully!")
                            st.rerun()
                        else:
                            st.error("An error occurred while saving. Please try again.")
                    else:
                        st.info("No modifications were detected.")


def show_analytics_tab():
    """📊 Analytics Tab Page"""
    st.markdown(
        """
        <div class="glass-card">
            <h2 style="margin: 0; font-size: 24px; font-weight: 800;">
                Campus <span class="text-gradient">Analytics Engine</span>
            </h2>
            <p style="color: #94a3b8; font-size: 14px; margin: 4px 0 0 0;">
                Interactive data analytics reflecting campus trends, resource distributions, and library metrics.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Selection filter for analytics
    col_sel1, col_sel2 = st.columns([2, 1])
    with col_sel1:
        category = st.selectbox(
            "Select Analytics Focus", 
            ["Digital Course Metrics", "Library Resource Utilisation", "Departmental AI Adoption"]
        )
    with col_sel2:
        timeframe = st.radio("Time Frame", ["This Term", "Annual"], horizontal=True)

    st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)

    if category == "Digital Course Metrics":
        # Interactive course metrics
        df_courses = pd.DataFrame({
            "Subject": ["AI Systems", "Computer Vision", "Web Engineering", "Data Analytics", "Information Security", "Software Architecture"],
            "Enrolled Students": [120, 85, 150, 200, 95, 110],
            "Avg Passing Grade": [87, 82, 78, 85, 80, 84],
            "Dept": ["CS", "CS", "IT", "Math", "IT", "CS"]
        })
        
        col_c1, col_c2 = st.columns([3, 2])
        with col_c1:
            fig1 = px.bar(
                df_courses, x="Subject", y="Enrolled Students", color="Dept", 
                title="Student Course Enrollment Distribution",
                color_discrete_map={"CS": "#8b5cf6", "IT": "#3b82f6", "Math": "#10b981"}
            )
            fig1.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#f8fafc")
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.plotly_chart(fig1, use_container_width=True, config={"displayModeBar": False})
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col_c2:
            fig2 = px.scatter(
                df_courses, x="Enrolled Students", y="Avg Passing Grade", color="Subject",
                size="Enrolled Students", title="Correlation: Enrollment vs. Avg Grade",
                height=350
            )
            fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#f8fafc")
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
            st.markdown("</div>", unsafe_allow_html=True)

    elif category == "Library Resource Utilisation":
        # Library resource analytics
        df_lib = pd.DataFrame({
            "Category": ["E-Journals", "Audio Books", "Textbooks", "Research Papers", "Study Desks", "AI Lab PCs"],
            "Requests / Usage": [6200, 3100, 4800, 7500, 2400, 1800]
        })
        
        col_l1, col_l2 = st.columns([1, 1])
        with col_l1:
            fig1 = px.pie(
                df_lib, values="Requests / Usage", names="Category", 
                title="Library Resource Utilization Share",
                color_discrete_sequence=["#2563eb", "#3b82f6", "#60a5fa", "#7c3aed", "#8b5cf6", "#a78bfa"]
            )
            fig1.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#f8fafc")
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.plotly_chart(fig1, use_container_width=True, config={"displayModeBar": False})
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col_l2:
            df_lib_trends = pd.DataFrame({
                "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
                "Physical Books": [420, 560, 680, 520, 310, 190],
                "Digital Access": [1200, 2400, 3800, 4200, 4500, 5100]
            })
            fig2 = px.line(df_lib_trends, x="Month", y=["Physical Books", "Digital Access"], 
                           title="Transition: Physical vs. Digital Library Access Trends")
            fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#f8fafc")
            fig2.update_traces(mode="lines+markers")
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
            st.markdown("</div>", unsafe_allow_html=True)

    else:
        # Departmental AI adoption data
        df_ai_dept = pd.DataFrame({
            "Department": ["Computer Science", "Electrical Eng", "Business School", "Bio-Medicine", "Humanities"],
            "API Queries (k)": [124.5, 88.2, 45.1, 72.3, 14.8],
            "Adoption Rate (%)": [94, 82, 54, 76, 28]
        })
        
        fig = px.bar(
            df_ai_dept, x="Department", y="API Queries (k)", color="Adoption Rate (%)",
            title="AI Adoption Rates and API Query Counts by Department",
            color_continuous_scale="Viridis"
        )
        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#f8fafc")
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown("</div>", unsafe_allow_html=True)


def generate_mock_ai_response(prompt: str) -> str:
    """Generates clean, detailed smart answers to campus questions or python code inquiries."""
    prompt_lower = prompt.lower()
    
    if "schedule" in prompt_lower or "calendar" in prompt_lower or "exam" in prompt_lower:
        return (
            "🗓 **Campus Schedule Alert:**\n\n"
            "According to the official Academic Registry:\n"
            "1. **Mid-term Research Portfolios** are due on **Friday, July 24** at 11:59 PM.\n"
            "2. **Hackathon Registrations** close on **July 18**.\n"
            "3. **Final Course Evaluations** will start on **August 10**.\n\n"
            "Is there a specific course syllabus or date you would like me to check?"
        )
    elif "library" in prompt_lower or "book" in prompt_lower or "study" in prompt_lower:
        return (
            "📚 **Smart Library Assistant:**\n\n"
            "The library catalog is currently fully indexed. Details:\n"
            "- **Digital Resource Access:** Active (9,500+ journals and ebooks online).\n"
            "- **Physical Libraries:** Open 24/7 during exams. Study Desks 1-20 are available for booking via the campus app.\n"
            "- **Course Reserves:** Digital copies of requested computer science books are available on your student hub dashboard."
        )
    elif "code" in prompt_lower or "python" in prompt_lower or "programming" in prompt_lower:
        return (
            "🐍 **AI Code Assistant:**\n\n"
            "Here is a sample Python snippet to connect your Streamlit application to a JSON database securely:\n"
            "```python\n"
            "import json\n"
            "from pathlib import Path\n"
            "\n"
            "def read_json_db(file_path: Path) -> dict:\n"
            "    if not file_path.exists():\n"
            "        return {}\n"
            "    try:\n"
            "        with open(file_path, 'r', encoding='utf-8') as f:\n"
            "            return json.load(f)\n"
            "    except json.JSONDecodeError:\n"
            "        return {}\n"
            "```\n"
            "Let me know if you need help with database queries, list comprehensions, or Pandas dataframes!"
        )
    else:
        return (
            "🤖 **SmartCampus AI:**\n\n"
            "I've processed your message. I am configured with the campus intelligence model. "
            "I can retrieve department statistics, library reserves, exam schedules, or guide you through "
            "programming exercises in Python, JavaScript, and HTML.\n\n"
            "**Recommended Prompts:**\n"
            "- *'What is the exam schedule for this term?'*\n"
            "- *'How can I check out textbooks from the digital library?'*\n"
            "- *'Show me python code to read from a file'*."
        )


def show_ai_assistant_tab():
    """🤖 AI Assistant Tab Page"""
    st.markdown(
        """
        <div class="glass-card">
            <h2 style="margin: 0; font-size: 24px; font-weight: 800;">
                SmartCampus <span class="text-gradient">AI Assistant</span>
            </h2>
            <p style="color: #94a3b8; font-size: 14px; margin: 4px 0 0 0;">
                Interact with the central AI model for coding assistance, campus guidelines, and information queries.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # API Key Presence Warning
    if not config.API_KEY or config.API_KEY == "YOUR_API_KEY_HERE":
        st.info("ℹ️ **Simulated Mode Active:** The standard API key is not set in `.env`. The AI Assistant is responding using the fallback campus intelligence knowledge model.")

    # Render Chat History
    chat_container = st.container()
    
    with chat_container:
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    # User Input Field
    user_input = st.chat_input("Ask a question about your courses, schedules, or coding tasks...")
    
    if user_input:
        # Add user query to conversation history
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
            
        # Increment requests stats
        st.session_state.ai_requests += 1
        st.session_state.ai_requests_today += 1
        
        # Generate reply
        with st.spinner("AI is thinking..."):
            reply = generate_mock_ai_response(user_input)
            
        # Add AI reply to history
        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
            
        # Refresh container to show new conversation flow
        st.rerun()


def show_settings_tab():
    """⚙ Settings Tab Page"""
    st.markdown(
        """
        <div class="glass-card">
            <h2 style="margin: 0; font-size: 24px; font-weight: 800;">
                System <span class="text-gradient">Settings</span>
            </h2>
            <p style="color: #94a3b8; font-size: 14px; margin: 4px 0 0 0;">
                Configure developer settings, inspect variables, and clear sessions.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container(border=True):
            st.markdown("<h4 style='margin-top:0; color:#f8fafc; font-weight:600; font-size:16px;'>Environment & Files</h4>", unsafe_allow_html=True)
            
            # Display file paths and credentials status
            db_exists = "Yes" if config.USER_DB_PATH.exists() else "No"
            api_configured = "Configured" if (config.API_KEY and config.API_KEY != "YOUR_API_KEY_HERE") else "Using Mock Fallback"
            
            st.markdown(
                f"""
                <div style="margin-top: 15px; display: flex; flex-direction: column; gap: 12px; font-size: 13px;">
                    <div>
                        <span style="color:#94a3b8; font-weight: 600;">DB File Status:</span> 
                        <span style="color:#f8fafc; font-family: monospace;">{db_exists}</span>
                    </div>
                    <div>
                        <span style="color:#94a3b8; font-weight: 600;">DB Location:</span> 
                        <span style="color:#f8fafc; font-family: monospace; font-size: 11px;">{config.USER_DB_PATH}</span>
                    </div>
                    <div>
                        <span style="color:#94a3b8; font-weight: 600;">AI API Status:</span> 
                        <span style="color:#f8fafc;">{api_configured}</span>
                    </div>
                    <div>
                        <span style="color:#94a3b8; font-weight: 600;">Session Duration:</span> 
                        <span style="color:#f8fafc;">Standard Session</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            st.markdown("<hr style='border-color: rgba(255,255,255,0.05); margin: 20px 0;'>", unsafe_allow_html=True)
            
            # System control actions
            st.markdown("<div style='font-size: 12px; color:#94a3b8; font-weight:700; text-transform:uppercase;'>Maintenance Actions</div>", unsafe_allow_html=True)
            
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
            if st.button("Reset AI Chat Session", use_container_width=True):
                st.session_state.chat_history = [
                    {"role": "assistant", "content": "Hello! I am your SmartCampus AI Assistant. Ask me anything about class schedules, homework, exam prep, or coding."}
                ]
                st.success("Chat history has been reset.")
                st.rerun()
            
    with col2:
        with st.container(border=True):
            st.markdown("<h4 style='margin-top:0; color:#f8fafc; font-weight:600; font-size:16px;'>Notification Preferences</h4>", unsafe_allow_html=True)
            
            # Simulation checklist
            st.checkbox("Enable daily email digests", value=True)
            st.checkbox("Receive push notifications on exam dates", value=True)
            st.checkbox("Share analytics insights with academic advisor", value=False)
            st.checkbox("Enable instant system logging and debugging console", value=False)
            
            st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
            
            st.info("🎨 Streamlit adapts to dark or light settings based on your browser or device system preferences. To override, adjust Streamlit settings via the top-right menu.")

# Direct page execution support
from utils.auth import init_session_state
from utils.styles import apply_global_css

init_session_state()
apply_global_css()

if not st.session_state.get("authenticated", False):
    st.switch_page("pages/login.py")
else:
    show_dashboard()
