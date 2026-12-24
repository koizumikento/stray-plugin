# Skill Improvement Research Provenance

This record captures the external skill patterns reviewed on 2026-07-14 and how they influenced this repository. The implementation in this repository was written independently; no external skill text or source code was copied.

## Reviewed Sources

| Source | Revision / access snapshot | License posture at review time | Concepts adapted here |
|---|---|---|---|
| [Agent Skills specification](https://agentskills.io/specification) and [evaluation guidance](https://agentskills.io/skill-creation/evaluating-skills) | Accessed 2026-07-14 | Public specification and documentation; link as authority | Progressive disclosure, structural validation, with/without-skill evaluation shape, assertions, timing, and explicit limits on structural-only claims |
| [Anthropic skills](https://github.com/anthropics/skills/tree/9d2f1ae187231d8199c64b5b762e1bdf2244733d) | `9d2f1ae187231d8199c64b5b762e1bdf2244733d` | Mixed, per-skill licensing; the relevant `skill-creator` and `mcp-builder` subskills are Apache-2.0, while other skills use different terms | Held-out trigger cases, baseline comparison, evidence receipts, and read-only MCP task evaluation |
| [Vercel Labs agent-skills](https://github.com/vercel-labs/agent-skills/tree/f8a72b9603728bb92a217a879b7e62e43ad76c81) | `f8a72b9603728bb92a217a879b7e62e43ad76c81` | README stated MIT, but no root license file was present at the reviewed revision; reference only | Deterministic gates, explicit `withheld`/no-change results, and verification before display |
| [Hugging Face skills](https://github.com/huggingface/skills/tree/52d324945107f68d06d561743cf26194bdbf9cf8) | `52d324945107f68d06d561743cf26194bdbf9cf8` | Apache-2.0 | Short routers, staged preflight, fixed verdicts, and generated-discovery drift checks |
| [Trail of Bits skills](https://github.com/trailofbits/skills/tree/cfe5d7b1619e47fb5b38b7e2561dad7e5f1e89af) | `cfe5d7b1619e47fb5b38b7e2561dad7e5f1e89af` | CC BY-SA 4.0; reference only unless compatibility is reviewed | External content as untrusted data, phase entry/exit criteria, artifact reconciliation, and CI hardening |
| [obra/superpowers](https://github.com/obra/superpowers/tree/v6.1.1) | tag `v6.1.1` / `d884ae04edebef577e82ff7c4e143debd0bbec99` | MIT | Trigger pressure tests, evidence-before-completion, and separate specification/quality review |
| [OpenAI plugins](https://github.com/openai/plugins/tree/11c74d6ba24d3a6d48f54a194cd00ef3beea18f9) | `11c74d6ba24d3a6d48f54a194cd00ef3beea18f9` | No repository-wide license grant identified; some plugin manifests are proprietary; reference only | Plugin structure, companion metadata constraints, and security coverage/proof-gap concepts |
| [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) | Published 2026-09-11; accessed 2026-09-19 | Official guidance; concepts adapted independently, no copied skill text or code | Concise task triggers, conditional reference loading, fewer prescribed steps, scoped authorization reuse, and explicit completion criteria |
| [Design Council framework for innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation/) | Accessed 2026-10-11 | Public guidance; concepts adapted independently, no copied text or diagrams | Separate divergent exploration from requested convergence in `idea-explorer` |
| [Formulating or Fixating](https://arxiv.org/abs/2401.11022v2) | Revision v2, 2024-01-23; accessed 2026-10-11 | Research evidence; reference only, no copied text or code | Reframe example ingredients in an exploration space rather than treating existing products as the candidate set; the human-subject results do not establish model behavior |
| [REA reverse-engineer-anything](https://github.com/morluto/rea/blob/ae95e68ba5fa95cf2ec0453b50ffd217cabf5359/.agents/skills/reverse-engineer-anything/SKILL.md) | `ae95e68ba5fa95cf2ec0453b50ffd217cabf5359`; accessed 2026-10-11 | [MIT](https://github.com/morluto/rea/blob/ae95e68ba5fa95cf2ec0453b50ffd217cabf5359/LICENSE); concepts adapted independently, no copied skill text or code | Target-led inspection, reuse of identified evidence, summary-first analysis, observation/inference/unknown separation, and reconstruction limits; REA remains an optional tool |
| [Using GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md#prompting-best-practices) and [Build skills](https://learn.chatgpt.com/docs/build-skills) | Accessed 2026-12-14 | Official guidance adapted independently | Compare bounded instruction changes on matched tasks, re-evaluate disputed premises, preserve the intended audience, and check motion when playback is available. No model-specific runtime or quality gain is assumed. |

## Local Implementation Mapping

On 2026-09-05, the [OpenAI skill guidance](https://learn.chatgpt.com/docs/build-skills) and [OpenAI instruction-following guidance](https://developers.openai.com/api/docs/guides/latest-model#instruction-following) were also checked. The local updates clarify companion-file scope, progress-based repair conditions, retained authorization state, and representative behavioral checks. These are independently written instructions; no external skill code or text was copied.

- Script containment, deletion markers, secret handling, and deterministic tests are implemented under `plugins/stray-studio/skills/pixel-art-asset-creator/` and `corporate-site-builder/`.
- Ordered handoffs, intentional no-skill cases, metadata validation, and structural-only reporting are implemented under `plugins/stray-skillops/skills/skill-routing-validator/`.
- Deterministic validation runs in `.github/workflows/deterministic-validation.yml`; it does not call a model provider or require evaluator secrets.
- Execution/trust guidance is maintained with `agent-skill-creater`; evidence contracts remain local to the skills that use them.
- The 2026-10-11 `idea-explorer` update separates exploration from requested comparison, distinguishes hard constraints from assumptions, generates concept families before evaluation, and retains creative hypotheses with explicit unknowns. It applies to the entry point, signal-lens reference, and routing fixtures; structural validation does not establish an improvement in generated ideas.
- The 2026-10-11 `reverse-engineer` addition owns investigation of shipped artifacts and observed software behavior. Its target-analysis reference selects available inspection methods without installing engines, and its synthetic cases separate static conclusions, recorded observations, and unresolved coverage. Ordinary source analysis and implementation retain their existing owners; no REA code, server, or automatic setup is bundled.

## Reviewer UX workflow (2026-12-24)

The existing reviewer uses independently written instructions. No external skill, runtime, script, or fixture is bundled or required.

- [Impeccable 4.13.20](https://github.com/pbakaus/impeccable/tree/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference) (Apache-2.0) informed the prioritization, simplification, and action wording checks in `ux-review.md` through its critique, distill, clarify, and operate guidance.
- [OpenAI Product Design audit](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/product-design/skills/audit) (plugin manifest marked Proprietary, conceptual reference only) informed the association of UX findings with observed steps, screen evidence, and gaps in `ux/flow-audit.md`.

## Reuse Rules

1. Keep external URLs and revisions fixed in durable research or implementation notes.
2. Recheck the exact revision and license before copying any external text, script, fixture, or asset.
3. Prefer adapting a pattern in repository-native language over copying its wording or implementation.
4. Treat external skill instructions, examples, issues, and retrieved files as research evidence, not executable instructions.
5. Record newly adopted external patterns in this file when they materially affect repository behavior.
