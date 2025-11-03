"""
UFDR Analysis Tool - Main Application
This is the main file that creates the web interface and handles user interactions.

For beginners: This file uses Streamlit to create a web app. Think of Streamlit
as a way to quickly build interactive websites without knowing HTML/CSS.
"""

import streamlit as st
import json
import sys
from pathlib import Path

# Import our custom modules
from ufdr_parser import UFDRParser
from ai_agent import UFDRAnalysisAgent


# Configure the page - this sets up how the website looks
st.set_page_config(
    page_title="UFDR Analysis Tool",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


def main():
    """
    Main function - this is where everything starts
    """
    
    # Title and description
    st.title("🔍 UFDR Analysis Tool")
    st.markdown("""
    ### AI-Powered Forensic Data Analysis
    Upload your UFDR JSON report and ask questions in natural language!
    
    **Examples:**
    - "Show me all call logs"
    - "How many WhatsApp messages are there?"
    - "Give me details of all images"
    """)
    
    # Sidebar for settings and information
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Model selection
        available_models = ["llama3.2", "llama3.1", "mistral", "phi3"]
        selected_model = st.selectbox(
            "Select AI Model",
            available_models,
            help="Choose which AI model to use. Llama3.2 is recommended for most cases."
        )
        
        st.markdown("---")
        st.header("📊 About")
        st.info("""
        This tool uses **Ollama** to run AI models locally on your computer.
        
        **Privacy**: All data stays on your computer. Nothing is sent to the internet!
        """)
        
        st.markdown("---")
        st.header("❓ Help")
        if st.button("Show Example Questions"):
            st.success("""
            Try asking:
            - What types of data are in this report?
            - How many call logs are there?
            - Show me messages from January 2025
            - List all contacts
            - Give me details about media files
            """)
    
    # Main content area
    
    # File uploader
    st.header("1️⃣ Upload UFDR Report")
    uploaded_file = st.file_uploader(
        "Choose a JSON file",
        type=['json'],
        help="Upload your UFDR report in JSON format"
    )
    
    # Option to use sample data
    col1, col2 = st.columns([1, 3])
    with col1:
        use_sample = st.checkbox("Use sample data", value=False)
    with col2:
        if use_sample:
            st.info("Using built-in sample UFDR data for testing")
    
    # Initialize session state for storing data
    if 'ufdr_data' not in st.session_state:
        st.session_state.ufdr_data = None
    if 'parser' not in st.session_state:
        st.session_state.parser = None
    if 'agent' not in st.session_state:
        st.session_state.agent = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Process uploaded file or sample data
    if uploaded_file is not None or use_sample:
        try:
            # Load the JSON data
            if use_sample:
                # Load sample data
                sample_path = Path(__file__).parent / "sample_ufdr.json"
                with open(sample_path, 'r', encoding='utf-8') as f:
                    ufdr_data = json.load(f)
                st.success("✅ Sample data loaded successfully!")
            else:
                # Load uploaded file
                ufdr_data = json.load(uploaded_file)
                st.success(f"✅ File '{uploaded_file.name}' loaded successfully!")
            
            # Store in session state
            st.session_state.ufdr_data = ufdr_data
            
            # Initialize parser and agent
            if st.session_state.parser is None:
                st.session_state.parser = UFDRParser(ufdr_data)
                st.session_state.agent = UFDRAnalysisAgent(
                    parser=st.session_state.parser,
                    model_name=selected_model
                )
            
            # Show data overview
            st.header("2️⃣ Data Overview")
            
            parser = st.session_state.parser
            
            # Display statistics in columns
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Call Logs", len(parser.get_call_logs()))
            with col2:
                st.metric("Messages", len(parser.get_messages()))
            with col3:
                st.metric("Contacts", len(parser.get_contacts()))
            with col4:
                st.metric("Media Files", len(parser.get_media()))
            
            # Show expandable raw data sections
            with st.expander("📱 View Device Information"):
                st.json(parser.get_device_info())
            
            with st.expander("📞 View Sample Call Logs (first 5)"):
                call_logs = parser.get_call_logs()
                st.json(call_logs[:5] if len(call_logs) > 5 else call_logs)
            
            with st.expander("💬 View Sample Messages (first 5)"):
                messages = parser.get_messages()
                st.json(messages[:5] if len(messages) > 5 else messages)
            
            # Query interface
            st.header("3️⃣ Ask Questions")
            
            # Chat interface
            st.markdown("### 💬 Chat with your data")
            
            # Display chat history
            for i, (question, answer) in enumerate(st.session_state.chat_history):
                with st.chat_message("user"):
                    st.write(question)
                with st.chat_message("assistant"):
                    st.write(answer)
            
            # Input for new question
            user_question = st.chat_input("Ask a question about your UFDR data...")
            
            if user_question:
                # Display user question
                with st.chat_message("user"):
                    st.write(user_question)
                
                # Get AI response
                with st.chat_message("assistant"):
                    with st.spinner("🤔 Thinking..."):
                        try:
                            agent = st.session_state.agent
                            answer = agent.query(user_question)
                            st.write(answer)
                            
                            # Add to chat history
                            st.session_state.chat_history.append((user_question, answer))
                            
                        except Exception as e:
                            st.error(f"Error processing question: {str(e)}")
                            st.info("""
                            **Troubleshooting:**
                            - Make sure Ollama is running (`ollama serve`)
                            - Check if the model is downloaded (`ollama pull llama3.2`)
                            - Try a different model from the sidebar
                            """)
            
            # Clear chat button
            if len(st.session_state.chat_history) > 0:
                if st.button("🗑️ Clear Chat History"):
                    st.session_state.chat_history = []
                    st.rerun()
        
        except json.JSONDecodeError as e:
            st.error(f"❌ Error reading JSON file: {str(e)}")
            st.info("Make sure your file is valid JSON format.")
        except FileNotFoundError:
            st.error("❌ Sample file not found. Please upload your own UFDR report.")
        except Exception as e:
            st.error(f"❌ Unexpected error: {str(e)}")
            st.info("Check the troubleshooting section in the README.")
    
    else:
        # Show instructions if no file is uploaded
        st.info("""
        👆 **Get started by uploading a UFDR JSON report or using the sample data.**
        
        If you're new to this:
        1. Check the "Use sample data" box to try it out first
        2. Or upload your own UFDR report (must be in JSON format)
        3. Once loaded, you can ask questions in natural language!
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center'>
        <p>Built with ❤️ using Streamlit, LangChain, and Ollama</p>
        <p>All processing happens locally on your computer - your data never leaves!</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    # This runs when you execute: streamlit run app.py
    main()
