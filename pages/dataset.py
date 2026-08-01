# ========================================
# Import Section
# ========================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ========================================
# Load the dataset
# ========================================

@st.cache_data
def load_dataset():
    return pd.read_csv("/home/acdsd10/Desktop/GA/data/cleaned_luggage_dataset.csv")

def app():

    st.title("📂 Dataset Explorer")

    st.markdown("---")

    df = load_dataset()

    st.subheader("📊 Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())

    st.markdown("---")

    st.subheader("👀 Dataset Preview")

    rows = st.selectbox("Show Rows", [5, 10, 20, 50], index=1)

    st.dataframe(df.head(rows), use_container_width=True)

    st.markdown("---")

    st.subheader("📋 Column Information")

    column_info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(column_info, use_container_width=True, hide_index=True)

    st.markdown("---")

    st.subheader("📈 Statistical Summary")

    st.dataframe(df.describe(include="all"), use_container_width=True)

    st.markdown("---")

    st.subheader("❓ Missing Value Analysis")

    missing = pd.DataFrame({
        "Feature": df.columns,
        "Missing": df.isnull().sum()
    })

    missing = missing.sort_values(by="Missing", ascending=False)

    st.dataframe(missing, use_container_width=True, hide_index=True)

    st.markdown("---")

    st.subheader("📊 Feature Distribution")

    numeric_columns = df.select_dtypes(include="number").columns.tolist()

    selected_feature = st.selectbox(
        "Select Numeric Feature",
        numeric_columns
    )

    fig, ax = plt.subplots(figsize=(8,4))

    ax.hist(df[selected_feature].dropna(), bins=30)

    ax.set_xlabel(selected_feature)
    ax.set_ylabel("Frequency")

    st.pyplot(fig)

    st.markdown("---")

    st.subheader("🔗 Correlation with Target")

    target = "delay_s"

    if target in df.columns:

        corr = (
            df.corr(numeric_only=True)[target]
            .sort_values(ascending=False)
            .reset_index()
        )

        corr.columns = ["Feature", "Correlation"]

        st.dataframe(
            corr,
            use_container_width=True,
            hide_index=True
        )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(label="📥 Download Dataset", data=csv, file_name="cleaned_luggage_dataset.csv", mime="text/csv")