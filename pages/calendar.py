"""Content Calendar page module."""

import datetime
import streamlit as st
import pandas as pd


def render_calendar_page():
    """Render the content calendar page."""
    st.subheader("📅 Content Calendar")
    
    if st.session_state.content_history:
        calendar_df = pd.DataFrame(st.session_state.content_history)
        calendar_df['date'] = pd.to_datetime(calendar_df['date']).dt.date
        
        st.dataframe(calendar_df[['date', 'topic', 'content_type', 'audience']], use_container_width=True)
        
        csv_export = calendar_df.to_csv(index=False)
        st.download_button(
            "📥 Export Full Calendar",
            data=csv_export,
            file_name=f"content_calendar_full_{datetime.date.today()}.csv",
            mime="text/csv"
        )
    else:
        st.info("📭 No scheduled content yet.")
