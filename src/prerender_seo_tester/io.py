"""File I/O utilities for the prerender SEO tester.

This module handles deterministic filename generation from URLs
and writing HTML content to files.
"""

import hashlib
import re
from pathlib import Path
from urllib.parse import urlparse


def generate_filename(url: str) -> str:
    """Generate a deterministic, filesystem-safe filename from a URL.

    The filename is constructed from:
    1. The domain name (sanitized)
    2. A truncated hash of the full URL for uniqueness

    This ensures:
    - Deterministic output: same URL always produces same filename
    - Filesystem safety: no illegal characters
    - Uniqueness: different URLs produce different filenames
    - Readability: domain name is preserved for human identification

    Args:
        url: The URL to generate a filename for.

    Returns:
        A filesystem-safe filename with .html extension.

    Examples:
        >>> generate_filename("https://example.com/page?q=test")
        'example_com_a1b2c3d4.html'
    """
    parsed = urlparse(url)

    # Sanitize domain: replace non-alphanumeric with underscore
    domain = parsed.netloc or "unknown"
    safe_domain = re.sub(r"[^a-zA-Z0-9]", "_", domain)
    # Collapse multiple underscores and strip leading/trailing
    safe_domain = re.sub(r"_+", "_", safe_domain).strip("_")

    # Create a hash of the full URL for uniqueness
    url_hash = hashlib.sha256(url.encode("utf-8")).hexdigest()[:8]

    return f"{safe_domain}_{url_hash}.html"


def write_html(content: str, output_dir: str | Path, filename: str) -> Path:
    """Write HTML content to a file.

    Args:
        content: The HTML content to write.
        output_dir: The directory to write the file to.
        filename: The filename to use.

    Returns:
        The full path to the written file.

    Raises:
        OSError: If the file cannot be written.
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    file_path = output_path / filename
    file_path.write_text(content, encoding="utf-8")

    return file_path


def save_response(url: str, content: str, output_dir: str | Path = ".") -> Path:
    """Save HTML response content to a file with auto-generated filename.

    This is a convenience function that combines filename generation
    and file writing.

    Args:
        url: The URL the content was fetched from (used for filename).
        content: The HTML content to save.
        output_dir: The directory to save the file to. Defaults to current dir.

    Returns:
        The full path to the saved file.
    """
    filename = generate_filename(url)
    return write_html(content, output_dir, filename)
