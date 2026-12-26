---
name: minimalist
description: Apply the Minimalist visual style to a web page, app screen, or interactive HTML preview when the user or another skill requests it. Use for UI styling, not requests to simplify code or shorten text.
---

# Minimalist

Style only the requested surface.
Preserve the product's behavior, content, accessibility, and layout constraints.
Choose the layout for the task; do not add controls just to demonstrate the style.

## Apply the style

Read the [Minimalist stylesheet](assets/minimalist.css) for the exact colors, typography, spacing, and control states.

- For standalone HTML, inline the stylesheet unchanged in `<style>` and use `<body class="minimalist">`.
  Limit additional CSS to layout rules.
- For an existing app, use the stylesheet on a `.minimalist` container or map its values to the app's existing components and state selectors.
  Keep changes local to the requested screen.
- When styling a preview shell, keep each embedded design in a separate document with its own styles, such as a titled `<iframe srcdoc>`.
  Do not theme the design under review unless explicitly requested.

## Compose the interface

Use dark text on white.
Use `--minimalist-focus` (light slate gray) for keyboard focus outlines.

- Separate groups with space first. Add a light separator or `.minimalist-panel` only when the boundary is still unclear. Avoid nested panels.
- Use `.minimalist-muted` for secondary text. For a subtitle, place a muted `p` or `small` directly after the heading.
- Use `button.minimalist-primary` for at most one action per group, such as saving or copying. Use plain buttons for secondary actions. Never use the primary style for a toggle.

## Distinguish views from choices

- Group related view buttons in `.minimalist-tabs` on one pale gray background without an outer border or shadow.
  Set `aria-pressed="true"` only on the active view, which uses white text on charcoal.
- Use `button.minimalist-choice` for an explicit choice. Set `aria-pressed` from the item's selection state, not from the active view.
  - Unselected (`aria-pressed="false"`): use a white button with dark text and a thin border. On hover or keyboard focus, use a pale gray background and keep the text dark.
  - Selected (`aria-pressed="true"`): use white text on charcoal. Show a check mark only in this state so that color is not the only cue.
- Switching views must not select or deselect an item. When the user returns to a view, show the item's current selection state.

## Style single-select dropdowns

- Use a labeled native `<select>` with a text label for each option. The stylesheet uses `appearance: base-select` where supported. Keep the native fallback, keyboard behavior, and form submission.
- For options with icons, put `<button type="button"><selectedcontent></selectedcontent></button>` first inside the select. Place a decorative SVG with `aria-hidden="true"` before each option's text.
- For an existing custom picker, match the stylesheet's white floating menu, rounded corners, thin border, and subtle shadow.
  Use a pale gray background on hover and `--minimalist-focus` for the keyboard focus outline.
  Show bold text and a trailing check mark only for the selected option.

## Fit the toolbar

Place `.minimalist-tabs` on the left of `.minimalist-toolbar` and `button.minimalist-choice` on the right when both are present.
Keep each button at least 40px high. Give icon-only buttons an accessible name.
Choose layout breakpoints based on the available space and actual labels.

1. Hide decorative icons first. Keep text labels and any check mark that indicates selection.
2. If the controls still do not fit, move the choice to the right of the next row.
3. Wrap the view buttons only if the group cannot fit on a row by itself.

## Verify

- Check at 320px, 390px, and at least 1280px wide. Look for horizontal page overflow, overlapping controls, clipped labels, and illegible icons.
- Use the pointer and `Tab`, `Enter`, and `Space` to check default, hover, keyboard focus, selected, and disabled states where available.
- When both controls are present, select an item, switch views, return, and deselect it. Confirm that the active view and the committed choice remain distinguishable throughout.
- In an open dropdown, hover and move with the arrow keys without changing the selection. Check that `Enter` commits, `Escape` cancels, and the menu fits above or below the field.
- For a preview shell, confirm that embedded designs retain their own appearance.

Report any checks you could not perform.
