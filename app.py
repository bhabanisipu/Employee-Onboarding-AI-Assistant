import streamlit as st

st.set_page_config(
    page_title="Employee Onboarding AI Assistant",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 Employee Onboarding AI Assistant")

st.write(
    "Your AI-powered assistant for a smooth and "
    "personalized employee onboarding experience."
)

st.divider()

st.header("Welcome to ABC Technologies!")

st.write(
    "We are happy to have you here. "
    "Use this platform to understand company policies, "
    "get personalized guidance, manage onboarding tasks, "
    "and access your training plan."
)

st.subheader("Explore Our Features")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📚 HR Policy Assistant")
    st.write(
        "Ask questions about company HR policies "
        "and receive answers based on HR documents."
    )

    st.markdown("### 👤 Personalized Onboarding")
    st.write(
        "Get onboarding guidance based on your "
        "role, department, and experience."
    )

    st.markdown("### ✅ Onboarding Task Management")
    st.write(
        "View your onboarding tasks, mark them "
        "completed, and track your progress."
    )


with col2:
    st.markdown("### 🌐 Multilingual HR Assistant")
    st.write(
        "Ask HR questions and receive answers "
        "in English, Hindi, or Odia."
    )

    st.markdown("### 🎓 Welcome & Training Plan")
    st.write(
        "Generate a personalized welcome message "
        "and five-day training plan."
    )


st.divider()

st.info(
    "Select a feature from the sidebar to get started."
)

st.caption(
    "AI-Powered Employee Onboarding Assistant | "
    "ABC Technologies Pvt. Ltd."
)
