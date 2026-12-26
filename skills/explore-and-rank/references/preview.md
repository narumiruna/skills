# Build an interactive preview

Use the builder for switching between options in place.
It renders the recommendations, rankings, editable controls and decisions from one UTF-8 JSON file.
You supply the proposals, reasons and HTML designs.
The browser does not need the skill, a package manager or network resources.

## Example

Save this example as `proposals.json` in a temporary workspace, not in the target project.
The two groups vary independently, but their choices also work together in the combined design.

```json
{
  "title": "Export toolbar",
  "groups": [
    {
      "id": "A",
      "name": "Foreground",
      "advice": "Choose A1 to make the export action easier to find.",
      "rule": "Reward clear text on white and a distinct action color.",
      "criteria": {"Legibility": 60, "Emphasis": 40},
      "preview": "<style>body{padding:32px;background:white}button{background:white;color:var(--ink);height:48px;padding:0 20px;border:1px solid;border-radius:8px}</style><button onclick=\"this.textContent='Exported'\">Export</button>",
      "controls": {"ink": {"type": "color", "label": "Text", "against": "#FFFFFF"}},
      "options": [
        {"id":"A1", "name":"Cobalt", "values":{"ink":"#1648BF"}, "scores":[55,39], "reason":"Distinct action color, slightly less contrast."},
        {"id":"A2", "name":"Slate", "values":{"ink":"#283442"}, "scores":[60,27], "reason":"Strong contrast, less distinct from body text."}
      ]
    },
    {
      "id": "B",
      "name": "Target size",
      "advice": "Choose B1 for a taller pointer target.",
      "rule": "Reward a larger target and less toolbar height.",
      "criteria": {"Target": 60, "Density": 40},
      "preview": "<style>body{padding:32px;background:white}button{background:white;color:#1648BF;height:var(--height);padding:0 20px;border:1px solid;border-radius:8px}</style><button onclick=\"this.textContent='Exported'\">Export</button>",
      "controls": {"height": {"type":"range", "label":"Height", "min":40, "max":56, "unit":"px"}},
      "options": [
        {"id":"B1", "name":"Roomy", "values":{"height":48}, "scores":[58,34], "reason":"Larger hit area, taller toolbar."},
        {"id":"B2", "name":"Compact", "values":{"height":40}, "scores":[43,40], "reason":"Saves 8 px but leaves less room to tap."}
      ]
    }
  ],
  "combined": "<style>body{padding:32px;background:white}button{background:white;color:var(--A-ink);height:var(--B-height);padding:0 20px;border:1px solid;border-radius:8px}</style><button onclick=\"this.textContent='Exported'\">Export</button>"
}
```

From that workspace, set `skill_dir` to the absolute directory containing `explore-and-rank/SKILL.md`.
The builder uses Python 3.11+ and the standard library.

```sh
mkdir -p public
uv run "$skill_dir/scripts/build-preview.py" proposals.json public/index.html
uv run --no-project python -m http.server 0 --bind 127.0.0.1 --directory public
```

The builder replaces the named output file only after validation.
If the sibling `minimalist` stylesheet is missing, it reports that the page uses plain controls.
Open the printed URL and perform the skill's browser checks before sharing it.

## Adapt the example

- Set `lang` to `zh-Hant` for Traditional Chinese controls (default: English).
  Write the title, group names, advice, rules, option names and reasons in the user's language.
- Give groups unique alphanumeric IDs starting with a letter and options stable IDs such as `A3`.
  Put the most important criterion first and list scores in the same order as the keys in `criteria`, even for numeric labels.
  The builder calculates totals, sorts by total then first score and keeps IDs unchanged.
- Supply HTML fragments you authored for this task, not untrusted markup from the target.
  Designs run in isolated sandboxed frames with inline styles and local scripts; use self-contained assets, simulated actions and no external requests.
  A group `preview` sets the common design; an option `preview` can replace it.
  The preview frame sizes to its content between `7rem` and the browser viewport height.
  Taller designs scroll inside the frame.
  For a layout-only comparison, omit `controls` and `values` and supply different option previews.
- Each option's `values` must match the group's editable keys exactly.
  These become CSS custom properties such as `var(--height)` in that group's design.
  Use names starting with a letter and containing only ASCII letters, digits, underscores and hyphens.
  Put locked values in the design itself, not in `controls`.
  - `color`: use `#RRGGBB` and optionally set `against` to a fixed hex color or another color key for live contrast.
    The built-in presets supply up to six foreground colors for light backgrounds.
    For a different background, more colors or a tailored selection, supply `palettes` on the group, e.g. `{"Ocean":["#005F73","#2452AA"],"Plum":["#71368A","#875000"]}` for two colors.
    List one hex value per editable color in declaration order, skipping ranges.
  - `range`: supply numeric `min` and `max`, optional `step` (default `1`) and optional `unit` (default unitless).
    For example, use `step: 0.05` for line height and `unit: "px"` for padding.
- Set `combined` only when groups share a meaningful design.
  Use group-prefixed properties such as `var(--A-ink)` and selectors such as `:root[data-d="D2"]` for option IDs.
  The selected view uses each group's saved snapshot or its top-ranked original if undecided.
- When rebuilding after explicit decisions, set `selected` on retained groups, e.g. `{"id":"B1","overrides":{"height":52}}`.
  Convert copied values back to their declared types without units and keep original scores and values unchanged.
  Omit `selected` for undecided or regenerated groups.
