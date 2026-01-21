"""Google crawler user-agent profile definitions.

This module provides user-agent strings for various Google crawlers.
These are used to emulate how Google fetches web pages during crawling.
"""

from typing import Dict


# Google crawler user-agent strings
# Source: https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers
GOOGLE_PROFILES: Dict[str, str] = {
    "googlebot-desktop": (
        "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
    ),
    "googlebot-smartphone": (
        "Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.6778.69 Mobile Safari/537.36 "
        "(compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
    ),
    "google-inspectiontool": (
        "Mozilla/5.0 (compatible; Google-InspectionTool/1.0)"
    ),
    "google-extended": (
        "Mozilla/5.0 (compatible; Google-Extended)"
    ),
}

# Default profile to use when none is specified
DEFAULT_PROFILE = "googlebot-desktop"

# Valid profile names for validation
VALID_PROFILES = frozenset(GOOGLE_PROFILES.keys())


class InvalidProfileError(ValueError):
    """Raised when an invalid Google crawler profile is requested."""

    def __init__(self, profile: str) -> None:
        self.profile = profile
        valid = ", ".join(sorted(VALID_PROFILES))
        super().__init__(
            f"Invalid profile: '{profile}'. Valid profiles are: {valid}"
        )


def get_user_agent(profile: str | None = None) -> str:
    """Get the user-agent string for a Google crawler profile.

    Args:
        profile: The name of the Google crawler profile. If None, uses the
            default profile (googlebot-desktop).

    Returns:
        The user-agent string for the specified profile.

    Raises:
        InvalidProfileError: If the profile name is not valid.
    """
    if profile is None:
        profile = DEFAULT_PROFILE

    if profile not in VALID_PROFILES:
        raise InvalidProfileError(profile)

    return GOOGLE_PROFILES[profile]


def list_profiles() -> list[str]:
    """Return a list of all available profile names.

    Returns:
        Sorted list of valid profile names.
    """
    return sorted(VALID_PROFILES)
