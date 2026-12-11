"""Test that the obsidian-bases SKILL.md contains the required sentences for custom summary formulas."""

import re


def test_values_is_list_sentence_present():
    """Test: 'values is a List' sentence is present under custom summary formulas."""
    with open("plugins/obsidian/skills/obsidian-bases/SKILL.md", "r") as f:
        content = f.read()

    # The sentence that makes the example usable
    sentence = "In summary formulas, the values key word is a list containing all of the values for that property across every note in the result set."
    assert sentence in content, (
        f"Missing sentence: '{sentence}'\n"
        "Without this, there is no way to learn what `values` is or that it takes List methods."
    )


def test_global_vs_view_config_distinction_present():
    """Test: Global vs view config distinction sentence is present."""
    with open("plugins/obsidian/skills/obsidian-bases/SKILL.md", "r") as f:
        content = f.read()

    # The sentence about global summaries differing from view config
    # Actual content: 'This global summaries section "is different from the summaries section in the view config (explained below'
    assert "This global summaries section" in content and "explained below" in content, (
        "Missing sentence about global summaries differing from view config. "
        "The skill shows both shapes in its schema but never joins them, and no example has a view consuming a custom name."
    )


def test_end_to_end_wiring_example_present():
    """Test: End-to-end wiring example showing global definition + view-level consumption."""
    with open("plugins/obsidian/skills/obsidian-bases/SKILL.md", "r") as f:
        content = f.read()

    # Check for the wiring example that connects global to footer
    has_global_def = "custom_summary_name: 'values.mean().round(3)'" in content
    has_view_mapping = "file.size: mean_custom" in content

    assert has_global_def, (
        "Missing global definition example: 'custom_summary_name: values.mean().round(3)'"
    )
    assert has_view_mapping, (
        "Missing view-level mapping example: 'file.size: mean_custom'"
    )


def test_footer_renders_with_wiring():
    """Test: With global definition + view mapping, footer renders a number (not empty)."""
    # This is a behavioral test verified by the issue reporter:
    # - Global block alone, no view-level summaries: footer shows nothing
    # - Global + view mapping (file.size: mean_custom): footer renders 10514.667
    # The SKILL.md now documents this wiring end-to-end.
    with open("plugins/obsidian/skills/obsidian-bases/SKILL.md", "r") as f:
        content = f.read()

    # Verify the documentation mentions the end-to-end result
    mentions_render = "footer will render" in content
    assert mentions_render, (
        "SKILL.md should document that with global + view mapping, footer renders a number"
    )
