"""
Image processing utilities for food recognition
"""
import numpy as np
from PIL import Image
from tensorflow.keras.applications.resnet50 import preprocess_input
from config.settings import IMG_HEIGHT, IMG_WIDTH

def preprocess_image_stable(image):
    """
    Stable image preprocessing function
    
    Args:
        image: PIL Image object
        
    Returns:
        Preprocessed image array ready for prediction
    """
    try:
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize image
        image = image.resize((IMG_WIDTH, IMG_HEIGHT))
        
        # Convert to array
        img_array = np.array(image)
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        # Preprocess for ResNet50
        img_array = preprocess_input(img_array)
        
        return img_array
        
    except Exception as e:
        print(f"Error in image preprocessing: {e}")
        # Fallback: simple normalization
        if image.mode != 'RGB':
            image = image.convert('RGB')
        image = image.resize((IMG_WIDTH, IMG_HEIGHT))
        img_array = np.array(image)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array.astype('float32') / 255.0
        return img_array

def validate_image(uploaded_file):
    """
    Validate uploaded image file
    
    Args:
        uploaded_file: Streamlit uploaded file object
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if uploaded_file is None:
        return False, "No file uploaded"
    
    # Check file extension
    file_extension = uploaded_file.name.split('.')[-1].lower()
    from config.settings import ALLOWED_EXTENSIONS
    
    if file_extension not in ALLOWED_EXTENSIONS:
        return False, f"File type {file_extension} not supported. Use: {', '.join(ALLOWED_EXTENSIONS)}"
    
    # Check file size (in MB)
    file_size_mb = uploaded_file.size / (1024 * 1024)
    from config.settings import MAX_FILE_SIZE
    
    if file_size_mb > MAX_FILE_SIZE:
        return False, f"File too large ({file_size_mb:.1f}MB). Max size: {MAX_FILE_SIZE}MB"
    
    try:
        # Try to open image
        image = Image.open(uploaded_file)
        return True, "Valid image"
    except Exception as e:
        return False, f"Invalid image file: {str(e)}"