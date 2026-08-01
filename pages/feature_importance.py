# ========================================
# Import Section
# ========================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ========================================
# Load the Feature importance
# ========================================

@st.cache_data
def load_feature_importance():
    return pd.read_csv("/home/acdsd10/Desktop/GA/data/Feature_Importance.csv")


def app():

    st.title("🌟 Feature Importance Dashboard")

    st.markdown("---")

    importance = load_feature_importance()

    importance = importance.sort_values(by="Importance", ascending=False)

    top10 = importance.head(10)

    col1, col2 = st.columns(2)

    col1.metric("Total Features", len(importance))

    col2.metric("Top Feature", importance.iloc[0]["Feature"])

    st.markdown("---")

    st.subheader("📊 Top 10 Important Features")

    st.dataframe(
        top10,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("📈 Top 10 Feature Importance")

    fig, ax = plt.subplots(figsize=(10,6))

    ax.barh(
        top10["Feature"],
        top10["Importance"]
    )

    ax.invert_yaxis()

    ax.set_xlabel("Importance Score")

    ax.set_ylabel("Feature")

    st.pyplot(fig)

    top10["Contribution (%)"] = (
        top10["Importance"]
        / top10["Importance"].sum()
    ) * 100

    st.subheader("📋 Contribution (%)")

    st.dataframe(
        top10[["Feature","Contribution (%)"]],
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("📝 Interpretation")

    st.info(
    """
    The Random Forest Regressor ranks features according to
    their contribution in reducing prediction error.

    Higher importance values indicate greater influence on
    the predicted baggage handling delay.

    The model identified throughput, inter-arrival time,
    and conveyor operating conditions as the primary factors
    affecting system delay.
    """
    )

    st.subheader("💡 Model Insights")

    st.success(
    """
    ✔ Throughput is the dominant operational factor.

    ✔ Inter-arrival time strongly influences congestion.

    ✔ Conveyor load contributes to baggage delays.

    ✔ Motor health and environmental conditions have
    secondary influence.

    ✔ Bag dimensions affect delay only under high traffic.
    """
    )

    with st.expander("📄 View All Feature Importance"):

        st.dataframe(
            importance,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("---")

    # st.metric("Total Features", len(importance))

    # st.metric("Most Important Feature", importance.iloc[0]["Feature"])