"""Configuration settings for the AI Content Generator app."""

import os
from dotenv import load_dotenv

try:
    load_dotenv()
except Exception:
    pass

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Model Configuration
AVAILABLE_MODELS = ["gpt-4o-mini", "gpt-3.5-turbo", "gpt-4"]
DEFAULT_MODEL = "gpt-4o-mini"

# Content Types
CONTENT_TYPES = [
    "Blog Posts",
    "Social Media Posts",
    "Email Campaigns",
    "Video Scripts",
    "Podcast Episodes",
    "Product Descriptions"
]

# Target Audiences
TARGET_AUDIENCES = [
    "General Public",
    "Business Professionals",
    "Tech Enthusiasts",
    "Students",
    "Entrepreneurs",
    "Marketers",
    "Developers"
]

# Content Goals
CONTENT_GOALS = [
    "Increase Engagement",
    "Drive Traffic",
    "Generate Leads",
    "Build Authority",
    "Educate Audience",
    "Promote Product"
]

# Writing Tones
WRITING_TONES = ["Professional", "Casual", "Friendly", "Authoritative", "Conversational"]

# Content Lengths
CONTENT_LENGTHS = ["Short (500-800 words)", "Medium (800-1500 words)", "Long (1500+ words)"]

# Language Styles
LANGUAGE_STYLES = ["Simple", "Technical", "Academic", "Creative"]

# Content Urgency
CONTENT_URGENCY = ["Evergreen", "Trending", "Seasonal", "News-based"]

# AI Parameters
DEFAULT_TEMPERATURE = 0.7
MAX_TOKENS = 1500

# Page Configuration
PAGE_TITLE = "AI Content Generator"
PAGE_ICON = "🚀"
PAGE_LAYOUT = "wide"
