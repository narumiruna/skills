---
name: create-docs
description: Create a new architecture overview (docs/architecture/<topic>.md), architecture decision record (ADR), request for comments (RFC), product requirements document (PRD), technical feasibility assessment, project README.md, glossary (docs/glossary.md), contributor guide (CONTRIBUTING.md), Jira Task draft, issue draft, or pull request draft from a Markdown template. Also use for an explicitly requested replacement or separate copy, not for ordinary revisions or reviews.
---

# Create Docs

## Choose the document

Use the document type the user requests, or choose one by the outcome they need.

| Outcome | Template | Default output if the project has no convention |
| --- | --- | --- |
| Explain how a system or subsystem is organized and how its components interact | [Architecture overview](assets/architecture.md) | `docs/architecture/<topic>.md` |
| Preserve a specific architecture decision and why it was made | [ADR](assets/adr.md) | `docs/decisions/NNNN-title-with-dashes.md` |
| Propose a change and ask reviewers for feedback | [RFC](assets/rfc.md) | `docs/rfc/NNNN-title-with-dashes.md` |
| Define a user problem, product requirements, and how to verify them | [PRD](assets/prd.md) | `docs/prd/<topic>.md` |
| Assess whether a proposed solution can meet technical requirements under the given constraints | [Technical feasibility assessment](assets/technical-feasibility.md) | `docs/feasibility/<topic>.md` |
| Explain what a project or package does and help a reader get started | [README](assets/readme.md) | `README.md` at the project or package root |
| Define shared project terms and distinguish similar concepts | [Glossary](assets/glossary.md) | `docs/glossary.md` |
| Explain how to report issues, verify changes, and contribute | [Contributor guide](assets/contributing.md) | `CONTRIBUTING.md` at the repository root |
| Draft a Jira Task with a clear purpose and acceptance criteria | [Jira Task](assets/jira-task.md) | Draft in chat |
| Report a problem, request a change, or track work in a general issue | [Issue](assets/issue.md) | Draft in chat |
| Explain a change and how you verified it for reviewers | [Pull request](assets/pull-request.md) | Draft in chat |

Use `write-plans` for an implementation task list and `write-agents-md` for agent instructions instead.

## Check the destination

Before reading a template, check the requested path and look for the target document where the project keeps documents of that type.
Ignore filename case when checking for existing documents.
For architecture overviews, check `docs/architecture/` and the project or package root for an overview of the same topic.
An overview of a different topic does not block creation.
For a glossary, check both `docs/` and the project or package root.
For a contributor guide, check for `CONTRIBUTING` files at the repository root and in `.github/` and `docs/`, regardless of file extension.
If the document exists, report its path and stop unless the user explicitly requested a replacement or a separate copy.
For replacement, inspect the current document and confirm any loss of unrelated edits before overwriting it.
For a copy, use a distinct destination.

Use the default output only when neither the user nor the project specifies one.
For the default architecture path, use a lowercase `<topic>`.
For the default ADR and RFC paths, use the next four-digit number in the destination directory (start at `0001`) and a lowercase title with hyphens.

## Create the document

1. Identify who will read the document and what they need to decide or do.
   Check nearby examples, code, configuration, and decisions supplied by the user.
   Include background from the conversation only when it helps that audience and is appropriate to share.
2. Follow the project's templates, naming, numbering, and status conventions.
   Read only the matching bundled template if no project template applies or if it leaves gaps.
   Include sections marked `(optional)` only when their prompts apply, and remove the marker from headings you keep.
3. Put the most important information first.
   Use project terms consistently and separate current behavior, proposals, confirmed decisions, and open questions.
   Do not invent approvals, requirements, metrics, commands, or definitions.
   When a material fact is missing, identify it as unresolved instead of treating it as settled.
4. Replace every required placeholder.
   Fill optional placeholders only when a value applies; otherwise remove them and any text or markup used only for those fields.
   Remove unused sections and template comments.
   Check local links, verify technical claims against sources, and run only safe, non-destructive examples when practical.
   Report verification gaps to the user separately unless they affect a reader's decision.
5. Return the draft in chat or create the new local document, as determined above.
   A draft alone does not authorize implementation or publication.
   If the user also requests posting an issue or opening a PR, verify the destination and content, apply `review-changes` for PR delivery, and return the verified URL.
