import streamlit as st


def app():

    st.title("ℹ️ About")

    # ==========================================================
    # Project Overview
    # ==========================================================

    st.header("📖 Project Overview")

    st.write("""
The **Airport Luggage Delay Prediction System** is an Industry 4.0
Machine Learning application designed to predict baggage handling
delays using operational, environmental, and equipment-related
parameters.

The application combines feature engineering, machine learning,
and interactive visualization to support baggage handling
operations with data-driven decision making.
""")

    # ==========================================================
    # Objectives
    # ==========================================================

    st.markdown("---")

    st.header("🎯 Objectives")

    objectives = [
        "Predict baggage handling delay using Machine Learning.",
        "Monitor conveyor operational conditions.",
        "Analyze the effect of bag characteristics on delay.",
        "Improve airport baggage handling efficiency.",
        "Provide an interactive prediction dashboard.",
        "Support Industry 4.0 smart airport applications."
    ]

    for obj in objectives:
        st.markdown(f"✅ {obj}")

    # ==========================================================
    # Workflow
    # ==========================================================

    st.markdown("---")

    st.header("🔄 Application Workflow")

    st.code("""
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Feature Engineering
      │
      ▼
Model Training
      │
      ▼
Random Forest Model
      │
      ▼
Streamlit Deployment
      │
      ▼
Delay Prediction
""")

    # ==========================================================
    # Technologies
    # ==========================================================

    st.markdown("---")

    st.header("🛠 Technologies Used")

    tech_col1, tech_col2 = st.columns(2)

    with tech_col1:

        st.markdown("""
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
        """)

    with tech_col2:

        st.markdown("""
- Streamlit
- Random Forest Regressor
- Feature Engineering
- Machine Learning Pipeline
- Data Visualization
        """)

    # ==========================================================
    # Machine Learning Summary
    # ==========================================================

    st.markdown("---")

    st.header("🤖 Machine Learning Summary")

    col1, col2 = st.columns(2)

    with col1:

        st.metric("Algorithm", "Random Forest")

        st.metric("Features", "57")

        st.metric("Target", "delay_s")

    with col2:

        st.metric("R² Score", "0.990")

        st.metric("CV R²", "0.989")

        st.metric("Prediction", "Regression")

    # ==========================================================
    # Project Features
    # ==========================================================

    st.markdown("---")

    st.header("✨ Application Features")

    features = [
        "Interactive Dashboard",
        "Real-time Delay Prediction",
        "Feature Engineering in Deployment",
        "Model Performance Dashboard",
        "Feature Importance Analysis",
        "Dataset Explorer",
        "Professional Streamlit Interface"
    ]

    for feature in features:
        st.markdown(f"⭐ {feature}")

    # ==========================================================
    # Developer Information
    # ==========================================================

    st.markdown("---")

    st.header("👨‍💻 Developer")

    st.info("""
**Project**

Airport Luggage Delay Prediction System

**Machine Learning Model**

Random Forest Regressor

**Framework**

Streamlit

**Purpose**

Educational, Research and Demonstration Project for
Industry 4.0 Smart Airport Systems.
""")

    # ==========================================================
    # Footer
    # ==========================================================

    st.markdown("---")

    st.caption(
        "Airport Luggage Delay Prediction System | Machine Learning Dashboard | Streamlit"
    )
