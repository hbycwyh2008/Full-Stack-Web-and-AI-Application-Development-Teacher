"""Independent Jupyter/Colab interactive teaching studio.

This file is a reference copy; every teacher notebook embeds its own copy
so an individual notebook remains runnable without downloading this module.
No network access, evaluation of learner-provided code, or JavaScript is used.
"""

def _lc2_html(value):
    from html import escape
    return escape(str(value))


def _lc2_main_studio(title, steps, versions, cases, run_solution):
    """Visual trace + real version/case runner, using ipywidgets in live notebooks."""
    import os
    assert isinstance(title, str) and title.strip()
    assert len(steps) >= 3 and all(
        {"title", "state", "explain"}.issubset(step) for step in steps
    )
    assert versions and cases and callable(run_solution)

    if os.environ.get("CI") or os.environ.get("LC2_HEADLESS"):
        print(f"Interactive studio checked: {title}, {len(steps)} trace steps")
        return

    try:
        import ipywidgets as W
        from IPython.display import HTML, clear_output, display
    except ImportError:
        print("Interactive controls need ipywidgets: %pip install ipywidgets")
        return

    step_slider = W.IntSlider(value=0, min=0, max=len(steps)-1, step=1,
                              description="Step", continuous_update=False,
                              layout=W.Layout(width="70%"))
    play = W.Play(value=0, min=0, max=len(steps)-1, step=1,
                  interval=1300, description="Play")
    W.jslink((play, "value"), (step_slider, "value"))
    previous = W.Button(description="Previous", icon="arrow-left",
                        layout=W.Layout(width="125px"))
    following = W.Button(description="Next", icon="arrow-right",
                         button_style="info", layout=W.Layout(width="105px"))
    reset = W.Button(description="Reset trace", icon="refresh",
                     layout=W.Layout(width="140px"))
    trace_display = W.Output()
    info = W.HTML(
        "<div style='color:#475569;font-size:12px;margin:4px 0'>"
        "The visual trace is a labelled teaching example. "
        "The selected test case below is executed independently.</div>"
    )

    def redraw_trace(_=None):
        index = step_slider.value
        item = steps[index]
        chips = [s.strip() for s in item["state"].split("|")]
        focus = item.get("focus", -1)
        tiles = "".join(
            "<div style='min-width:46px;padding:9px 12px;border-radius:11px;"
            f"background:{'#DBEAFE' if j == focus else '#E9EEF8'};"
            f"border:2px solid {'#2563EB' if j == focus else '#CBD5E1'};"
            "font:600 15px sans-serif;color:#172554;text-align:center'>"
            f"{_lc2_html(part)}</div>"
            for j, part in enumerate(chips)
        )
        progress = "".join(
            "<span style='display:inline-block;width:16px;height:6px;"
            f"margin-right:5px;border-radius:6px;background:{'#2563EB' if k<=index else '#CBD5E1'}'></span>"
            for k in range(len(steps))
        )
        html = (
            "<div style='background:#F8FAFF;border:1px solid #CBD5E1;"
            "border-radius:16px;padding:18px;margin:8px 0;color:#14263F'>"
            f"<div style='color:#2563EB;font:bold 12px sans-serif'>TRACE {index+1}/{len(steps)}</div>"
            f"<h3 style='font:700 20px sans-serif;margin:7px 0'>{_lc2_html(item['title'])}</h3>"
            f"<div style='display:flex;gap:8px;flex-wrap:wrap;margin:15px 0'>{tiles}</div>"
            f"<p style='font:15px/1.6 sans-serif'>{_lc2_html(item['explain'])}</p>"
            f"<div>{progress}</div></div>"
        )
        with trace_display:
            clear_output(wait=True)
            display(HTML(html))

    def step_next(_): step_slider.value = min(step_slider.max, step_slider.value+1)
    def step_previous(_): step_slider.value = max(step_slider.min, step_slider.value-1)
    def step_reset(_):
        play.value = 0
        step_slider.value = 0

    previous.on_click(step_previous)
    following.on_click(step_next)
    reset.on_click(step_reset)
    step_slider.observe(redraw_trace, names="value")

    case_options = [(f"{j+1}. {str(c[0])[:75]}", j) for j,c in enumerate(cases)]
    case_picker = W.Dropdown(options=case_options, description="Case",
                             layout=W.Layout(width="95%"))
    version_picker = W.Dropdown(options=list(versions), value=list(versions)[0],
                                description="Version",
                                layout=W.Layout(width="250px"))
    custom = W.Checkbox(value=False, description="Custom input", indent=False)
    custom_text = W.Textarea(value=str(cases[0][1]), rows=5,
                            description="Input", layout=W.Layout(width="95%"))
    case_output = W.Output()
    run_button = W.Button(description="Run selected version", button_style="success",
                          icon="play", layout=W.Layout(width="220px"))
    all_button = W.Button(description="Compare all versions", icon="check",
                          layout=W.Layout(width="220px"))

    def case_change(change):
        if not custom.value:
            custom_text.value = str(cases[case_picker.value][1])

    case_picker.observe(case_change, names="value")

    def show_case(run_all):
        label, default_input, expected = cases[case_picker.value][:3]
        data = custom_text.value if custom.value else str(default_input)
        targets = versions.items() if run_all else [(version_picker.value, versions[version_picker.value])]
        cards = []
        for key, source in targets:
            try:
                actual = str(run_solution(source, data)).strip()
                correct = None if custom.value else actual == str(expected).strip()
                if not custom.value and correct is False:
                    try:
                        import math
                        correct = math.isclose(float(actual), float(expected),
                                               rel_tol=1e-10, abs_tol=1e-10)
                    except (ValueError, TypeError, OverflowError):
                        pass
                status = "CUSTOM (no expected answer)" if custom.value else ("PASS" if correct else "MISMATCH")
                color = "#15803D" if correct else ("#64748B" if custom.value else "#B45309")
                result_text = actual if len(actual) <= 1400 else actual[:1400] + "\n... (truncated)"
                cards.append(
                    "<div style='border-left:5px solid "+color+";background:#F8FAFC;"
                    "margin:8px 0;padding:12px;border-radius:8px'>"
                    f"<b>{_lc2_html(key)}</b> — {_lc2_html(status)}<br>"
                    "<pre style='white-space:pre-wrap;font-size:12px'>"
                    f"{_lc2_html(result_text)}</pre></div>"
                )
            except Exception as exc:
                cards.append(
                    "<div style='border-left:5px solid #DC2626;background:#FEF2F2;"
                    "padding:10px;margin:8px 0'>"
                    f"<b>{_lc2_html(key)} ERROR</b> — {_lc2_html(type(exc).__name__)}: "
                    f"{_lc2_html(exc)}</div>"
                )
        with case_output:
            clear_output(wait=True)
            display(HTML(
                "<h4 style='font:700 17px sans-serif;color:#172554'>Live program results</h4>"
                + "".join(cards)
            ))

    run_button.on_click(lambda _: show_case(False))
    all_button.on_click(lambda _: show_case(True))
    display(W.VBox([
        W.HTML(f"<h3 style='font:700 21px sans-serif;color:#172554'>Interactive Lab · {_lc2_html(title)}</h3>"),
        info, W.HBox([previous, following, reset, play]),
        step_slider, trace_display,
        W.HTML("<h4 style='font:700 17px sans-serif;color:#172554'>Try actual textbook versions / 运行完整版本</h4>"),
        case_picker, W.HBox([version_picker, custom]), custom_text,
        W.HBox([run_button, all_button]), case_output
    ], layout=W.Layout(width="100%")))
    redraw_trace()


def _lc2_practice_studio(chapter, topics, exercises):
    """Select real indexed exercises and interactively plan without inventing answers."""
    import os
    assert 1 <= chapter <= 10 and len(exercises) >= 5 and topics
    assert all("name" in e for e in exercises)

    if os.environ.get("CI") or os.environ.get("LC2_HEADLESS"):
        print(f"Practice studio checked: chapter {chapter}, {len(exercises)} exercises")
        return

    try:
        import ipywidgets as W
        from IPython.display import HTML, clear_output, display
    except ImportError:
        print("Interactive controls need ipywidgets: %pip install ipywidgets")
        return

    picker = W.Dropdown(
        options=[(f"Exercise {i+1}: {e['name'][:72]}",i) for i,e in enumerate(exercises)],
        description="Problem", layout=W.Layout(width="95%"))
    card_output = W.HTML()
    notes = W.Textarea(description="Define/Plan",
                       placeholder="Input, output, constraints, simplest algorithm, pseudocode...",
                       rows=5,layout=W.Layout(width="95%"))
    checks = [
        W.Checkbox(description=t, value=False, indent=False,
                   layout=W.Layout(width="95%"))
        for t in ("Defined inputs and outputs", "Written pseudocode",
                  "Tested valid and boundary cases", "Explained an improvement/transfer")
    ]
    count = W.HTML()
    show_button = W.Button(description="Review my process", icon="check",
                           button_style="info")
    feedback = W.Output()

    def set_problem(_=None):
        ex = exercises[picker.value]
        link = (
            f"<a href='{_lc2_html(ex['url'])}' target='_blank' rel='noopener'>Open judge problem</a>"
            if ex.get("url") else "Use the original textbook / listed contest archive"
        )
        card_output.value = (
            "<div style='border-radius:12px;border:1px solid #CBD5E1;"
            "background:#F1F5FB;padding:15px'>"
            f"<b>Exercise {picker.value+1}: {_lc2_html(ex['name'])}</b><br>"
            f"<span style='color:#475569'>Chapter concept: {_lc2_html(topics)}</span><br>"
            f"{link}<br><small>Read the real judge/book statement; this planner does not invent an official answer.</small></div>"
        )
        notes.value = ""
        for check in checks: check.value = False
        update_progress()
        with feedback:
            clear_output(wait=True)

    def update_progress(_=None):
        done = sum(bool(c.value) for c in checks)
        count.value = (
            f"<b style='color:#1D4ED8'>Planning progress: {done}/4</b>"
            "<div style='height:8px;border-radius:7px;background:#CBD5E1;margin:6px 0'>"
            f"<div style='width:{done*25}%;height:8px;background:#16A34A;border-radius:7px'></div></div>"
        )

    def review(_):
        done = sum(c.value for c in checks)
        with feedback:
            clear_output(wait=True)
            status = (
                "All process checkpoints marked. Verify correctness against the judge."
                if done == 4 else
                f"{4-done} checkpoint(s) remain. The checkboxes are self-reports, not automatic grading."
            )
            if not notes.value.strip():
                status += " Your Define/Plan notes are still empty."
            display(HTML(
                "<div style='padding:13px;background:#EFF6FF;border-left:5px solid #2563EB'>"
                + _lc2_html(status) + "</div>"
            ))

    picker.observe(set_problem, names="value")
    for c in checks: c.observe(update_progress, names="value")
    show_button.on_click(review)
    display(W.VBox([
        W.HTML(f"<h3 style='font:700 20px sans-serif;color:#172554'>Chapter {chapter} · Interactive Exercise Planner</h3>"),
        picker,card_output,notes,*checks,count,show_button,feedback
    ]))
    set_problem()
