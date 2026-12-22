"""Python utilities including PEP-8 wrappers."""

from collections.abc import Mapping
from datetime import UTC, datetime
from textwrap import dedent
from typing import override


class DateTimeZ(datetime):
    """Display UTC as Z and omit fractional seconds by default."""

    @override
    def isoformat(self, sep: str = 'T', timespec: str = 'seconds') -> str:
        """Pass timespec='microseconds' to include all stored digits."""
        value = super().isoformat(sep, timespec)
        return value.removesuffix('+00:00') + 'Z' if value.endswith('+00:00') else value


def compact[K, V](
    mapping: Mapping[K, V | None] | None = None, /, **kwargs: V | None
) -> dict[K | str, V]:
    """Build a dict like dict(), dropping `None`, empty strings `''`, and empty bytes `b''`.

    Keep other falsy values like 0, False, and []. Django and type-annotated code favor '' over
    None for absent strings. This rule is the best forecast balance of usability; revisit as real
    usage examples accrue.
    """
    return {
        key: value
        for key, value in {**(mapping or {}), **kwargs}.items()
        if value is not None and not (isinstance(value, str | bytes) and not value)
    }


def identity[T](value: T, /) -> T:
    """Return value unchanged, for interfaces requiring a callable."""
    return value


def nowz() -> DateTimeZ:
    """Return the current UTC time, retaining fractional seconds for arithmetic."""
    return DateTimeZ.now(UTC)


def undent(string: str) -> str:
    """Dedent, then strip the leading newline of a triple-quoted literal."""
    return dedent(string).lstrip()
