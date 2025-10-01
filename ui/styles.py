"""
CSS styles and UI styling utilities
"""
from config.settings import GRADIENTS, COLORS, NUTRITION_COLORS

def get_main_css():
    """
    Get main CSS styles for the application
    
    Returns:
        str: CSS styles
    """
    return f"""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Reset and base styles */
    .stApp {{
        font-family: 'Inter', sans-serif;
        # background: linear-gradient(135deg, #f5f7fa 0%, ##538194 100%);
        background: #76818a;
        background: linear-gradient(90deg,rgba(118, 129, 138, 1) 0%, rgba(99, 207, 142, 1) 82%, rgba(237, 221, 83, 1) 100%);
        min-height: 100vh;
    }}
    
    /* Hide Streamlit branding */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Complete Sidebar Background Override */
    .css-1d391kg, .css-1aumxhk, .stSidebar {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }}
    
    /* Sidebar container */
    .stSidebar > div:first-child {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
        border-right: 2px solid rgba(255, 255, 255, 0.2) !important;
    }}
    
    /* All sidebar elements */
    .stSidebar .block-container {{
        background: transparent !important;
    }}
    
    /* Sidebar content wrapper */
    .css-1lcbmhc, .css-1d391kg, .css-1y4p8pa {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }}
    
    /* Make sidebar text white for contrast */
    .stSidebar * {{
        color: white !important;
    }}
    
    /* Sidebar markdown text */
    .stSidebar .stMarkdown {{
        color: white !important;
    }}
    
    /* Force background on all sidebar divs */
    .stSidebar div[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }}
    
    /* Alternative approach - target by data attributes */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }}
    
    section[data-testid="stSidebar"] > div {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }}
    
    /* Streamlit sidebar specific classes */
    .css-1y4p8pa {{
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }}
    
    /* Custom app header */
    .app-header {{
        background: {GRADIENTS['header']};
        color: white;
        padding: 3rem 2rem;
        border-radius: 25px;
        text-align: center;
        margin: 1rem 0 2rem 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        backdrop-filter: blur(10px);
    }}
    
    .app-header h1 {{
        margin: 0;
        font-size: 3rem;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }}
    
    .app-header p {{
        margin: 0.8rem 0 0 0;
        font-size: 1.2rem;
        opacity: 0.9;
        font-weight: 400;
    }}
    

    
    
    /* Upload section */
    .upload-section {{
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }}
 
    /* File uploader styling */
    .stFileUploader > div > div > div > div {{
        background: {GRADIENTS['upload']};
        border: none;
        border-radius: 15px;
        color: white;
        text-align: center;
        padding: 2rem;
    }}
    
    /* Buttons */
    .stButton > button {{
        background: {GRADIENTS['header']};
        color: white;
        border: none;
        border-radius: 15px;
        padding: 0.8rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.25);
    }}
    
    /* Results section */
    .result-card {{
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }}
    
    /* Metric cards */
    .metric-card {{
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.2s ease;
    }}
    
    .metric-card:hover {{
        transform: translateY(-5px);
    }}
    
    /* Responsive design */
    @media (max-width: 768px) {{
        .app-header {{
            padding: 2rem 1rem;
        }}
        
        .app-header h1 {{
            font-size: 2rem;
        }}
        
        .app-header p {{
            font-size: 1rem;
        }}
        
        .upload-section {{
            padding: 1rem;
        }}
        
        .result-card {{
            padding: 1rem;
        }}
    }}
    
    /* Progress bars */
    .stProgress > div > div > div > div {{
        background: {GRADIENTS['header']};
        border-radius: 10px;
    }}
    
    /* Info boxes */
    .info-box {{
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid {COLORS['info']};
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }}
    
    /* Success/Error/Warning styling */
    .stSuccess {{
        background: linear-gradient(135deg, {COLORS['success']}, {COLORS['success']}dd);
        color: white;
        border-radius: 15px;
        padding: 1rem;
        border: none;
    }}
    
    .stError {{
        background: linear-gradient(135deg, {COLORS['error']}, {COLORS['error']}dd);
        color: white;
        border-radius: 15px;
        padding: 1rem;
        border: none;
    }}
    
    .stWarning {{
        background: linear-gradient(135deg, {COLORS['warning']}, {COLORS['warning']}dd);
        color: white;
        border-radius: 15px;
        padding: 1rem;
        border: none;
    }}
    
    /* Sticky Tab styling */
    .stTabs {{
        position: sticky !important;
        top: 0 !important;
        z-index: 999 !important;
        background: rgba(255, 255, 255, 0.95) !important;
        backdrop-filter: blur(10px) !important;
        border-bottom: 2px solid rgba(0, 0, 0, 0.1) !important;
        margin: 0 !important;
        padding: 0 !important;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1) !important;
    }}
    
    .stTabs [data-baseweb="tab-list"] {{
        gap: 1rem !important;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        padding: 1rem 2rem !important;
        border-radius: 0 !important;
        margin: 0 !important;
        justify-content: center !important;
    }}
    
    .stTabs [data-baseweb="tab"] {{
        color: white !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        padding: 0.8rem 2rem !important;
        border-radius: 25px !important;
        border: 2px solid transparent !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1) !important;
    }}
    
    .stTabs [data-baseweb="tab"]:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15) !important;
    }}
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {{
        background: rgba(255, 255, 255, 0.25) !important;
        border: 2px solid rgba(255, 255, 255, 0.4) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 15px rgba(255, 255, 255, 0.2) !important;
    }}
    
    /* Tab content styling */
    .stTabs [data-baseweb="tab-panel"] {{
        padding-top: 1rem !important;
    }}
    </style>
    """

def get_nutrition_card_style(nutrition_type):
    """
    Get CSS style for nutrition cards
    
    Args:
        nutrition_type: Type of nutrition (calories, protein, etc.)
        
    Returns:
        str: CSS color for the nutrition type
    """
    return NUTRITION_COLORS.get(nutrition_type, COLORS['primary'])

def get_confidence_gradient(confidence_level):
    """
    Get gradient style based on confidence level
    
    Args:
        confidence_level: Confidence level (high, medium, low)
        
    Returns:
        str: CSS gradient
    """
    if confidence_level == "high":
        return GRADIENTS['success']
    elif confidence_level == "medium":
        return GRADIENTS['warning']
    else:
        return GRADIENTS['error']

def get_sidebar_custom_css():
    """
    Additional CSS specifically for sidebar styling
    """
    return """
    <style>
    /* AGGRESSIVE SIDEBAR STYLING - Apply to all possible sidebar selectors */
    .stSidebar,
    .css-1d391kg,
    .css-1aumxhk,
    .css-1y4p8pa,
    .css-1lcbmhc,
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] > div,
    section[data-testid="stSidebar"] > div > div,
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 50%, #667eea 100%) !important;
    }
    
    /* Force background on everything inside sidebar */
    .stSidebar * {
        background-color: transparent !important;
        color: white !important;
    }
    
    /* Alternative: Use a solid color if gradient doesn't work */
    /*
    .stSidebar,
    section[data-testid="stSidebar"] {
        background: #667eea !important;
    }
    */
    </style>
    """