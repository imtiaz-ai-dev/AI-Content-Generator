"""AI client utilities for OpenAI API interactions."""

import streamlit as st
from openai import OpenAI
from config.settings import DEFAULT_TEMPERATURE, MAX_TOKENS


def initialize_client(api_key: str) -> OpenAI:
    """Initialize OpenAI client with API key."""
    try:
        return OpenAI(api_key=api_key)
    except Exception as e:
        raise Exception(f"Invalid API Key: {str(e)}")


def generate_content(
    client: OpenAI,
    model: str,
    system_prompt: str,
    user_prompt: str,
    temperature: float = DEFAULT_TEMPERATURE,
    max_tokens: int = MAX_TOKENS
) -> str:
    """Generate content using OpenAI API."""
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            max_tokens=max_tokens,
            temperature=temperature,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise Exception(f"Error generating content: {str(e)}")


def build_system_prompt(content_type: str, audience: str, goals: list, tone: str) -> str:
    """Build system prompt for AI content generation."""
    goals_text = ", ".join(goals) if goals else "general engagement"
    return f"""You are an expert content strategist and {content_type.lower()} creator. 
    Create comprehensive, high-quality content that achieves these goals: {goals_text}.
    Target audience: {audience}. Tone: {tone}."""


def build_user_prompt(
    topic: str,
    content_type: str,
    audience: str,
    goals: list,
    tone: str,
    length: str,
    context: str,
    language_style: str,
    include_seo: bool
) -> str:
    """Build user prompt for AI content generation."""
    goals_text = ", ".join(goals) if goals else "general engagement"
    seo_section = "3. SEO keywords and meta description" if include_seo else ""
    
    return f"""Create content strategy for: {topic}

Content Type: {content_type}
Target Audience: {audience}
Goals: {goals_text}
Tone: {tone}
Length: {length}
Context: {context if context else 'None provided'}

Please provide:
1. 5 compelling titles/headlines
2. Content outline with key points
{seo_section}
4. Call-to-action suggestions
5. Content calendar suggestions
6. Engagement strategies

Format with clear headers and bullet points."""
