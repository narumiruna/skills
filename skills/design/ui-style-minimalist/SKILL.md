---
name: ui-style-minimalist
description: "Apply the Minimalist UI style to web app overviews and dashboards. Use only when the user explicitly specifies Minimalist, ui-style-minimalist, or the path to this file."
---

# Minimalist

Apply this style to the specified web app overview or dashboard only when the user explicitly selects it.
Preserve existing product behavior, brand requirements, text contrast, visible keyboard focus, and required target sizes.

## Overall

- Place the two main sections in equal-width columns when space allows.
  Otherwise, stack them in a single column in content order.
- Leave `2rem` of vertical space between the page header and the main sections.
- Make the page title the visual focus with a font size of `1.875rem` and a weight of `750`.
  Keep list items and action labels less prominent.
- Reserve the accent color for primary actions and main section headings.
  Keep the page header and other main surfaces neutral.

## Components

- Separate overview list items with whitespace alone.
  Do not add a border around the list, dividers between rows, or cards around individual items.
- Give each list item `0.25rem` of top and bottom padding without reducing the required target size.
- When an overview list is empty, add a small, decorative monochrome outline icon and keep the message explaining that no data is available.
- In horizontal navigation, underline the current page and keep a separate keyboard focus indicator.
- Give primary actions a neutral background and use the accent color for the border, text, and any existing icons.
  Do not use a solid accent fill.

## Details

- Apply a `0.375rem` corner radius only to primary actions.
- Use the font’s default letter spacing for the page title (`letter-spacing: normal`).
- In light mode, add a `1px` divider in `#7c887a` below the top navigation.
- Use the Green and stone palette for light mode:
  - Page background: `#edefe7`
  - Content surfaces: `#fbfcf7`
  - Primary text: `#222a21`
  - Secondary text: `#52614e`
  - Accent: `#356245`

## Checks

Check column order, primary actions, and keyboard focus at both wide and narrow viewport widths.
Verify that text is easy to read in both populated and empty lists.
If you cannot preview the screen, report which checks remain unverified.
