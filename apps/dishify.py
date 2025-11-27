import streamlit as st 
from openai import OpenAI
from dotenv import load_dotenv
import os
from PIL import Image
from io import BytesIO
import base64
import tempfile

# Load environment variables
load_dotenv()

# Configure OpenAI API
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize session state variables
if "response" not in st.session_state:
    st.session_state["response"] = ""

if "audio" not in st.session_state:
    st.session_state["audio"] = None

if "play_tts" not in st.session_state:
    st.session_state["play_tts"] = False

# Function to get response from OpenAI API
def get_gemini_response(prompt, uploaded_file=None):
    messages = []
    
    if uploaded_file:
        # Save uploaded file to a temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_file_path = tmp_file.name
        
        try:
            with open(tmp_file_path, "rb") as image_file:
                image_data = base64.b64encode(image_file.read()).decode()
                messages.append({
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_data}"
                            }
                        }
                    ]
                })
        finally:
            os.unlink(tmp_file_path)
    else:
        messages.append({
            "role": "user",
            "content": prompt
        })
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        stream=True
    )
    
    for chunk in response:
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content

# Generate speech from text using OpenAI TTS
def text_to_speech(text):
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        input=text
    )
    audio_file = BytesIO()
    for chunk in response.iter_bytes():
        audio_file.write(chunk)
    audio_file.seek(0)
    return audio_file


def main():
    # Modern ChefGenius styling
    st.markdown("""
    <style>
        /* ChefGenius Module Styles */
        .chefgenius-header {
            font-family: 'Space Grotesk', sans-serif;
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 50%, #ff6b6b 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-size: 2.8rem;
            font-weight: 700;
            margin-bottom: 0.3rem;
        }
        
        .chefgenius-subtitle {
            font-family: 'Inter', sans-serif;
            color: #94a3b8;
            font-size: 1.1rem;
            margin-bottom: 2rem;
        }
        
        /* Input styling */
        .stTextInput > div > div > input {
            background: rgba(240, 147, 251, 0.05);
            border: 1px solid rgba(240, 147, 251, 0.3);
            border-radius: 12px;
            color: #e2e8f0;
            padding: 0.75rem 1rem;
            font-family: 'Inter', sans-serif;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: rgba(240, 147, 251, 0.6);
            box-shadow: 0 0 0 2px rgba(240, 147, 251, 0.2);
        }
        
        /* Action buttons */
        .stButton > button {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            font-family: 'Inter', sans-serif;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(240, 147, 251, 0.4);
        }
        
        /* Recipe card */
        .recipe-card {
            background: rgba(15, 23, 42, 0.95);
            border: 1px solid rgba(240, 147, 251, 0.3);
            border-radius: 16px;
            padding: 2rem;
            margin-top: 1.5rem;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        }
        
        .recipe-card p {
            color: #f1f5f9 !important;
            font-size: 1rem;
            line-height: 1.8;
        }
        
        .recipe-card strong, .recipe-card b {
            color: #f093fb !important;
        }
        
        .recipe-header {
            font-family: 'Space Grotesk', sans-serif;
            color: #f093fb;
            font-size: 1.3rem;
            font-weight: 600;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        /* File uploader styling */
        [data-testid="stFileUploader"] {
            background: rgba(240, 147, 251, 0.05);
            border: 1px solid rgba(240, 147, 251, 0.2);
            border-radius: 16px;
            padding: 1rem;
        }
        
        /* Feature pills */
        .feature-pills {
            display: flex;
            gap: 0.5rem;
            margin-bottom: 1.5rem;
            flex-wrap: wrap;
        }
        
        .pill {
            background: rgba(240, 147, 251, 0.1);
            border: 1px solid rgba(240, 147, 251, 0.2);
            border-radius: 20px;
            padding: 0.4rem 0.8rem;
            font-size: 0.8rem;
            color: #f093fb;
            font-family: 'Inter', sans-serif;
        }
        
        /* Spinner */
        .stSpinner > div {
            color: #f093fb;
        }
        
        /* Global text color fix */
        .stMarkdown, .stMarkdown p, .stMarkdown li, .stMarkdown span {
            color: #f1f5f9 !important;
        }
        
        /* Headers in results */
        .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
            color: #f093fb !important;
        }
        
        /* List items */
        .stMarkdown ol li, .stMarkdown ul li {
            color: #f1f5f9 !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # Header
    st.markdown('<div class="chefgenius-header">👨‍🍳 ChefGenius</div>', unsafe_allow_html=True)
    st.markdown('<div class="chefgenius-subtitle">AI Recipe Generation • Culinary Intelligence at Your Fingertips</div>', unsafe_allow_html=True)
    
    # Feature pills
    st.markdown("""
    <div class="feature-pills">
        <span class="pill">🍳 Recipe Ideas</span>
        <span class="pill">🥗 Ingredient Analysis</span>
        <span class="pill">📖 Step-by-Step Guide</span>
        <span class="pill">🎙️ Voice Instructions</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Input for text prompt
    user_input = st.text_input("🔍 What would you like to cook today?", key="user_input", placeholder="e.g., 'pasta with mushrooms' or 'healthy breakfast ideas'")
    
    # File uploader
    uploaded_file = st.file_uploader("📸 Or upload an image of ingredients/dish", type=["jpg", "jpeg", "png"])
    
    # Display uploaded image
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="📷 Your Image", use_container_width=True)
    
    # Submit button
    submit = st.button("✨ Generate Recipe")
    
    if submit:
        st.session_state["response"] = ""
        
        if not uploaded_file and not user_input:
            st.warning("⚠️ Please provide either an image or describe what you'd like to cook.")
            return

        st.markdown('<div class="recipe-header">🍽️ Your Recipe</div>', unsafe_allow_html=True)
        
        # Show loading spinner while connecting to API
        with st.spinner('👨‍🍳 ChefGenius is crafting your perfect recipe...'):
            response_generator = get_gemini_response(
                user_input if user_input else "Provide a detailed recipe for this dish.", 
                uploaded_file
            )
            
            response_container = st.empty()
            response_text = ""
            
            for chunk in response_generator:
                response_text += chunk
                response_container.markdown(f"""
                <div class="recipe-card">
                    <p style='white-space: pre-wrap; color: #e2e8f0; font-family: Inter, sans-serif; line-height: 1.7;'>{response_text}</p>
                </div>
                """, unsafe_allow_html=True)

        # Store the generated response
        st.session_state["response"] = response_text

    # Display stored response
    if st.session_state["response"] and not submit:
        st.markdown('<div class="recipe-header">🍽️ Your Recipe</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="recipe-card">
            <p style='white-space: pre-wrap; color: #e2e8f0; font-family: Inter, sans-serif; line-height: 1.7;'>{st.session_state['response']}</p>
        </div>
        """, unsafe_allow_html=True)

    # Play DIY button for TTS
    if st.session_state["response"]:
        # Cache audio to avoid regenerating
        if 'audio_text' not in st.session_state:
            st.session_state["audio_text"] = None
            
        if st.button("🔊 Listen to Recipe"):
            # Only regenerate audio if text has changed
            if st.session_state["audio_text"] != st.session_state["response"]:
                with st.spinner('🎙️ Generating voice instructions...'):
                    st.session_state["audio"] = text_to_speech(st.session_state["response"])
                    st.session_state["audio_text"] = st.session_state["response"]
            st.session_state["play_tts"] = True

    # Play audio if available
    if st.session_state["play_tts"] and st.session_state["audio"]:
        st.session_state["audio"].seek(0)  # Reset audio position
        audio_bytes = st.session_state["audio"].read()
        audio_b64 = base64.b64encode(audio_bytes).decode()
        st.audio(f"data:audio/mp3;base64,{audio_b64}", format="audio/mp3")
        st.session_state["play_tts"] = False  # Reset after playing

if __name__ == "__main__":
    main()
