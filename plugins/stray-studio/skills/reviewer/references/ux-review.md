# UX review

Use when the question is how well an existing experience supports a task. Apply the [reviewer's mode and reporting rules](../SKILL.md#workflow). For an observed journey, effort measurement, or comparison, combine this with the [flow audit](ux/flow-audit.md).

## 1. Define success from the user's point of view

Identify who is doing what, where they start, what they already know, and what would tell them they are done. Use stated roles, permissions, device, input method, and constraints. State consequential assumptions. Ask only if the missing detail changes the review materially and other evidence cannot resolve it.

Include required consent, error prevention, and verification throughout. For a known result, trace the shortest legitimate path you can substantiate. Compare it with what the interface invites the user to do. For exploration or enjoyment, apply [task completion and exploration](../../../references/interaction-design.md). Trace one meaningful change, the visible consequence, and how the person can compare, revert, or finish. A task can shift between the two.

## 2. Examine the task from relevant perspectives

Choose the perspectives that could change the recommendation. Use the [UI checks](ui-review.md) for the affected components. Treat simulated perspectives as hypotheses about people.

| Perspective | What to inspect | What to preserve |
|---|---|---|
| First use | Can someone find the starting point and recognize the right action without internal vocabulary? Does the empty state explain how to begin? | A visible entry point and meaningful defaults |
| Repeated work | Which decisions, entries, or searches recur for the next item? Do returning, resuming, and switching views retain filters, selection, focus, and draft context? | Speed for practiced users, keyboard access, correct item identity |
| Exploration | Can someone tell what changed and return to a useful result? Is another attempt a deliberate comparison, recovery from confusion, or unexplained? | Freedom to experiment and a direct way to finish |
| Mistake or interruption | Can someone detect what failed, what took effect, and how to correct or resume without duplicate work? Try an applicable failure path when safe. | Entered values, clear consequences, safe cancellation and retry |
| Assisted or asynchronous work | Can the user distinguish suggested, pending, saved, and executed actions? Can they inspect, correct, or reject a proposal before a consequential action? | User control, visible progress, a reliable outcome signal |

## 3. Locate the cause and propose a small change

1. Check the information needed at each decision. Flag hidden prerequisites, choices that look equivalent, and facts the user must remember across screens. Prefer showing relevant context where it is needed.
2. Identify competing primary actions, redundant inputs, repeated confirmations, or explanations that compensate for an unclear control. Consider a better default, grouping related choices, or revealing occasional settings on demand. Retain required functions and explain how users will find them.
3. For ambiguous wording, give a concrete replacement in the interface language. Name the action and its effect. Error text should say what happened, what was preserved when known, and how to proceed. Verify the proposed promise against actual behavior.
4. Check the tradeoff. A shortcut may hide the path for a novice or remove an essential safeguard. Test recommendations against applicable keyboard, narrow-screen, and recovery paths. Avoid adding permanent instructions or panels when a local change suffices.

## 4. Report what matters

Lead with blockers, risk of loss or unintended actions, then recurring effort and recoverable confusion. Explain frequency only when supported. Consolidate symptoms with the same cause. Preserve useful behavior in the recommendation.

For each material finding, locate the screen or step, describe the evidence and user consequence, suggest the smallest correction, and state how to check it. Separate observed behavior from inferred confusion, likelihood, or benefit. A static image supports visible layout and wording only. Mark untested navigation, timing, persistence, focus, and assistive technology behavior explicitly where material.

Example with an observed return path: “After opening a result and returning, the date filter resets. The next item requires selecting the date again. Keep the filter on return and retain the explicit reset action. Verify by reopening the same list and then deliberately clearing it.” With only a picture of the list, record filter restoration as an open check.
