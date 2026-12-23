---
name: architecture-design
description: Design a system's architecture before implementation. Writes local architecture files: .mmd diagrams plus decisions.md (the agent's reference: containers, one flowchart per core feature, decisions with intent, requirement coverage) and publishes a visual Claude Artifact of container-box diagrams and flowcharts for the human. Reads product/spec.md and CONTEXT.md from product-discovery. Use after a product spec exists and the user wants to see how the system is structured and operates. Not for feature-level design or code.
---

# Architecture Design

Turn `product/spec.md` into a system architecture. One design, two outputs:
- **Local, for agents:** `.mmd` diagrams for structure, `decisions.md` for intent. No HTML in the repo.
- **Claude Artifact, for the human:** hand-laid SVG boxes and flowcharts. Published, never saved in the project (write the HTML to the scratchpad).

```
architecture/
  containers.mmd           boundaries, containers, data ownership
  decisions.md             decisions with why + rejected option, coverage, risks, open questions
  features/<feature>.mmd   one flowchart per core feature (J-xx)
```

## Inputs
- Read `product/handoff.md` first if it exists: the user's taste, rejected ideas and open questions.
- Read `product/spec.md` and `CONTEXT.md`. Name boxes and data using glossary terms exactly.
- Ask only about real gaps: missing quality targets, constraints, or integrations that change the architecture. Never invent requirements or silently make decisions. Put significant choices to the user with a recommendation.
- No spec? Gather the essentials first: purpose, users, quality targets, constraints.

## Design rules
- No services, queues, or caches without a requirement that needs them. Size to the spec's appetite.
- Every container has one responsibility and owns its data. Mark the source of truth for each entity.
- Show trust and deployment boundaries, sync vs async, and failure handling on critical paths.
- Every `FR-xx` and `QA-xx` maps to the node(s) that satisfy it. A requirement with no owner is a gap; ask about it.

## Diagrams
1. **Containers** (always): one grouped box diagram. Outside the group: people, clients, external systems. Inside: entry point, services, databases. Each box: bold name plus one line of tech and responsibility. Title is a claim ("Everything runs on X except Y").
2. **One flowchart per core feature** (every `J-xx` that is a core capability, not just the one critical journey): left-to-right steps, a diamond for each routing decision, labelled branches, the failure path, ending in a highlighted box for the final state or human decision. Title is a claim ("Every candidate ends with a human decision"). More than ~10 nodes: split the feature.
3. Data movement or deployment diagrams only if a table or the container diagram cannot say it.

## Writing the agent files
Built for an agent that reads them cold and then edits code. Rules:
- **Stable ids = glossary/code names.** Node ids are the same in every file (`api`, `reviewQueue`) and match the module or service names the code will use. Never rename between files.
- **Small files.** One diagram per file, so an agent loads only the feature it is building.
- **Every node says where it lives and what it owns**, as a trailing comment: `%% owns: Candidate, Decision · code: backend/agents/`. Code paths are intended locations; fine if the repo is empty.
- **Every edge is a verb + protocol and says sync/async**: `api -- "writes · SQL" --> db`, `api -. "enqueues · async" .-> worker`.
- **Intent lives in `decisions.md`, in plain prose** (diagrams show structure, text carries why; agents that see only structure "optimize" it away). Sections: `## Decisions` (one entry each: `AD-01 <decision>. Why: <QA-xx / constraint>. Rejected: <option, why not>.`), `## Coverage` (`FR-01: api, db · J-01`; `GAP FR-07: no owner`), `## Risks and open questions`. Tell agents to propose a superseding AD-xx, not silently change an accepted one.
- **Header per `.mmd` and in `decisions.md`**: `%% Source: product/spec.md · Artifact: <url> · Status: draft|approved`. The artifact URL lets later sessions open the human view.
- Plain Mermaid: `flowchart LR/TD`, `subgraph` per boundary, no `classDef`, no HTML in labels. Keep it parseable.
- The `.mmd` and the artifact must show the same nodes and edges.

## Building
1. Draft the design, settle key decisions with the user.
2. Write the `.mmd` files and `decisions.md`.
3. Run Artifact `quickstart` with `intent: "other"`. Copy [page-template.html](page-template.html) to the scratchpad, replace the sample SVGs with the real diagrams (containers, then one section per core feature), keep the `<defs>` marker per svg, delete unused sections.
4. Publish as an Artifact (icon: `diagram`). Open it and check: no overlapping text, no arrow through a box, text fits its box, dark mode reads. Fix and republish to the same URL.
5. Put the artifact URL in each `.mmd` header and `decisions.md` and in `AGENTS.md` if the project has one.
6. Updates: edit the `.mmd` files and the scratchpad HTML, republish to the same URL (read the artifact first if the scratchpad copy is gone).

## Visual style (match the template exactly)
- Plain rounded boxes, thin grey outline, no icons, gradients or shadows. Container group: light grey fill, bigger radius.
- **One** highlighted box per diagram (blue): what the diagram is about.
- Arrows: thin grey, straight or one right-angle elbow, never crossing a box. Labels (`over the internet`, `yes`) beside the line in muted text. Arrows point caller to callee.
- Sibling boxes share a row at equal widths; flow downward from people to infrastructure, left to right for steps.
- Use the template's `.d-*` classes and CSS variables only (dark mode). No hard-coded colors.

## Scope
Not this skill's job: DB schemas, API contracts, function-level design, code, implementation planning.

## Done when
- Artifact diagrams render cleanly, each title states its claim, each core feature has its own flowchart.
- `.mmd` files and `decisions.md` match the artifact and follow the rules above.
- Coverage maps every FR/QA to a node, no gaps.
- Each significant decision has its why and the alternative it beat.
- Assumptions, risks, and open questions are listed (in the artifact and `decisions.md`).
- The user has reviewed the artifact link.
- `product/handoff.md`, if it exists, is updated per `~/.claude/skills/next/handoff.md`.
