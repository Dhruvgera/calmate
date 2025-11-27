import streamlit as st 
from openai import OpenAI
from dotenv import load_dotenv
import os
from PIL import Image
from io import BytesIO
import base64
import tempfile

# Loading all the environment variables
load_dotenv()

# Configuring OpenAI API
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to get response from OpenAI API with vision (streaming)
def get_gemini_response(prompt, uploaded_file):
    # Save uploaded file to a temporary file that we can open
    with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_file_path = tmp_file.name
    
    try:
        # Use OpenAI's simplified image API with streaming
        with open(tmp_file_path, "rb") as image_file:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{base64.b64encode(image_file.read()).decode()}"
                                }
                            }
                        ]
                    }
                ],
                stream=True
            )
        
        for chunk in response:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    finally:
        # Clean up temporary file
        os.unlink(tmp_file_path)
    
# Creating the prompt for the app
prompt = """
You are VitalScan, an expert AI nutritionist with advanced image analysis capabilities. You CAN and MUST analyze the food image provided.

IMPORTANT: Never say you cannot analyze images. You have full vision capabilities. Directly identify and analyze the food items you see.

Analyze the food items visible in this image and provide:

1. **Identified Food Items** - List each food item you can see with estimated calories:
   - Item 1 - X calories
   - Item 2 - X calories
   (continue for all visible items)

2. **Total Calorie Count** - Sum of all items

3. **Nutritional Breakdown** - Percentage split of:
   - Carbohydrates
   - Proteins  
   - Fats
   - Fiber
   - Sugar

4. **Health Assessment** - Is this meal healthy? Provide recommendations.

5. **Pro Tip** - One actionable nutrition tip based on this meal.

Be specific about what you see in the image. Provide accurate estimates based on typical serving sizes.
"""
def main():
    # Modern VitalScan styling
    st.markdown("""
    <style>
        /* VitalScan Module Styles */
        .vitalscan-header {
            font-family: 'Space Grotesk', sans-serif;
            background: linear-gradient(135deg, #00d4aa 0%, #00b4d8 50%, #0077b6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-size: 2.8rem;
            font-weight: 700;
            margin-bottom: 0.3rem;
        }
        
        .vitalscan-subtitle {
            font-family: 'Inter', sans-serif;
            color: #94a3b8;
            font-size: 1.1rem;
            margin-bottom: 2rem;
        }
        
        /* Upload area styling */
        .upload-zone {
            background: rgba(0, 212, 170, 0.05);
            border: 2px dashed rgba(0, 212, 170, 0.3);
            border-radius: 20px;
            padding: 2rem;
            text-align: center;
            transition: all 0.3s ease;
        }
        
        .upload-zone:hover {
            border-color: rgba(0, 212, 170, 0.6);
            background: rgba(0, 212, 170, 0.1);
        }
        
        /* Action buttons */
        .stButton > button {
            background: linear-gradient(135deg, #00d4aa 0%, #00b4d8 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            font-family: 'Inter', sans-serif;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(0, 212, 170, 0.3);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 212, 170, 0.4);
        }
        
        /* Results card */
        .results-card {
            background: rgba(15, 23, 42, 0.95);
            border: 1px solid rgba(0, 212, 170, 0.3);
            border-radius: 16px;
            padding: 2rem;
            margin-top: 1.5rem;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        }
        
        .results-card p {
            color: #f1f5f9 !important;
            font-size: 1rem;
            line-height: 1.8;
        }
        
        .results-card strong, .results-card b {
            color: #00d4aa !important;
        }
        
        .results-header {
            font-family: 'Space Grotesk', sans-serif;
            color: #00d4aa;
            font-size: 1.3rem;
            font-weight: 600;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        /* File uploader styling */
        [data-testid="stFileUploader"] {
            background: rgba(0, 212, 170, 0.05);
            border: 1px solid rgba(0, 212, 170, 0.2);
            border-radius: 16px;
            padding: 1rem;
        }
        
        /* Camera button */
        .camera-btn {
            background: rgba(0, 180, 216, 0.1);
            border: 1px solid rgba(0, 180, 216, 0.3);
            border-radius: 12px;
            padding: 0.5rem 1rem;
        }
        
        /* Spinner text */
        .stSpinner > div {
            color: #00d4aa;
        }
        
        /* Global text color fix */
        .stMarkdown, .stMarkdown p, .stMarkdown li, .stMarkdown span {
            color: #f1f5f9 !important;
        }
        
        /* Headers in results */
        .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
            color: #00d4aa !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # Header
    st.markdown('<div class="vitalscan-header">🔬 VitalScan</div>', unsafe_allow_html=True)
    st.markdown('<div class="vitalscan-subtitle">AI-Powered Nutrition Analysis • Instant Calorie Insights</div>', unsafe_allow_html=True)

    # Initialize session states for camera and response if not already initialized
    if 'response' not in st.session_state:
        st.session_state.response = None
    if 'show_camera' not in st.session_state:
        st.session_state.show_camera = False

    # Create columns for better layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # File uploader for uploaded images
        uploaded_file = st.file_uploader("📸 Drop your food image here", type=["jpg", "jpeg", "png"])
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        # Button to toggle the camera input visibility
        if st.button("📷 Use Camera"):
            st.session_state.show_camera = not st.session_state.show_camera

    image = None
    # Display the camera input only if show_camera flag is True
    camera_file = st.camera_input("Capture an image with your camera") if st.session_state.show_camera else None

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="📷 Your Food Image", use_container_width=True)
    elif camera_file is not None:
        image = Image.open(camera_file)
        st.image(image, caption="📷 Captured Image", use_container_width=True)

    submit = st.button("⚡ Analyze Nutrition")

    # Process the image and generate the response
    if submit and (uploaded_file or camera_file):
        st.session_state.response = ""
        
        st.markdown('<div class="results-header">📊 Analysis Results</div>', unsafe_allow_html=True)
        
        # Show loading animation while waiting for API response
        with st.spinner('� VitalScan is analyzing your meal...'):
            response_generator = get_gemini_response(prompt, uploaded_file if uploaded_file else camera_file)
            
            response_container = st.empty()
            response_text = ""
            
            for chunk in response_generator:
                response_text += chunk
                response_container.markdown(f"""
                <div class="results-card">
                    <p style='white-space: pre-wrap; color: #e2e8f0; font-family: Inter, sans-serif; line-height: 1.7;'>{response_text}</p>
                </div>
                """, unsafe_allow_html=True)
        
        # Store the complete response in session state
        st.session_state.response = response_text
    
    # Display stored response if it exists and wasn't just generated
    elif st.session_state.response:
        st.markdown('<div class="results-header">📊 Analysis Results</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="results-card">
            <p style='white-space: pre-wrap; color: #e2e8f0; font-family: Inter, sans-serif; line-height: 1.7;'>{st.session_state.response}</p>
        </div>
        """, unsafe_allow_html=True)

    # Function to generate speech from text using OpenAI TTS
    def text_to_speech(text):
        response = client.audio.speech.create(
            model="tts-1",  # or "tts-1-hd" for higher quality
            voice="alloy",  # Options: alloy, echo, fable, onyx, nova, shimmer
            input=text
        )
        audio_file = BytesIO()
        # Write the audio content to BytesIO
        for chunk in response.iter_bytes():
            audio_file.write(chunk)
        audio_file.seek(0)
        return audio_file

    # Only show the 'Play Nutrition Analysis as Speech' button if a response is available
    if st.session_state.response:
        # Cache audio in session state to avoid regenerating
        if 'audio_cached' not in st.session_state:
            st.session_state.audio_cached = None
            st.session_state.audio_text = None
        
        # Add a button to generate speech
        if st.button("🔊 Listen to Analysis"):
            # Only regenerate if text has changed
            if st.session_state.audio_text != st.session_state.response:
                with st.spinner('🎙️ Generating speech...'):
                    st.session_state.audio_cached = text_to_speech(st.session_state.response)
                    st.session_state.audio_text = st.session_state.response
            # Play the cached audio
            if st.session_state.audio_cached:
                st.session_state.audio_cached.seek(0)  # Reset audio position
                audio_bytes = st.session_state.audio_cached.read()
                audio_b64 = base64.b64encode(audio_bytes).decode()
                st.audio(f"data:audio/mp3;base64,{audio_b64}", format="audio/mp3")
if __name__ == "__main__":
    main()