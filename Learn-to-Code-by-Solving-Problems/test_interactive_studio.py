"""Smoke-test actual ipywidgets construction and callback wiring, not just syntax.

Run from this folder:
  python test_interactive_studio.py

In GitHub Actions we temporarily clear CI only for these controlled calls, so
the same live UI code that Jupyter uses is exercised headlessly.
"""
import os
from unittest.mock import patch

import ipywidgets as W
from interactive_studio_runtime import _lc2_main_studio, _lc2_practice_studio


def flatten(widget):
    yield widget
    for child in getattr(widget, "children", ()):
        yield from flatten(child)


def capture_widget(func):
    displayed = []

    def remember(obj, *args, **kwargs):
        displayed.append(obj)

    before = os.environ.pop("CI", None)
    headless = os.environ.pop("LC2_HEADLESS", None)
    try:
        with patch("IPython.display.display", remember), patch(
            "IPython.display.clear_output", lambda **kwargs: None
        ):
            func()
    finally:
        if before is not None:
            os.environ["CI"] = before
        if headless is not None:
            os.environ["LC2_HEADLESS"] = headless

    roots = [d for d in displayed if isinstance(d, W.VBox)]
    assert roots, "A live interactive VBox should be displayed"
    return roots[0], displayed


def test_main():
    steps = [
        {"title": "Read", "state": "A | B | C", "explain": "Read three values.", "focus": 0},
        {"title": "Move", "state": "B | A | C", "explain": "Swap first two.", "focus": 1},
        {"title": "Finish", "state": "B | A | C", "explain": "Final state.", "focus": 2},
    ]

    def runner(source, data):
        if source == "upper":
            return data.upper()
        return data.lower()

    root, displayed = capture_widget(lambda: _lc2_main_studio(
        "Smoke Example", steps, {"V1": "lower", "V2": "upper"},
        [("a", "AbC", "abc"), ("b", "XyZ", "xyz")], runner
    ))
    widgets = list(flatten(root))
    slider = next(w for w in widgets if isinstance(w, W.IntSlider))
    buttons = {w.description: w for w in widgets if isinstance(w, W.Button)}
    assert "Next" in buttons
    assert "Previous" in buttons
    assert "Run selected version" in buttons
    assert "Compare all versions" in buttons
    assert slider.value == 0
    buttons["Next"].click()
    assert slider.value == 1
    buttons["Previous"].click()
    assert slider.value == 0
    buttons["Reset trace"].click()
    assert slider.value == 0
    case_picker = next(
        w for w in widgets
        if isinstance(w, W.Dropdown) and w.description == "Case"
    )
    inp = next(w for w in widgets if isinstance(w, W.Textarea))
    case_picker.value = 1
    assert inp.value == "XyZ"
    buttons["Run selected version"].click()
    buttons["Compare all versions"].click()
    checkbox = next(w for w in widgets if isinstance(w, W.Checkbox))
    checkbox.value = True
    inp.value = "Own data"
    buttons["Run selected version"].click()
    assert any(isinstance(w, W.Output) for w in widgets)
    print("PASS interactive main: step controls, case selection, run/compare, custom input")


def test_exercises():
    exercises = [
        {"name": f"Exercise {i}", "url": "https://example.org/problem"}
        for i in range(1, 6)
    ]
    root, displayed = capture_widget(
        lambda: _lc2_practice_studio(1, "I/O and arithmetic", exercises)
    )
    widgets = list(flatten(root))
    picker = next(w for w in widgets if isinstance(w, W.Dropdown))
    checks = [w for w in widgets if isinstance(w, W.Checkbox)]
    button = next(w for w in widgets if isinstance(w, W.Button))
    notes = next(w for w in widgets if isinstance(w, W.Textarea))
    assert len(checks) == 4
    picker.value = 3
    assert picker.value == 3
    notes.value = "Input + output + pseudocode"
    for check in checks:
        check.value = True
    button.click()
    assert all(check.value for check in checks)
    print("PASS interactive exercise: picker, editable notes, checklist, live progress")


if __name__ == "__main__":
    test_main()
    test_exercises()
    print("INTERACTIVE_SMOKE_PASS")
