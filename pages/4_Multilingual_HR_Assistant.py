import streamlit as st

from src.multilingual import ask_multilingual_question


st.set_page_config(
    page_title="Multilingual HR Assistant",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Multilingual HR Assistant")

st.write(
    "Ask questions about HR policies and "
    "receive answers in your preferred language."
)

st.divider()

language = st.selectbox(
    "Choose Your Language",
    ["English", "Hindi", "Odia","telgu"]
)


# Enter HR question
question = st.text_area(
    "Enter Your HR Question",
    placeholder="Example: How many casual leaves are available?"
)


# Generate answer
if st.button("Get Answer", type="primary"):

    if not question.strip():
        st.warning("Please enter your question.")

    else:
        with st.spinner("Finding HR information and generating answer..."):

            try:
                answer = ask_multilingual_question(
                    question,
                    language
                )

                st.subheader("HR Assistant Response")

                st.write(answer)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
