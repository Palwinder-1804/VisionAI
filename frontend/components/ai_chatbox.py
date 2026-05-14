import requests
import streamlit as st

API_URL = (
    "http://127.0.0.1:8000/ai/chat"
)


def render_ai_chat():

    st.subheader("🤖 AI Assistant")

    if "messages" not in st.session_state:

        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(
            message["role"]
        ):

            st.markdown(
                message["content"]
            )

    prompt = st.chat_input(
        "Ask VisionMate AI..."
    )

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):

            st.markdown(prompt)

        try:

            response = requests.post(
                API_URL,
                json={
                    "prompt": prompt
                },
                timeout=120
            )

            if response.status_code != 200:

                detail = response.text

                try:

                    body = response.json()

                    detail = body.get(
                        "detail",
                        detail
                    )

                except Exception:

                    pass

                ai_response = (
                    f"Backend Error ({response.status_code}): "
                    f"{detail}"
                )

            else:

                data = response.json()

                ai_response = data.get(
                    "response",
                    "No response from AI"
                )

        except Exception as e:

            ai_response = (
                f"AI Service Error: {str(e)}"
            )

        with st.chat_message(
            "assistant"
        ):

            st.markdown(ai_response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response
        })