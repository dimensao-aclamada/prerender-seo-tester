"""HTTP fetcher for retrieving web pages as Google crawlers.

This module provides functionality to fetch web pages using Google crawler
user-agents, capturing the raw HTTP response without JavaScript execution.
"""

from pathlib import Path

import requests
from requests.exceptions import RequestException

from .io import save_response
from .profiles import get_user_agent, InvalidProfileError


class FetchError(Exception):
    """Raised when an HTTP fetch operation fails."""

    def __init__(self, url: str, message: str) -> None:
        self.url = url
        super().__init__(f"Failed to fetch '{url}': {message}")


def fetch(
    url: str,
    profile: str | None = None,
    timeout: float = 30.0,
) -> str:
    """Fetch a URL using a Google crawler user-agent.

    Performs an HTTP GET request with the specified Google crawler profile,
    follows redirects, and returns the raw response body.

    Args:
        url: The URL to fetch.
        profile: The Google crawler profile to use. Defaults to googlebot-desktop.
            Valid profiles: googlebot-desktop, googlebot-smartphone,
            google-inspectiontool, google-extended.
        timeout: Request timeout in seconds. Defaults to 30.

    Returns:
        The raw HTML response body as a string.

    Raises:
        InvalidProfileError: If an invalid profile name is specified.
        FetchError: If the HTTP request fails.
    """
    user_agent = get_user_agent(profile)

    headers = {
        "User-Agent": user_agent,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=timeout,
            allow_redirects=True,
        )
        response.raise_for_status()
    except RequestException as e:
        raise FetchError(url, str(e)) from e

    # Decode using the response's apparent encoding
    # requests will detect encoding from headers and content
    # Falls back to UTF-8 if detection fails
    if response.encoding is None:
        response.encoding = "utf-8"

    return response.text


def fetch_and_save(
    url: str,
    output_dir: str | Path = ".",
    profile: str | None = None,
    timeout: float = 30.0,
) -> Path:
    """Fetch a URL and save the response to an HTML file.

    This is the main entry point for fetching and persisting web page content.
    The filename is deterministically generated from the URL.

    Args:
        url: The URL to fetch.
        output_dir: Directory to save the HTML file. Defaults to current dir.
        profile: The Google crawler profile to use. Defaults to googlebot-desktop.
        timeout: Request timeout in seconds. Defaults to 30.

    Returns:
        Path to the saved HTML file.

    Raises:
        InvalidProfileError: If an invalid profile name is specified.
        FetchError: If the HTTP request fails.
        OSError: If the file cannot be written.
    """
    content = fetch(url, profile=profile, timeout=timeout)
    return save_response(url, content, output_dir)
