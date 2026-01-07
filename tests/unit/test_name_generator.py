"""Unit tests for NameGenerator service."""

import re

import pytest

from flowstate.services.name_generator import generate_name


class TestNameGenerator:
    """Test cases for name generation."""

    def test_generate_name_returns_string(self) -> None:
        """Test that generate_name returns a string."""
        name = generate_name()
        assert isinstance(name, str)

    def test_generate_name_format(self) -> None:
        """Test that generated name matches Adjective Animal format."""
        name = generate_name()
        # Pattern: Capitalized word, space, capitalized word
        pattern = r"^[A-Z][a-z]+ [A-Z][a-z]+$"
        assert re.match(pattern, name), f"Name '{name}' doesn't match expected format"

    def test_generate_name_uniqueness(self) -> None:
        """Test that names can be generated avoiding existing names."""
        existing = {"Swift Penguin", "Brave Otter"}
        name = generate_name(existing_names=existing)

        assert name not in existing

    def test_generate_name_deterministic_with_seed(self) -> None:
        """Test that same seed produces same name."""
        name1 = generate_name(seed=42)
        name2 = generate_name(seed=42)

        assert name1 == name2

    def test_generate_name_different_seeds_different_names(self) -> None:
        """Test that different seeds produce different names."""
        name1 = generate_name(seed=42)
        name2 = generate_name(seed=123)

        # With enough variety, different seeds should usually produce different names
        # This isn't guaranteed but is highly likely
        assert name1 != name2

    def test_generate_multiple_unique_names(self) -> None:
        """Test generating multiple unique names."""
        names: set[str] = set()
        for i in range(10):
            name = generate_name(existing_names=names, seed=i)
            assert name not in names
            names.add(name)

        assert len(names) == 10
