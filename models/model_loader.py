"""
Model loading and management utilities
"""
import os
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model
import streamlit as st
from config.settings import MODEL_PATH, IMG_HEIGHT, IMG_WIDTH

@st.cache_resource
def load_model_stable():
    """
    Load model with multiple fallback strategies
    
    Returns:
        tuple: (model, model_type) where model_type indicates which model was loaded
    """
    print("🔄 Starting model loading process...")
    
    # Strategy 1: Try to load the trained model
    if os.path.exists(MODEL_PATH):
        try:
            print(f"📁 Found model file: {MODEL_PATH}")
            model = keras.models.load_model(MODEL_PATH, compile=False)
            print("✅ Successfully loaded trained model")
            
            # Verify model structure
            if hasattr(model, 'predict'):
                test_input = tf.random.normal((1, IMG_HEIGHT, IMG_WIDTH, 3))
                _ = model.predict(test_input, verbose=0)
                print("✅ Model prediction test successful")
                return model, "trained_model"
            else:
                print("❌ Model doesn't have predict method")
                
        except Exception as e:
            print(f"❌ Error loading trained model: {e}")
            if "preprocess_input" in str(e):
                print("🔍 Lambda layer serialization issue detected")
    else:
        print(f"❌ Model file not found: {MODEL_PATH}")
    
    # Strategy 2: Create functional model with ResNet50 base
    try:
        print("🔄 Creating functional fallback model...")
        
        # Create base model
        base_model = ResNet50(
            weights='imagenet',
            include_top=False,
            input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)
        )
        
        # Add custom classification head
        x = base_model.output
        x = GlobalAveragePooling2D()(x)
        x = Dense(512, activation='relu', name='custom_dense_1')(x)
        x = Dense(256, activation='relu', name='custom_dense_2')(x)
        predictions = Dense(131, activation='softmax', name='predictions')(x)
        
        # Create final model
        model = Model(inputs=base_model.input, outputs=predictions)
        
        # Compile model
        model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        print("✅ Functional fallback model created successfully")
        print(f"📊 Model has {model.count_params():,} parameters")
        
        return model, "functional_fallback"
        
    except Exception as e:
        print(f"❌ Error creating functional model: {e}")
    
    # Strategy 3: Simple sequential model
    try:
        print("🔄 Creating simple sequential model...")
        
        model = keras.Sequential([
            ResNet50(
                weights='imagenet',
                include_top=False,
                input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)
            ),
            GlobalAveragePooling2D(),
            Dense(512, activation='relu'),
            Dense(131, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        print("✅ Sequential fallback model created")
        return model, "sequential_fallback"
        
    except Exception as e:
        print(f"❌ Error creating sequential model: {e}")
    
    print("❌ All model loading strategies failed")
    return None, "failed"

def get_model_info(model, model_type):
    """
    Get information about the loaded model
    
    Args:
        model: The loaded model
        model_type: Type of model loaded
        
    Returns:
        dict: Model information
    """
    if model is None:
        return {"status": "failed", "message": "No model loaded"}
    
    try:
        param_count = model.count_params()
        input_shape = model.input_shape
        output_shape = model.output_shape
        
        info = {
            "status": "success",
            "type": model_type,
            "parameters": f"{param_count:,}",
            "input_shape": input_shape,
            "output_shape": output_shape,
            "layers": len(model.layers)
        }
        
        if model_type == "trained_model":
            info["message"] = "✅ Using trained model with custom weights"
        elif model_type == "functional_fallback":
            info["message"] = "⚠️ Using ResNet50 with ImageNet weights (fallback)"
        elif model_type == "sequential_fallback":
            info["message"] = "⚠️ Using simple sequential model (fallback)"
        
        return info
        
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error getting model info: {str(e)}"
        }