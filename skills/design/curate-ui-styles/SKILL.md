---
name: curate-ui-styles
description: Create, compare, and fine-tune reusable UI style skills in one local browser tab. Start with the main style, then refine only what the user wants to change. Show 3–5 visual options per question. Use when the user wants to choose a UI look, save a style for future interfaces, or manage a collection of UI styles; not for one-off layout fixes.
---

# Curate UI styles

Turn visual preferences into reusable Agent Skills that tell an agent how to style a UI.
Run the interview and manage its output without changing product code, installing skills, or publishing anything unless separately requested.

## Choose the operation

- **Create:** Establish the main style before asking about individual design choices.
- **Refine:** Read the selected style and ask only about the requested changes and their direct dependencies.
- **Resume:** Read the named interview draft, show its latest unanswered question or pending review, and continue without restarting.
- **Manage:** List or show saved styles, compare them on the same surface, or copy one under a new ID without changing the original.
- **Export:** Copy a selected style skill to a user-approved local destination.

Run the interview in the current project unless the user supplies a different workspace.
For a new style, propose `~/.agents/skills/design/ui-style-<id>/SKILL.md` unless the user specifies another destination.
When refining an existing style, keep its current path.
Read the [style skill format](references/style-skill.md) before creating, refining, comparing, copying, or exporting a style.
For creation, copying or export, use an unused destination unless the user explicitly requests replacement of that specific style.
Before replacing it, check the resolved path and preserve unrelated files and changes.

## Set up an interview

1. Establish the product, one representative screen or flow, and any fixed brand, platform, or accessibility constraints from the request and workspace.
2. If context is missing, use a stated assumption and a representative screen, or ask one setup question if the missing context would make the choices misleading.
3. If the user has already chosen a direction, build on it without repeating the opening question.
   Keep that direction when resuming or refining unless the user wants to change it.

## Choose the main style

1. Show the same complete screen in 3–5 distinct, named styles using the [question bank](references/question-bank.md) as a guide.
   Combine typography, spacing, color, and component treatments to express each direction.
   Describe what distinguishes each style in one sentence.
2. Ask which direction to build on and wait for the user's choice before exploring details.
   If none fits, offer new directions or accept a custom one.
3. Record the chosen direction and its defining traits, not every detail of the sample.
   Show the chosen screen on its own for review and ask in chat what, if anything, to change.
   If the user is satisfied, go directly to save confirmation.

## Refine only what the user wants to change

Choose follow-up questions from the [question bank](references/question-bank.md) only for requested changes and their direct dependencies.
Work from broad to narrow when several changes are related:

| Layer | User-facing label | What the user compares |
| --- | --- | --- |
| Macro | 整體（遠） | Full screens: composition, page rhythm, and visual emphasis. |
| Meso | 元件（中） | Groups of components: navigation, information surfaces, and action hierarchy. |
| Micro | 細節（近） | Close-ups: corner shapes, exact palette, type details, and borders. |

## Keep an interview draft

Keep a local draft at `.ui-style-interviews/<session-id>/interview.md` with a fresh session ID, or use another location requested by the user.
Record the mode, target, constraints, base style (if any), and chosen direction.
For each question, record its ID, preview path, ordered letter-to-option mapping, and explicit answer or skip.
For a refinement, also record a fingerprint or snapshot of the starting style so a resumed interview can detect outside edits.
Keep drafts separate from saved styles.

## Serve the previews

Save question and review pages in a `previews/` subdirectory beside `interview.md`, using lowercase kebab-case filenames such as `01-main-style.html`.
Keep drafts, saved skills, and other project content outside `previews/`; the server manages its own state files there.
On resume, if the current preview predates this layout, copy it into `previews/` and preserve its option labels and order.

Use the [preview server](scripts/serve_previews.py) with `uv` and Python 3.10 or later.
Set `skill_dir` to the absolute path of this installed skill and `preview_dir` to the interview's `previews/` directory.

```bash
uv run --no-project "$skill_dir/scripts/serve_previews.py" "$preview_dir"
```

Start the command once in a managed background process, or use `nohup` with input redirected from `/dev/null` and output to a fresh log outside `previews/`, and keep the stop handle for this interview.
Check that the printed `http://127.0.0.1:<port>/` returns HTTP 200, then give it to the user once and ask them to keep that tab open.
Set `question_html` to the exact filename and `choice_count` to the number of options shown (3, 4, or 5).
Publish the question and wait for the browser answer with a tool timeout above 180 seconds:

```bash
uv run --no-project "$skill_dir/scripts/serve_previews.py" "$preview_dir" --show-question "$question_html" --choices "$choice_count"
uv run --no-project "$skill_dir/scripts/serve_previews.py" "$preview_dir" --wait-for-answer "$question_html"
```

Tell the user the URL before entering the first wait, using a user-visible progress message if supported.
If the client cannot show the URL before blocking, end the turn with the URL and ask the user to say `continue` once after opening it or submitting.
Treat the returned letter like a chat answer, record it in the draft, and publish the next question or review without ending the turn or sending a new link.
On exit code 3, leave the tab open and tell the user they can still submit, then say `continue` in chat so you can read the pending answer for that same question.
When resuming, reuse the filename and option count from the draft so an existing answer keeps its meaning.
Older questions without a recorded count have three options.
For a review file, use `--show-review "$review_html"` instead, which replaces the preview in the same tab without answer controls.
Keep generated previews self-contained and isolated; only the viewer handles submissions.
If the browser cannot reach loopback or run the viewer, offer a direct preview URL, or a local HTML path and short descriptions, and collect the answer in chat.
Do not expose the server on the network or create a tunnel without explicit authorization.
Stop only this interview's server when the user explicitly pauses, cancels, or finishes; for a foreground run, press Ctrl+C.

## Ask one visual question at a time

1. State the current decision in the user's language: main style or a specific follow-up.
2. Generate one self-contained HTML file with 3–5 distinct options labeled consecutively from A (A–C, A–D, or A–E).
   Add a fourth or fifth option only when it offers a meaningful alternative.
   Adapt the [comparison preview](assets/compare-question.html) so each letter has one matching preview.
3. Keep the content, available actions, preview frame, viewport conditions, and settled choices the same.
   For follow-ups, vary only the requested property and include the current treatment as one option when viable.
4. If the user asks for scores or a ranking, use `explore-and-rank` to evaluate these same options against the user's goals.
   Keep the preview names and letters fixed regardless of rank.
5. Publish the question and wait for the user to choose one of the displayed letters in the browser or chat.
   - Accept skip, go back, replace the variants, custom choices, or early finish in chat, not as additional visual options.
   - Show letters in the generated preview as labels, not as a second set of answer controls.
6. Update the draft after each reply and before presenting the next question.
   - Resolve the letter against the preview the user answered and record the actual design choice.
     Preserve any reason the user gives without inferring approval of unrelated details in the sample.
   - Record a skip as unresolved or as “keep current” for refinement.
   - When revising a question, write a new preview file and keep each letter tied to the file it was shown in.
   - If an earlier decision changes, revisit only downstream answers that depend on it and preserve the rest.

Use complete mock screens for macro choices, a realistic component group for meso choices, and close-ups in context for micro choices.
Use fictional sample content and local HTML/CSS; do not embed external assets, trackers, live actions, or raw user-supplied markup.
Check that all options stay readable, keyboard accessible when selectable, and comparable at narrow and wide widths.
Never trade contrast, focus visibility, or required UI behavior for a preference.

## Review and save

1. Show the chosen direction with any refinements in one representative HTML preview in the same tab.
   Reuse the current review if nothing changed.
   Summarize the proposed rules by layer so the user can confirm what the style will include.
2. For refinement, show the before and after on the same content and name what stays unchanged.
3. Separate confirmed preferences from unresolved or unasked items; do not turn a skipped choice into a rule.
   - If no preference was confirmed, do not create an empty style or rewrite the base style.
4. Confirm the preview, style name, and destination before creating or updating the saved style.
   Reuse confirmation already given for the same choices.
   If a symlink changes where the destination points, show the resolved path as well.
5. Write the style skill only after confirmation, or retain only the draft if the user pauses or cancels.
6. Check the saved skill against the confirmed preview and answers.
   Verify valid frontmatter, consistent rules, and enough detail to reproduce the style without interview files.
7. Report the saved skill path and how to reuse it, or report the draft path and how to resume if nothing was saved.
