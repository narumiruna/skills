# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Assemble a self-contained Explore and Rank decision page without running its designs."""

import argparse
import json
import math
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CSS = ASSETS.parents[1] / "minimalist/assets/minimalist.css"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(obj, key):
    value = obj.get(key)
    require(isinstance(value, str) and value.strip(), f"expected nonempty {key}")
    if key in ("name", "id"):
        require("\n" not in value and "\r" not in value, f"{key} must fit on one line")
    return value


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def color(value):
    return isinstance(value, str) and re.fullmatch(r"#[a-fA-F0-9]{6}", value)


def prepare_controls(group):
    controls = group.setdefault("controls", {})
    require(isinstance(controls, dict), "controls must be an object")
    colors = [k for k, c in controls.items() if c["type"] == "color"]
    for key, field in controls.items():
        require(
            re.fullmatch(r"[a-zA-Z][\w-]*", key, re.ASCII),
            f"invalid control name {key}",
        )
        text(field, "label")
        if key in colors:
            require("unit" not in field, f"{key}: colors do not take a unit")
            ref = field.get("against")
            require(
                ref is None or color(ref) or ref in colors,
                f"invalid contrast reference for {key}",
            )
        else:
            require(field["type"] == "range", f"{key}: use color or range")
            lo, hi, step = field["min"], field["max"], field.setdefault("step", 1)
            require(
                all(map(number, (lo, hi, step))) and lo < hi and step > 0,
                f"invalid range for {key}",
            )
            require(
                re.fullmatch(r"[a-zA-Z%]*", field.get("unit", "")),
                f"invalid unit for {key}",
            )

    if not colors:
        require(not group.get("palettes"), "palettes require color controls")
        return
    if "palettes" not in group:
        library = json.loads((ASSETS / "palettes.json").read_text(encoding="utf-8"))
        group["palettes"] = {k: v[: len(colors)] for k, v in library.items()}
    palettes = group["palettes"]
    require(isinstance(palettes, dict) and palettes, "supply at least one palette")
    for name, values in palettes.items():
        require(
            isinstance(values, list)
            and len(values) == len(colors)
            and all(map(color, values)),
            f"{name}: supply one #RRGGBB per editable color ({len(colors)} required)",
        )


def check_values(group, values):
    controls = group["controls"]
    require(
        isinstance(values, dict) and values.keys() == controls.keys(),
        f"values must match controls: {', '.join(controls) or '(none)'}",
    )
    for name, value in values.items():
        field = controls[name]
        if field["type"] == "color":
            require(color(value), f"{name}: use #RRGGBB")
            values[name] = value.upper()
        else:
            require(
                number(value) and field["min"] <= value <= field["max"],
                f"{name} outside range",
            )
            steps = (value - field["min"]) / field["step"]
            require(
                math.isclose(steps, round(steps), abs_tol=1e-8),
                f"{name} must align with step",
            )


def prepare_group(group):
    for key in ("name", "advice", "rule"):
        text(group, key)
    prepare_controls(group)
    criteria = group["criteria"]
    require(
        isinstance(criteria, dict)
        and all(number(n) and n > 0 for n in criteria.values())
        and sum(criteria.values()) == 100,
        "criterion maxima must total 100",
    )
    # JavaScript reorders integer-like object keys; keep labels in score order.
    group["criteria"] = list(criteria.items())
    options = group["options"]
    require(isinstance(options, list) and options, "supply ranked options")
    by_id = {}
    for option in options:
        key = text(option, "id")
        require(key not in by_id, f"duplicate option ID: {key}")
        by_id[key] = option
        text(option, "name")
        text(option, "reason")
        text(option if "preview" in option else group, "preview")
        check_values(group, option.setdefault("values", {}))
        scores = option["scores"]
        require(
            isinstance(scores, list)
            and len(scores) == len(criteria)
            and all(
                number(s) and 0 <= s <= cap for s, cap in zip(scores, criteria.values())
            ),
            f"{key}: give one score within each criterion's maximum",
        )
        option["total"] = round(sum(scores), 8)
    options.sort(key=lambda o: (o["total"], o["scores"][0]), reverse=True)
    if "selected" in group:
        selected = group["selected"]
        require(selected["id"] in by_id, "selected ID must match an option")
        selected["values"] = by_id[selected["id"]]["values"] | selected.get(
            "overrides", {}
        )
        check_values(group, selected["values"])


def build(spec):
    text(spec, "title")
    if "combined" in spec:
        text(spec, "combined")
    ids = set()
    require(
        isinstance(spec["groups"], list) and spec["groups"], "supply at least one group"
    )
    for group in spec["groups"]:
        key = text(group, "id")
        require(
            re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", key) and key.lower() not in ids,
            f"expected a unique alphanumeric group ID starting with a letter: {key}",
        )
        ids.add(key.lower())
        prepare_group(group)

    page = (ASSETS / "preview.html").read_text(encoding="utf-8")
    if CSS.is_file():
        page = page.replace("/* minimalist */", CSS.read_text(encoding="utf-8"))
    else:
        print("minimalist not found; using plain HTML controls", file=sys.stderr)
        page = page.replace(
            "/* minimalist */",
            """
            [hidden] { display: none !important }
            body { max-width: 76rem; margin: auto; padding: 1rem; font: 1rem/1.5 sans-serif }
            button { min-height: 40px }
            button[aria-pressed=true] { font-weight: bold; outline: 2px solid }
            .minimalist-toolbar, .minimalist-tabs { display: flex; flex-wrap: wrap; gap: 10px }
        """,
        )
    for script in ("controls.js", "decisions.js"):
        page = page.replace(
            f"/* {script} */", (ASSETS / script).read_text(encoding="utf-8")
        )
    # Keep design markup (including closing script tags) inside the JSON data block.
    data = json.dumps(spec, allow_nan=False, ensure_ascii=False).replace("<", r"\u003c")
    return page.replace("<!-- spec -->", data)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Example: uv run scripts/build-preview.py proposals.json public/index.html",
    )
    parser.add_argument(
        "spec", type=Path, help="UTF-8 proposals JSON (see references/preview.md)"
    )
    parser.add_argument(
        "output",
        type=Path,
        help="HTML file to create or replace in an existing directory",
    )
    args = parser.parse_args()
    try:
        require(
            args.output.suffix.lower() == ".html"
            and args.output.resolve() != args.spec.resolve(),
            "choose a separate .html output path",
        )
        page = build(json.loads(args.spec.read_text(encoding="utf-8")))
        args.output.write_text(page, encoding="utf-8")
    except KeyError as exc:
        parser.error(f"missing field: {exc}")
    except (ValueError, TypeError, AttributeError, OverflowError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
