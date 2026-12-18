# {{Project or package name}} architecture

## System context

<!-- What does the system do, who calls it, and where does its responsibility end?
Name the external systems it relies on and what each provides. -->

## Components and boundaries

<!-- Map each major responsibility to a module or service and link to its source.
Explain which components may depend on each other and which boundaries must stay intact.
Add a Mermaid diagram if it makes those relationships easier to follow. -->

## Key flows

<!-- Trace a representative operation from its entry point to the observable result.
Name the components involved, what passes between them, and where state changes.
Include a failure path when it affects the outcome. -->

## Data ownership (optional)

<!-- When components share or replicate data, identify the source of truth,
who can write to it, and how other copies stay consistent. -->

## Deployment (optional)

<!-- When runtime boundaries affect behavior, show what runs together,
what runs separately, and how the parts communicate across trust boundaries. -->

## Design constraints and trade-offs (optional)

<!-- Which constraints explain the current design? What does it make easier or harder?
Link to relevant ADRs for the decision history. -->
