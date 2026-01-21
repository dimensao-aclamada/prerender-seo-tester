"""Tests for the profiles module."""

import pytest

from prerender_seo_tester.profiles import (
    get_user_agent,
    list_profiles,
    InvalidProfileError,
    GOOGLE_PROFILES,
    DEFAULT_PROFILE,
    VALID_PROFILES,
)


class TestGetUserAgent:
    """Tests for get_user_agent function."""

    def test_default_profile(self):
        """Should return Googlebot desktop when no profile specified."""
        ua = get_user_agent()
        assert ua == GOOGLE_PROFILES["googlebot-desktop"]

    def test_default_profile_explicit_none(self):
        """Should return Googlebot desktop when None passed."""
        ua = get_user_agent(None)
        assert ua == GOOGLE_PROFILES["googlebot-desktop"]

    def test_googlebot_desktop(self):
        """Should return correct user-agent for Googlebot desktop."""
        ua = get_user_agent("googlebot-desktop")
        assert "Googlebot/2.1" in ua
        assert "compatible" in ua

    def test_googlebot_smartphone(self):
        """Should return correct user-agent for Googlebot smartphone."""
        ua = get_user_agent("googlebot-smartphone")
        assert "Googlebot/2.1" in ua
        assert "Mobile" in ua
        assert "Android" in ua

    def test_google_inspectiontool(self):
        """Should return correct user-agent for Google-InspectionTool."""
        ua = get_user_agent("google-inspectiontool")
        assert "Google-InspectionTool" in ua

    def test_google_extended(self):
        """Should return correct user-agent for Google-Extended."""
        ua = get_user_agent("google-extended")
        assert "Google-Extended" in ua

    def test_invalid_profile_raises_error(self):
        """Should raise InvalidProfileError for unknown profile."""
        with pytest.raises(InvalidProfileError) as exc_info:
            get_user_agent("invalid-profile")

        assert exc_info.value.profile == "invalid-profile"
        assert "invalid-profile" in str(exc_info.value)
        assert "googlebot-desktop" in str(exc_info.value)

    def test_invalid_profile_error_lists_valid_options(self):
        """Error message should list all valid profile names."""
        with pytest.raises(InvalidProfileError) as exc_info:
            get_user_agent("not-a-profile")

        error_message = str(exc_info.value)
        for profile in VALID_PROFILES:
            assert profile in error_message


class TestListProfiles:
    """Tests for list_profiles function."""

    def test_returns_list(self):
        """Should return a list."""
        profiles = list_profiles()
        assert isinstance(profiles, list)

    def test_returns_all_profiles(self):
        """Should return all defined profiles."""
        profiles = list_profiles()
        assert len(profiles) == len(VALID_PROFILES)
        for profile in profiles:
            assert profile in VALID_PROFILES

    def test_returns_sorted_list(self):
        """Should return profiles in sorted order."""
        profiles = list_profiles()
        assert profiles == sorted(profiles)


class TestConstants:
    """Tests for module constants."""

    def test_default_profile_is_valid(self):
        """DEFAULT_PROFILE should be a valid profile."""
        assert DEFAULT_PROFILE in VALID_PROFILES

    def test_valid_profiles_matches_google_profiles(self):
        """VALID_PROFILES should contain all keys from GOOGLE_PROFILES."""
        assert set(VALID_PROFILES) == set(GOOGLE_PROFILES.keys())

    def test_all_user_agents_are_strings(self):
        """All user-agent values should be non-empty strings."""
        for profile, ua in GOOGLE_PROFILES.items():
            assert isinstance(ua, str), f"{profile} should have string UA"
            assert len(ua) > 0, f"{profile} should have non-empty UA"
