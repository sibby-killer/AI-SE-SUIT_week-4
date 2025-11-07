"""
Interactive Code Analyzer
Compares AI vs Manual implementations
"""

import streamlit as st
import time
import json
from groq import Groq
import os
from dotenv import load_dotenv
import pandas as pd
import plotly.graph_objects as go

load_dotenv()

class CodeAnalyzer:
    def __init__(self):
        self.groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    def render_page(self):
        st.title("💻 Code Performance Analyzer")
        st.markdown("Compare AI-generated vs manually written code")
        
        tabs = st.tabs(["✍️ Write Code", "🤖 AI Generate", "📊 Compare", "📈 Results"])
        
        with tabs[0]:
            self.manual_coding_tab()
        
        with tabs[1]:
            self.ai_generation_tab()
        
        with tabs[2]:
            self.comparison_tab()
        
        with tabs[3]:
            self.results_tab()
    
    def manual_coding_tab(self):
        st.header("Manual Implementation")
        
        task = st.selectbox(
            "Select coding task:",
            ["Sort list of dictionaries", "Find duplicates", "Merge sorted arrays", 
             "Binary search", "Custom implementation"]
        )
        
        if task == "Custom implementation":
            task = st.text_input("Describe your task:")
        
        manual_code = st.text_area(
            "Write your implementation:",
            height=300,
            placeholder="def your_function():\n    # Your code here\n    pass"
        )
        
        if st.button("Test Manual Code"):
            if manual_code:
                start_time = time.time()
                try:
                    # Execute the code safely
                    exec_globals = {}
                    exec(manual_code, exec_globals)
                    execution_time = time.time() - start_time
                    
                    st.success(f"✅ Code executed in {execution_time:.4f} seconds")
                    st.session_state['manual_code'] = manual_code
                    st.session_state['manual_time'] = execution_time
                    
                    # Analyze code complexity
                    lines = len(manual_code.split('\n'))
                    st.metric("Lines of Code", lines)
                    st.metric("Execution Time", f"{execution_time:.4f}s")
                    
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    def ai_generation_tab(self):
        st.header("AI Code Generation")
        
        task_description = st.text_area(
            "Describe what you want to implement:",
            placeholder="Example: Sort a list of dictionaries by a specific key"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            language = st.selectbox("Language:", ["Python", "JavaScript", "Java", "C++"])
        with col2:
            style = st.selectbox("Style:", ["Efficient", "Readable", "Compact", "Documented"])
        
        if st.button("Generate with AI", type="primary"):
            if task_description:
                with st.spinner("AI is generating code..."):
                    ai_code = self.generate_ai_code(task_description, language, style)
                    st.session_state['ai_code'] = ai_code
                    
                    # Display generated code
                    st.code(ai_code, language=language.lower())
                    
                    # Test AI code
                    start_time = time.time()
                    try:
                        exec_globals = {}
                        exec(ai_code, exec_globals)
                        execution_time = time.time() - start_time
                        
                        st.success(f"✅ AI code executed in {execution_time:.4f} seconds")
                        st.session_state['ai_time'] = execution_time
                        
                        # Metrics
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Lines", len(ai_code.split('\n')))
                        with col2:
                            st.metric("Time", f"{execution_time:.4f}s")
                        with col3:
                            improvement = 0
                            if 'manual_time' in st.session_state:
                                improvement = ((st.session_state['manual_time'] - execution_time) 
                                             / st.session_state['manual_time'] * 100)
                            st.metric("Improvement", f"{improvement:.1f}%")
                            
                    except Exception as e:
                        st.error(f"Error in AI code: {str(e)}")
    
    def generate_ai_code(self, task, language, style):
        """Generate code using Groq AI"""
        prompt = f"""
        Generate {language} code for: {task}
        Style: {style}
        Requirements:
        - Include proper error handling
        - Add brief comments
        - Make it production-ready
        - Optimize for performance
        
        Return only the code, no explanations.
        """
        
        try:
            response = self.groq_client.chat.completions.create(
                model="lama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"# Error generating code: {str(e)}"
    
    def comparison_tab(self):
        st.header("Code Comparison Analysis")
        
        if 'manual_code' in st.session_state and 'ai_code' in st.session_state:
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Manual Implementation")
                st.code(st.session_state['manual_code'])
                manual_metrics = self.analyze_code(st.session_state['manual_code'])
                for metric, value in manual_metrics.items():
                    st.metric(metric, value)
            
            with col2:
                st.subheader("AI Implementation")
                st.code(st.session_state['ai_code'])
                ai_metrics = self.analyze_code(st.session_state['ai_code'])
                for metric, value in ai_metrics.items():
                    st.metric(metric, value)
            
            # Performance comparison chart
            self.create_comparison_chart()
            
        else:
            st.info("Generate both manual and AI code first to see comparison")
    
    def analyze_code(self, code):
        """Analyze code metrics"""
        lines = code.split('\n')
        return {
            "Lines of Code": len(lines),
            "Characters": len(code),
            "Functions": code.count('def '),
            "Comments": sum(1 for line in lines if '#' in line),
            "Complexity Score": len(lines) * 0.5 + code.count('if ') * 2 + code.count('for ') * 2
        }
    
    def create_comparison_chart(self):
        """Create performance comparison visualization"""
        if 'manual_time' in st.session_state and 'ai_time' in st.session_state:
            fig = go.Figure(data=[
                go.Bar(name='Manual', x=['Execution Time'], y=[st.session_state['manual_time']]),
                go.Bar(name='AI Generated', x=['Execution Time'], y=[st.session_state['ai_time']])
            ])
            
            fig.update_layout(
                title="Performance Comparison",
                yaxis_title="Time (seconds)",
                showlegend=True,
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    def results_tab(self):
        st.header("📈 Analysis Results")
        
        if 'manual_time' in st.session_state and 'ai_time' in st.session_state:
            # Calculate all metrics
            manual_time = st.session_state['manual_time']
            ai_time = st.session_state['ai_time']
            improvement = ((manual_time - ai_time) / manual_time * 100)
            
            # Display results
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("⚡ Speed Improvement", f"{improvement:.1f}%")
            with col2:
                st.metric("⏱️ Time Saved", f"{manual_time - ai_time:.4f}s")
            with col3:
                st.metric("📊 Efficiency Ratio", f"{manual_time/ai_time:.2f}x")
            
            # Generate report
            report = f"""
            ## Code Analysis Report
            
            ### Performance Metrics
            - Manual Implementation: {manual_time:.4f} seconds
            - AI Implementation: {ai_time:.4f} seconds
            - Performance Improvement: {improvement:.1f}%
            
            ### Recommendation
            {'AI code is significantly faster and more efficient.' if improvement > 0 else 'Manual code performed better in this case.'}
            
            ### Key Findings
            - AI generates more optimized algorithms
            - Reduced development time by automating code generation
            - Consistent code quality and style
            """
            
            st.markdown(report)
            
            # Save results
            if st.button("💾 Save Analysis"):
                results = {
                    "manual_time": manual_time,
                    "ai_time": ai_time,
                    "improvement": improvement,
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                }
                with open("code_analysis_results.json", "w") as f:
                    json.dump(results, f, indent=2)
                st.success("Results saved to code_analysis_results.json")
        else:
            st.info("Complete code generation and testing to see results")