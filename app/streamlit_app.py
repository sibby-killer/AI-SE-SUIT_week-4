"""
AI Software Engineering Toolkit
Professional Interactive System
"""

import streamlit as st
import sys
from pathlib import Path
import os

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

# Page Configuration
st.set_page_config(
    page_title="AI Software Engineering Toolkit",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'analysis_complete' not in st.session_state:
    st.session_state.analysis_complete = False
if 'test_results' not in st.session_state:
    st.session_state.test_results = None
if 'model_trained' not in st.session_state:
    st.session_state.model_trained = False

# Sidebar Navigation
page = st.sidebar.selectbox(
    "Select Tool",
    ["🏠 Home", "📄 Generate Theory Report", "💻 Code Analyzer", 
     "🧪 Test Automation", "📊 Predictive Analytics", "⚖️ Bias Detector", 
     "🚀 Doc Generator"]
)

# Home Page
if page == "🏠 Home":
    st.title("AI Software Engineering Toolkit")
    st.markdown("Select a tool from the sidebar to begin")
    
    col1, col2 = st.columns(2)
    with col1:
        st.button("🚀 Quick Analysis", key="quick", use_container_width=True)
    with col2:
        st.button("📊 Full Suite Run", key="full", use_container_width=True)

# Theory Report Generator
elif page == "📄 Generate Theory Report":
    st.title("Theory Report Generator")
    
    if st.button("Generate PDF Report", type="primary"):
        with st.spinner("Generating comprehensive report..."):
            from src.part1_theory.pdf_generator import TheoryPDFGenerator
            generator = TheoryPDFGenerator()
            filepath = generator.generate_report()
            
            st.success(f"✅ Report generated: {filepath}")
            
            # Read and offer download
            with open(filepath, "rb") as pdf_file:
                pdf_bytes = pdf_file.read()
                st.download_button(
                    label="📥 Download PDF Report",
                    data=pdf_bytes,
                    file_name="theory_report.pdf",
                    mime="application/pdf"
                )

# Code Analyzer
elif page == "💻 Code Analyzer":
    from src.part2_practical.task1_code_completion.analyzer import CodeAnalyzer
    analyzer = CodeAnalyzer()
    analyzer.render_page()

# Test Automation
elif page == "🧪 Test Automation":
    from src.part2_practical.task2_automated_testing.test_runner import TestAutomation
    tester = TestAutomation()
    tester.render_page()

# Predictive Analytics
elif page == "📊 Predictive Analytics":
    from src.part2_practical.task3_predictive_analytics.ml_dashboard import MLDashboard
    ml_dash = MLDashboard()
    ml_dash.render_page()

# Bias Detector
elif page == "⚖️ Bias Detector":
    from src.part3_ethics.bias_analyzer import BiasAnalyzer
    bias = BiasAnalyzer()
    bias.render_page()

# Doc Generator
elif page == "🚀 Doc Generator":
    from src.bonus.doc_generator import DocGenerator
    doc_gen = DocGenerator()
    doc_gen.render_page()