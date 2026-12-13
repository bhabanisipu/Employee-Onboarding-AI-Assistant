import streamlit as st

from src.rag_pipeline import ask_hr_question


st.set_page_config(
    page_title="HR Policy Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 HR Policy Assistant")

st.write(
    "Ask questions about company HR policies. "
    "Our AI assistant will find relevant information "
    "from the available HR documents."
)

st.divider()

question = st.text_area(
    "Enter your HR policy question:",
    placeholder="Example: How many casual leaves are available?"
)


if st.button("Get Answer", type="primary"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Searching HR policies and generating answer..."):

            try:
                result = ask_hr_question(question)

                st.subheader("Answer")
                st.write(result["answer"])

                st.divider()

                st.subheader("Source Documents")

                if result["sources"]:
                    for source in result["sources"]:
                        st.write(
                            f"📄 {source['document']} "
                            f"— Page {source['page']}"
                        )
                else:
                    st.info("No source documents were returned.")

            except Exception as e:
                st.error(f"Something went wrong: {e}")
