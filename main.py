import streamlit as st 
from io import StringIO
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from prompts import assistant_prompt

# Constants
PAGE_TITLE = "CodingMaster AI"
PAGE_ICON = "👨‍💻"
GEMINI_MODEL_NAME = "gemini-2.5-flash"
API_KEY_PROMPT = 'Enter Gemini API Key'
FILE_UPLOAD_PROMPT = "Drag and drop or browse your Python file"
FILE_UPLOAD_TYPE = ["py"]
ASSISTANT_PROMPT = assistant_prompt

def main():
    # Set page config
    st.set_page_config(
        page_title=PAGE_TITLE, 
        page_icon=PAGE_ICON, 
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Inject custom CSS for a beautiful modern look
    st.markdown("""
        <style>
        /* Main title styling */
        .main-title {
            font-size: 2.8rem;
            font-weight: 800;
            background: -webkit-linear-gradient(45deg, #00c6ff, #0072ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0px;
            padding-bottom: 0px;
        }
        .subtitle {
            color: #8892b0;
            font-size: 1.1rem;
            margin-top: -10px;
            margin-bottom: 2rem;
        }
        /* Footer styling */
        .footer {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            background-color: transparent;
            color: #64ffda;
            text-align: center;
            padding: 10px;
            font-family: 'Courier New', monospace;
            font-size: 0.9rem;
            letter-spacing: 1px;
            z-index: 100;
        }
        /* Sidebar styling tweak */
        [data-testid="stSidebar"] {
            background-color: #0e1117;
        }
        </style>
    """, unsafe_allow_html=True)

    # --- HEADER SECTION ---
    st.markdown('<p class="main-title">🛸 CodingMaster-AI</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Your intelligent pair-programmer & code reviewer</p>', unsafe_allow_html=True)
    
    # --- SIDEBAR DESIGN ---
    with st.sidebar:
        st.image("https://img.icons8.com/cosmetic-type/100/cyberpunk-computer.png", width=80)
        st.markdown("### **Control Panel**")
        
        # Elegant API Key input
        google_api_key = st.text_input(API_KEY_PROMPT, type='password', help="Your API key remains local and safe.")
        
        st.divider()
        st.markdown('#### **✨ EchoLogic Adventure**')
        st.caption('''
        Upload a Python file to get started. 
        Our AI engine will analyze your logic, pinpoint bugs, and refactor it for peak performance.
        ''')
        
        st.divider()
        # "Created by" placement inside the sidebar as well for extra visibility
        st.markdown("⚡ *Crafted with ❤️ by **Saurabh***")

    # Guard check for API key
    if not google_api_key:
        st.warning("⚠️ **Action Required:** Please enter your Gemini API key in the sidebar to unlock the AI reviewer.")
        
        # Beautiful fallback hero section when no file is uploaded yet
        st.info("""
        ### How it works:
        1. 🔑 **Provide your Gemini API Key** in the sidebar.
        2. 📂 **Upload** your `.py` source file.
        3. 🚀 **Receive instant feedback** on code optimization, security, and styling!
        """)
        
        # Persistent sleek footer at the bottom
        st.markdown('<div class="footer">🤖 Created by Saurabh | Powered by Gemini 2.5</div>', unsafe_allow_html=True)
        st.stop()

    # --- MAIN CONTENT AREA ---
    
    # Using layout columns to balance the screen nicely
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("### 📂 **Upload Source Code**")
        user_file = st.file_uploader(FILE_UPLOAD_PROMPT, type=FILE_UPLOAD_TYPE, label_visibility="collapsed")
        
        if user_file:
            decoded = StringIO(user_file.getvalue().decode('utf-8'))
            contents = decoded.read()
            
            with st.container(border=True):
                st.markdown(f"📄 **Current File:** `{user_file.name}`")
                st.code(contents, language='python', line_numbers=True)

    with col2:
        st.markdown("### 🚀 **AI Code Review**")
        
        if user_file:
            review_box = st.container(border=True)
            with review_box:
                with st.spinner('🧬 Analyzing code architecture and syntax...'):
                    try:
                        # LangChain Model Initialization
                        chat = ChatGoogleGenerativeAI(
                            model=GEMINI_MODEL_NAME, 
                            temperature=0.4, # Slightly lowered for more deterministic/factual code reviews
                            api_key=google_api_key
                        )
                        
                        assistant_text = SystemMessage(content=ASSISTANT_PROMPT)
                        user_text = HumanMessage(content=contents)

                        # Invoke Model
                        response = chat.invoke([assistant_text, user_text])
                        
                        st.markdown("### 💡 Recommendations")
                        st.markdown(response.content)
                        
                    except Exception as e:
                        st.error(f"An error occurred during the analysis: {str(e)}")
        else:
            # Placeholder when waiting for file upload
            st.info("Waiting for file upload to initiate review session...")

    # --- VISUAL FOOTER ---
    st.markdown('<div class="footer">🤖 Created by Saurabh | Powered by Gemini 2.5</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()