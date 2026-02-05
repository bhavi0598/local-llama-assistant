import streamlit as st
import ollama

def local_ai_agent_model_llama():
    st.set_page_config(page_title="Local AI Assistant", layout="centered")

    st.title("🤖 Local AI Assistant")
    st.caption("Powered by LLaMA 3.2:1B (Ollama)")

    # -------- Response Area (TOP) --------
    response_container = st.container()

    # Spacer to push input to bottom feel
    st.markdown("<br><br>", unsafe_allow_html=True)

    # -------- Input Area (BOTTOM) --------
    col1, col2 = st.columns([5, 1])

    with col1:
        user_input = st.text_input(
            "",
            placeholder="Type your question here...",
            label_visibility="collapsed"
        )

    with col2:
        send_clicked = st.button("Send")

    # -------- AI Response Logic --------
    if send_clicked and user_input:
        with response_container:
            st.markdown("**AI:**")

            response_area = st.empty()
            full_response = ""

            stream = ollama.generate(
                model="llama3.2:1b",
                prompt=user_input,
                stream=True
            )

            for chunk in stream:
                full_response += chunk["response"]
                response_area.markdown(full_response)

if __name__ == "__main__":
    local_ai_agent_model_llama()

