"""
UI components for the Food Recognition App
"""
import streamlit as st
from PIL import Image

from config.settings import GRADIENTS, NUTRITION_COLORS
from models.predictor import get_confidence_level, classify_cuisine_type
from models.model_loader import load_model_stable
from models.predictor import predict_food_stable
from utils.image_processing import preprocess_image_stable
from st_on_hover_tabs import on_hover_tabs
from ui.about_team import render_about_us_page,render_about_project_page
import streamlit as st

def render_header():
    """Render the application header with navigation tabs"""
    
    
    # st.set_page_config(layout="wide")
    
    # st.header("Custom tab component for on-hover navigation bar")
    # st.markdown('<style>' + open('./ui/styles.py').read() + '</style>', unsafe_allow_html=True)
    
    
    with st.sidebar:
        tabs = on_hover_tabs(tabName=['Food Recognition', 'About Us'], 
                             iconName=['dashboard', 'info'], default_choice=0,
                             styles = {'navtab': {
                                                'background': 'linear-gradient(180deg, #667eea 100%, #764ba2 00%)',
                                                'color': "#FFFFFF",
                                                'font-size': '18px',
                                                'transition': '.3s',
                                                'white-space': 'nowrap',
                                                'text-transform': 'uppercase'},
                                    'tabStyle': {':hover :hover': {'color': 'red',
                                                                    'cursor': 'pointer'}},
                                    'tabStyle' : {'list-style-type': 'none',
                                                    'margin-bottom': '30px',
                                                    'padding-left': '30px'},
                                    'iconStyle':{'position':'fixed',
                                                    'left':'7.5px',
                                                    'text-align': 'left'},
                                    
                                    },
                            key="1")
    
    st.markdown("""
    <style>
    /* FORCE SIDEBAR BACKGROUND CHANGE */
    .stSidebar {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }
    
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }
    
    section[data-testid="stSidebar"] > div {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }
    
    /* All CSS classes that might control sidebar */
    .css-1d391kg, .css-1aumxhk, .css-1y4p8pa, .css-1lcbmhc {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }
    
    /* Make text white for visibility */
    .stSidebar * {
        color: white !important;
    }
    </style>
    
    <script>
    setTimeout(function() {
        const sidebar = document.querySelector('section[data-testid="stSidebar"]');
        if (sidebar) {
            sidebar.style.background = 'linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%)';
            const sidebarDivs = sidebar.querySelectorAll('div');
            sidebarDivs.forEach(div => {
                div.style.background = 'linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%)';
            });
        }
    }, 100);
    </script>
    """, unsafe_allow_html=True)
   
    if tabs =='Food Recognition':
        # st.title("🤖 AI Food Recognition System")
        render_about_project_page()
        return "food_recognition"
        
    elif tabs == 'About Us':
        render_about_us_page()
        return "about_us"
    
    return None
        
    

def render_upload_section_with_button(model, model_type):
    """Render upload section with analyze button"""
    col_upload, col_button = st.columns([2, 1])
    
    with col_upload:
        st.subheader("📸 Upload Food Image")
        uploaded_file = st.file_uploader(
            "",
            type=["jpg", "jpeg", "png"],
            help="Supported: JPG, PNG, JPEG • Max size: 200MB",
            label_visibility="collapsed"
        )
        
        if uploaded_file is None:
            st.markdown("""
            <div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                        border-radius: 15px; color: white; margin: 1rem 0;">
                <h3 style="margin: 0;">📸 Select Food Image</h3>
                <p style="margin: 0.5rem 0 0 0;">Drag & drop or click to select file</p>
                <p style="margin: 0.3rem 0 0 0; font-size: 0.9rem; opacity: 0.9;">
                    💡 Tip: Clearer images give better results!
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
    
    with col_button:
        if uploaded_file is not None:
            st.subheader("")  # Empty space for alignment
            if st.button("🔍 Analyze Food", type="primary", use_container_width=True, key="analyze_button_component"):
                with st.spinner("Analyzing food image..."):
                    try:
                        # Import here to avoid circular imports
                        from utils.image_processing import preprocess_image_stable
                        from models.predictor import predict_food_stable
                        from PIL import Image
                        
                        # Process image
                        image = Image.open(uploaded_file)
                        processed_image = preprocess_image_stable(image)
                        
                        # Make prediction
                        result = predict_food_stable(model, processed_image, model_type)
                        
                        # Display results
                        render_results(result)
                        
                    except Exception as e:
                        st.error(f"❌ Error during analysis: {str(e)}")
    
    return uploaded_file


def render_results(result):
    """
    Render prediction results with beautiful design
    
    Args:
        result: Prediction result dictionary
    """
    if "error" in result:
        render_error_message(result['error'])
        return
    
    if not result.get("success"):
        render_error_message("Analysis failed. Please try again with another image")
        return
    
    # Performance note
    if result.get("performance_note"):
        render_warning_message(result['performance_note'])
    
    # Main result
    render_main_result(result)
    
    # Nutrition information
    if result.get('nutrition'):
        render_nutrition_info(result['nutrition'])
    
    # Top predictions
    if result.get('top_3_predictions') and len(result['top_3_predictions']) > 1:
        render_top_predictions(result['top_3_predictions'])
    
    # Food category
    render_food_category(result.get('class_name', ''))

def render_error_message(error_msg):
    """Render error message"""
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #ff6b6b, #ee5a52); color: white; 
                padding: 1.5rem; border-radius: 15px; text-align: center; margin: 1rem 0;">
        <h3 style="margin: 0; font-size: 1.3rem;">❌ Analysis Error</h3>
        <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">{error_msg}</p>
    </div>
    """, unsafe_allow_html=True)

def render_warning_message(warning_msg):
    """Render warning message"""
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #ffd93d, #ff9f43); color: white; 
                padding: 1rem; border-radius: 12px; text-align: center; margin: 1rem 0;">
        <span style="font-size: 1rem;">⚠️ {warning_msg}</span>
    </div>
    """, unsafe_allow_html=True)

def render_main_result(result):
    """Render main prediction result"""
    confidence_pct = result['confidence'] * 100
    confidence_info = get_confidence_level(result['confidence'])
    
    gradient = GRADIENTS.get(confidence_info['color'], GRADIENTS['success'])
    
    st.markdown(f"""
    <div style="background: {gradient}; color: white; padding: 2rem; 
                border-radius: 20px; text-align: center; margin: 1.5rem 0; box-shadow: 0 8px 25px rgba(0,0,0,0.15);">
        <h1 style="margin: 0; font-size: 2rem; font-weight: bold;">🍽️ {result['food_name']}</h1>
        <div style="margin: 1rem 0; background: rgba(255,255,255,0.2); 
                    padding: 0.8rem; border-radius: 15px; backdrop-filter: blur(10px);">
            <h3 style="margin: 0; font-size: 1.1rem;">{confidence_info['icon']} {confidence_info['description']}</h3>
            <div style="background: rgba(255,255,255,0.3); border-radius: 25px; height: 8px; margin: 0.8rem 0;">
                <div style="background: white; height: 8px; border-radius: 25px; width: {confidence_pct}%; 
                            transition: width 0.5s ease;"></div>
            </div>
            <p style="margin: 0; font-size: 1.2rem; font-weight: bold;">{confidence_pct:.1f}%</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_nutrition_info(nutrition):
    """Render nutrition information as horizontal bar charts"""
    st.markdown("""
    <div style="margin: 1 rem 0;">
        <h2 style="text-align: center; color: #2E8B57; margin-bottom: 1.5rem; 
                   font-size: 1.8rem;">🥗 Nutrition Information</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Nutrition metrics with reference values for percentage calculation
    metrics = [
        ("🔥", "Calories", nutrition.get('calories', 0), "", "calories", 2000),  # Daily reference: 2000 calories
        ("🥩", "Protein", nutrition.get('protein', 0), "g", "protein", 50),     # Daily reference: 50g
        ("🧈", "Fat", nutrition.get('fat', 0), "g", "fat", 65),                 # Daily reference: 65g
        ("🍞", "Carbs", nutrition.get('carbs', 0), "g", "carbs", 300),          # Daily reference: 300g
        ("🌾", "Fiber", nutrition.get('fiber', 0), "g", "fiber", 25)            # Daily reference: 25g
    ]
    
  
    
    for i, (icon, label, value, unit, color_key, daily_ref) in enumerate(metrics):
        color = NUTRITION_COLORS[color_key]
        
        # Calculate percentage of daily reference value (max 100%)
        percentage = min((value / daily_ref) * 100, 100) if daily_ref > 0 else 0
        
        st.markdown(f"""
        <div style="margin: {'0.5rem 0' if i == 0 else '1rem 0'};">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.8rem;">
                <div style="display: flex; align-items: center; gap: 1rem;">
                    <div style="background: {color}20; padding: 0.5rem; border-radius: 12px; 
                               display: flex; align-items: center; justify-content: center; min-width: 50px;">
                        <span style="font-size: 1.6rem;">{icon}</span>
                    </div>
                    <span style="font-size: 1.2rem; font-weight: 700; color: #2c3e50;">{label}</span>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 1.4rem; font-weight: bold; color: {color}; margin-bottom: 0.2rem;">
                        {value}{unit}
                    </div>
                    <div style="font-size: 0.9rem; color: #7f8c8d;">
                        {percentage:.1f}% of daily needs
                    </div>
                </div>
            </div>
            <div style="background: #e9ecef; border-radius: 20px; height: 20px; overflow: hidden; position: relative;">
                <div style="background: linear-gradient(135deg, {color}, {color}aa); 
                           height: 100%; width: {percentage}%; border-radius: 20px;
                           transition: width 1s ease-out; position: relative;
                           box-shadow: inset 0 2px 4px rgba(0,0,0,0.1);">
                    <div style="position: absolute; top: 0; left: 0; right: 0; bottom: 0;
                               background: linear-gradient(90deg, transparent 0%, rgba(255,255,255,0.4) 50%, transparent 100%);
                               animation: shimmer 2.5s infinite;"></div>
                </div>
                <div style="position: absolute; right: 8px; top: 50%; transform: translateY(-50%);
                           font-size: 0.75rem; color: #6c757d; font-weight: 600;">
                    Needs: {daily_ref}{unit}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Add animation CSS
    st.markdown("""
    <style>
    @keyframes shimmer {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    /* Responsive adjustments for bar charts */
    @media (max-width: 768px) {
        .nutrition-bar-container {
            padding: 1rem !important;
        }
        .nutrition-bar-header {
            flex-direction: column !important;
            align-items: flex-start !important;
            gap: 0.3rem !important;
        }
        .nutrition-bar-value {
            align-self: flex-end !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)

def render_top_predictions(top_predictions):
    """Render top 3 predictions"""
    st.markdown("""
    <h3 style="text-align: center; color: #2E8B57; margin: 2rem 0 1rem 0; 
               font-size: 1.5rem;">🏆 Top 3 Predictions</h3>
    """, unsafe_allow_html=True)
    
    medal_colors = ["#FFD700", "#C0C0C0", "#CD7F32"]  # Gold, Silver, Bronze
    medal_icons = ["🥇", "🥈", "🥉"]
    
    for i, pred in enumerate(top_predictions[:3]):
        confidence_pct = pred["confidence"] * 100
        if confidence_pct > 1:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, {medal_colors[i]}, {medal_colors[i]}aa); 
                        color: white; padding: 1rem; border-radius: 12px; margin: 0.5rem 0;
                        box-shadow: 0 4px 12px rgba(0,0,0,0.15);">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="display: flex; align-items: center; gap: 0.8rem;">
                        <span style="font-size: 1.5rem;">{medal_icons[i]}</span>
                        <span style="font-size: 1.1rem; font-weight: bold;">{pred['name']}</span>
                    </div>
                    <span style="font-size: 1.1rem; font-weight: bold;">{confidence_pct:.1f}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

def render_food_category(class_name):
    """Render food category information"""
    cuisine_info = classify_cuisine_type(class_name)
    
    if cuisine_info['type'] == 'vietnamese':
        gradient = "linear-gradient(135deg, #FF6B6B, #4ECDC4)"
    else:
        gradient = "linear-gradient(135deg, #4ECDC4, #44A08D)"
    
    st.markdown(f"""
    <div style="background: {gradient}; color: white; padding: 1.5rem; 
                border-radius: 15px; text-align: center; margin: 2rem 0;
                box-shadow: 0 6px 20px rgba(0,0,0,0.15);">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">{cuisine_info['icon']}</div>
        <h3 style="margin: 0; font-size: 1.3rem;">{cuisine_info['name']}</h3>
        <p style="margin: 0.5rem 0 0 0; opacity: 0.9; font-size: 0.95rem;">{cuisine_info['description']}</p>
    </div>
    """, unsafe_allow_html=True)

def render_footer():
    """Render application footer"""
    st.markdown(f"""
    <div style="margin-top: 4rem; padding: 2rem; background: {GRADIENTS['footer']}; 
                border-radius: 20px; text-align: center; color: white;">
        <h3 style="margin: 0 0 1rem 0; font-size: 1.5rem;">🤖 AI Food Recognition System</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); 
                    gap: 1.5rem; margin: 1.5rem 0;">
            <div>
                <h4 style="margin: 0 0 0.5rem 0; color: #FFD700;">📊 Statistics</h4>
                <p style="margin: 0; opacity: 0.9;">131 food types</p>
                <p style="margin: 0; opacity: 0.9;">30+ Vietnamese dishes</p>
                <p style="margin: 0; opacity: 0.9;">101 international dishes</p>
            </div>
            <div>
                <h4 style="margin: 0 0 0.5rem 0; color: #FFD700;">🔬 Technology</h4>
                <p style="margin: 0; opacity: 0.9;">ResNet50 Deep Learning</p>
                <p style="margin: 0; opacity: 0.9;">TensorFlow & Keras</p>
                <p style="margin: 0; opacity: 0.9;">Streamlit Framework</p>
            </div>
            <div>
                <h4 style="margin: 0 0 0.5rem 0; color: #FFD700;">📱 Features</h4>
                <p style="margin: 0; opacity: 0.9;">Responsive Design</p>
                <p style="margin: 0; opacity: 0.9;">Nutrition analysis</p>
                <p style="margin: 0; opacity: 0.9;">Multi-language support</p>
            </div>
        </div>
        <div style="margin-top: 2rem; padding-top: 1.5rem; border-top: 1px solid rgba(255,255,255,0.3);">
            <p style="margin: 0; font-size: 0.9rem; opacity: 0.8;">
                💡 Tip: For best results, take clear photos and ensure food takes up most of the frame
            </p>
            <p style="margin: 0.5rem 0 0 0; font-size: 0.8rem; opacity: 0.7;">
                Made with ❤️ for food lovers | Version 2.0
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)