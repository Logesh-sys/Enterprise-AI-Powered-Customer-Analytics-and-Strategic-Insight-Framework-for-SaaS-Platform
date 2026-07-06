import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# Load Data
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv("Customer_Intelligence_Profile.csv")


def show_page():

    df = load_data()

    st.title("📊 Executive Dashboard")
    st.caption("Enterprise Customer Intelligence Overview")

    st.divider()

    # =====================================================
    # Sidebar Filters
    # =====================================================

    st.sidebar.header("Dashboard Filters")

    cluster = st.sidebar.multiselect(
        "Customer Segment",
        options=sorted(df["Cluster_Label"].unique()),
        default=sorted(df["Cluster_Label"].unique())
    )

    engagement = st.sidebar.multiselect(
        "Engagement Level",
        options=sorted(df["Engagement_Level"].unique()),
        default=sorted(df["Engagement_Level"].unique())
    )

    filtered_df = df[
        (df["Cluster_Label"].isin(cluster)) &
        (df["Engagement_Level"].isin(engagement))
    ]

    # =====================================================
    # KPI Cards
    # =====================================================

    st.subheader("📌 Key Business Metrics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Customers",
        f"{len(filtered_df):,}"
    )

    c2.metric(
        "High Risk",
        (filtered_df["Risk_Score"] >= 70).sum()
    )

    c3.metric(
        "Average Revenue",
        f"${filtered_df['Predicted_Next_Quarter_Revenue'].mean():,.0f}"
    )

    c4.metric(
        "Avg Churn Probability",
        f"{filtered_df['Churn_Probability'].mean()*100:.2f}%"
    )

    st.divider()

    # =====================================================
    # Charts Row 1
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            filtered_df,
            x="Risk_Score",
            nbins=25,
            color_discrete_sequence=["crimson"],
            title="Risk Score Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        segment = (
            filtered_df["Cluster_Label"]
            .value_counts()
            .reset_index()
        )

        segment.columns = ["Segment", "Customers"]

        fig = px.bar(
            segment,
            x="Segment",
            y="Customers",
            color="Customers",
            title="Customer Segments"
        )

        st.plotly_chart(fig, use_container_width=True)

    # =====================================================
    # Charts Row 2
    # =====================================================

    col3, col4 = st.columns(2)

    with col3:

        fig = px.scatter(
            filtered_df,
            x="Risk_Score",
            y="Predicted_Next_Quarter_Revenue",
            color="Cluster_Label",
            size="Revenue_Potential_Score",
            hover_data=["Customer_ID"],
            title="Risk vs Revenue"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col4:

        fig = px.pie(
            filtered_df,
            names="Engagement_Level",
            title="Engagement Level"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # =====================================================
    # Revenue Potential
    # =====================================================

    st.subheader("💰 Revenue Potential")

    fig = px.histogram(
        filtered_df,
        x="Revenue_Potential_Score",
        nbins=20,
        color_discrete_sequence=["green"]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # =====================================================
    # High Risk Customers
    # =====================================================

    st.subheader("🚨 Top 15 High Risk Customers")

    high_risk = (
        filtered_df
        .sort_values("Risk_Score", ascending=False)
        .head(15)
    )

    st.dataframe(
        high_risk[
            [
                "Customer_ID",
                "Cluster_Label",
                "Risk_Score",
                "Churn_Probability",
                "Predicted_Next_Quarter_Revenue",
                "Revenue_Potential_Score",
                "Engagement_Level"
            ]
        ],
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # Search Customer
    # =====================================================

    st.subheader("🔍 Customer Lookup")

    customer = st.selectbox(
        "Select Customer",
        filtered_df["Customer_ID"]
    )

    customer_df = filtered_df[
        filtered_df["Customer_ID"] == customer
    ]

    st.dataframe(
        customer_df,
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # Full Dataset
    # =====================================================

    with st.expander("📄 View Complete Dataset"):

        st.dataframe(
            filtered_df,
            use_container_width=True
        )