# AI Content Generator

A powerful Streamlit application that generates comprehensive content strategies using OpenAI's GPT models.

## Project Structure

```
AI Blog Idea Generator/
├── src/
│   └── main.py                 # Main application entry point
├── config/
│   └── settings.py             # Configuration and constants
├── utils/
│   ├── __init__.py             # Utils module initialization
│   ├── ai_client.py            # OpenAI API interactions
│   ├── styling.py              # UI styling and rendering
│   └── export.py               # Export functionality
├── pages/
│   ├── __init__.py             # Pages module initialization
│   ├── sidebar.py              # Sidebar configuration
│   ├── generator.py            # Content generator page
│   ├── analytics.py            # Analytics page
│   ├── calendar.py             # Content calendar page
│   └── history.py              # Content history page
├── assets/                     # Static files and styles
├── app.py                      # Original app (for reference)
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Features

- 🎯 **Content Generation**: Generate blog posts, social media content, emails, scripts, and more
- 📊 **Analytics**: Track content generation metrics and statistics
- 📅 **Content Calendar**: Manage and schedule generated content
- 📚 **History**: View and manage all previously generated content
- 🔧 **Advanced Options**: Control tone, length, style, and urgency
- 💾 **Export Options**: Download content as TXT, JSON, or CSV

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your OpenAI API key:
   - Create a `.env` file in the project root
   - Add: `OPENAI_API_KEY=your_key_here`

## Usage

To run the application:

```bash
streamlit run src/main.py
```

Or run the original app:
```bash
streamlit run app.py
```

## Configuration

Edit `config/settings.py` to customize:
- Available AI models
- Content types
- Target audiences
- Writing tones
- Content lengths
- Language styles
- And more...

## Dependencies

- streamlit >= 1.28.0
- openai >= 1.0.0
- python-dotenv >= 1.0.0
- pandas >= 2.0.0

## Module Overview

### `src/main.py`
Main application entry point that orchestrates all pages and components.

### `config/settings.py`
Centralized configuration with all constants and default values.

### `utils/`
- **ai_client.py**: Handles OpenAI API interactions and prompt building
- **styling.py**: UI theme and header/footer rendering
- **export.py**: Content export in multiple formats

### `pages/`
- **sidebar.py**: Configuration sidebar rendering
- **generator.py**: Main content generation page
- **analytics.py**: Content statistics and metrics
- **calendar.py**: Content scheduling and calendar view
- **history.py**: View and manage previous generations

## Created by

**Imtiaz Hussain**

---

*Made with ❤️ using Streamlit and OpenAI*
