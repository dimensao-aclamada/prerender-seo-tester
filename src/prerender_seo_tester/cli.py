"""Command-line interface for prerender-seo-tester.

Usage:
    pst fetch <url>             Fetch URL as Googlebot and print content
    pst fetch <url> -p <profile> Fetch with specific profile
"""

import argparse
import sys

from . import __version__
from .fetcher import fetch, FetchError
from .profiles import list_profiles, InvalidProfileError, DEFAULT_PROFILE


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        prog="pst",
        description="Prerender SEO Tester - Fetch web pages as Google crawlers",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # fetch command
    fetch_parser = subparsers.add_parser(
        "fetch",
        help="Fetch a URL and return content as Google sees it",
    )
    fetch_parser.add_argument(
        "url",
        help="The URL to fetch",
    )
    fetch_parser.add_argument(
        "-p", "--profile",
        default=DEFAULT_PROFILE,
        choices=list_profiles(),
        help=f"Google crawler profile to use (default: {DEFAULT_PROFILE})",
    )
    fetch_parser.add_argument(
        "-t", "--timeout",
        type=float,
        default=30.0,
        help="Request timeout in seconds (default: 30)",
    )

    return parser


def cmd_fetch(args: argparse.Namespace) -> int:
    """Execute the fetch command."""
    try:
        content = fetch(args.url, profile=args.profile, timeout=args.timeout)
        print(content)
        return 0
    except InvalidProfileError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except FetchError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def main(argv: list[str] | None = None) -> int:
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    if args.command == "fetch":
        return cmd_fetch(args)

    return 0


if __name__ == "__main__":
    sys.exit(main())
