"""Sidebar configuration module."""

import os
import streamlit as st
from config.settings import (
    AVAILABLE_MODELS,
    CONTENT_TYPES,
    TARGET_AUDIENCES,
    CONTENT_GOALS,
    WRITING_TONES,
    CONTENT_LENGTHS,
    LANGUAGE_STYLES,
    CONTENT_URGENCY
)


def render_sidebar():
    """Render the sidebar with configuration options."""
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # API Key input
        st.subheader("🔑 API Key")
        api_key_input = st.text_input(
            "OpenAI API Key",
            type="password",
            value=os.getenv("OPENAI_API_KEY", "")
        )
        
        # Basic settings
        model = st.selectbox("AI Model", AVAILABLE_MODELS)
        temperature = st.slider("Creativity", 0.0, 1.0, 0.7)
        
        # Content type
        st.subheader("📝 Content Type")
        content_type = st.selectbox("Choose Type", CONTENT_TYPES)
        
        # Target audience
        st.subheader("🎯 Audience")
        audience = st.selectbox("Target Audience", TARGET_AUDIENCES)
        
        # Goals
        goals = st.multiselect("Goals", CONTENT_GOALS)
        
        # SEO settings
        include_seo = st.checkbox("Include SEO", value=True)
    
    return api_key_input, model, temperature, content_type, audience, goals, include_seo
