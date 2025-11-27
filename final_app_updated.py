# nutreto.ai - Your AI-Powered Nutrition Platform
import streamlit as st

# Set the page config at the start
st.set_page_config(
    page_title="nutreto.ai | AI Nutrition Platform",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern dark theme styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #0f0f23 100%);
        border-right: 1px solid rgba(99, 102, 241, 0.2);
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #e2e8f0;
    }
    
    /* Brand Header */
    .brand-header {
        font-family: 'Space Grotesk', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .brand-tagline {
        font-family: 'Inter', sans-serif;
        color: #94a3b8;
        text-align: center;
        font-size: 0.95rem;
        font-weight: 400;
        margin-bottom: 2rem;
    }
    
    /* Module Cards */
    .module-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        transition: all 0.3s ease;
    }
    
    .module-card:hover {
        background: rgba(99, 102, 241, 0.1);
        border-color: rgba(99, 102, 241, 0.4);
        transform: translateY(-2px);
    }
    
    .module-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .module-title {
        font-family: 'Space Grotesk', sans-serif;
        color: #f1f5f9;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.25rem;
    }
    
    .module-desc {
        font-family: 'Inter', sans-serif;
        color: #64748b;
        font-size: 0.85rem;
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(99, 102, 241, 0.3);
        border-radius: 12px;
        color: #e2e8f0;
    }
    
    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Divider */
    .sidebar-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(99, 102, 241, 0.3), transparent);
        margin: 1.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar content
with st.sidebar:
    st.markdown('<div class="brand-header">nutreto.ai</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-tagline">AI-Powered Nutrition Intelligence</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    
    # Module descriptions
    st.markdown("""
    <div class="module-card">
        <div class="module-icon">🔬</div>
        <div class="module-title">VitalScan</div>
        <div class="module-desc">AI calorie & nutrition analysis from food images</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="module-card">
        <div class="module-icon">👨‍🍳</div>
        <div class="module-title">ChefGenius</div>
        <div class="module-desc">AI-powered recipe generation & cooking assistant</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    
    # Navigation
    page = st.selectbox(
        "🚀 Select Module",
        ("VitalScan", "ChefGenius"),
        label_visibility="visible"
    )

# Display selected page content
if page == "VitalScan":
    from apps import CalMate as calMate
    calMate.main()
elif page == "ChefGenius":
    from apps import dishify as dishify
    dishify.main()
