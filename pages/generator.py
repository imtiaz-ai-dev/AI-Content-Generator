"""Content Generator page module."""

import datetime
import streamlit as st
from utils import (
    generate_content,
    build_system_prompt,
    build_user_prompt,
    create_txt_export,
    create_json_export,
    create_csv_export,
    get_export_filename
)


def render_generator_page(client, model, temperature, content_type, audience, goals, include_seo):
    """Render the content generator page."""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader(f"Generate {content_type}")
        
        # Main topic input
        topic = st.text_input(
            "🎯 Main Topic/Keyword:",
            placeholder="e.g., artificial intelligence, digital marketing"
        )
        
        # Additional context
        context = st.text_area(
            "📝 Additional Context (optional):",
            placeholder="Provide any specific requirements, tone, or focus areas..."
        )
        
        # Advanced options
        with st.expander("🔧 Advanced Options"):
            col_a, col_b = st.columns(2)
            with col_a:
                tone = st.selectbox(
                    "Writing Tone",
                    ["Professional", "Casual", "Friendly", "Authoritative", "Conversational"]
                )
                length = st.selectbox(
                    "Content Length",
                    ["Short (500-800 words)", "Medium (800-1500 words)", "Long (1500+ words)"]
                )
            with col_b:
                language_style = st.selectbox(
                    "Language Style",
                    ["Simple", "Technical", "Academic", "Creative"]
                )
                urgency = st.selectbox(
                    "Content Urgency",
                    ["Evergreen", "Trending", "Seasonal", "News-based"]
                )
    
    with col2:
        st.subheader("📊 Stats")
        
        today_count = len([h for h in st.session_state.content_history if h.get('date', '').startswith(str(datetime.date.today()))])
        total_count = len(st.session_state.content_history)
        
        st.metric("Today", today_count)
        st.metric("Total", total_count)
        
        if goals:
            st.write("**Goals:**")
            for goal in goals:
                st.write(f"• {goal}")
    
    # Generate button
    if st.button("🚀 Generate Content", type="primary", use_container_width=True):
        if not topic.strip():
            st.warning("⚠️ Please enter a topic first.")
        else:
            with st.spinner("🤖 AI is crafting your content strategy..."):
                # Build prompts
                system_prompt = build_system_prompt(content_type, audience, goals, tone)
                user_prompt = build_user_prompt(
                    topic, content_type, audience, goals, tone, length, context, language_style, include_seo
                )
                
                try:
                    output = generate_content(client, model, system_prompt, user_prompt, temperature)
                    
                    # Save to history
                    content_entry = {
                        'date': str(datetime.datetime.now()),
                        'topic': topic,
                        'content_type': content_type,
                        'audience': audience,
                        'goals': goals,
                        'output': output
                    }
                    st.session_state.content_history.append(content_entry)
                    
                    # Display results
                    st.success("✅ Content Strategy Generated!")
                    
                    # Create expandable sections
                    with st.expander("📝 Generated Content Strategy", expanded=True):
                        st.markdown(output)
                    
                    # Download options
                    col_d1, col_d2, col_d3 = st.columns(3)
                    
                    with col_d1:
                        st.download_button(
                            "📄 Download as TXT",
                            data=create_txt_export(output),
                            file_name=get_export_filename(content_type, topic, "txt"),
                            mime="text/plain"
                        )
                    
                    with col_d2:
                        st.download_button(
                            "📊 Download as JSON",
                            data=create_json_export(content_entry),
                            file_name=get_export_filename(content_type, topic, "json"),
                            mime="application/json"
                        )
                    
                    with col_d3:
                        st.download_button(
                            "📅 Add to Calendar CSV",
                            data=create_csv_export(topic, content_type, audience),
                            file_name=get_export_filename(content_type, topic, "csv"),
                            mime="text/csv"
                        )
                        
                except Exception as e:
                    st.error(f"❌ Error generating content: {str(e)}")
