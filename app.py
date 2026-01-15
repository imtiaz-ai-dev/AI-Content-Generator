import os
import json
import datetime
import streamlit as st
from openai import OpenAI
import pandas as pd

try:
    from dotenv import load_dotenv 
    load_dotenv()
except Exception:
    pass 

st.set_page_config(page_title="AI Content Generator", page_icon="🚀", layout="wide")

# Light black and white theme CSS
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

st.markdown("<h1 style='text-align: center; color: #343a40;'>🚀 AI Content Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #495057; font-size: 18px;'>Generate comprehensive content strategies with AI-powered insights</p>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6c757d; font-size: 14px; margin-top: -10px;'>Created by <b>Imtiaz Hussain</b></p>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Initialize session state
if 'content_history' not in st.session_state:
    st.session_state.content_history = []

with st.sidebar:
    st.header("⚙️ Settings")
    
    # API Key input
    st.subheader("🔑 API Key")
    api_key_input = st.text_input("OpenAI API Key", type="password", value=os.getenv("OPENAI_API_KEY", ""))
    
    # Basic settings
    model = st.selectbox("AI Model", ["gpt-4o-mini", "gpt-3.5-turbo", "gpt-4"])
    temperature = st.slider("Creativity", 0.0, 1.0, 0.7)
    
    # Content type
    st.subheader("📝 Content Type")
    content_type = st.selectbox("Choose Type", [
        "Blog Posts", "Social Media Posts", "Email Campaigns", 
        "Video Scripts", "Podcast Episodes", "Product Descriptions"
    ])
    
    # Target audience
    st.subheader("🎯 Audience")
    audience = st.selectbox("Target Audience", [
        "General Public", "Business Professionals", "Tech Enthusiasts",
        "Students", "Entrepreneurs", "Marketers", "Developers"
    ])
    
    # Goals
    goals = st.multiselect("Goals", [
        "Increase Engagement", "Drive Traffic", "Generate Leads",
        "Build Authority", "Educate Audience", "Promote Product"
    ])
    
    # SEO settings
    include_seo = st.checkbox("Include SEO", value=True)

if not api_key_input:
    st.warning("⚠️ Please enter your OpenAI API Key in the sidebar to continue.")
    st.info("💡 Get your API key from: https://platform.openai.com/account/api-keys")
    st.stop()

try:
    client = OpenAI(api_key=api_key_input)
except Exception as e:
    st.error(f"❌ Invalid API Key. Please check your key and try again.")
    st.stop()

# Main content area with tabs
tab1, tab2, tab3, tab4 = st.tabs(["🎯 Content Generator", "📊 Analytics", "📅 Content Calendar", "📚 History"])

with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader(f"Generate {content_type}")
        
        # Main topic input
        topic = st.text_input("🎯 Main Topic/Keyword:", placeholder="e.g., artificial intelligence, digital marketing")
        
        # Additional context
        context = st.text_area("📝 Additional Context (optional):", 
                              placeholder="Provide any specific requirements, tone, or focus areas...")
        
        # Advanced options
        with st.expander("🔧 Advanced Options"):
            col_a, col_b = st.columns(2)
            with col_a:
                tone = st.selectbox("Writing Tone", ["Professional", "Casual", "Friendly", "Authoritative", "Conversational"])
                length = st.selectbox("Content Length", ["Short (500-800 words)", "Medium (800-1500 words)", "Long (1500+ words)"])
            with col_b:
                language_style = st.selectbox("Language Style", ["Simple", "Technical", "Academic", "Creative"])
                urgency = st.selectbox("Content Urgency", ["Evergreen", "Trending", "Seasonal", "News-based"])
    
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
                # Build comprehensive prompt
                goals_text = ", ".join(goals) if goals else "general engagement"
                
                system_prompt = f"""You are an expert content strategist and {content_type.lower()} creator. 
                Create comprehensive, high-quality content that achieves these goals: {goals_text}.
                Target audience: {audience}. Tone: {tone}. Style: {language_style}."""
                
                user_prompt = f"""Create content strategy for: {topic}
                
                Content Type: {content_type}
                Target Audience: {audience}
                Goals: {goals_text}
                Tone: {tone}
                Length: {length}
                Context: {context if context else 'None provided'}
                
                Please provide:
                1. 5 compelling titles/headlines
                2. Content outline with key points
                3. {'SEO keywords and meta description' if include_seo else ''}
                4. Call-to-action suggestions
                5. Content calendar suggestions
                6. Engagement strategies
                
                Format with clear headers and bullet points."""

                try:
                    resp = client.chat.completions.create(
                        model=model,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt},
                        ],
                        max_tokens=1500,
                        temperature=temperature,
                    )

                    output = resp.choices[0].message.content.strip()
                    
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
                            data=output,
                            file_name=f"{content_type.lower().replace(' ', '_')}_{topic.replace(' ', '_')}_{datetime.date.today()}.txt",
                            mime="text/plain"
                        )
                    
                    with col_d2:
                        # Create JSON export
                        json_data = json.dumps(content_entry, indent=2)
                        st.download_button(
                            "📊 Download as JSON",
                            data=json_data,
                            file_name=f"content_strategy_{datetime.date.today()}.json",
                            mime="application/json"
                        )
                    
                    with col_d3:
                        # Create CSV for content calendar
                        df_data = {
                            'Date': [datetime.date.today()],
                            'Topic': [topic],
                            'Content Type': [content_type],
                            'Audience': [audience],
                            'Status': ['Generated']
                        }
                        df = pd.DataFrame(df_data)
                        csv = df.to_csv(index=False)
                        st.download_button(
                            "📅 Add to Calendar CSV",
                            data=csv,
                            file_name=f"content_calendar_{datetime.date.today()}.csv",
                            mime="text/csv"
                        )
                        
                except Exception as e:
                    st.error(f"❌ Error generating content: {str(e)}")

with tab2:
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

with tab3:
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

with tab4:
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

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #495057;'>Made with ❤️ by <b>Imtiaz Hussain</b></p>", unsafe_allow_html=True)
