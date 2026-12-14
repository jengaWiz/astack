"""Shared error base so the CLI can report any astack failure cleanly."""


class AstackError(Exception):
    """Base class for expected, user-facing astack errors."""
