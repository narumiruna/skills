# Using GPT-6.3

This guide covers GPT-6.3 Astra (`gpt-6.3-astra`).

## Prompting

OpenAI's [prompting guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices) recommends starting with the existing prompt.
Try removing broad formatting, coding style, or frontend design instructions one at a time.
Compare each change on the same tasks with the reasoning settings used in production.
Keep required project conventions, design constraints, and output formats.
For example, if a status field accepts one line, keep that limit and try removing a general rule to always include a summary and next steps.

- **Independent judgment:** Ask the model to weigh user feedback against the evidence.
  It should explain why a conclusion still holds, investigate uncertainty, or acknowledge and correct a specific mistake.
- **Task completion:** Define how to verify the result and let the model try another approach within scope if the first one fails.
  Require approval before substituting a different outcome.
  If only part of the task is blocked, ask it to finish the rest and report what remains and why.
- **Progress updates:** If the application displays updates, specify when to send them and what to report.
  For example, outline the plan at the start and flag findings or changes in direction while the user can still intervene.
  Skip routine updates when nothing has changed.
- **Writing for others:** State the audience and purpose, and distinguish background notes from information the reader should receive.
  For example, a customer outage notice should name affected features and the next update time, not internal troubleshooting steps.
- **Code-driven animation:** Describe the motion and distinguish example tools from required ones.
  If the model can inspect the rendered sequence, ask it to check motion between frames, such as whether a planted foot stays still until the next step.

## Migration from GPT-6.2 Astra

When [switching to GPT-6.3 Astra](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#gpt-6.3-astra-migrating-from-gpt-62-astra), keep the existing tools and reasoning effort as a starting point.
GPT-6.3 Astra does not support Pro mode or Ultrafast mode.

- **Pro mode:** Remove `reasoning.mode` if set to `"pro"`.
- **Ultrafast in the Responses API:** Set `service_tier` to `"fast"` or omit it to use the project default.
- **Ultrafast in the Agents API:** Change the tier in the same request as the model.
  Omitting it preserves `"ultrafast"` and the update fails.
  For a saved agent, set `service_tier` to `"fast"` or `"auto"` alongside `model`; this affects only new sessions.
  For an existing session, set `agent.service_tier` to `"fast"` or `null` alongside `agent.model`.
