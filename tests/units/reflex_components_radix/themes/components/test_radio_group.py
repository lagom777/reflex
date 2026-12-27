from typing import Literal

import pytest
from reflex_components_radix.themes.components.radio_group import radio_group

import reflex as rx


class RadioState(rx.State):
    """State with the default choices of a radio group."""

    text: str = "low"
    literal: Literal["low", "high"] = "low"
    number: int = 1


@pytest.mark.parametrize("name", ["text", "literal"])
def test_string_default_value_is_not_quoted(name: str):
    """A string default must equal the item value, so it is not JSON encoded.

    Args:
        name: The state var to use as the default value.
    """
    default_value = getattr(RadioState, name)

    group = radio_group(["low", "high"], default_value=default_value)

    assert str(group.default_value) == str(default_value)


def test_number_default_value_is_converted_to_a_string():
    """A number default is JSON encoded, because the item values are strings."""
    group = radio_group(["1", "2"], default_value=RadioState.number)

    assert "JSON.stringify" in str(group.default_value)
