# Prerender SEO Tester

A Python module that fetches web pages using Google crawler user-agents and saves the raw HTTP response to HTML files. This captures exactly what search engine crawlers see at fetch time, without JavaScript execution.

## Features

- Fetch URLs using authentic Google crawler user-agents
- Support for multiple Google profiles:
  - `googlebot-desktop` (default) - Standard Googlebot
  - `googlebot-smartphone` - Mobile Googlebot
  - `google-inspectiontool` - URL Inspection Tool
  - `google-extended` - Google-Extended crawler
- Deterministic, filesystem-safe filenames
- No JavaScript execution - captures raw HTTP responses
- Follows HTTP redirects automatically

## Installation

```bash
pip install -e .
```

For development:
```bash
pip install -e ".[dev]"
```

## Usage

### Basic Usage

```python
from prerender_seo_tester import fetch_and_save

# Fetch using default Googlebot desktop profile
path = fetch_and_save("https://example.com", output_dir="./output")
print(f"Saved to: {path}")
```

### Specify a Profile

```python
from prerender_seo_tester import fetch_and_save

# Fetch as mobile Googlebot
path = fetch_and_save(
    "https://example.com",
    profile="googlebot-smartphone",
    output_dir="./output"
)
```

### Fetch Without Saving

```python
from prerender_seo_tester import fetch

# Just get the HTML content
html = fetch("https://example.com", profile="googlebot-desktop")
print(html)
```

### List Available Profiles

```python
from prerender_seo_tester import list_profiles

profiles = list_profiles()
print(profiles)
# ['google-extended', 'google-inspectiontool', 'googlebot-desktop', 'googlebot-smartphone']
```

### Get User-Agent Strings

```python
from prerender_seo_tester import get_user_agent

ua = get_user_agent("googlebot-desktop")
print(ua)
# Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)
```

## API Reference

### Functions

#### `fetch(url, profile=None, timeout=30.0) -> str`

Fetch a URL and return the raw HTML response.

- `url`: The URL to fetch
- `profile`: Google crawler profile name (optional, defaults to `googlebot-desktop`)
- `timeout`: Request timeout in seconds (default: 30)
- Returns: Raw HTML response body
- Raises: `FetchError` on network failure, `InvalidProfileError` for invalid profile

#### `fetch_and_save(url, output_dir=".", profile=None, timeout=30.0) -> Path`

Fetch a URL and save the response to an HTML file.

- `url`: The URL to fetch
- `output_dir`: Directory to save the file (default: current directory)
- `profile`: Google crawler profile name (optional)
- `timeout`: Request timeout in seconds (default: 30)
- Returns: Path to the saved HTML file

#### `list_profiles() -> list[str]`

Return a list of all available profile names.

#### `get_user_agent(profile=None) -> str`

Get the user-agent string for a profile.

### Exceptions

#### `FetchError`

Raised when an HTTP fetch operation fails. Contains the `url` attribute.

#### `InvalidProfileError`

Raised when an invalid profile name is specified. Contains the `profile` attribute.

## Testing

```bash
pytest
```

## License

MIT
