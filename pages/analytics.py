"""Analytics page module."""

import streamlit as st
import pandas as pd


def render_analytics_page():
    """Render the analytics page."""
    st.subheader("📊 Content Analytics")
    
    if st.session_state.content_history:
        # Create analytics from history
        df_history = pd.DataFrame(st.session_state.content_history)
        
        col_a1, col_a2, col_a3 = st.columns(3)
        
        with col_a1:
            st.metric("Total Content", len(df_history))
        
        with col_a2:
            st.metric("Content Types", df_history['content_type'].nunique())
        
        with col_a3:
            st.metric("Audiences Targeted", df_history['audience'].nunique())
        
        st.subheader("Content Type Distribution")
        if 'content_type' in df_history.columns:
            type_counts = df_history['content_type'].value_counts()
            st.bar_chart(type_counts)
        
        st.subheader("Recent Content History")
        st.dataframe(df_history[['date', 'topic', 'content_type', 'audience']].tail(10))
    else:
        st.info("📭 No content generated yet. Start creating in the Content Generator tab!")
