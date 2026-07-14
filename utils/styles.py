import streamlit as st

def apply_global_css():
    """
    Applies custom global CSS styles to Streamlit, overriding default themes 
    to achieve a premium glassmorphic, AI-inspired design.
    """
    css = """
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <style>
        /* Base styles */
        html, body, p, div, span, h1, h2, h3, h4, h5, h6, select, input, button, textarea {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }
        
        /* Application Background */
        .stApp {
            background: radial-gradient(circle at 10% 20%, rgba(15, 23, 42, 0.98) 0%, rgba(9, 12, 22, 1) 90%);
            color: #f8fafc;
        }
        
        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background-color: rgba(15, 23, 42, 0.8) !important;
            backdrop-filter: blur(20px) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
        }
        
        section[data-testid="stSidebar"] .stMarkdown {
            color: #94a3b8;
        }
        
        /* Text input overrides */
        div[data-testid="stTextInput"] input, 
        div[data-testid="stTextArea"] textarea, 
        div[data-testid="stNumberInput"] input {
            background-color: rgba(30, 41, 59, 0.5) !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            color: #f8fafc !important;
            border-radius: 12px !important;
            padding: 12px 16px !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            font-size: 14px;
        }
        
        div[data-testid="stTextInput"] input:focus,
        div[data-testid="stTextArea"] textarea:focus {
            border-color: #8b5cf6 !important;
            box-shadow: 0 0 0 2px rgba(139, 92, 246, 0.2) !important;
            background-color: rgba(30, 41, 59, 0.8) !important;
        }
        
        /* Button overrides */
        div.stButton > button {
            background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%) !important;
            color: #ffffff !important;
            border: None !important;
            border-radius: 12px !important;
            padding: 12px 24px !important;
            font-weight: 600 !important;
            letter-spacing: 0.5px !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            box-shadow: 0 4px 15px rgba(59, 130, 246, 0.25) !important;
            width: 100%;
        }
        
        div.stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 22px rgba(139, 92, 246, 0.4) !important;
            background: linear-gradient(135deg, #4f46e5 0%, #9333ea 100%) !important;
            color: #ffffff !important;
        }
        
        div.stButton > button:active {
            transform: translateY(0) !important;
            box-shadow: 0 2px 8px rgba(139, 92, 246, 0.2) !important;
        }
        
        /* Secondary buttons (like Toggle Auth Page) */
        div.stButton.secondary-btn > button {
            background: transparent !important;
            border: 1px solid rgba(255, 255, 255, 0.15) !important;
            color: #f1f5f9 !important;
            box-shadow: none !important;
        }
        
        div.stButton.secondary-btn > button:hover {
            background: rgba(255, 255, 255, 0.05) !important;
            border-color: rgba(255, 255, 255, 0.3) !important;
        }

        /* Glassmorphic cards */
        .glass-card {
            background: rgba(30, 41, 59, 0.45) !important;
            backdrop-filter: blur(16px) !important;
            border: 1px solid rgba(255, 255, 255, 0.07) !important;
            border-radius: 16px !important;
            padding: 24px !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.25) !important;
            margin-bottom: 20px !important;
            transition: transform 0.3s ease, border-color 0.3s ease !important;
        }
        
        .glass-card:hover {
            border-color: rgba(139, 92, 246, 0.3) !important;
            transform: translateY(-3px) !important;
        }

        /* Native border container styling - simplified to avoid Chromium rendering bugs */
        div[data-testid="stVerticalBlockBorder"] {
            background-color: rgba(30, 41, 59, 0.45) !important;
            border: 1px solid rgba(255, 255, 255, 0.07) !important;
            border-radius: 16px !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2) !important;
            padding: 20px !important;
            margin-bottom: 20px !important;
        }
        
        /* Premium Stat Card */
        .stat-card {
            background: linear-gradient(135deg, rgba(30, 41, 59, 0.6) 0%, rgba(17, 24, 39, 0.8) 100%);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-left: 4px solid #3b82f6;
            border-radius: 12px;
            padding: 20px;
            text-align: left;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
            transition: all 0.3s ease;
        }
        
        .stat-card.purple {
            border-left-color: #8b5cf6;
        }
        
        .stat-card.emerald {
            border-left-color: #10b981;
        }
        
        .stat-card.rose {
            border-left-color: #f43f5e;
        }
        
        .stat-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
            border-color: rgba(255, 255, 255, 0.1);
        }
        
        .stat-label {
            font-size: 12px;
            font-weight: 600;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.75px;
            margin-bottom: 6px;
        }
        
        .stat-value {
            font-size: 28px;
            font-weight: 800;
            color: #f8fafc;
            line-height: 1.2;
        }
        
        .stat-desc {
            font-size: 11px;
            color: #64748b;
            margin-top: 4px;
        }

        /* Banner styling */
        .welcome-banner {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.15) 0%, rgba(139, 92, 246, 0.15) 100%);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(139, 92, 246, 0.2);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 25px;
            position: relative;
            overflow: hidden;
        }
        
        .welcome-banner::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -30%;
            width: 300px;
            height: 300px;
            background: radial-gradient(circle, rgba(139, 92, 246, 0.2) 0%, transparent 70%);
            filter: blur(20px);
            pointer-events: none;
        }
        
        /* Table Styling */
        .table-container {
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.05);
            margin-top: 10px;
        }
        
        .custom-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }
        
        .custom-table th {
            background-color: rgba(30, 41, 59, 0.8);
            color: #94a3b8;
            font-weight: 600;
            text-align: left;
            padding: 12px 16px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        }
        
        .custom-table td {
            padding: 12px 16px;
            color: #e2e8f0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.03);
            background-color: rgba(15, 23, 42, 0.2);
        }
        
        .custom-table tr:hover td {
            background-color: rgba(30, 41, 59, 0.3);
        }
        
        /* Badges */
        .badge {
            display: inline-block;
            padding: 3px 8px;
            border-radius: 6px;
            font-size: 10px;
            font-weight: 700;
            text-transform: uppercase;
        }
        
        .badge-success { background-color: rgba(16, 185, 129, 0.15); color: #10b981; border: 1px solid rgba(16, 185, 129, 0.25); }
        .badge-warning { background-color: rgba(245, 158, 11, 0.15); color: #f59e0b; border: 1px solid rgba(245, 158, 11, 0.25); }
        .badge-danger { background-color: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid rgba(239, 68, 68, 0.25); }
        .badge-info { background-color: rgba(59, 130, 246, 0.15); color: #3b82f6; border: 1px solid rgba(59, 130, 246, 0.25); }

        /* Typography utils */
        .text-gradient {
            background: linear-gradient(135deg, #60a5fa 0%, #c084fc 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 800;
        }
        
        .text-muted {
            color: #94a3b8 !important;
        }

        /* Option Menu Sidebar override */
        .nav-link {
            border-radius: 8px !important;
            margin: 4px 0 !important;
            padding: 10px 15px !important;
            transition: all 0.2s ease !important;
        }
        
        .nav-link:hover {
            background-color: rgba(255, 255, 255, 0.05) !important;
            color: white !important;
        }
        
        .nav-link.active {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.2) 0%, rgba(139, 92, 246, 0.2) 100%) !important;
            border-left: 3px solid #8b5cf6 !important;
            font-weight: 600 !important;
        }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def card(title: str, content: str, hover_effect: bool = True):
    """
    Renders a custom HTML glassmorphic card.
    """
    card_class = "glass-card" if hover_effect else "glass-card no-hover"
    html = f"""
    <div class="{card_class}">
        <h4 style="margin-top:0; margin-bottom:12px; color:#f8fafc; font-weight:600; font-size:16px;">{title}</h4>
        <div style="color:#cbd5e1; font-size:14px; line-height:1.6;">{content}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def stat_card(label: str, value: str, description: str = "", theme: str = "blue"):
    """
    Renders a premium metric stat card.
    Theme values: "blue", "purple", "emerald", "rose"
    """
    html = f"""
    <div class="stat-card {theme}">
        <div class="stat-label">{label}</div>
        <div class="stat-value">{value}</div>
        <div class="stat-desc">{description}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def welcome_banner(fullname: str, date_str: str, time_str: str):
    """
    Renders a welcoming visual banner.
    """
    html = f"""
    <div class="welcome-banner">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 15px;">
            <div>
                <h1 style="margin: 0; font-size: 28px; font-weight: 800; color: #ffffff;">
                    Welcome back, <span class="text-gradient">{fullname}</span>!
                </h1>
                <p style="margin: 5px 0 0 0; color: #94a3b8; font-size: 14px;">
                    SmartCampusAI Hub is online. Let's make today productive.
                </p>
            </div>
            <div style="text-align: right; min-width: 150px;">
                <div style="font-size: 14px; font-weight: 600; color: #e2e8f0;">{date_str}</div>
                <div style="font-size: 12px; color: #64748b; margin-top: 3px;">Logged in at {time_str}</div>
            </div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
