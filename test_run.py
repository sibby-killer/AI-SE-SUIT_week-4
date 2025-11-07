"""Quick test to verify everything is working"""

import os
import sys
from pathlib import Path

def check_structure():
    """Check if all folders exist"""
    print("Checking project structure...")
    
    required_folders = [
        "app", "src", "data", "notebooks", "docs"
    ]
    
    for folder in required_folders:
        if Path(folder).exists():
            print(f"✅ {folder}/ exists")
        else:
            print(f"❌ {folder}/ missing")
    
    print("\nChecking for key files...")
    files = [
        ".env",
        "requirements.txt",
        "app/streamlit_app.py",
        "src/part1_theory/pdf_generator.py"
    ]
    
    for file in files:
        if Path(file).exists():
            print(f"✅ {file} exists")
        else:
            print(f"❌ {file} missing")

def test_imports():
    """Test if key imports work"""
    print("\nTesting imports...")
    try:
        import streamlit
        print("✅ Streamlit imported")
    except:
        print("❌ Streamlit not installed")
    
    try:
        import groq
        print("✅ Groq imported")
    except:
        print("❌ Groq not installed")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        if os.getenv("GROQ_API_KEY"):
            print("✅ Environment variables loaded")
        else:
            print("⚠️ .env file exists but GROQ_API_KEY not found")
    except:
        print("❌ dotenv not working")

if __name__ == "__main__":
    print("="*50)
    print("AI-SE-Suite System Check")
    print("="*50)
    
    check_structure()
    test_imports()
    
    print("\n" + "="*50)
    print("Ready to run commands:")
    print("1. streamlit run app/streamlit_app.py")
    print("2. python src/part1_theory/pdf_generator.py")
    print("="*50)