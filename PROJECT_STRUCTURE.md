# nutreto.ai - AI-Powered Nutrition Platform

```
nutreto.ai/
├── final_app_updated.py    # Main application entry point
├── apps/                   # Application modules
│   ├── CalMate.py         # VitalScan - AI nutrition analysis module
│   └── dishify.py         # ChefGenius - AI recipe generation module
├── assets/                 # Static assets (images, logos)
│   ├── CalMate-bg.png     # VitalScan assets
│   ├── chef.png           # ChefGenius assets
│   └── *.png, *.jpeg      # Other image assets
├── images/                 # Image resources
│   └── testing/           # Test images for the application
├── docs/                   # Documentation
│   └── README.md          # Project documentation
├── legacy/                 # Old/unused files (kept for reference)
├── requirements.txt        # Python dependencies
└── .env                   # Environment variables (create this)
```

## Modules:
- **🔬 VitalScan** (`apps/CalMate.py`): AI-powered calorie & nutrition analysis from food images
- **👨‍🍳 ChefGenius** (`apps/dishify.py`): AI recipe generation & culinary intelligence

## Features:
- Modern dark theme UI with gradient accents
- Real-time streaming AI responses
- Text-to-speech for hands-free cooking
- Image upload and camera capture support

## Setup:
1. Create a `.env` file with your `OPENAI_API_KEY`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run final_app_updated.py`