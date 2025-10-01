def render_about_us_page():
    """Render About Us page with team members information"""
    import streamlit as st
    
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border-radius: 20px; color: white; margin-bottom: 2rem;">
        <h1 style="margin: 0; font-size: 2.5rem;">Project plan for NutriDish: AI-based Food Recognition & Nutrition Web Application (Food-101 + Vietnamese Dishes)</h1>
        <p style="margin: 1rem 0 0 0; font-size: 1.2rem; opacity: 0.9;">
            Supervisor: Assoc. Prof. Dr. Hoang Van Dung.<br>
            <br>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Team members information
    st.markdown("""
    <div style="margin: 2rem 0;">
        <h2 style="text-align: center; color: #2E8B57; margin-bottom: 2rem;">🌟 Team Members</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Create team member cards in 3 columns
    col1, col2, col3 = st.columns(3)
    
    with col1:
        render_team_member_card(
            name="Tran Dinh Khuong",
            role="Training Model",
            student_id="23110035",
            description="...",
            avatar="👨‍💻",
            # skills=["TensorFlow", "Keras", "Python"],
            color="#667eea"
        )
        
    with col2:
        render_team_member_card(
            name="Nguyen Nhat Phat", 
            role="Dataset Scraper",
            student_id="23110053",
            description="...",
            avatar="👩‍💻",
            # skills=["Streamlit", "HTML/CSS", "JavaScript"],
            color="#f093fb"
        )
    
    with col3:
        render_team_member_card(
            name="Tran Huynh Xuan Thanh",
            role="Web App Deploy", 
            student_id="23110060",
            description="....",
            avatar="👨‍🔬",
            # skills=["Data Analysis", "Python", "Pandas"],
            color="#4ECDC4"
        )
    # Project information
    st.markdown("""
    <div style="background: #206fb0;
background: linear-gradient(90deg,rgba(32, 111, 176, 1) 0%, rgba(99, 207, 142, 1) 82%, rgba(237, 221, 83, 1) 100%); padding: 2rem; 
                border-radius: 20px; margin: 2rem 0; border: 1px solid #4ECDC4;">
        <h3 style="color: #2E8B57; text-align: center; margin-bottom: 1.5rem;">📚 Project Information</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem;">
        The Food Recognition & Nutrition Web App project aims to build a web application that uses AI to recognize dishes from images and provide corresponding nutritional information. Users can upload photos of food, and the system will identify the dish name (e.g., pho bo, pizza, sushi, etc.) and, if possible, detect the location of the dish in the image using object detection algorithms. The app then queries a nutrition database to retrieve basic information such as calories, protein, fat, and carbohydrates. All results are displayed visually on a user-friendly web interface (frontend may use Streamlit, backend uses FastAPI).
        This is an integrated problem combining computer vision and web application development. The system requires not only high accuracy in food image recognition but also fast real-time interaction for a good user experience. The report and practical deployment will comply with the requirements of the 15-week IT project, and results will be presented in a standard student scientific report.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Contact information
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                color: white; padding: 2rem; border-radius: 20px; text-align: center; margin: 2rem 0;">
        <h3 style="margin: 0 0 1rem 0;">📧 Contact Us</h3>
        <p style="margin: 0.5rem 0; opacity: 0.9;">
            📧 Email: team@aifoodrecognition.edu
        </p>
        <p style="margin: 0.5rem 0; opacity: 0.9;">
            🌐 GitHub: github.com/your-team/ai-food-recognition
        </p>
        <p style="margin: 0.5rem 0; opacity: 0.9;">
            💬 For questions or collaboration opportunities
        </p>
    </div>
    """, unsafe_allow_html=True)

def render_team_member_card(name, role, student_id, description, avatar,color):
    """Render individual team member card using Streamlit components"""
    import streamlit as st
    
    # Create container with custom styling
    with st.container():
        st.markdown(f"""
        <div style="background: white; border-radius: 15px; padding: 1.5rem; margin: 1rem 0; 
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1); border-left: 4px solid {color};
                    border: 1px solid #e9ecef; text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 0.5rem;">{avatar}</div>
            <h3 style="margin: 0; color: #2c3e50; font-size: 1.2rem;">{name}</h3>
            <p style="margin: 0.3rem 0; color: {color}; font-weight: 600; font-size: 0.9rem;">{role}</p>
            <p style="margin: 0.2rem 0; color: #7f8c8d; font-size: 0.85rem;">ID: {student_id}</p>
            <p style="color: #5a6c7d; line-height: 1.4; margin: 1rem 0; font-size: 0.85rem;">
                {description}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Skills section using Streamlit columns for better layout
        # st.markdown("**🛠️ Skills:**")
        # skills_text = " • ".join(skills)
        # st.markdown(f"<p style='text-align: center; color: {color}; font-size: 0.8rem; margin: 0.5rem 0;'>{skills_text}</p>", unsafe_allow_html=True)
def render_about_project_page():
    """Render Project"""
    import streamlit as st
    
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border-radius: 20px; color: white; margin-bottom: 0rem;">
        <h1 style="margin: 0; font-size: 2.5rem;">AI Food Recognition System</h1>
        <p style="margin: 1rem 0 0 0; font-size: 1.2rem; opacity: 0.9;">
        Group 3<br>
        </p>
    </div>
    """, unsafe_allow_html=True)