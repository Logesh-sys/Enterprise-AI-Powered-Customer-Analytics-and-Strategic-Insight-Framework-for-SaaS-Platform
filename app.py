import streamlit as st

# Import all pages
import mypages.dashboard as dashboard
import mypages.churn as churn
import mypages.revenue as revenue
import mypages.segmentation as segmentation
import mypages.advisor as advisor
import mypages.about as about

# ===================================================
# Page Configuration
# ===================================================

st.set_page_config(
    page_title="Enterprise AI Customer Analytics",
    page_icon="🚀",
    layout="wide"
)

# ===================================================
# Sidebar
# ===================================================

st.sidebar.title("🚀 Enterprise AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📊 Dashboard",
        "⚠️ Churn Prediction",
        "💰 Revenue Forecast",
        "👥 Customer Segmentation",
        "🤖 AI Business Advisor",
        "ℹ️ About"
    ]
)

# ===================================================
# HOME
# ===================================================

if page == "🏠 Home":

    st.title("🚀 Enterprise AI-Powered Customer Analytics")

    st.subheader("Strategic Insight Framework for SaaS Platforms")

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Customers", "5,000")
    c2.metric("ML Models", "3")
    c3.metric("AI Model", "Llama 3.2")
    c4.metric("LLM", "Ollama")

    st.divider()

    st.header("📌 Project Overview")

    st.markdown("""
This project integrates **Machine Learning**, **Customer Analytics**, and **Generative AI**
to generate business insights for SaaS companies.

### Features

- ✅ Customer Churn Prediction
- ✅ Revenue Forecasting
- ✅ Customer Segmentation
- ✅ Customer Intelligence Fusion
- ✅ Risk & Opportunity Scoring
- ✅ AI Business Advisor (Llama 3.2)

---

### Workflow

Customer Data

⬇

Data Cleaning

⬇

Feature Engineering

⬇

Machine Learning Models

⬇

Customer Intelligence

⬇

Generative AI Insights

⬇

Business Decision Support
""")

# ===================================================
# DASHBOARD
# ===================================================

elif page == "📊 Dashboard":
    dashboard.show_page()

# ===================================================
# CHURN
# ===================================================

elif page == "⚠️ Churn Prediction":
    churn.show_page()

# ===================================================
# REVENUE
# ===================================================

elif page == "💰 Revenue Forecast":
    revenue.show_page()

# ===================================================
# SEGMENTATION
# ===================================================

elif page == "👥 Customer Segmentation":
    segmentation.show_page()

# ===================================================
# ADVISOR
# ===================================================

elif page == "🤖 AI Business Advisor":
    advisor.show_page()

# ===================================================
# ABOUT
# ===================================================

elif page == "ℹ️ About":
    about.show_page()