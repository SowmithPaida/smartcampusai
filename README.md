# SmartCampusAI 🎓

SmartCampusAI is a production-ready, highly interactive Streamlit application that serves as a central hub for student analytics, campus announcements, and natural language AI assistance. Featuring a modern, minimalist glassmorphic interface, it offers complete user session management, a secure JSON-based local database, and responsive data charts.

---

## Key Features

1. **🔒 Secure User Authentication**:
   - Complete login, registration, and logout flows.
   - Robust input validation (email structure, minimum 8-character password, password matching checks).
   - High-grade security using `bcrypt` for password hashing and verification.
   - Persistent session management using Streamlit's `st.session_state`.
   
2. **🎨 Premium Visual Interface**:
   - Custom-tailored CSS with beautiful HSL dark space gradients.
   - Glassmorphic panels, animated buttons, soft shadows, and hover transitions.
   - Sidebar icons and navigation utilizing `streamlit-option-menu`.
   - Adapts to system display settings automatically.

3. **📊 Interactive Data Analytics**:
   - Dynamic charts powered by Plotly and Pandas representing campus resource engagement, enrollment share, and library digital resource usage.
   - Live filters to toggle analytical focuses.

4. **🤖 Smart AI Assistant**:
   - Chat-based interface mapping directly to campus intelligence metrics.
   - Responds to schedules, course guidelines, digital library availability, and Python programming queries.
   - Seamless simulated mode if no API key is supplied in `.env`.

5. **⚙️ Profile & System Settings**:
   - Update user profile credentials in real time with security validation.
   - Clear session history, examine backend file paths, and manage notification preferences.

---

## Project Structure

```
SmartCampusAI/
│
├── app.py                  # Main application entry point & routing coordinator
├── config.py               # Environment configuration and path resolving
├── requirements.txt        # Python package dependencies
├── .env                    # System environment credentials
├── .gitignore              # Ignored folder settings for Git
├── README.md               # User manual & installation document
│
├── assets/                 # Graphics assets
│   ├── logo.png            # Generated Application Logo
│   └── background.jpg      # Generated Abstract Mesh Background
│
├── database/               # Local JSON Database directory
│   └── users.json          # File database containing hashed user records
│
├── pages/                  # Streamlit page modules
│   ├── login.py            # User authentication interface
│   ├── register.py         # Account sign-up form
│   └── dashboard.py        # Central logged-in student dashboard tabs
│
└── utils/                  # Backend utility library
    ├── auth.py             # Security, validators, and sessions
    ├── database.py         # Thread-safe JSON database operations
    └── styles.py           # Custom CSS rules and layout widgets
```

---

## Installation & Setup

Ensure you have Python 3.11+ installed. Follow these instructions:

### 1. Clone or Move to Project Folder
Navigate to the directory containing the source files:
```bash
cd SmartCampusAI
```

### 2. Create a Virtual Environment
It is highly recommended to isolate your Python workspace:
```bash
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Package Dependencies
Install the required packages in one step:
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
A `.env` template file has been generated. To use custom LLMs:
- Open `.env`.
- Replace `YOUR_GEMINI_OR_OPENAI_API_KEY_HERE` with your actual AI token.
- If left empty, the application falls back gracefully to local simulated assistance mode.

### 5. Launch the Application
Run the Streamlit server locally:
```bash
streamlit run app.py
```
After launching, your default browser will open automatically to the local address (typically `http://localhost:8501`).

---

## Deployment Steps

To host the application on **Streamlit Community Cloud**:
1. Push the folder contents to a public or private repository on **GitHub**.
2. Go to [Streamlit Share](https://share.streamlit.io/) and log in with your GitHub account.
3. Click **New app**, choose your repository, branch, and select `app.py` as the entrypoint path.
4. Expand **Advanced settings** and paste your `.env` key-value pairs (like `API_KEY=xxx`) into the **Secrets** textarea.
5. Click **Deploy!** Your application will be live in minutes.
