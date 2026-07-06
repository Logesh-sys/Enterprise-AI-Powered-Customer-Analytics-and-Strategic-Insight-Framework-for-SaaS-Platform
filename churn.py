import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# Load Data
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("churn_predictions.csv")


# ==========================================
# Churn Page
# ==========================================

def show_page():

    df = load_data()

    st.title("⚠️ Customer Churn Prediction")
    st.markdown("Analyze customer churn risk using machine learning predictions.")

    st.divider()

    # ==========================================
    # KPI Cards
    # ==========================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Customers",
        len(df)
    )

    c2.metric(
        "Predicted Churn",
        int(df["Predicted_Churn"].sum())
    )

    c3.metric(
        "Average Probability",
        f"{df['Churn_Probability'].mean()*100:.2f}%"
    )

    c4.metric(
        "High Risk (>70%)",
        int((df["Churn_Probability"] >= 0.70).sum())
    )

    st.divider()

    # ==========================================
    # Charts
    # ==========================================

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            df,
            x="Churn_Probability",
            nbins=25,
            color="Predicted_Churn",
            title="Churn Probability Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        churn_summary = (
            df["Predicted_Churn"]
            .value_counts()
            .rename(index={0: "No Churn", 1: "Churn"})
            .reset_index()
        )

        churn_summary.columns = ["Prediction", "Customers"]

        fig = px.pie(
            churn_summary,
            names="Prediction",
            values="Customers",
            title="Predicted Churn"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ==========================================
    # High Risk Customers
    # ==========================================

    st.subheader("🚨 Top 20 High Risk Customers")

    high_risk = df.sort_values(
        by="Churn_Probability",
        ascending=False
    )

    display_columns = [
        "Customer_ID",
        "Cluster_Label",
        "Health_Score",
        "Renewal_Probability",
        "Actual_Churn",
        "Predicted_Churn",
        "Churn_Probability"
    ]

    # Keep only columns that actually exist
    display_columns = [col for col in display_columns if col in df.columns]

    st.dataframe(
        high_risk[display_columns].head(20),
        use_container_width=True
    )

    st.divider()

    # ==========================================
    # Customer Explorer
    # ==========================================

    st.subheader("🔍 Customer Explorer")

    customer_id = st.selectbox(
        "Select Customer ID",
        df["Customer_ID"]
    )

    customer = df[df["Customer_ID"] == customer_id]

    st.dataframe(
        customer,
        use_container_width=True
    )

    st.divider()

    # ==========================================
    # Download
    # ==========================================

    st.download_button(
        label="📥 Download Predictions",
        data=df.to_csv(index=False),
        file_name="churn_predictions.csv",
        mime="text/csv"
    )

    st.divider()

    # ==========================================
    # Complete Dataset
    # ==========================================

    st.subheader("Prediction Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )