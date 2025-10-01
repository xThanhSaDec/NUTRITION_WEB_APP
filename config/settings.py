"""
Configuration settings for the Food Recognition App
"""
import os
from pathlib import Path

# App settings
APP_TITLE = "AI Food Recognition"
APP_DESCRIPTION = "Recognize food and analyze nutrition using artificial intelligence"
APP_VERSION = "2.0"

# Model settings
MODEL_PATH = "best_model_phase2.keras"
IMG_HEIGHT = 224
IMG_WIDTH = 224
BATCH_SIZE = 32

# File upload settings
ALLOWED_EXTENSIONS = ["jpg", "jpeg", "png"]
MAX_FILE_SIZE = 200  # MB

# UI settings
CONFIDENCE_THRESHOLDS = {
    "high": 0.7,
    "medium": 0.4,
    "low": 0.0
}

# Colors for UI
COLORS = {
    "primary": "#4CAF50",
    "secondary": "#2196F3",
    "warning": "#FF9800",
    "error": "#F44336",
    "success": "#4CAF50",
    "info": "#00BCD4"
}

# Gradients
GRADIENTS = {
    "header": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
    "upload": "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
    "success": "linear-gradient(135deg, #4CAF50, #45a049)",
    "warning": "linear-gradient(135deg, #ff9f43, #ffa726)",
    "error": "linear-gradient(135deg, #ff6b6b, #ee5a52)",
    "footer": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"
}

# Nutrition colors
NUTRITION_COLORS = {
    "calories": "#FF6B35",
    "protein": "#4ECDC4", 
    "fat": "#45B7D1",
    "carbs": "#96CEB4",
    "fiber": "#FFEAA7"
}

# Vietnamese food keywords for classification
VIETNAMESE_FOOD_KEYWORDS = [
    'banh', 'bun', 'pho', 'com', 'goi', 'hu', 'mi', 
    'nem', 'xoi', 'ca', 'canh', 'cao', 'chao'
]

# Project paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"