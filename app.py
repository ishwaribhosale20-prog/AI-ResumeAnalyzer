import streamlit as st
from ui import show_ui

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def main():
    show_ui()

if __name__ == "__main__":
    main()