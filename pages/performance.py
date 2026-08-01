# ========================================
# Import Section
# ========================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ========================================
# Load Model Comparison
# ========================================

@st.cache_data
def load_results():
    return pd.read_csv("/home/acdsd10/Desktop/GA/data/Model_Comparison.csv")

results = load_results()

def app():

    st.title("📈 Model Performance Dashboard")

    st.markdown("---")

    best_model = results.loc[results["Model"] == "Random Forest"].iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "MAE",
        f"{best_model['MAE']:.4f}"
    )

    col2.metric(
        "RMSE",
        f"{best_model['RMSE']:.4f}"
    )

    col3.metric(
        "R² Score",
        f"{best_model['R2']:.4f}"
    )

    col4.metric(
        "CV R²",
        f"{best_model['CV_R2']:.4f}"
    )

    st.markdown("---")

    st.success(
        """
    🏆 **Selected Model**

    **Random Forest Regressor**

    This model achieved the highest prediction accuracy
    among all evaluated machine learning algorithms.
    """
    )

    # ========================================
    # Model Comparison Table
    # ========================================

    st.markdown("## 📊 Model Comparison")

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )

    # ========================================
    # MAE Comparison plot
    # ========================================

    st.markdown("## 📈 MAE Comparison")

    fig, ax = plt.subplots(figsize=(9,4))

    ax.bar(
        results["Model"],
        results["MAE"]
    )

    ax.set_ylabel("MAE")
    ax.set_xlabel("Model")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    # ========================================
    # RMSE Comparison plot
    # ========================================

    st.markdown("## 📈 RMSE Comparison")

    fig, ax = plt.subplots(figsize=(9,4))

    ax.bar(
        results["Model"],
        results["RMSE"]
    )

    ax.set_ylabel("RMSE")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    # ========================================
    # R2 Comparison plot
    # ========================================

    st.markdown("## 📈 R² Score Comparison")

    fig, ax = plt.subplots(figsize=(9,4))

    ax.bar(
        results["Model"],
        results["R2"]
    )

    ax.set_ylabel("R² Score")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    # ========================================
    # Model Ranking
    # ========================================

    st.markdown("## 🏅 Model Ranking")

    ranking = results.sort_values(
        by="R2",
        ascending=False
    )

    ranking.insert(
        0,
        "Rank",
        range(1, len(ranking)+1)
    )

    st.dataframe(
        ranking,
        use_container_width=True,
        hide_index=True
    )

    # ========================================
    # Final Summary
    # ========================================

    st.markdown("---")

    st.info(
    """
    ### Final Model Summary

    • Selected Algorithm : Random Forest Regressor

    • Features Used : 57

    • Training/Test Split : 80/20

    • Feature Engineering : Yes

    • Hyperparameter Tuning : No

    • Deployment Pipeline : pipeline.pkl

    • Prediction Type : Regression
    """
    )