"""
Prediction logic for food recognition
"""
import numpy as np
from data.food_data import NUTRITION_DATABASE, CLASS_MAPPING, get_display_name

def predict_food_stable(model, processed_image, model_type):
    """
    Make food prediction with error handling
    
    Args:
        model: Loaded model
        processed_image: Preprocessed image array
        model_type: Type of model being used
        
    Returns:
        dict: Prediction results
    """
    try:
        if model is None:
            return {"error": "Model not loaded"}
        
        # Make prediction
        predictions = model.predict(processed_image, verbose=0)
        
        if predictions is None or len(predictions) == 0:
            return {"error": "No predictions returned from model"}
        
        # Get the first prediction (batch size = 1)
        pred = predictions[0]
        
        # Get top predictions
        top_indices = np.argsort(pred)[-3:][::-1]  # Top 3 in descending order
        top_confidences = pred[top_indices]
        
        # Get class names and display names
        top_predictions = []
        for idx, confidence in zip(top_indices, top_confidences):
            class_name = CLASS_MAPPING.get(idx, f"class_{idx}")
            display_name = get_display_name(class_name)
            
            top_predictions.append({
                "class_id": int(idx),
                "class_name": class_name,
                "name": display_name,
                "confidence": float(confidence)
            })
        
        # Main prediction (highest confidence)
        main_prediction = top_predictions[0]
        class_name = main_prediction["class_name"]
        food_name = main_prediction["name"]
        confidence = main_prediction["confidence"]
        
        # Get nutrition information
        nutrition = NUTRITION_DATABASE.get(class_name, {
            "calories": 200,
            "protein": 10,
            "fat": 8,
            "carbs": 25,
            "fiber": 3
        })
        
        # Prepare result
        result = {
            "success": True,
            "food_name": food_name,
            "class_name": class_name,
            "confidence": confidence,
            "nutrition": nutrition,
            "top_3_predictions": top_predictions
        }
        
        # Add performance note for fallback models
        if model_type in ["functional_fallback", "sequential_fallback"]:
            result["performance_note"] = (
                # "Using ImageNet weights. For better accuracy, "
                # "the model needs to be retrained with food data."
            )
        
        return result
        
    except Exception as e:
        return {"error": f"Prediction failed: {str(e)}"}

def get_confidence_level(confidence):
    """
    Get confidence level description
    
    Args:
        confidence: Confidence score (0-1)
        
    Returns:
        dict: Confidence level info
    """
    from config.settings import CONFIDENCE_THRESHOLDS
    
    if confidence >= CONFIDENCE_THRESHOLDS["high"]:
        return {
            "level": "high",
            "description": "Độ tin cậy cao",
            "icon": "🎯",
            "color": "success"
        }
    elif confidence >= CONFIDENCE_THRESHOLDS["medium"]:
        return {
            "level": "medium", 
            "description": "Độ tin cậy trung bình",
            "icon": "⚠️",
            "color": "warning"
        }
    else:
        return {
            "level": "low",
            "description": "Độ tin cậy thấp", 
            "icon": "❓",
            "color": "error"
        }

def classify_cuisine_type(class_name):
    """
    Classify if food is Vietnamese or International
    
    Args:
        class_name: Food class name
        
    Returns:
        dict: Cuisine classification info
    """
    from config.settings import VIETNAMESE_FOOD_KEYWORDS
    
    class_name_lower = class_name.lower()
    
    if any(vn_word in class_name_lower for vn_word in VIETNAMESE_FOOD_KEYWORDS):
        return {
            "type": "vietnamese",
            "icon": "🇻🇳",
            "name": "Vietnamese Cuisine",
            "description": "Traditional Vietnamese dishes"
        }
    else:
        return {
            "type": "international",
            "icon": "🌍", 
            "name": "International Cuisine",
            "description": "Dishes from around the world"
        }