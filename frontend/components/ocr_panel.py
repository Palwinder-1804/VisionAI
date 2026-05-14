import streamlit as st


def render_ocr_text(ocr_text):

    st.subheader("📋 OCR Text")

    if not ocr_text:

        st.info("No text detected")

        return

    for text in ocr_text:

        st.write(f"• {text}")