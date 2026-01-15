"""Main application file for AI Content Generator."""

import streamlit as st
from config.settings import PAGE_TITLE, PAGE_ICON, PAGE_LAYOUT
from utils import apply_custom_theme, render_header, render_footer, initialize_client
from pages import (
    render_sidebar,
    render_generator_page,
    render_analytics_page,
    render_calendar_page,
    render_history_page
)


def main():
    """Main application function."""
    # Configure page
    st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout=PAGE_LAYOUT)
    
    # Apply theme
    apply_custom_theme()
    
    # Render header
    render_header()
    
    # Initialize session state
    if 'content_history' not in st.session_state:
        st.session_state.content_history = []
    
    # Render sidebar and get settings
    api_key_input, model, temperature, content_type, audience, goals, include_seo = render_sidebar()
    
    # Validate API key
    if not api_key_input:
        st.warning("⚠️ Please enter your OpenAI API Key in the sidebar to continue.")
        st.info("💡 Get your API key from: https://platform.openai.com/account/api-keys")
        st.stop()
    
    # Initialize client
    try:
        client = initialize_client(api_key_input)
    except Exception as e:
        st.error(f"❌ Invalid API Key. Please check your key and try again.")
        st.stop()
    
    # Main content area with tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🎯 Content Generator", "📊 Analytics", "📅 Content Calendar", "📚 History"])
    
    with tab1:
        render_generator_page(client, model, temperature, content_type, audience, goals, include_seo)
    
    with tab2:
        render_analytics_page()
    
    with tab3:
        render_calendar_page()
    
    with tab4:
        render_history_page()
    
    # Render footer
    render_footer()


if __name__ == "__main__":
    main()
