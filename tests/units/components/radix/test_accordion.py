"""Tests for Radix Accordion components."""

import pytest
from reflex_base.vars.base import Var
from reflex_components_radix.primitives.accordion import (
    AccordionContent,
    AccordionHeader,
    AccordionIcon,
    AccordionItem,
    AccordionTrigger,
)


@pytest.mark.parametrize(
    ("component", "default"),
    [
        (AccordionItem, "AccordionItem"),
        (AccordionHeader, "AccordionHeader"),
        (AccordionTrigger, "AccordionTrigger"),
        (AccordionIcon, "AccordionChevron"),
        (AccordionContent, "AccordionContent"),
    ],
)
def test_accordion_part_class_names(component, default) -> None:
    """The class name of a part is added to a string, a list or a Var.

    Args:
        component: The accordion part.
        default: The class name of the part.
    """
    assert component.create().class_name == default
    assert component.create(class_name="p-2").class_name == f"p-2 {default}"
    assert component.create(class_name=["mt-4", "p-2"]).class_name == (
        f"mt-4 p-2 {default}"
    )

    class_name = str(
        component.create(class_name=Var("busy", _var_type=str).guess_type()).class_name
    )
    assert "busy" in class_name
    assert default in class_name


def test_accordion_item_uses_ssr_safe_first_item_selector() -> None:
    """Use Emotion-safe selectors for the first accordion item."""
    style = AccordionItem.create().add_style()

    assert style is not None
    assert "&:first-of-type" in style
    assert not any(":first-child" in selector for selector in style)
    assert any(
        "data-variant='ghost'" in selector and ":first-of-type" in selector
        for selector in style
    )
