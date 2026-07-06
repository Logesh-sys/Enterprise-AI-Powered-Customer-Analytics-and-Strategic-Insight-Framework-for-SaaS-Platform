import streamlit as st


def show_page():

    st.title("ℹ️ About")

    st.markdown(
        """
        ## Enterprise AI-Powered Customer Analytics &
        Strategic Insight Framework

        This project demonstrates how **Machine Learning**, **Business Intelligence**,
        and **Generative AI** can be integrated into a single decision-support platform
        for SaaS organizations.

        It helps business leaders identify customer risks, forecast revenue,
        understand customer segments, and generate AI-driven business recommendations.
        """
    )

    st.divider()

    # =====================================================
    # Project Highlights
    # =====================================================

    st.subheader("🚀 Project Highlights")

    col1, col2 = st.columns(2)

    with col1:

        st.success("""
### Machine Learning

- Customer Churn Prediction
- Revenue Forecasting
- Customer Segmentation
- Risk Scoring
- Revenue Potential Analysis
""")

    with col2:

        st.info("""
### AI & Analytics

- Customer Intelligence Dashboard
- Executive Business Insights
- AI Business Advisor (Llama 3.2)
- Interactive Visualizations
- Strategic Recommendations
""")

    st.divider()

    # =====================================================
    # Technologies
    # =====================================================

    st.subheader("🛠 Technology Stack")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:
        st.markdown("""
### Data Science

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
""")

    with tech2:
        st.markdown("""
### Visualization

- Streamlit
- Plotly
- Matplotlib
- Seaborn
""")

    with tech3:
        st.markdown("""
### AI

- Ollama
- Llama 3.2 (3B)
- Prompt Engineering
- Business Intelligence
""")

    st.divider()

    # =====================================================
    # ML Models
    # =====================================================

    st.subheader("📊 Machine Learning Models")

    st.table(
        {
            "Model": [
                "Customer Churn Prediction",
                "Revenue Forecasting",
                "Customer Segmentation",
                "AI Business Advisor"
            ],
            "Technique": [
                "Gradient Boosting",
                "Regression",
                "K-Means Clustering",
                "Llama 3.2 via Ollama"
            ]
        }
    )

    st.divider()

    # =====================================================
    # Workflow
    # =====================================================

    st.subheader("📌 Solution Workflow")

    st.code(
"""
Customer Data
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Machine Learning Models
      │
      ├── Churn Prediction
      ├── Revenue Forecast
      └── Customer Segmentation
      │
      ▼
Customer Intelligence Profile
      │
      ▼
Executive Dashboard
      │
      ▼
AI Business Advisor
      │
      ▼
Strategic Business Recommendations
""",
        language="text"
    )

    st.divider()

    # =====================================================
    # Business Value
    # =====================================================

    st.subheader("💼 Business Value")

    st.markdown("""
This solution enables organizations to:

- Reduce customer churn proactively
- Improve revenue forecasting accuracy
- Identify high-value customer segments
- Prioritize customers based on business risk
- Support executive decision-making using AI
- Generate actionable recommendations through Llama 3.2
""")

    st.divider()

    # =====================================================
    # Author
    # =====================================================

    st.subheader("👨‍💻 Developer")

    st.info("""
**Project:** Enterprise AI-Powered Customer Analytics & Strategic Insight Framework

**Developed using**

- Machine Learning
- Streamlit
- Plotly
- Ollama
- Llama 3.2
- Python
""")