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
- **Task completion:** Specify the outcome, how to verify it, and which decisions the model can make on its own.
  If an approach fails, let the model try another within the agreed scope.
  Require approval before expanding the scope or substituting a different outcome.
  If only part of the task is blocked, ask it to finish the rest and report what remains and why.
- **Progress updates:** If the application displays updates, specify when to send them and what to report.
  For example, outline the plan at the start and flag findings or changes in direction while the user can still intervene.
  Skip routine updates when nothing has changed.
- **Writing for others:** State the audience and purpose, and distinguish background notes from information the reader should receive.
  For example, a customer outage notice should name affected features and the next update time, not internal troubleshooting steps.
- **Code-driven animation:** Describe the motion and distinguish example tools from required ones.
  If the model can inspect the rendered sequence, ask it to check motion between frames, such as whether a planted foot stays still until the next step.

### Reviewing agent instructions

Compare the task prompt with the `AGENTS.md` files and skills the agent actually loads.

- Flag duplicate or conflicting rules, especially requests for approval that the user has already granted.
- Keep durable repository conventions in `AGENTS.md` and one-time requirements in the task prompt.
- Replace blanket reading lists with [directions on when to use each document](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra#up-to-date-agentsmd).
- Require a fixed sequence only when changing the order would affect the result or violate a constraint.
- Check that an [ambiguous follow-up such as “continue”](https://community.openai.com/t/what-does-okay-continue-mean-to-gpt-6-3-astra-an-experiment-with-four-models/1449739) resumes the agreed task without authorizing extra work.
- Match the evidence to the requested behavior.
  Ask the agent to distinguish direct observations from simulations and assumptions, and to report what remains unverified.
  For example, a passing playback test in one session does not verify [playback after a restart](https://community.openai.com/t/gpt-6-3-astra-on-a-real-software-project/1431006/11).

## Responses API

- **Tool calling:** Use the [Responses API for tool calls](https://developers.openai.com/api/docs/guides/deployment-checklist#choose-a-model-for-the-workload) because GPT-6.3 Astra does not support them in Chat Completions.
- **Repository instructions:** Unlike Codex, a direct Responses API request does not [load `AGENTS.md` files](https://developers.openai.com/cookbook/examples/codex/prompting/readme#using-agentsmd).
  The application must supply the trusted instructions it needs.
- **Prompt caching:** Put reusable instructions in the first `developer` message at the start of `input` to [make them eligible for caching](https://developers.openai.com/api/docs/guides/prompt-caching#how-prefix-matching-works).
  Reserve top-level `instructions` for the current request because they follow `input` and are not cached.
- **Persistent reasoning:** Choose either a fixed `reasoning.effort` or [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning#using-persistent-reasoning).
  For persistent reasoning, omit `reasoning.effort`, include the hosted `clock` tool, and set `reasoning.experimental.persistent.deadline` to `"24h"`.

## Migration from GPT-6.2 Astra

When [switching to GPT-6.3 Astra](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#gpt-6.3-astra-migrating-from-gpt-62-astra), start with the existing tools and reasoning effort unless you switch to persistent reasoning.
GPT-6.3 Astra does not support Pro mode or Ultrafast mode.

- **Pro mode:** Remove `reasoning.mode` if set to `"pro"`.
- **Ultrafast in the Responses API:** Set `service_tier` to `"fast"` or omit it to use the project default.
- **Ultrafast in the Agents API:** Change the tier in the same request as the model.
  Omitting it preserves `"ultrafast"` and the update fails.
  For a saved agent, set `service_tier` to `"fast"` or `"auto"` alongside `model`; this affects only new sessions.
  For an existing session, set `agent.service_tier` to `"fast"` or `null` alongside `agent.model`.
