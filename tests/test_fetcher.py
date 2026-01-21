"""Tests for the fetcher module."""

import pytest
import responses
from pathlib import Path
from requests.exceptions import ConnectionError as RequestsConnectionError

from prerender_seo_tester.fetcher import fetch, fetch_and_save, FetchError
from prerender_seo_tester.profiles import InvalidProfileError, GOOGLE_PROFILES


class TestFetch:
    """Tests for fetch function."""

    @responses.activate
    def test_fetches_url(self):
        """Should fetch URL and return content."""
        responses.add(
            responses.GET,
            "https://example.com",
            body="<html><body>Hello</body></html>",
            status=200,
        )

        result = fetch("https://example.com")

        assert result == "<html><body>Hello</body></html>"

    @responses.activate
    def test_uses_googlebot_user_agent_by_default(self):
        """Should use Googlebot desktop user-agent by default."""
        responses.add(
            responses.GET,
            "https://example.com",
            body="<html></html>",
            status=200,
        )

        fetch("https://example.com")

        request = responses.calls[0].request
        assert "Googlebot/2.1" in request.headers["User-Agent"]

    @responses.activate
    def test_uses_specified_profile(self):
        """Should use specified profile user-agent."""
        responses.add(
            responses.GET,
            "https://example.com",
            body="<html></html>",
            status=200,
        )

        fetch("https://example.com", profile="googlebot-smartphone")

        request = responses.calls[0].request
        ua = request.headers["User-Agent"]
        assert "Mobile" in ua
        assert "Android" in ua

    @responses.activate
    def test_follows_redirects(self):
        """Should follow HTTP redirects."""
        responses.add(
            responses.GET,
            "https://example.com",
            status=301,
            headers={"Location": "https://example.com/new"},
        )
        responses.add(
            responses.GET,
            "https://example.com/new",
            body="<html>redirected</html>",
            status=200,
        )

        result = fetch("https://example.com")

        assert result == "<html>redirected</html>"

    @responses.activate
    def test_raises_fetch_error_on_network_failure(self):
        """Should raise FetchError on network failure."""
        responses.add(
            responses.GET,
            "https://example.com",
            body=RequestsConnectionError("Connection refused"),
        )

        with pytest.raises(FetchError) as exc_info:
            fetch("https://example.com")

        assert "example.com" in str(exc_info.value)

    @responses.activate
    def test_raises_fetch_error_on_http_error(self):
        """Should raise FetchError on HTTP error status."""
        responses.add(
            responses.GET,
            "https://example.com",
            status=500,
        )

        with pytest.raises(FetchError) as exc_info:
            fetch("https://example.com")

        assert "example.com" in str(exc_info.value)

    def test_raises_invalid_profile_error(self):
        """Should raise InvalidProfileError for unknown profile."""
        with pytest.raises(InvalidProfileError):
            fetch("https://example.com", profile="invalid-profile")

    @responses.activate
    def test_decodes_utf8_content(self):
        """Should decode UTF-8 content correctly."""
        content = "<html><body>日本語</body></html>"
        responses.add(
            responses.GET,
            "https://example.com",
            body=content.encode("utf-8"),
            status=200,
            content_type="text/html; charset=utf-8",
        )

        result = fetch("https://example.com")

        assert result == content

    @responses.activate
    def test_sets_accept_headers(self):
        """Should set appropriate Accept headers."""
        responses.add(
            responses.GET,
            "https://example.com",
            body="<html></html>",
            status=200,
        )

        fetch("https://example.com")

        request = responses.calls[0].request
        assert "text/html" in request.headers["Accept"]

    @responses.activate
    def test_all_profiles_can_be_used(self):
        """All defined profiles should be usable."""
        for profile in GOOGLE_PROFILES.keys():
            responses.reset()
            responses.add(
                responses.GET,
                "https://example.com",
                body="<html></html>",
                status=200,
            )

            result = fetch("https://example.com", profile=profile)

            assert result == "<html></html>"
            # Verify profile was actually used
            request = responses.calls[0].request
            assert request.headers["User-Agent"] == GOOGLE_PROFILES[profile]


class TestFetchAndSave:
    """Tests for fetch_and_save function."""

    @responses.activate
    def test_fetches_and_saves_file(self, tmp_path: Path):
        """Should fetch URL and save to file."""
        content = "<html><body>Test</body></html>"
        responses.add(
            responses.GET,
            "https://example.com",
            body=content,
            status=200,
        )

        result = fetch_and_save("https://example.com", output_dir=tmp_path)

        assert result.exists()
        assert result.read_text(encoding="utf-8") == content

    @responses.activate
    def test_returns_path_to_saved_file(self, tmp_path: Path):
        """Should return Path to the saved file."""
        responses.add(
            responses.GET,
            "https://example.com",
            body="<html></html>",
            status=200,
        )

        result = fetch_and_save("https://example.com", output_dir=tmp_path)

        assert isinstance(result, Path)
        assert result.suffix == ".html"

    @responses.activate
    def test_uses_specified_profile(self, tmp_path: Path):
        """Should use specified profile."""
        responses.add(
            responses.GET,
            "https://example.com",
            body="<html></html>",
            status=200,
        )

        fetch_and_save(
            "https://example.com",
            output_dir=tmp_path,
            profile="google-inspectiontool",
        )

        request = responses.calls[0].request
        assert "Google-InspectionTool" in request.headers["User-Agent"]

    @responses.activate
    def test_propagates_fetch_error(self, tmp_path: Path):
        """Should propagate FetchError on fetch failure."""
        responses.add(
            responses.GET,
            "https://example.com",
            status=404,
        )

        with pytest.raises(FetchError):
            fetch_and_save("https://example.com", output_dir=tmp_path)

    def test_propagates_invalid_profile_error(self, tmp_path: Path):
        """Should propagate InvalidProfileError."""
        with pytest.raises(InvalidProfileError):
            fetch_and_save(
                "https://example.com",
                output_dir=tmp_path,
                profile="bad-profile",
            )

    @responses.activate
    def test_deterministic_filename(self, tmp_path: Path):
        """Same URL should produce same filename on repeated calls."""
        responses.add(
            responses.GET,
            "https://example.com/page",
            body="<html>1</html>",
            status=200,
        )
        responses.add(
            responses.GET,
            "https://example.com/page",
            body="<html>2</html>",
            status=200,
        )

        result1 = fetch_and_save("https://example.com/page", output_dir=tmp_path)
        result2 = fetch_and_save("https://example.com/page", output_dir=tmp_path)

        assert result1.name == result2.name


class TestFetchError:
    """Tests for FetchError exception."""

    def test_includes_url_in_message(self):
        """Error message should include the URL."""
        error = FetchError("https://example.com", "Connection refused")
        assert "https://example.com" in str(error)

    def test_includes_reason_in_message(self):
        """Error message should include the reason."""
        error = FetchError("https://example.com", "Connection refused")
        assert "Connection refused" in str(error)

    def test_url_attribute(self):
        """Should expose URL as attribute."""
        error = FetchError("https://example.com", "reason")
        assert error.url == "https://example.com"
