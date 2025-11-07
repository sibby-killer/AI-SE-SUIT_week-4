"""Test API connections"""
import os
from dotenv import load_dotenv
import requests

# Load environment variables
load_dotenv()

def test_groq():
    """Test Groq API"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ GROQ_API_KEY not found in .env")
        return
    
    if api_key.startswith("gsk_"):
        print("✅ Groq API key format looks correct")
    else:
        print("⚠️ Groq API key might be incorrect (should start with gsk_)")

def test_github():
    """Test GitHub token"""
    token = os.getenv("GITHUB_TOKEN")
    username = os.getenv("GITHUB_USERNAME")
    
    if not token:
        print("❌ GITHUB_TOKEN not found in .env")
        return
    
    headers = {"Authorization": f"token {token}"}
    response = requests.get("https://api.github.com/user", headers=headers)
    
    if response.status_code == 200:
        print(f"✅ GitHub token valid for user: {response.json()['login']}")
    else:
        print(f"❌ GitHub token invalid: {response.status_code}")

def test_kaggle():
    """Test Kaggle credentials"""
    username = os.getenv("KAGGLE_USERNAME")
    key = os.getenv("KAGGLE_KEY")
    
    if not username or not key:
        print("❌ Kaggle credentials not found in .env")
        return
    
    print(f"✅ Kaggle credentials set for user: {username}")

if __name__ == "__main__":
    print("Testing API configurations...\n")
    test_groq()
    test_github()
    test_kaggle()