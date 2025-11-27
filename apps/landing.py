import streamlit as st

# Page selection
if 'page' not in st.session_state:
    st.session_state.page = 'landing'

# Modern styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    .landing-title {
        font-family: 'Space Grotesk', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    .landing-subtitle {
        font-family: 'Inter', sans-serif;
        color: #94a3b8;
        text-align: center;
        font-size: 1.2rem;
        margin-bottom: 3rem;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .feature-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .feature-title {
        font-family: 'Space Grotesk', sans-serif;
        color: #f1f5f9;
        font-size: 1.1rem;
        font-weight: 600;
    }
    
    .feature-desc {
        font-family: 'Inter', sans-serif;
        color: #64748b;
        font-size: 0.9rem;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 1rem 3rem;
        font-weight: 600;
        font-size: 1.1rem;
        font-family: 'Inter', sans-serif;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
    }
    
    .auth-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 20px;
        padding: 2rem;
        max-width: 400px;
        margin: 0 auto;
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(99, 102, 241, 0.3);
        border-radius: 12px;
        color: #e2e8f0;
        padding: 0.75rem 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Define the landing page
def landing_page():
    st.markdown('<div class="landing-title">nutreto.ai</div>', unsafe_allow_html=True)
    st.markdown('<div class="landing-subtitle">AI-Powered Nutrition Intelligence • Transform Your Health Journey</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-grid">
        <div class="feature-card">
            <div class="feature-icon">🔬</div>
            <div class="feature-title">VitalScan</div>
            <div class="feature-desc">Instant calorie & nutrition analysis from food photos</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">👨‍🍳</div>
            <div class="feature-title">ChefGenius</div>
            <div class="feature-desc">AI-powered recipe generation & cooking assistant</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🎙️</div>
            <div class="feature-title">Voice Guide</div>
            <div class="feature-desc">Hands-free audio instructions while cooking</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Smart Insights</div>
            <div class="feature-desc">Personalized health recommendations</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🚀 Get Started"):
            st.session_state.page = 'login_signup'

# Define the login/signup page
def login_signup_page():
    st.markdown('<div class="landing-title">nutreto.ai</div>', unsafe_allow_html=True)
    
    option = st.selectbox("Choose an option", ["Login", "Signup"])

    if option == "Login":
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("🔐 Login"):
            st.session_state.page = 'main_app'
    elif option == "Signup":
        new_username = st.text_input("New Username")
        new_password = st.text_input("New Password", type="password")
        if st.button("✨ Create Account"):
            st.success("🎉 Account created! You can now log in.")

# Routing logic
if st.session_state.page == 'landing':
    landing_page()
elif st.session_state.page == 'login_signup':
    login_signup_page()
elif st.session_state.page == 'main_app':
    st.markdown('<div class="landing-title">Welcome to nutreto.ai</div>', unsafe_allow_html=True)

