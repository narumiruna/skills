# Using GPT-6.2

This guide covers GPT-6.2 Astra (`gpt-6.2-astra`) and GPT-6.2 Sol (`gpt-6.2-sol`).

## Prompting

OpenAI's [prompting guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-astra#prompting-best-practices) describes two tendencies specifically for Astra: it writes more concisely by default and may wait for confirmation when intent is unclear.
When migrating to Astra, check whether instructions such as “be concise” still help.
Do not assume Sol has the same defaults.

For either model, tailor the prompt to the task:

- **Writing:** Name the audience and give readers the context they need.
  Ask for a final answer that stands on its own without progress updates or internal shorthand.
  When editing, preserve the author's wording outside the requested changes.
- **Task completion:** Define the outcome, how to verify it, and which decisions require user input.
  Let the model state reasonable, reversible assumptions and continue authorized work within scope.
  Require it to ask before expanding scope or taking an irreversible action.
  Ask it to check each requested result before reporting completion.
- **Coding:** Specify project conventions and the behavior callers rely on.
  Ask the model to reuse existing logic where correct and to prefer readable code over dense shortcuts.
- **Frontend design:** Specify the imagery and typography that matter to the design.
  When a visual reference is available, ask the model to render the result and compare it with the reference.
  Keep labels, instructions, and status feedback that help people use the interface.

## API and Migration

The [GPT-6.2 migration guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-astra#gpt-6.2-astra-migration-quickstart) applies to both models.

- **Reasoning:** Start new integrations at `medium`.
  Replace `none` or `minimal` with `low`.
- **Tool calls:** Use the Responses API.
  Both models support Chat Completions, but not tool calls through that endpoint.
- **Instruction order:** The Responses API appends top-level `instructions` after `input`.
  To make reusable instructions eligible for caching, put them in a `developer` message as the first item in `input`.
  Reserve top-level `instructions` for the current request.
- **Conversation history:** Editing earlier messages or tool calls mid-conversation causes the Responses API to drop reasoning items.
  Keep the prefix unchanged when adjusting settings between turns.
  Certain model changes, including downgrades, and changes to the end user or organization also drop reasoning items.
