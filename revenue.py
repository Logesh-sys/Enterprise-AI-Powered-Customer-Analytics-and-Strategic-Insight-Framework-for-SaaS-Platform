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
# Revenue Forecast Page
# ==========================================

def show_page():

    df = load_data()

    st.title("💰 Revenue Forecast")

    st.markdown(
        "Predicted revenue insights generated using the machine learning regression model."
    )

    st.divider()

    # ==========================================
    # KPI Cards
    # ==========================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Customers",
        len(df)
    )

    c2.metric(
        "Total Forecast Revenue",
        f"${df['Next_Quarter_Revenue_USD'].sum():,.0f}"
    )

    c3.metric(
        "Average Revenue",
        f"${df['Next_Quarter_Revenue_USD'].mean():,.0f}"
    )

    c4.metric(
        "Maximum Revenue",
        f"${df['Next_Quarter_Revenue_USD'].max():,.0f}"
    )

    st.divider()

    # ==========================================
    # Revenue Distribution
    # ==========================================

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            df,
            x="Next_Quarter_Revenue_USD",
            nbins=30,
            title="Revenue Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        revenue_cluster = (
            df.groupby("Cluster_Label")["Next_Quarter_Revenue_USD"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            revenue_cluster,
            x="Cluster_Label",
            y="Next_Quarter_Revenue_USD",
            color="Cluster_Label",
            title="Revenue by Customer Segment"
        )

        st.plotly_chart(fig, use_container_width=True)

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
        title="Health Score vs Forecast Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ==========================================
    # Top Revenue Customers
    # ==========================================

    st.subheader("🏆 Top 20 Revenue Customers")

    top = df.sort_values(
        "Next_Quarter_Revenue_USD",
        ascending=False
    )

    display_cols = [
        "Customer_ID",
        "Cluster_Label",
        "Health_Score",
        "Total_Transactions",
        "Next_Quarter_Revenue_USD"
    ]

    display_cols = [c for c in display_cols if c in df.columns]

    st.dataframe(
        top[display_cols].head(20),
        use_container_width=True
    )

    st.divider()

    # ==========================================
    # Customer Revenue Explorer
    # ==========================================

    st.subheader("🔍 Customer Revenue Explorer")

    customer = st.selectbox(
        "Select Customer",
        df["Customer_ID"]
    )

    result = df[df["Customer_ID"] == customer]

    st.dataframe(
        result,
        use_container_width=True
    )

    st.divider()

    # ==========================================
    # Download
    # ==========================================

    st.download_button(
        "📥 Download Revenue Forecast",
        data=df.to_csv(index=False),
        file_name="Revenue_Forecast.csv",
        mime="text/csv"
    )

    st.divider()

    # ==========================================
    # Complete Dataset
    # ==========================================

    st.subheader("Revenue Forecast Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )