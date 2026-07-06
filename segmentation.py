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
# Customer Segmentation Page
# ==========================================

def show_page():

    df = load_data()

    st.title("👥 Customer Segmentation")

    st.markdown(
        "Analyze customer segments generated using Machine Learning clustering."
    )

    st.divider()

    # ==========================================
    # KPI Cards
    # ==========================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Customers", len(df))
    c2.metric("Segments", df["Cluster_Label"].nunique())
    c3.metric("Avg Health Score", f"{df['Health_Score'].mean():.1f}")
    c4.metric("Avg Revenue", f"${df['Next_Quarter_Revenue_USD'].mean():,.0f}")

    st.divider()

    # ==========================================
    # Segment Distribution
    # ==========================================

    col1, col2 = st.columns(2)

    with col1:

        cluster_count = (
            df["Cluster_Label"]
            .value_counts()
            .reset_index()
        )

        cluster_count.columns = ["Cluster", "Customers"]

        fig = px.bar(
            cluster_count,
            x="Cluster",
            y="Customers",
            color="Cluster",
            title="Customer Distribution by Segment"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.pie(
            cluster_count,
            names="Cluster",
            values="Customers",
            title="Segment Share"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ==========================================
    # Segment Comparison
    # ==========================================

    segment_summary = (
        df.groupby("Cluster_Label")
        .agg({
            "Health_Score": "mean",
            "Next_Quarter_Revenue_USD": "mean",
            "Churn_Probability": "mean",
            "Total_Transactions": "mean"
        })
        .reset_index()
    )

    st.subheader("📊 Segment Performance")

    st.dataframe(
        segment_summary.round(2),
        use_container_width=True
    )

    st.divider()

    # ==========================================
    # Scatter Plot
    # ==========================================

    fig = px.scatter(
        df,
        x="Health_Score",
        y="Next_Quarter_Revenue_USD",
        color="Cluster_Label",
        size="Total_Transactions",
        hover_data=["Customer_ID"],
        title="Customer Segments"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ==========================================
    # Segment Explorer
    # ==========================================

    st.subheader("🔍 Segment Explorer")

    segment = st.selectbox(
        "Select Customer Segment",
        sorted(df["Cluster_Label"].unique())
    )

    segment_df = df[df["Cluster_Label"] == segment]

    st.dataframe(
        segment_df,
        use_container_width=True
    )

    st.divider()

    # ==========================================
    # Business Insights
    # ==========================================

    st.subheader("💡 Business Insights")

    avg_churn = segment_df["Churn_Probability"].mean()
    avg_revenue = segment_df["Next_Quarter_Revenue_USD"].mean()

    if avg_churn > 0.7:
        st.error(
            "High churn-risk segment. Consider retention campaigns and proactive customer success engagement."
        )
    elif avg_revenue > df["Next_Quarter_Revenue_USD"].mean():
        st.success(
            "High-value customer segment. Focus on upselling and premium product offerings."
        )
    else:
        st.info(
            "Moderate-value segment. Increase engagement through personalized onboarding and feature adoption."
        )

    st.divider()

    # ==========================================
    # Download
    # ==========================================

    st.download_button(
        "📥 Download Segmentation Data",
        data=segment_df.to_csv(index=False),
        file_name="customer_segmentation.csv",
        mime="text/csv"
    )

    st.divider()

    # ==========================================
    # Full Dataset
    # ==========================================

    st.subheader("Complete Segmentation Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )