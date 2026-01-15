"""Export utilities for content generation."""

import json
import datetime
import pandas as pd


def create_txt_export(output: str) -> str:
    """Create TXT export of generated content."""
    return output


def create_json_export(content_entry: dict) -> str:
    """Create JSON export of content entry."""
    return json.dumps(content_entry, indent=2)


def create_csv_export(topic: str, content_type: str, audience: str) -> str:
    """Create CSV export for content calendar."""
    df_data = {
        'Date': [datetime.date.today()],
        'Topic': [topic],
        'Content Type': [content_type],
        'Audience': [audience],
        'Status': ['Generated']
    }
    df = pd.DataFrame(df_data)
    return df.to_csv(index=False)


def get_export_filename(content_type: str, topic: str, file_format: str) -> str:
    """Generate appropriate filename for export."""
    topic_clean = topic.replace(' ', '_')
    date_str = datetime.date.today()
    
    if file_format == "txt":
        return f"{content_type.lower().replace(' ', '_')}_{topic_clean}_{date_str}.txt"
    elif file_format == "json":
        return f"content_strategy_{date_str}.json"
    elif file_format == "csv":
        return f"content_calendar_{date_str}.csv"
    else:
        return f"export_{date_str}.txt"
