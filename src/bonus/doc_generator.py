"""
AI Documentation Generator
"""

import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

class DocGenerator:
    def __init__(self):
        self.groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    def render_page(self):
        st.title("🚀 AI Documentation Generator")
        st.markdown("Generate documentation from code automatically")
        
        tabs = st.tabs(["Generate Docs", "API Docs", "README Generator"])
        
        with tabs[0]:
            self.generate_docs_tab()
        
        with tabs[1]:
            self.api_docs_tab()
        
        with tabs[2]:
            self.readme_generator_tab()
    
    def generate_docs_tab(self):
        st.header("Code Documentation Generator")
        
        code_input = st.text_area(
            "Paste your code here:",
            height=300,
            placeholder="def your_function():\n    pass"
        )
        
        doc_style = st.selectbox(
            "Documentation Style:",
            ["Google", "Numpy", "Sphinx", "Markdown"]
        )
        
        if st.button("Generate Documentation"):
            if code_input:
                with st.spinner("Generating documentation..."):
                    docs = self.generate_documentation(code_input, doc_style)
                    st.markdown("### Generated Documentation")
                    st.code(docs, language="python")
                    
                    st.download_button(
                        "📥 Download Documentation",
                        docs,
                        "documentation.md",
                        mime="text/markdown"
                    )
    
    def generate_documentation(self, code, style):
        """Generate documentation using AI"""
        prompt = f"""
        Generate {style} style documentation for this code:
        
        {code}
        
        Include:
        - Function/class descriptions
        - Parameter documentation
        - Return value documentation
        - Example usage
        """
        
        try:
            response = self.groq_client.chat.completions.create(
                model="llama-3.2-90b-text-preview",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating documentation: {str(e)}"
    
    def api_docs_tab(self):
        st.header("API Documentation Generator")
        
        endpoint = st.text_input("API Endpoint:", "/api/users")
        method = st.selectbox("Method:", ["GET", "POST", "PUT", "DELETE"])
        
        parameters = st.text_area(
            "Parameters (JSON):",
            '{"id": "integer", "name": "string"}'
        )
        
        if st.button("Generate API Docs"):
            # Using string concatenation to avoid f-string issues
            api_doc = "# API Documentation\n\n"
            api_doc += f"## {method} {endpoint}\n\n"
            api_doc += "### Description\n"
            api_doc += f"This endpoint handles {method} requests for {endpoint}\n\n"
            api_doc += "### Parameters\n"
            api_doc += "```json\n"
            api_doc += f"{parameters}\n"
            api_doc += "```\n\n"
            api_doc += "### Response\n"
            api_doc += "```json\n"
            api_doc += "{\n"
            api_doc += '    "success": true,\n'
            api_doc += '    "data": {}\n'
            api_doc += "}\n"
            api_doc += "```\n\n"
            api_doc += "### Example Request\n"
            api_doc += "```bash\n"
            api_doc += f"curl -X {method} http://api.example.com{endpoint}\n"
            api_doc += "```\n"
            
            st.markdown(api_doc)
            
            # Download button
            st.download_button(
                "📥 Download API Documentation",
                api_doc,
                f"api_doc_{endpoint.replace('/', '_')}.md",
                mime="text/markdown"
            )
    
    def readme_generator_tab(self):
        st.header("README Generator")
        
        project_name = st.text_input("Project Name:", "My Project")
        description = st.text_area("Project Description:", 
                                   "A brief description of what this project does.")
        
        features = st.text_area("Features (one per line):", 
                                "Feature 1\nFeature 2\nFeature 3")
        
        if st.button("Generate README"):
            # Generate features list
            features_list = "\n".join([f"- {f.strip()}" for f in features.split("\n") if f.strip()])
            
            # Build README using string concatenation
            readme = f"# {project_name}\n\n"
            readme += "## 📋 Description\n"
            readme += f"{description}\n\n"
            readme += "## ✨ Features\n"
            readme += f"{features_list}\n\n"
            readme += "## 📦 Installation\n\n"
            readme += "```bash\n"
            readme += "# Clone the repository\n"
            readme += f"git clone https://github.com/yourusername/{project_name.lower().replace(' ', '-')}.git\n\n"
            readme += "# Install dependencies\n"
            readme += "pip install -r requirements.txt\n"
            readme += "```\n\n"
            readme += "## 🚀 Usage\n\n"
            readme += "```python\n"
            readme += f"import {project_name.lower().replace(' ', '_')}\n"
            readme += "```\n\n"
            readme += "## 📄 License\n"
            readme += "MIT License\n"
            
            st.markdown(readme)
            
            # Download button
            st.download_button(
                "📥 Download README",
                readme,
                "README.md",
                mime="text/markdown"
            )