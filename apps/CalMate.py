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
You are an expert nutritionist. Analyze the food items from the image and calculate the total calories.
Also, provide the details of every food item with calorie intake in the following format:

1. Item 1 - No of Calories
2. Item 2 - No of Calories
3. Item 3 - No of Calories
-------
-------
The details are very important and at the end I want you to give me the sum of all the items and a total of calories of that meal.

Finally, mention whether the food is healthy or not. Also, provide the percentage split of carbohydrates, fats, fibers, sugar, and important nutrients in the diet.

If the diet is healthy, write a healthy quote and praise the user. If the diet is not healthy, educate the user with some recommendations for healthier alternatives.
"""
def main():
    # Setting up Streamlit App (Front-end Setup)
    #st.set_page_config(page_title="CalMate", page_icon="🍽️")

    # Load and display the logo in the header
    logo = Image.open("assets/CalMate-bg.png")
    st.image(logo, width=350)

    st.header("Calmate - Your Calorie Advisor App")


    # Initialize session states for camera and response if not already initialized
    if 'response' not in st.session_state:
        st.session_state.response = None
    if 'show_camera' not in st.session_state:
        st.session_state.show_camera = False

    # File uploader for uploaded images
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    image = None

    # Button to toggle the camera input visibility
    if st.button("Open Camera"):
        st.session_state.show_camera = not st.session_state.show_camera

    # Display the camera input only if show_camera flag is True
    camera_file = st.camera_input("Capture an image with your camera") if st.session_state.show_camera else None

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image.", use_container_width=True)
    elif camera_file is not None:
        image = Image.open(camera_file)
        st.image(image, caption="Captured Image.", use_container_width=True)

    submit = st.button("Tell me the Total Calories!!")

    # Process the image and generate the response
    if submit and (uploaded_file or camera_file):
        st.session_state.response = ""
        
        st.header("The Response is:")
        
        # Show loading animation while waiting for API response
        with st.spinner('🔍 Analyzing your food... Please wait while AI works its magic! 🍽️'):
            response_generator = get_gemini_response(prompt, uploaded_file if uploaded_file else camera_file)
            
            response_container = st.empty()
            response_text = ""
            
            for chunk in response_generator:
                response_text += chunk
                response_container.markdown(f"<p style='white-space: pre-wrap;'>{response_text}</p>", unsafe_allow_html=True)
        
        # Store the complete response in session state
        st.session_state.response = response_text
    
    # Display stored response if it exists and wasn't just generated
    elif st.session_state.response:
        st.header("The Response is:")
        st.markdown(f"<p style='white-space: pre-wrap;'>{st.session_state.response}</p>", unsafe_allow_html=True)

    # Background styling with gradient and image
    page_bg_gradient_with_image = '''
    <style>
    [data-testid="stAppViewContainer"] {
        background-image: url('https://img.freepik.com/premium-photo/fresh-fruits-vegetables-grey-background-healthy-eating-concept-flat-lay-copy-space_1101366-601.jpg?semt=ais_hybrid'), linear-gradient(270deg, #a8e063, #f76b1c, #a8e063);
        background-size: cover, 800% 800%;
        background-position: center, 0% 50%;
        animation: moveGradient 12s ease infinite;
    }

    /* Define the gradient animation */
    @keyframes moveGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    </style>
    '''
    page_bg_gradient_with_image = """
<style>
[data-testid="stAppViewContainer"] {
    position: relative;
    background-image: url('https://img.freepik.com/premium-photo/fresh-fruits-vegetables-grey-background-healthy-eating-concept-flat-lay-copy-space_1101366-601.jpg?semt=ais_hybrid');
    background-size: cover;
    background-position: center;
}

[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(270deg, #a8e063, #f76b1c, #a8e063);
    background-size: 400% 400%;
    z-index: -1;
    opacity: 0.7;
    animation: moveGradient 8s ease infinite;
}

/* Define the gradient animation */
@keyframes moveGradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
</style>
"""
    st.markdown(page_bg_gradient_with_image, unsafe_allow_html=True)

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
        if st.button("Play Nutrition Analysis as Speech"):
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