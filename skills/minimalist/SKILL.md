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

Use white space, dark text, and light separators for hierarchy.
Use `.minimalist-muted` for secondary text and `.minimalist-panel` for content that needs a frame.
Reserve blue for visible keyboard focus.

- Group related view buttons in `.minimalist-tabs` on one pale gray background without an outer border or shadow.
  Set `aria-pressed="true"` only on the active view, which uses white text on charcoal.
- For an explicit selection, use `button.minimalist-choice` with `aria-pressed="false"` until selected.
  Keep the unselected button white with dark text and a thin border.
  On hover or keyboard focus, change the background to pale gray and keep the text dark.
  Show a check mark and white text on charcoal only when `aria-pressed="true"`.
- When both controls are present, place the view group on the left of `.minimalist-toolbar` and the choice button on the right.
  Use the same 40px minimum height for each view button and the choice button.
  Switching views does not commit a choice.
- Use `button.minimalist-primary` for a primary action such as saving or copying, not for a selection toggle.

## Verify

Check the result at narrow and wide widths.
Try pointer and keyboard interaction, including hover, focus, selection, and deselection where available.
Verify that labels and icons stay legible, the current view and committed choice remain distinguishable, and embedded designs retain their own appearance.
Report any states you could not check.
