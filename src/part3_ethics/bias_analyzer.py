"""
Bias Analysis Module
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

class BiasAnalyzer:
    def render_page(self):
        st.title("⚖️ Bias Detection & Fairness Analysis")
        
        tabs = st.tabs(["Detect Bias", "Fairness Metrics", "Mitigation"])
        
        with tabs[0]:
            st.header("Bias Detection")
            
            # Sample bias detection
            st.subheader("Dataset Bias Check")
            
            # Create sample biased data
            np.random.seed(42)
            data = pd.DataFrame({
                'age': np.random.randint(20, 60, 1000),
                'gender': np.random.choice(['M', 'F'], 1000, p=[0.7, 0.3]),
                'income': np.random.normal(50000, 20000, 1000),
                'approved': np.random.choice([0, 1], 1000, p=[0.4, 0.6])
            })
            
            st.dataframe(data.head())
            
            # Show gender distribution
            gender_dist = data['gender'].value_counts()
            fig = px.pie(values=gender_dist.values, names=gender_dist.index, 
                        title="Gender Distribution (Biased)")
            st.plotly_chart(fig)
            
            if st.button("Analyze Bias"):
                male_approval = data[data['gender'] == 'M']['approved'].mean()
                female_approval = data[data['gender'] == 'F']['approved'].mean()
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Male Approval Rate", f"{male_approval:.2%}")
                with col2:
                    st.metric("Female Approval Rate", f"{female_approval:.2%}")
                
                bias_score = abs(male_approval - female_approval)
                if bias_score > 0.1:
                    st.error(f"⚠️ High bias detected: {bias_score:.2%} difference")
                else:
                    st.success("✅ Low bias detected")
        
        with tabs[1]:
            st.header("Fairness Metrics")
            st.info("Fairness metrics help evaluate model equity across different groups")
            
            metrics = {
                "Demographic Parity": "Equal positive prediction rates across groups",
                "Equal Opportunity": "Equal true positive rates across groups",
                "Equalized Odds": "Equal TPR and FPR across groups",
                "Calibration": "Similar prediction accuracy across groups"
            }
            
            for metric, description in metrics.items():
                st.subheader(metric)
                st.write(description)
                st.metric(metric, f"{np.random.uniform(0.7, 0.95):.2%}")
        
        with tabs[2]:
            st.header("Bias Mitigation Strategies")
            
            strategies = {
                "Pre-processing": [
                    "Resampling to balance dataset",
                    "Feature selection to remove discriminatory attributes",
                    "Synthetic data generation for underrepresented groups"
                ],
                "In-processing": [
                    "Fairness constraints in optimization",
                    "Adversarial debiasing",
                    "Fair representation learning"
                ],
                "Post-processing": [
                    "Threshold optimization",
                    "Calibration adjustment",
                    "Output modification for fairness"
                ]
            }
            
            for stage, methods in strategies.items():
                st.subheader(f"{stage} Techniques")
                for method in methods:
                    st.write(f"• {method}")