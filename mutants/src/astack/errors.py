"""Shared error base so the CLI can report any astack failure cleanly."""
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class AstackError(Exception):
    """Base class for expected, user-facing astack errors."""
