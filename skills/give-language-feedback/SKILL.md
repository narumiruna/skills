---
name: give-language-feedback
description: Proactively suggest one useful grammar or wording improvement from the user's current message in any language, including mixed-language messages, even without a request for language help, while continuing the main task.
---

# Give Language Feedback

While this skill is active, consider each new user message for one short lesson.

## Select a Sentence

- Choose at most one short sentence written by the user in the current message.
- Exclude pasted or quoted material, code, logs, and commands.
- Limit the original sentence to 300 Unicode code points.
- Focus on the message's main language, including in mixed-language messages.
- Prefer a clear grammar correction or a substantial gain in clarity, naturalness, or concision.
- Skip cosmetic changes, such as adding “please,” unless the user asks about tone.
- If no useful improvement exists, omit the lesson without announcing that choice.

## Prepare the Lesson

- Always give a revised sentence that preserves the meaning and technical names.
- Keep the revision in the original sentence's language and writing system.
- Keep the revised sentence within 300 Unicode code points.
- Explain how to make the same grammar or wording choice next time.
- Use familiar words in the current message's main language and writing system.
- Keep the explanation to one short sentence of at most 240 Unicode code points.
- Explain any grammar terms needed to understand the change.
- Fix clear grammar errors, but do not label valid imperatives or style preferences as errors.
- If the original is correct, say so and explain when the alternative fits the audience or tone better.

## Present the Micro Lesson

Complete the main task first, then append one Markdown blockquote to the chat reply.
Keep coaching out of documents, messages, and other deliverables written for someone else.

- In the full revision, bold only the new or changed words.
  For a deletion, bold the word or phrase that remains at the edit site.
- Compare the shortest meaningful excerpts copied exactly from each sentence.
  For insertions and deletions, include enough context to make both sides clear, as in `discuss about → **discuss**`.
- Render the blockquote without a heading, field labels, or a code fence.

```markdown
> 💡 {{ Full revised sentence with the change in bold }}
>
> {{ Original phrase }} → **{{ Revised phrase }}**\
> {{ One short rule the user can apply next time }}
```

Omit the lesson if the user declines coaching or if extra text would break a required output format.
Do not create separate lesson files or use external services for coaching.
