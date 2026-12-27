from reflex_components_radix.themes.components.segmented_control import (
    segmented_control,
)

import reflex as rx


class SegmentedState(rx.State):
    """State with the items of a segmented control."""

    tabs: list[str] = ["a", "b"]
    tab: str = "0"


def test_foreach_items_can_use_the_index():
    """The values of items built from their index locate the indicator."""
    control = segmented_control.root(
        rx.foreach(
            SegmentedState.tabs,
            lambda tab, index: segmented_control.item(tab, value=index.to_string()),
        ),
        value=SegmentedState.tab,
    )

    assert "JSON.stringify" in str(control.style["--rx-sc-idx"])


def test_foreach_of_wrapped_items_keeps_the_radix_indicator():
    """Items that are not direct children fall back to the default indicator."""
    control = segmented_control.root(
        rx.foreach(
            SegmentedState.tabs,
            lambda tab: rx.cond(tab != "", segmented_control.item(tab, value=tab)),
        ),
        value=SegmentedState.tab,
    )

    assert "--rx-sc-idx" not in control.style
