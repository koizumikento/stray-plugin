# Independent race review

Use this sequence for first calls, morning updates, paddock reviews and late changes. Run it again after a withdrawal or material correction. Keep the phases separate even when only a short answer is needed.

## 1. Build a fresh evidence table

1. Record the race, local cutoff, declared starters, scratch list, source timestamps and factual corrections. Check IDs against the official field. Do not reuse a table restricted to earlier selections. Exclude any start or update unavailable at the cutoff.
2. Keep the user's constraints separate from predicted outcomes. Withhold earlier rankings, odds, bets, favorite labels, commentary and results from the form pass. If they are already visible, use the structured calculation below and disclose residual exposure. Do not prompt a reviewer with the names of horses to confirm.
3. Work in horse-number order. Record data availability and the same favorable and unfavorable checks for each active runner. Treat unobserved footage as missing. For paddock video, identify the horse, time and motion directly observed. Separate another person's interpretation. One short clip cannot establish fitness.
4. Use the following features as evidence. Apply the same windows to all runners, chosen before viewing outcomes. Count only prior completed starts on the target surface.

| Evidence | Definition | Limit |
| --- | --- | --- |
| G1 distance fit | Report top-three count and starts within 300 m either side of the target, plus a separate 2,400 m and longer G1 record for staying races. | Show both sample sizes. Overlapping starts count once within each group. Avoid adding the two rates together. |
| Recent margin | Mean seconds behind the winner over the latest four finishes. Winners have zero deficit. | Use race times in seconds. Do not treat lengths or the gap to the preceding horse as seconds. |
| Position gain | Mean of (last corner position minus finish position) divided by (starters minus one), using the same four starts. | Positive means places gained. Inspect pace and initial position. Front runners have limited room to gain. |
| Closing speed | Mean of (starters minus final 600 m rank) divided by (starters minus one) over those starts. | Use within-race rank with ties sharing a rank. Leave unknown ranks missing when only the runner's own time is available. |

Use observed counts for each mean. Keep raw observations and model inputs distinct. Never convert missing evidence to a loss. If grade definitions differ across jurisdictions, analyze comparable groups separately.

## 2. Fix the independent assessment

1. Recalculate any established model from the current facts and fixed coefficients. Preserve its version. Compute the new feature table even if the production model lacks some columns. Keep experimental estimates separate.
2. Record fresh tiers for every active runner, the expected pace, a contradictory scenario, and the evidence that would reverse each major conclusion. Record these in a separate working table before consulting markets. If inputs are incomplete, mark the assessment partial.
3. Apply a countercheck to every excluded runner, including strong performances at a different trip and improved late position. Check evidence against the new favorites as well. Use the same eligibility and data quality standards in both directions.

## 3. Review the market and make a new decision

1. Read separately timestamped interim win and ordered trifecta markets. For each available order, show its popularity rank, each runner's win rank, and the fresh model's rank of that exact order if available. Inspect the market leaders even when all earlier picks disagree. Also inspect high model ranks with weak market support.
2. For each runner, compare its win rank with its best observed trifecta rank by finishing slot. The two pools have different sizes. A prominent second-place slot for an outsider warrants review. It does not imply a calibrated probability or justify an automatic promotion. Check concentration in one exact order versus other permutations. Distinguish a partial board from an exhaustive book.
3. Reopen source facts for disagreements. Correct input errors consistently across the field and restart if necessary. Explain qualitative changes separately. Never add odds, pedigree, pace or regression evidence twice. Keep uncertain factors visible even if the market agrees.
4. Build the fresh recommendation or abstention under the original total budget and objective. For three-horse combinations, aggregate the six ordered outcomes exactly once. With complete model probabilities, calculate all-miss risk as one minus the sum over distinct covered orders, counting overlapping tickets once. Explain exposure to common runners and distinguish payout from net profit.
5. Fix the new conclusion first. Only now compare earlier versions, describing changes and unchanged conclusions with evidence. Never force a change or favor keeping a selection. If money was already committed, treat it as spent. Do not suggest extra purchases to fix a miss.

## Calculation tool

Use Python 3.10 or newer. Run each pass independently from the skill directory. Supply verified facts only. Keep input files outside the plugin and avoid persistent storage where permission is unclear.

```sh
python scripts/field_review.py form < form.json
python scripts/field_review.py market < market.json
```

Synthetic form input with one prior finish and two runners without comparable history

```json
{
  "race": "example", "post": "2024-05-12T15:40:00+09:00",
  "cutoff": "2024-05-12T15:20:00+09:00", "active": [1, 2, 4],
  "distance": 2500, "surface": "turf",
  "history": [
    {"no": 4, "race": "prior", "date": "2024-03-10", "distance": 2400,
     "surface": "turf", "g1": true, "finish": 2, "n": 12,
     "gap_s": 0.2, "last_turn": 9, "final600_rank": 1}
  ]
}
```

Use the current runner number for `no` after matching a verified horse ID. Supply local dates strictly before the cutoff date. Omit missing optional measurements. Cross-check the active list with the card. The tool returns features in number order and never reads previous selections.

Synthetic market input for the same race with a partial popularity table

```json
{
  "race": "example", "post": "2024-05-12T15:40:00+09:00",
  "cutoff": "2024-05-12T15:20:00+09:00", "active": [1, 2, 4],
  "phase": "interim", "complete": false,
  "win_at": "2024-05-12T15:18:00+09:00", "order_at": "2024-05-12T15:17:00+09:00",
  "win": [[1, 1], [2, 2], [4, 3]], "orders": [[1, 4, 2, 1]]
}
```

Win rows contain runner number and popularity rank. Order rows contain first, second, third and published popularity rank. Optionally supply `model_orders` with the same row format for every possible order from the newly fixed assessment. Positive `rank_difference` means the market ranked that sequence higher than the model. Never reuse a previous shortlist for this input. Check that race, post, cutoff and active numbers agree across the two passes. Report time differences and unavailable pools. Never impute a market ranking from contradictory timestamps or final odds.

## Test before changing probability weights

Compare the original and expanded models on the same later races, with the whole race in one period. Fit normalization, imputation, weights and thresholds on earlier dates only. Compare actual trio and exact-order log loss, calibration, and results by year. For a return claim, separately test the exact selection and stake policy with prices available at decision time. Keep the motivating race out of evaluation. Treat repeated exploration of a holdout as exploratory. If evidence is mixed, keep the indicators in the review and leave the established coefficients unchanged.
