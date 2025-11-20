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
    # Display logo
    logo = Image.open("chef.png")
    st.image(logo, width=100)
    
    st.header("Dishify - Your Personal Chef, One Chat Away!")
    
    # Input for text prompt
    user_input = st.text_input("Enter dish or ingredient query here:", key="user_input")
    
    # File uploader
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    
    # Display uploaded image
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)
    
    # Submit button
    submit = st.button("Generate Recipe")
    
    if submit:
        st.session_state["response"] = ""
        
        if not uploaded_file and not user_input:
            st.warning("Please provide either an image or a text query.")
            return
        
        # Show loading spinner while connecting to API
        with st.spinner('👨‍🍳 Your personal chef is preparing the recipe... This may take a moment!'):
            response_generator = get_gemini_response(
                user_input if user_input else "Provide a detailed recipe for this dish.", 
                uploaded_file
            )
            
            response_container = st.empty()
            response_text = ""
            
            for chunk in response_generator:
                response_text += chunk
                response_container.markdown(f"<p style='white-space: pre-wrap;'>{response_text}</p>", unsafe_allow_html=True)
        
        # Store the generated response
        st.session_state["response"] = response_text

    # Display stored response
    if st.session_state["response"]:
        st.markdown(f"<p style='font-size:18px; white-space: pre-wrap;'>{st.session_state['response']}</p>", unsafe_allow_html=True)

    # Play DIY button for TTS
    if st.session_state["response"]:
        # Cache audio to avoid regenerating
        if 'audio_text' not in st.session_state:
            st.session_state["audio_text"] = None
            
        if st.button("🎤 Play The DIY"):
            # Only regenerate audio if text has changed
            if st.session_state["audio_text"] != st.session_state["response"]:
                with st.spinner('🎙️ Generating speech...'):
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

    # Display highlighted text during TTS
    if st.session_state["highlighted_text"]:
        st.markdown(st.session_state["highlighted_text"], unsafe_allow_html=True)

    # Background styling
    page_bg_gradient_with_image = '''
    <style>
    [data-testid="stAppViewContainer"] {
        background-image: url('https://img.freepik.com/premium-photo/fresh-fruits-vegetables-grey-background-healthy-eating-concept-flat-lay-copy-space_1101366-601.jpg?semt=ais_hybrid'), linear-gradient(270deg, #a8e063, #f76b1c, #a8e063);
        background-size: cover, 800% 800%;
        background-position: center, 0% 50%;
        animation: moveGradient 12s ease infinite;
    }
    @keyframes moveGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    [data-testid="stAppViewContainer"] div {
        background-color: transparent !important;
    }
    </style>
    '''
    st.markdown(page_bg_gradient_with_image, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
