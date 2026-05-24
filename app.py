import streamlit as st
from main import run_pipeline
from core.rag_engine import ask_question


st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎥",
    layout="wide"
)

st.title("🎥 AI Video Assistant")
st.caption("YouTube / Audio → Transcript → Summary → Meeting Chat")


source = st.text_input(
    "Enter YouTube URL or local file path"
)

language = st.selectbox(
    "Language",
    [
        "english",
        "hinglish"
    ]
)


if st.button("Process Video"):

    if source:

        with st.spinner("Processing..."):

            result = run_pipeline(
                source,
                language
            )

        st.session_state["result"] = result


if "result" in st.session_state:

    result = st.session_state["result"]

    st.success("Processing Complete")

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Summary",
            "Transcript",
            "Action Items",
            "Decisions",
            "Meeting Chat"
        ]
    )

    with tab1:

        st.subheader(result["title"])

        st.markdown(result["summary"])


    with tab2:

        st.text_area(
            "Transcript",
            result["transcript"],
            height=400
        )


    with tab3:

        st.markdown(result["action_items"])

        st.markdown("### Open Questions")

        st.markdown(
            result["open_questions"]
        )


    with tab4:

        st.markdown(
            result["key_decisions"]
        )


    with tab5:

        question = st.text_input(
            "Ask anything about meeting"
        )

        if question:

            answer = ask_question(
                result["rag_chain"],
                question
            )

            st.chat_message(
                "assistant"
            ).write(answer)