"""
Interactive Machine Learning Dashboard
"""

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report
import plotly.express as px
import plotly.graph_objects as go
import joblib
import os

class MLDashboard:
    def render_page(self):
        st.title("📊 Predictive Analytics Dashboard")
        st.markdown("Train and evaluate machine learning models")
        
        tabs = st.tabs(["📤 Data Upload", "🔧 Train Model", "📈 Evaluate", "🎯 Predict"])
        
        with tabs[0]:
            self.data_upload_tab()
        
        with tabs[1]:
            self.train_model_tab()
        
        with tabs[2]:
            self.evaluate_tab()
        
        with tabs[3]:
            self.predict_tab()
    
    def data_upload_tab(self):
        st.header("Upload Dataset")
        
        # Option to use sample data
        use_sample = st.checkbox("Use sample dataset (Iris)")
        
        if use_sample:
            from sklearn.datasets import load_iris
            data = load_iris()
            df = pd.DataFrame(data.data, columns=data.feature_names)
            df['target'] = data.target
            st.session_state['data'] = df
            st.success("✅ Sample dataset loaded")
        else:
            uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
            if uploaded_file:
                df = pd.read_csv(uploaded_file)
                st.session_state['data'] = df
                st.success(f"✅ Dataset loaded: {len(df)} rows, {len(df.columns)} columns")
        
        # Display data
        if 'data' in st.session_state:
            st.subheader("Data Preview")
            st.dataframe(st.session_state['data'].head())
            
            # Basic statistics
            st.subheader("Dataset Statistics")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", len(st.session_state['data']))
            with col2:
                st.metric("Columns", len(st.session_state['data'].columns))
            with col3:
                st.metric("Missing Values", st.session_state['data'].isnull().sum().sum())
            
            # Data distribution
            st.subheader("Data Distribution")
            numeric_cols = st.session_state['data'].select_dtypes(include=[np.number]).columns
            selected_col = st.selectbox("Select column to visualize:", numeric_cols)
            
            fig = px.histogram(st.session_state['data'], x=selected_col, nbins=30)
            st.plotly_chart(fig, use_container_width=True)
    
    def train_model_tab(self):
        st.header("Train Machine Learning Model")
        
        if 'data' not in st.session_state:
            st.warning("Please upload data first")
            return
        
        df = st.session_state['data']
        
        # Select features and target
        columns = df.columns.tolist()
        target_col = st.selectbox("Select target column:", columns)
        feature_cols = st.multiselect("Select feature columns:", 
                                      [c for c in columns if c != target_col],
                                      default=[c for c in columns if c != target_col])
        
        if not feature_cols:
            st.warning("Please select at least one feature column")
            return
        
        # Model parameters
        st.subheader("Model Configuration")
        col1, col2 = st.columns(2)
        with col1:
            model_type = st.selectbox("Model Type:", 
                ["Random Forest", "Decision Tree", "Logistic Regression", "SVM"])
            test_size = st.slider("Test Set Size", 0.1, 0.5, 0.2)
        
        with col2:
            if model_type == "Random Forest":
                n_estimators = st.number_input("Number of Trees", 10, 200, 100)
                max_depth = st.number_input("Max Depth", 1, 20, 10)
        
        if st.button("🚀 Train Model", type="primary"):
            with st.spinner("Training model..."):
                # Prepare data
                X = df[feature_cols]
                y = df[target_col]
                
                # Split data
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=test_size, random_state=42
                )
                
                # Train model
                if model_type == "Random Forest":
                    model = RandomForestClassifier(
                        n_estimators=n_estimators,
                        max_depth=max_depth,
                        random_state=42
                    )
                
                model.fit(X_train, y_train)
                
                # Make predictions
                y_pred = model.predict(X_test)
                
                # Calculate metrics
                accuracy = accuracy_score(y_test, y_pred)
                f1 = f1_score(y_test, y_pred, average='weighted')
                
                # Store in session state
                st.session_state['model'] = model
                st.session_state['X_test'] = X_test
                st.session_state['y_test'] = y_test
                st.session_state['y_pred'] = y_pred
                st.session_state['feature_cols'] = feature_cols
                
                # Display results
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Accuracy", f"{accuracy:.3f}")
                with col2:
                    st.metric("F1-Score", f"{f1:.3f}")
                with col3:
                    st.metric("Training Samples", len(X_train))
                
                st.success("✅ Model trained successfully!")
                
                # Save model option
                if st.button("💾 Save Model"):
                    os.makedirs("data/models", exist_ok=True)
                    joblib.dump(model, "data/models/model.pkl")
                    st.success("Model saved to data/models/model.pkl")
    
    def evaluate_tab(self):
        st.header("Model Evaluation")
        
        if 'model' not in st.session_state:
            st.warning("Please train a model first")
            return
        
        # Get stored values
        y_test = st.session_state['y_test']
        y_pred = st.session_state['y_pred']
        model = st.session_state['model']
        X_test = st.session_state['X_test']
        
        # Confusion Matrix
        st.subheader("Confusion Matrix")
        from sklearn.metrics import confusion_matrix
        cm = confusion_matrix(y_test, y_pred)
        
        fig = px.imshow(cm, text_auto=True, color_continuous_scale='Blues')
        fig.update_layout(title="Confusion Matrix")
        st.plotly_chart(fig, use_container_width=True)
        
        # Feature Importance (for tree-based models)
        if hasattr(model, 'feature_importances_'):
            st.subheader("Feature Importance")
            importance_df = pd.DataFrame({
                'feature': st.session_state['feature_cols'],
                'importance': model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            fig = px.bar(importance_df, x='importance', y='feature', orientation='h')
            fig.update_layout(title="Feature Importance", height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        # Classification Report
        st.subheader("Classification Report")
        report = classification_report(y_test, y_pred, output_dict=True)
        report_df = pd.DataFrame(report).transpose()
        st.dataframe(report_df)
        
        # Model Performance Over Time (simulated)
        st.subheader("Performance Metrics")
        metrics_data = {
            'Metric': ['Accuracy', 'Precision', 'Recall', 'F1-Score'],
            'Score': [
                accuracy_score(y_test, y_pred),
                report_df.loc['weighted avg', 'precision'],
                report_df.loc['weighted avg', 'recall'],
                report_df.loc['weighted avg', 'f1-score']
            ]
        }
        
        metrics_df = pd.DataFrame(metrics_data)
        fig = go.Figure(data=[
            go.Bar(x=metrics_df['Metric'], y=metrics_df['Score'])
        ])
        fig.update_layout(title="Model Performance Metrics", yaxis_range=[0, 1])
        st.plotly_chart(fig, use_container_width=True)
    
    def predict_tab(self):
        st.header("Make Predictions")
        
        if 'model' not in st.session_state:
            st.warning("Please train a model first")
            return
        
        st.subheader("Enter Values for Prediction")
        
        # Create input fields for each feature
        input_data = {}
        cols = st.columns(2)
        for i, feature in enumerate(st.session_state['feature_cols']):
            with cols[i % 2]:
                input_data[feature] = st.number_input(
                    f"{feature}:",
                    value=0.0
                )
        
        if st.button("🎯 Predict", type="primary"):
            # Prepare input
            input_df = pd.DataFrame([input_data])
            
            # Make prediction
            prediction = st.session_state['model'].predict(input_df)[0]
            probability = st.session_state['model'].predict_proba(input_df)[0]
            
            # Display result
            st.success(f"Prediction: **{prediction}**")
            
            # Show probabilities
            st.subheader("Prediction Probabilities")
            prob_df = pd.DataFrame({
                'Class': range(len(probability)),
                'Probability': probability
            })
            
            fig = px.bar(prob_df, x='Class', y='Probability')
            fig.update_layout(title="Class Probabilities")
            st.plotly_chart(fig, use_container_width=True)