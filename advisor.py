import streamlit as st
import pandas as pd
import requests

# ==========================================================
# Load Customer Intelligence Profile
# ==========================================================

@st.cache_data
def load_data():
    return pd.read_csv("Customer_Intelligence_Profile.csv")


# ==========================================================
# Ollama Function
# ==========================================================

def ask_llama(prompt):

    url = "http://localhost:11434/api/generate"

    payload = {
    "model": "llama3.2:3b",
    "prompt": prompt,
    "stream": False
}

    try:

        response = requests.post(url, json=payload, timeout=180)

        if response.status_code == 200:
            return response.json()["response"]

        return f"Error {response.status_code}: {response.text}"

    except Exception as e:

        return f"Connection Error:\n{e}"


# ==========================================================
# AI Advisor
# ==========================================================

def show_page():

    df = load_data()

    st.title("🤖 AI Business Advisor")

    st.markdown(
        "Enterprise Business Advisor powered by **Llama 3.2 (Ollama)**"
    )

    st.divider()

    # ================================
    # KPI Cards
    # ================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Customers", len(df))

    c2.metric(
        "High Risk Customers",
        int((df["Risk_Score"] >= 70).sum())
    )

    c3.metric(
        "Average Revenue",
        f"${df['Predicted_Next_Quarter_Revenue'].mean():,.0f}"
    )

    c4.metric(
        "Average Churn",
        f"{df['Churn_Probability'].mean()*100:.2f}%"
    )

    st.divider()

    st.subheader("Example Questions")

    st.info("""
• Which customer segment has the highest churn risk?

• Which customers should receive premium support?

• Which segment generates the highest revenue?

• Give executive business recommendations.

• How can we reduce churn?

• Suggest marketing strategies for each segment.

• Which segment has the highest revenue potential?

• Summarize the overall business health.
""")

    question = st.text_area(
        "Ask the AI Business Advisor",
        height=180
    )

    if st.button("Generate Recommendation"):

        with st.spinner("Llama 3.2 is analyzing your customer intelligence..."):

            summary = f"""

Enterprise Customer Intelligence Summary

Total Customers:
{len(df)}

Average Churn Probability:
{df['Churn_Probability'].mean():.3f}

Average Revenue:
{df['Predicted_Next_Quarter_Revenue'].mean():.2f}

Highest Revenue:
{df['Predicted_Next_Quarter_Revenue'].max():.2f}

Average Risk Score:
{df['Risk_Score'].mean():.2f}

Average Revenue Potential:
{df['Revenue_Potential_Score'].mean():.2f}

Average Engagement Score:
{df['Engagement_Score'].mean():.2f}

Customer Segments:
{df['Cluster_Label'].value_counts().to_dict()}

Engagement Levels:
{df['Engagement_Level'].value_counts().to_dict()}
"""

            prompt = f"""
You are an experienced SaaS Business Consultant.

Below is the Customer Intelligence Summary generated from machine learning models.

{summary}

User Question:

{question}

Provide the answer using this format.

# Executive Summary

# Business Insights

# Strategic Recommendations

# Expected Business Impact

Write professionally.
"""

            answer = ask_llama(prompt)

        st.success("Recommendation Generated Successfully")

        st.markdown("## 🤖 AI Recommendation")

        st.markdown(answer)

    st.divider()

    st.subheader("Customer Intelligence Preview")

    st.dataframe(df.head(20), use_container_width=True)