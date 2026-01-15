"""Styling and UI utilities for the Streamlit app."""

import streamlit as st


def apply_custom_theme():
    """Apply light black and white theme CSS to the app."""
    st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 50%, #f8f9fa 100%);
        }
        .stTabs [data-baseweb="tab-list"] {
            background: rgba(0, 0, 0, 0.05);
            border-radius: 10px;
        }
        .stTabs [data-baseweb="tab"] {
            color: #495057;
        }
        div[data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.98);
        }
    </style>
    """, unsafe_allow_html=True)


def render_header():
    """Render the main header of the application."""
    st.markdown("<h1 style='text-align: center; color: #343a40;'>🚀 AI Content Generator</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #495057; font-size: 18px;'>Generate comprehensive content strategies with AI-powered insights</p>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #6c757d; font-size: 14px; margin-top: -10px;'>Created by <b>Imtiaz Hussain</b></p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)


def render_footer():
    """Render the footer of the application."""
    st.markdown("---")
    st.markdown("<p style='text-align: center; color: #495057;'>Made with ❤️ by <b>Imtiaz Hussain</b></p>", unsafe_allow_html=True)
