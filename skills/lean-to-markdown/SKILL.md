---
name: lean-to-markdown
description: Turn existing Lean 4 proofs, declarations, or .lean files into code-free English Markdown in the style of a mathematics textbook. Use for Lean proof documents (證明文件), paper proofs, or mathematical notes for readers who do not know Lean. Skip writing or verifying Lean code, explaining tactics, and creating slides.
---

# Lean proofs to textbook Markdown

Write a concise mathematics textbook passage, not a tutorial on how to discover the proof.

## Identify the mathematics

- Read the requested source and the definitions, notation, variables, and hypotheses in scope.
  If the source is unclear, ask which file or result to use.
- For a selected result, include only the prerequisites needed to understand its statement and proof.
  For a whole file, group related results and omit programming demonstrations, diagnostics, and repeated exercises.
- Trace each argument to its mathematical steps, including witnesses, case splits, and the facts used by automation.
  Use declarations and proofs as evidence, not comments alone.
  If an essential step is missing or admitted, identify the gap in the reply rather than presenting a completed proof.

## Write the document

Use English prose and standard mathematical notation throughout.
Do not include code, tactic names, proof states, implementation identifiers, source paths, or verification logs in the document.

- Open with the mathematical title, setting, notation, and necessary definitions, without a chapter overview.
  Assume standard background appropriate to the subject.
- Order results by mathematical dependency, not file order.
  Use an example or observation to clarify a definition, a lemma for a supporting argument, a proposition for an independent result, and a theorem for the main conclusion.
  Keep a local claim inside its proof.
  Omit any category that does not serve the argument.
  For a short result, a definition, a statement, and a proof may suffice.
- State each result once and give its proof immediately afterward.
  When the source gives distinct proofs, keep them under the same statement and name each method.
  Do not replace the original argument with an easier one.
- Add a corollary only when it follows directly and include the deduction.
  For a counterexample, state which hypothesis is dropped, check the remaining hypotheses, and show how the conclusion fails.

## Write the proofs

Be concise in prose, explicit in logic, and sufficiently detailed in calculations.
Never sacrifice mathematical clarity for brevity.

- Introduce choices in quantifier order.
  Say how each witness or constant is chosen, what it depends on, and when it must work uniformly.
- When applying a definition, lemma, or theorem, identify the relevant hypotheses and show what they give in the present case.
- State the bounds used in a calculation before combining them.
  Show key substitutions and intermediate equalities, including where an inequality becomes strict or reverses direction.
  Use an `aligned` display for a chain of estimates or equalities, with one meaningful transformation per line.
  Combine routine arithmetic only when the reader can follow the transition without reconstructing an argument.
- Keep short expressions inline and let the calculation carry the argument without repeating each line in prose.
  Limit intuition to a sentence at a key choice or a brief closing remark.
  Omit step headings, comparison tables, and recaps unless requested.

Use Markdown headings, bold statement labels, italic proof labels, and `$\square$` at the end of each completed proof.
Use `$...$` for inline mathematics and `$$` on separate lines for displays.
In longer documents, number statements consecutively within each section and refer to them by number.

For example, suppose $d(p,x)<r$ and $d(p,y)\ge 2r$.
The triangle inequality gives

$$
\begin{aligned}
d(x,y)&\ge d(p,y)-d(p,x)\\
&\ge 2r-d(p,x)\\
&> 2r-r\\
&=r.
\end{aligned}
$$

The strict inequality comes from $d(p,x)<r$, even when $d(p,y)=2r$.

## Check and deliver

- Compare the result with the source, especially domains, quantifier order, strict inequalities, exceptional cases, and the direction of each implication.
  Read each calculation line by line and supply any missing bound, substitution, or justification.
  Remove repeated explanations and results that do not support the requested mathematics.
  Check that every reference resolves and that mathematical notation and Markdown delimiters are consistent.
- Honor a requested destination or a preview-only request.
  Otherwise, convert `lean/Example/<Name>.lean` to `lean/docs/<Name>.md` for a whole file and return individual results or pasted snippets in chat.
  Do not overwrite an unrelated document or replace a whole document with a partial conversion.
- Leave the Lean sources and slides unchanged.
  Report the output path and any omissions separately from the mathematical text.
