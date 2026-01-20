import streamlit as st
import sys
import os
import time
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from rag_system import SanskritRAGSystem

# Page configuration
st.set_page_config(
    page_title="Sanskrit RAG System",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Sanskrit styling
st.markdown("""
    <style>
    .sanskrit-text {
        font-family: 'Noto Sans Devanagari', serif;
        font-size: 18px;
        line-height: 1.6;
    }
    .devanagari-input {
        font-family: 'Noto Sans Devanagari', serif;
        font-size: 16px;
    }
    .stTextArea textarea {
        font-family: 'Noto Sans Devanagari', serif !important;
        font-size: 16px !important;
    }
    .answer-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 10px 0;
        min-height: 100px;
    }
    .question-box {
        background-color: #e8f4fd;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #0066cc;
        margin: 10px 0;
    }
    .error-box {
        background-color: #ffe6e6;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #ff4444;
        margin: 10px 0;
    }
    .success-box {
        background-color: #e6ffe6;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #44ff44;
        margin: 10px 0;
    }
    .loading-box {
        background-color: #fff3cd;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #ffc107;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'rag_system' not in st.session_state:
    st.session_state.rag_system = SanskritRAGSystem()
if 'documents_loaded' not in st.session_state:
    st.session_state.documents_loaded = False
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'current_answer' not in st.session_state:
    st.session_state.current_answer = None
if 'is_processing' not in st.session_state:
    st.session_state.is_processing = False

# Title and description
st.title("📚 Sanskrit RAG System")
st.markdown("### Question-Answering System for Sanskrit Documents")

# Sidebar for system status and controls
with st.sidebar:
    st.header("System Status")
    
    # Load documents button
    if st.button("Load Documents", type="primary"):
        with st.spinner("Loading Sanskrit documents..."):
            try:
                # Load documents using the improved RAG system
                doc_count, chunk_count = st.session_state.rag_system.load_documents("../data/sanskrit_docs")
                st.session_state.documents_loaded = True
                
                st.success(f"✅ Successfully loaded {doc_count} documents")
                st.success(f"✅ Created {chunk_count} text chunks")
                st.success("✅ System is ready for questions")
                
            except Exception as e:
                st.error(f"❌ Error loading documents: {str(e)}")
                st.session_state.documents_loaded = False
    
    # System status
    if st.session_state.documents_loaded:
        st.success("🟢 System Active")
    else:
        st.warning("🔴 System Inactive - Load documents first")
    
    st.divider()
    
    # Sample questions
    st.header("Sample Sanskrit Questions")
    sample_questions = [
        "मूर्खभृत्यस्य कथायां शंखनादः शर्करां कथं नाशयति?",
        "संस्कृत साहित्य में नीति शास्त्र की महत्वपूर्ण रचनाएं कौन सी हैं?",
        "पंचतंत्र की कथाओं का उद्देश्य क्या है?",
        "संस्कृत भाषा में धर्म और अर्थ का सम्बन्ध कैसा है?"
    ]
    
    for i, question in enumerate(sample_questions):
        if st.button(f"Question {i+1}: {question[:30]}...", key=f"sample_{i}"):
            st.session_state.sample_question = question

# Main interface
if st.session_state.documents_loaded:
    st.markdown("---")
    
    # Question input section
    col1, col2 = st.columns([3, 1])
    
    with col1:
        default_question = st.session_state.get('sample_question', '')
        
        question = st.text_area(
            "**Ask your question in Sanskrit:**",
            value=default_question,
            height=100,
            placeholder="Type your Sanskrit question here... Example: मूर्खभृत्यस्य कथायां शंखनादः शर्करां कथं नाशयति?",
            help="Enter your question in Sanskrit and click 'Get Answer' to receive a detailed response"
        )
    
    with col2:
        st.write("")
        st.write("")
        ask_button = st.button("Get Answer", type="primary", use_container_width=True)
    
    # Process question
    if ask_button and question.strip() and not st.session_state.is_processing:
        st.session_state.is_processing = True
        
        with st.spinner("🔍 Searching documents..."):
            try:
                result = st.session_state.rag_system.ask_question(question)
                
                if isinstance(result, dict):
                    st.session_state.current_answer = result
                    
                    chat_entry = {
                        "question": question,
                        "answer": result.get("answer", ""),
                        "timestamp": time.time()
                    }
                    st.session_state.chat_history.append(chat_entry)
                    
                else:
                    st.session_state.current_answer = {
                        "answer": f"Error: {result}"
                    }
                    
            except Exception as e:
                st.session_state.current_answer = {
                    "answer": f"Exception: {str(e)}"
                }
            
            st.session_state.is_processing = False
    
    if st.session_state.current_answer is not None:
        st.markdown("---")
        st.markdown("### � Answer")
        
        answer_data = st.session_state.current_answer
        
        answer_text = answer_data.get("answer", "")
        if answer_text:
            st.markdown(f'<div class="answer-box sanskrit-text">{answer_text}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="error-box">No answer was generated from the documents.</div>', unsafe_allow_html=True)

    # Display chat history
    if st.session_state.chat_history:
        st.markdown("---")
        st.markdown("### 💬 Question & Answer History")
        
        for i, chat in enumerate(reversed(st.session_state.chat_history[-5:]), 1):
            with st.container():
                st.markdown(f"**Question {i}:**")
                st.markdown(f'<div class="question-box sanskrit-text">{chat["question"]}</div>', unsafe_allow_html=True)
                
                st.markdown(f"**Answer:**")
                answer_text = chat.get("answer", "")
                if answer_text:
                    st.markdown(f'<div class="answer-box sanskrit-text">{answer_text}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box">No answer was stored for this question.</div>', unsafe_allow_html=True)
                
                st.markdown("---")

else:
    # Welcome message when system is not loaded
    st.info("👋 Welcome! Click 'Load Documents' in the sidebar to start using the Sanskrit Q&A system.")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Documents", "0", delta="Waiting to load")
    
    with col2:
        st.metric("Chunks", "0", delta="Waiting to load")
    
    with col3:
        st.metric("Status", "Inactive", delta="Load documents")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p>🕉️ Sanskrit RAG System - Digital Revival of Ancient Wisdom</p>
    <p style='font-size: 14px;'>Ask questions in Sanskrit and get context-aware answers from Sanskrit documents.</p>
</div>
""", unsafe_allow_html=True)
