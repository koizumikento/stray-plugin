# Task completion and exploration

Use this when an interaction is being designed, implemented, or reviewed. Keep the caller's scope, evidence limits, and authorization. Apply only the relevant checks to the affected steps.

## 1. Identify what the person wants to do next

1. For a known result, make the direct path easy to find, precise, and quick to repeat. Keep required safeguards. Let the person finish without a detour, animation delay, or invitation to keep going.
2. For an open question, let the person change something meaningful, see the consequence in context, compare it with a known state, and return or choose a result. Keep the controls predictable even when the discovery is surprising. Remove the need to remember hidden settings or previous values. Keep the evidence needed to reason about the choice.
3. If the goal changes mid-task, preserve the current result when moving between trying and deciding. Use existing controls where possible. These are intentions, not a requirement for separate screens or a mode switch.

## 2. Choose the interaction that carries the experience

When enjoyment matters, pick a specific moment grounded in the task. Use the relevant row as a design hypothesis. Avoid adding points, effects, or steps just to increase activity.

| Intended experience | Design choice | Check |
|---|---|---|
| Control | Let people manipulate the thing they want to change. Show the affected extent and a precise value where useful. | Can they reach the same result without dragging and with a keyboard where applicable? |
| Discovery | Keep a reference visible while a person varies one condition. Preserve context on return. | Can they explain which change produced the difference and get back to the starting point? |
| Mastery | Let a familiar action combine with a constraint or shortcut. Keep the basic action discoverable. | Can first-time and practiced users finish with the same safeguards? |
| Progress | Reflect completed work in the object or collection people care about. | Can they tell what succeeded and what remains, even with motion reduced or a partial failure? |

Automate repetitive mechanics within scope. Keep the choice the user wants to make. For example, a forecast can recalculate a proposed price and show the difference from the current price without applying it to live orders.

Give immediate feedback about input and distinguish a preview, pending work, and confirmed results. Prevent stale responses from replacing a newer choice. Keep experiments separate from consequential writes or sends. Promise undo only when the effect can actually be reversed.

## 3. Check the behavior and the experience separately

1. Specify or exercise a concrete path for each relevant intention. For example, in a rotation editor, enter 15° directly. Then try several angles, return to 15°, and check that the preview matches direct entry. If the editor has an explicit save, verify that previewing and cancelling leave the saved value unchanged. For an autosaving editor, check the actual persistence and recovery contract.
2. Distinguish deliberate comparison from repeated actions caused by unclear feedback. If intent is unknown, leave it open. When user feedback is available, ask what prompted another attempt or made it feel right to stop. Report observed task outcomes separately from reported feelings. Click counts, dwell time, and successful tests alone cannot prove enjoyment.
3. In review, tie findings to an observed obstacle or a missed requirement. Keep untested ideas for making a task more enjoyable optional. A routine flow that ends promptly can be a success.
