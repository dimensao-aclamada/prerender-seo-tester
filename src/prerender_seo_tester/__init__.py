"""Prerender SEO Tester - Fetch web pages as Google crawlers.

This module provides functionality to fetch web pages using Google crawler
user-agents, capturing the raw HTTP response without JavaScript execution.

Example usage:
    from prerender_seo_tester import fetch_and_save, list_profiles

    # Fetch using default Googlebot desktop profile
    path = fetch_and_save("https://example.com", output_dir="./output")

    # Fetch using smartphone profile
    path = fetch_and_save(
        "https://example.com",
        profile="googlebot-smartphone",
        output_dir="./output"
    )

    # List available profiles
    profiles = list_profiles()
"""

from .fetcher import fetch, fetch_and_save, FetchError
from .io import generate_filename, save_response
from .profiles import (
    get_user_agent,
    list_profiles,
    InvalidProfileError,
    GOOGLE_PROFILES,
    DEFAULT_PROFILE,
    VALID_PROFILES,
)

__version__ = "0.1.0"

__all__ = [
    # Main functions
    "fetch",
    "fetch_and_save",
    # Profile utilities
    "get_user_agent",
    "list_profiles",
    # File utilities
    "generate_filename",
    "save_response",
    # Exceptions
    "FetchError",
    "InvalidProfileError",
    # Constants
    "GOOGLE_PROFILES",
    "DEFAULT_PROFILE",
    "VALID_PROFILES",
]
