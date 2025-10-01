"""
AI Food Recognition App - Main Application
Clean and modular structure with separated concerns
"""
import streamlit as st
from PIL import Image

from config.settings import APP_TITLE
from models.model_loader import load_model_stable
from models.predictor import predict_food_stable
from utils.image_processing import preprocess_image_stable, validate_image
from ui.styles import get_main_css
from ui.components import (
    render_header, 
    render_upload_section_with_button, 
    render_results, 
    render_footer
)


# streamlit run app.py  
# uvicorn main:app --reload


#command about git on vscode
#.gitignore
#notepad .gitignore
#*.keras

#day git len
# git init
# git branch -M main
# git remote remove origin
# git remote add origin https://github.com/xThanhSaDec/IT_PROJECT_NUTRITION_WEB_APP.git
# git add .
# git commit -m "Initial commit without keras model"
# git push -u origin main
# git push origin main --force: Đè code local lên repo GitHub (xóa sạch remote cũ)
# git lfs install
# git add .gitattributes
# git commit -m "Enable LFS for keras models"
# git add best_model_phase2.keras
# git commit -m "Add keras model with LFS"
# git push origin main
#git status
# Remove-Item -Recurse -Force .git
# rm -r -fo .git


st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def main():
    """Main application function"""
    
    # Apply CSS styles
    st.markdown(get_main_css(), unsafe_allow_html=True)
    
    # Render header and get selected tab
    selected_tab = render_header()
    
    # Only show upload section and model loading for Food Recognition tab
    uploaded_file = None
    if selected_tab == "food_recognition":
        # Load model (cached)
        model, model_type = load_model_stable()
        
        if model is None:
            st.error("❌ Could not load any model. Please check your setup.")
            st.stop()
        
        # Render upload section
        uploaded_file = render_upload_section_with_button(model, model_type)
    
    # Process uploaded file
    if uploaded_file is not None:
        # Validate image
        is_valid, error_msg = validate_image(uploaded_file)
        
        if not is_valid:
            st.error(f"❌ {error_msg}")
            return
        
    if selected_tab == "food_recognition":
        render_footer()

if __name__ == "__main__":
    main()