**Quote Scraper**
================

A Python script to scrape quotes from various websites.

### Description
Extracts quotes from websites, saving them to a text file for later use.

### Features

*   Extracts quote with title and source from specified URLs
*   Handles both HTML and plain text formats
*   Saves quotes to a text file

### Installation

```bash
pip install -r requirements.txt
```

### Usage Examples

```python
from quotescraperscraper import QuoteScraper

# Initialize the scraper with a URL list
scraper = QuoteScraper(['https://example.com/quote1', 'https://example.com/quote2'])

# Scrape quotes and save to file
scraper.scrape_quotes('quotes.txt')
```

### Requirements

*   Python 3.8+
*   `beautifulsoup4` for HTML parsing
*   `requests` for making HTTP requests