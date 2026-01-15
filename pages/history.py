"""Content History page module."""

import streamlit as st


def render_history_page():
    """Render the content history page."""
    st.subheader("📚 Content History")
    
    if st.session_state.content_history:
        for idx, entry in enumerate(reversed(st.session_state.content_history)):
            with st.expander(f"📄 {entry['topic']} - {entry['content_type']} ({entry['date'][:10]})"):
                st.write(f"**Audience:** {entry['audience']}")
                st.write(f"**Goals:** {', '.join(entry.get('goals', []))}")
                st.markdown("---")
                st.markdown(entry['output'])
        
        if st.button("🗑️ Clear History"):
            st.session_state.content_history = []
            st.rerun()
    else:
        st.info("📭 No content history available.")
