# Stray Plugin Suite

Repo-local Codex plugin family for skill operations, research workflows, delivery/artifact production, robotics software, and Japan government document work.

The marketplace bundle is defined in `.agents/plugins/marketplace.json` as `stray-suite`. It currently exposes five local plugins:

| Plugin | Root | Purpose |
|---|---|---|
| Stray Skill Ops | `plugins/stray-skillops/` | Create, search, validate, evaluate, and operate Codex skills and subagents. |
| Stray Research | `plugins/stray-research/` | Run current briefs, specialized and multi-track investigations, software reverse engineering, process analysis, unit economics, model experiments, product direction, maintenance triage, global and Japan patent research, API terms checks, and specialist Japanese data workflows. |
| Stray Studio | `plugins/stray-studio/` | Build, review, gate change readiness, and produce apps, Slack apps, security preflights, test strategies, corporate sites, landing pages, content, visual artifacts, pixel-art assets, screenshots, and playbooks. |
| Stray Japan Gov Docs | `plugins/stray-japan-govdocs/` | Work with Japanese government whitepapers, official documents, evidence, KPI, budget, cases, chart data, statistics, the bundled administrative-procedures MCP, open data, citations, and caches. |
| Stray Robotics | `plugins/stray-robotics/` | Build, debug, test, containerize, and CI-enable ROS 2-first robotics software workflows with hardware safety boundaries. |

## Repository Layout

```text
.agents/plugins/marketplace.json
plugins/
  stray-skillops/
    .codex-plugin/plugin.json
    skills/
  stray-research/
    .codex-plugin/plugin.json
    skills/
  stray-studio/
    .codex-plugin/plugin.json
    skills/
  stray-japan-govdocs/
    .codex-plugin/plugin.json
    references/
    skills/
  stray-robotics/
    .codex-plugin/plugin.json
    skills/
AGENTS.md
README.md
```

Each plugin is a normal Codex plugin with a `.codex-plugin/plugin.json` manifest and a `skills/` directory. Most skills are instruction-first `SKILL.md` files. Add `scripts/` or `references/` only when the skill needs deterministic tooling or larger supporting material. This plugin family keeps skill identity, routing descriptions, tool prerequisites, and unavailable-tool behavior in `SKILL.md` and does not ship per-skill `agents/openai.yaml` files.

## Plugin Contents

### Stray Skill Ops

`plugins/stray-skillops/` owns workflows for maintaining a healthy skill and subagent system.

| Skill | Use for |
|---|---|
| `agent-skill-creater` | Creating or updating Codex agent skills under this plugin family or project-scoped `.agents/skills/`. The spelling is intentional; preserve it unless explicitly renaming. |
| `skills-search` | Finding existing skills before creating a new one and deciding whether to adopt, adapt, or write a skill. |
| `skill-routing-validator` | Designing and validating positive and near-miss routing cases across a local skill set. |
| `subagent-creator` | Creating or updating custom Codex subagents under `.codex/agents/`. |
| `multi-agent-patterns` | Comparing single/multi-agent coordination against a simple baseline and defining verifiable handoffs, shared state, authority, and quality gates. |
| `ai-eval-ci` | Adding repeatable AI quality gates with outcome checks, repeated-trial reliability, calibrated scoring, and matched runtime conditions. |
| `context-compression` | Compressing long-running task context while preserving file paths, decisions, errors, and next steps. |

Notable support files:

- `plugins/stray-skillops/skills/agent-skill-creater/references/authoring-guide.md`
- `plugins/stray-skillops/skills/subagent-creator/references/subagent-best-practices.md`
- `plugins/stray-skillops/skills/skill-routing-validator/references/routing-cases.json`
- `plugins/stray-skillops/skills/skill-routing-validator/references/workflow-validation-cases.md` adds independently authored fictional completion, evidence-scope, prompt-repair, reference-loading, delegation, and design-handoff checks, with development and untouched confirmation cases; structural validation does not execute these behavioral cases.
- `plugins/stray-skillops/skills/skill-routing-validator/scripts/validate_routing_cases.py`

### Stray Research

`plugins/stray-research/` owns current research, specialized and multi-track investigations, software reverse engineering, decision support, patent research, API terms checks, Japan-specific data lookups (company, weather, news), and horse racing analysis. Skills that depend on current facts generally require internet or browser access. Reverse engineering uses accessible artifacts or observations and suitable available tools; REA is optional, and native/runtime capabilities depend on the host and tools.

| Skill | Use for |
|---|---|
| `web-researcher` | Current, source-backed answers or briefs that must start from web research. |
| `domain-researcher` | Investigating hypotheses, changes since a baseline, theories, simultaneous constraints and comparative cases with sourced evidence, including bounded code/model-license questions. |
| `reverse-engineer` | Explaining existing software features and version differences from shipped packages, binaries, firmware, or observed app/web behavior, with evidence and explicit unknowns. |
| `web-content-distiller` | Turning a provided URL or page into clean, analysis-ready content. |
| `idea-explorer` | Revisiting earlier ideas and exploring distinct uses for assets, data, products and observed behaviors with current evidence. Rank only on request. |
| `product-designer` | Designing products and AI features, including customer discovery, workflow/agent selection, trials, prototype gates, feature consolidation and migration. |
| `workflow-analyst` | Tracing operations across roles and systems to diagnose queues, workload and rework and choose an improvement trial. |
| `unit-economics` | Estimating feasible prices, volumes, workload limits and recovery periods under explicit assumptions. |
| `model-benchmark` | Planning or running controlled, matched AI comparisons with failure analysis and reproducibility evidence. |
| `mcp-server-designer` | Designing or reviewing MCP servers, upstream capability coverage, tool shapes, resources, auth, pagination, errors, shared application and safe-write contracts, and read-only or mutation evaluation contracts without executing them. |
| `japan-news-brief` | Producing a fixed-format Japanese news roundup from current sources. |
| `japan-weather-data-researcher` | Retrieving timestamped JMA station, AMeDAS, recent-history, time-series, and forecast data. |
| `japan-company-info-researcher` | Looking up identified Japanese companies and corporate activity data through gBizINFO. |
| `github-maintainer` | Read-only triage of GitHub issues and PRs with recommended next maintainer actions. |
| `global-patent-researcher` | Planning or conducting public-web global patent research for prior art, novelty, invalidity candidates, FTO prechecks, or landscapes. Not legal advice. |
| `japan-patent-researcher` | Conducting Japan-focused public patent research with J-PlatPat, Japanese terms, FI, and F-term search logs. Not legal advice. |
| `api-terms-checker` | Checking current practical usage restrictions for third-party APIs or SaaS terms. Not legal advice. |
| `keiba-yosou-agent` | Analyzing Japanese horse racing races from official, licensed, or user-provided data with probability ranges, value checks, ticket-structure caveats, and responsible-use guardrails. |

Notable support files:

- Specialist skills declare required tools, setup expectations, and unavailable-tool behavior in `SKILL.md`.
- `plugins/stray-research/skills/product-designer/references/ai-feature-design.md` covers human/AI responsibilities, workflow/agent selection criteria and examples, information sufficiency, recovery, and source-backed evidence limits.
- `plugins/stray-research/skills/reverse-engineer/references/` contains target-specific inspection routes and synthetic validation cases; structural checks and manual case review do not establish runtime or provider support.
- `plugins/stray-research/skills/mcp-server-designer/references/application-contracts.md` generalizes application-backed MCP actor boundaries, caller contracts, replay/version behavior, read completeness, isolated mutation evaluation, and publication/discovery evidence; the existing read-only evaluation contract remains separate.
- Validation cases exist at:
  - `plugins/stray-research/skills/api-terms-checker/references/validation-cases.md`
- `plugins/stray-research/skills/japan-company-info-researcher/references/endpoint-guide.md` maps gBizINFO data groups to tool families.
- `plugins/stray-research/skills/japan-news-brief/references/` contains the news source guide and fixed output format.
- `plugins/stray-research/skills/keiba-yosou-agent/references/` contains source, analysis, betting-structure, and output-format guides.

### Stray Studio

`plugins/stray-studio/` owns delivery, review, read-only change-readiness gates, security preflight, and artifact production. It is execution-oriented: build the thing, review or gate the change, or produce the usable artifact.

| Skill | Use for |
|---|---|
| `agent-system-designer` | Designing single-agent or combined AI systems across prompts, context, tools, authoritative state, harness, loops, graphs, human review capacity, recovery, and outcome verification; design only unless implementation is requested. |
| `fullstack-app-builder` | Building, modifying, or debugging shipped app flows across UI, API, auth, data, supporting IaC, and bounded AI workflow/agent behavior with outcome verification. |
| `iac-builder` | Planning, implementing, or repairing repository-managed IaC, including Kubernetes manifests, Helm charts, and Kustomize overlays, with applicable identity, DB, network, storage, runtime, operations, recovery, lifecycle, and cost controls; live operations require matching authorization. |
| `cloudflare-cf-cli` | Choosing between Cloudflare's `cf` and Wrangler CLIs, then discovering and running the requested `cf` command with the right target and effect checks. |
| `platform-native-ui-designer` | Turning defined iOS, iPadOS, macOS, watchOS, tvOS, or visionOS features and flows into implementation-ready UI specifications using the user's own notes attributed to current official Apple documentation. |
| `slack-app-builder` | Planning, building, validating, installing, deploying, or debugging Slack apps with Slack CLI, manifests, Bolt, Deno Slack SDK, events, workflows, and Web API calls. |
| `corporate-site-builder` | Creating or revising corporate websites with company IA, home and lower pages, business/service sections, news, careers, IR, sustainability, governance, trust links, and responsive implementation. |
| `landing-page-builder` | Creating or revising landing pages with conversion structure, messaging hierarchy, CTA flow, responsive implementation, and SEO basics. |
| `test-design-strategist` | Designing risk-based software test strategies, matrices, cases, regression scopes, and release gates without implementing test code. |
| `reviewer` | Reviewing code, skills, artifacts, docs, UI, validation plans, release/compliance readiness, and plugin skill sets. Includes requirement-to-outcome tracing, focused usability reviews and step-by-step UX audits of existing flows. |
| `change-readiness-review` | Deciding read-only whether an author's exact local changes are ready to push or an open PR is ready for an initial or repeat human review request. |
| `security-preflight` | Running security-focused preflights for repositories, diffs, CI/CD workflows, dependencies, secrets, IaC, containers, and release surfaces before shipping. |
| `artifact-theme-applier` | Applying a coherent visual theme to an existing artifact without changing its core structure. |
| `brand-designer` | Naming products, screening for possible confusion and defining brand identity, visual principles, tone and style guides. |
| `article-writer` | Drafting or revising publishable articles, including evidence-based experiment narratives, blog posts and newsletters. |
| `japanese-ai-style-editor` | Diagnosing or revising AI-like Japanese in an existing draft while preserving meaning and register. |
| `proposal-writer` | Drafting decision-oriented proposals, plans, internal requests, business cases, or approval memos. |
| `ops-playbook-writer` | Turning operational knowledge into SOPs, runbooks, playbooks, checklists, or handoff guides. |
| `json-canvas-editor` | Creating, editing, or repairing JSON Canvas `.canvas` files. |
| `marketing-screenshot-creator` | Planning or producing polished app screenshots for docs, landing pages, release notes, demos, or social posts. |
| `slack-gif-creator` | Creating Slack-friendly animated GIFs with sizing, loop timing, crop, and file-size constraints. |
| `pixel-art-asset-creator` | Creating, repairing, or packaging pixel-art style sprites, icons, item sheets, animation rows, or tilesets from a concept, reference image, or asset brief. |

Notable support files:

- `plugins/stray-studio/skills/platform-native-ui-designer/references/`
- [Shared document lint workflow](plugins/stray-studio/references/document-lint.md) gives writing, Japanese editing, and document-review skills the same small textlint/prh/markdownlint baseline, a Japanese length-warning profile, explicit final-file commands, and an inspected existing-document pilot. The bundled runner is read-only; CI uses the same configs and lockfile.
- `plugins/stray-studio/skills/reviewer/references/` includes [UX review](plugins/stray-studio/skills/reviewer/references/ux-review.md) for task friction and [flow audit](plugins/stray-studio/skills/reviewer/references/ux/flow-audit.md) for observed steps, evidence limits, and repeatable comparisons.
- `plugins/stray-studio/skills/change-readiness-review/references/`
- `plugins/stray-studio/skills/change-readiness-review/scripts/`
- `plugins/stray-studio/skills/change-readiness-review/tests/`
- `plugins/stray-studio/skills/security-preflight/references/`
- `plugins/stray-studio/skills/slack-app-builder/references/`
- `plugins/stray-studio/skills/agent-system-designer/references/design-patterns.md` separates prompt/context/state, loop types, graph control, and harness responsibilities with source-backed selection criteria. Product decisions stay with `product-designer`, topology-only work with `multi-agent-patterns`, and settled implementation with `fullstack-app-builder`.
- `plugins/stray-studio/skills/fullstack-app-builder/references/`
- `plugins/stray-studio/skills/fullstack-app-builder/references/ai-feature-implementation.md` covers control boundaries, context and durable state, tool authority, execution budgets, recovery, evaluation, and model-upgrade simplification.
- `plugins/stray-studio/skills/fullstack-app-builder/references/windows-winapp-cli.md` is loaded selectively for Windows SDK setup, API/WinUI discovery, package identity, MSIX/signing, and app UI validation; it distinguishes standalone and npm CLI surfaces, development and distribution identity, host and Sandbox execution, and structural checks from actual Windows runtime evidence.
- The app API, data, and identity references cover shared tool/API commands, patch receipts, versioned evidence, and trusted ingress. The change-readiness public-contract module keeps deployment, registration, client definitions, and actual-call evidence separate without requiring production writes for a PR gate.
- `plugins/stray-studio/references/iac-baseline.md` gives IaC/app builders and reviewers an applicability map plus DB/credential/network controls; `iac-lifecycle.md` and `iac-operations.md` add change/state/dependency and runtime/storage/operations/cost details. They distinguish applicability, code, manual bootstrap, defaults, and runtime evidence; security reviews retain their narrower scope.
- `plugins/stray-studio/references/kubernetes.md` adds selectively loaded Kubernetes workload, rollout, capacity, traffic, storage, security, and validation guidance for IaC/app builders and reviewers. It preserves configuration ownership and distinguishes local rendering, server acceptance, and runtime evidence.
- [Constants and configuration](plugins/stray-studio/references/constants-and-configuration.md) guides app, IaC, Slack, site/LP, AI-system design, and review workflows through value ownership, defaults, loading/validation, public/secret boundaries, and change timing. It avoids both scattered literals and speculative configuration; ROS 2 keeps a self-contained parameter/calibration summary in its own plugin. Synthetic cases are a decision rubric, not model-execution evidence.
- `plugins/stray-studio/references/ci-placement.md` guides builders, test planning, and reviews before CI work is added or expanded, including through existing script/config entry points. It separates automation, execution place/frequency, and merge/release blocking, with primary sources and synthetic decision checks. AI eval and ROS 2 skills keep standalone summaries without depending on another installed plugin. This does not add a CI job or prove runtime compliance.
- [Test scope and completion](plugins/stray-studio/references/test-scope.md) guides app implementation and test design through impact-based selection, broader-run triggers, valid result reuse, and explicit exit criteria while retaining required checks. Its synthetic decision checks are a behavioral rubric, not evidence of model execution.
- `plugins/stray-studio/skills/iac-builder/references/validation-cases.md` defines synthetic behavioral cases; structural routing validation does not execute them or prove live infrastructure controls.
- `plugins/stray-studio/skills/landing-page-builder/references/`
- `plugins/stray-studio/skills/pixel-art-asset-creator/scripts/`

Trademark notice: Apple, iPadOS, macOS, watchOS, tvOS, and visionOS are trademarks of Apple Inc. IOS is a Cisco trademark or registered trademark in the United States and other countries, used under license. This independent project is not sponsored, endorsed, or approved by Apple Inc. See the current [Apple Trademark List](https://www.apple.com/legal/intellectual-property/trademark/appletmlist.html).

### Stray Japan Gov Docs

`plugins/stray-japan-govdocs/` owns request-driven workflows for Japanese government whitepapers and official policy documents.

| Skill | Use for |
|---|---|
| `japan-gov-request-router` | Routing broad or ambiguous Japan government document requests to the right workflow. |
| `japan-gov-background-builder` | Building official social or policy background and government framing. |
| `japan-gov-evidence-finder` | Finding official evidence and sources for claims. |
| `japan-gov-priority-checker` | Checking whether a theme is treated as a current or rising government priority. |
| `japan-gov-owner-mapper` | Mapping a theme to relevant ministries, agencies, whitepapers, and policy contexts. |
| `japan-gov-proposal-context-adapter` | Translating a business idea or service into proposal-ready government context without overstating endorsement. |
| `japan-gov-citation-auditor` | Auditing existing citations for officialness, freshness, edition fit, and claim/source alignment. |
| `japan-gov-kpi-finder` | Finding official KPI or indicator candidates for Japan policy and social issues. |
| `japan-gov-estat-data-analyst` | Searching, retrieving, and analyzing identified Japanese official statistics through e-Stat tooling. |
| `japan-gov-administrative-procedures-data-analyst` | Searching and aggregating the Digital Agency administrative-procedures survey through the bundled MCP with provenance and quality notes. |
| `japan-gov-project-links-data-analyst` | Discovering, profiling, joining, and analyzing MLIT Project LINKS datasets. |
| `japan-real-estate-info-library-analyst` | Retrieving and analyzing MLIT Real Estate Information Library data and layers. |
| `japan-gov-budget-tracer` | Tracing policy issues to government programs, budgets, and administrative review materials. |
| `japan-gov-case-finder` | Finding official case examples from whitepapers and government documents. |
| `japan-gov-chart-data-tracer` | Tracing chart, table, figure, or statistic source data behind whitepaper figures. |
| `japan-govdoc-cache-manager` | Managing temporary local caches and traceability for official PDFs, HTML, spreadsheets, and source indexes. |
| `japan-whitepaper-brief` | Briefing a named whitepaper, annual report, chapter, or official policy document. |

Shared references live at `plugins/stray-japan-govdocs/references/`:

- `download-cache-policy.md`
- `egov-whitepaper-route-map.md`
- `evaluation-rubric.md`
- `official-url-model.md`

Temporary document caches should be kept under `tmp/japan-govdocs/`. The repository ignores `tmp/`.
Cache validation support lives at `plugins/stray-japan-govdocs/skills/japan-govdoc-cache-manager/scripts/validate_cache.py`.

### Stray Robotics

`plugins/stray-robotics/` owns ROS 2-first robotics software development workflows, with explicit safety boundaries for live hardware and networked robots.

| Skill | Use for |
|---|---|
| `ros2-development` | Creating, modifying, debugging, testing, containerizing, or CI-enabling ROS 2 workspaces, packages, nodes, launch files, interfaces, simulations, and robot integrations. |

## Maintenance

When adding or materially broadening a user-facing skill:

1. Put the skill under the matching `plugins/<plugin-name>/skills/<skill-name>/` directory.
2. Update the relevant plugin table above so README discovery matches the installed skill surface.
3. Review the matching `.codex-plugin/plugin.json` `interface.longDescription` and `interface.defaultPrompt`.
4. Validate JSON manifests:

```bash
python3 - <<'PY'
import json
json.load(open('.agents/plugins/marketplace.json'))
json.load(open('plugins/stray-skillops/.codex-plugin/plugin.json'))
json.load(open('plugins/stray-research/.codex-plugin/plugin.json'))
json.load(open('plugins/stray-studio/.codex-plugin/plugin.json'))
json.load(open('plugins/stray-japan-govdocs/.codex-plugin/plugin.json'))
json.load(open('plugins/stray-robotics/.codex-plugin/plugin.json'))
print('json-ok')
PY
```

5. Validate skill routing, frontmatter, local and sibling references, companion metadata, manifest JSON, and README inventory. The default check pairs workflow IDs with the shared rubric and rejects conflicting routes for identical prompts. For a custom inventory, use `--cases PATH` and optionally `--workflow-cases PATH` for its own rubric.

```bash
uv run --with pyyaml python plugins/stray-skillops/skills/skill-routing-validator/scripts/validate_routing_cases.py
```
