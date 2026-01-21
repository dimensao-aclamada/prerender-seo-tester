"""Tests for the io module."""

import pytest
from pathlib import Path

from prerender_seo_tester.io import (
    generate_filename,
    write_html,
    save_response,
)


class TestGenerateFilename:
    """Tests for generate_filename function."""

    def test_basic_url(self):
        """Should generate valid filename for basic URL."""
        filename = generate_filename("https://example.com")
        assert filename.endswith(".html")
        assert "example_com" in filename

    def test_deterministic(self):
        """Same URL should always produce same filename."""
        url = "https://example.com/page?q=test"
        filename1 = generate_filename(url)
        filename2 = generate_filename(url)
        assert filename1 == filename2

    def test_different_urls_produce_different_filenames(self):
        """Different URLs should produce different filenames."""
        filename1 = generate_filename("https://example.com/page1")
        filename2 = generate_filename("https://example.com/page2")
        assert filename1 != filename2

    def test_filesystem_safe_characters(self):
        """Filename should only contain filesystem-safe characters."""
        url = "https://example.com/path?query=value&foo=bar#fragment"
        filename = generate_filename(url)
        # Should not contain problematic characters
        assert "/" not in filename
        assert "?" not in filename
        assert "&" not in filename
        assert "#" not in filename
        assert ":" not in filename

    def test_handles_subdomains(self):
        """Should handle URLs with subdomains."""
        filename = generate_filename("https://www.sub.example.com/page")
        assert "www_sub_example_com" in filename

    def test_handles_port_numbers(self):
        """Should handle URLs with port numbers."""
        filename = generate_filename("https://example.com:8080/page")
        assert "example_com_8080" in filename

    def test_handles_empty_path(self):
        """Should handle URLs with empty path."""
        filename = generate_filename("https://example.com")
        assert filename.endswith(".html")

    def test_url_with_unicode(self):
        """Should handle URLs with unicode characters."""
        filename = generate_filename("https://example.com/path/日本語")
        assert filename.endswith(".html")
        # Filename should still be valid
        assert "/" not in filename


class TestWriteHtml:
    """Tests for write_html function."""

    def test_creates_file(self, tmp_path: Path):
        """Should create the HTML file."""
        content = "<html><body>Test</body></html>"
        result = write_html(content, tmp_path, "test.html")

        assert result.exists()
        assert result.name == "test.html"

    def test_writes_correct_content(self, tmp_path: Path):
        """Should write the exact content provided."""
        content = "<html><body>Test Content</body></html>"
        result = write_html(content, tmp_path, "test.html")

        assert result.read_text(encoding="utf-8") == content

    def test_creates_parent_directories(self, tmp_path: Path):
        """Should create parent directories if they don't exist."""
        nested_dir = tmp_path / "a" / "b" / "c"
        content = "<html></html>"

        result = write_html(content, nested_dir, "test.html")

        assert result.exists()
        assert nested_dir.exists()

    def test_overwrites_existing_file(self, tmp_path: Path):
        """Should overwrite existing file."""
        filepath = tmp_path / "test.html"
        filepath.write_text("old content")

        new_content = "<html>new</html>"
        write_html(new_content, tmp_path, "test.html")

        assert filepath.read_text() == new_content

    def test_handles_unicode_content(self, tmp_path: Path):
        """Should handle unicode content correctly."""
        content = "<html><body>日本語テスト</body></html>"
        result = write_html(content, tmp_path, "test.html")

        assert result.read_text(encoding="utf-8") == content

    def test_accepts_string_path(self, tmp_path: Path):
        """Should accept string path instead of Path object."""
        content = "<html></html>"
        result = write_html(content, str(tmp_path), "test.html")

        assert result.exists()


class TestSaveResponse:
    """Tests for save_response function."""

    def test_saves_with_generated_filename(self, tmp_path: Path):
        """Should save using auto-generated filename."""
        url = "https://example.com/page"
        content = "<html><body>Test</body></html>"

        result = save_response(url, content, tmp_path)

        assert result.exists()
        assert result.suffix == ".html"
        assert "example_com" in result.name

    def test_content_matches_input(self, tmp_path: Path):
        """Saved content should match input."""
        url = "https://example.com"
        content = "<html><body>Test Content</body></html>"

        result = save_response(url, content, tmp_path)

        assert result.read_text(encoding="utf-8") == content

    def test_deterministic_filename(self, tmp_path: Path):
        """Same URL should produce same filename."""
        url = "https://example.com/page"
        content = "<html></html>"

        result1 = save_response(url, content, tmp_path)
        result2 = save_response(url, content, tmp_path)

        assert result1.name == result2.name

    def test_default_output_dir(self, monkeypatch, tmp_path: Path):
        """Should use current directory by default."""
        monkeypatch.chdir(tmp_path)
        url = "https://example.com"
        content = "<html></html>"

        result = save_response(url, content)

        assert result.resolve().parent == tmp_path
