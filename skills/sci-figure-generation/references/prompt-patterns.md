# SCI Figure Prompt Patterns

Use these patterns as starting points. Keep prompts English-only for arXiv papers unless the user explicitly chooses another venue/language.

## Global Style Block

```text
Academic journal figure style, white background, clean IEEE/BioRender-inspired layout, rounded panels, deep navy outlines, teal and orange accents, minimal labels, readable serif-like typography, no logos, no watermark, no decorative dark space background.
```

## Safety Block

```text
Constraints: English only; no Chinese characters; no private IP addresses; no hostnames; no local paths; no vendor names; no chip model names; no private model/runtime labels; no exact private generation throughput; no fake accuracy; no flight validation claim; no radiation qualification claim; no calibrated spacecraft power claim.
```

## Graphical Abstract Pattern

```text
Use case: infographic-diagram
Asset type: arXiv graphical abstract / Figure candidate
Primary request: Create an English-only graphical abstract for <paper/system>.
Composition: wide 16:9 left-to-right workflow with 4-6 rounded modules.
Required labels, exactly:
"<label 1>"
"<label 2>"
"<label 3>"
Emphasized conclusion: <one evidence-bounded conclusion>.
Global style: <style block>.
Constraints: <safety block>.
Avoid: clutter, small text, unsupported hardware, unsupported metrics.
```

## Workflow Figure Pattern

```text
Use case: infographic-diagram
Asset type: Method workflow figure candidate
Primary request: Create an English-only workflow diagram for <system/process>.
Composition: left-to-right pipeline with a lower dashed event/status lane.
Logic: <step 1> -> <step 2> -> <step 3> -> <done>.
Required labels, exactly:
"User Instruction"
"Agent Orchestrator"
"Tool Call"
"Detection Result"
"Local Summary"
"SSE Stream"
"Done"
Constraints: <safety block>.
Avoid: invented classes, private service names, tiny labels.
```

## Evidence Snapshot Pattern

```text
Use case: infographic-diagram
Asset type: Results evidence snapshot
Primary request: Create an English-only evidence snapshot for <paper>.
Composition: 2x2 card layout. Use cards and callouts, not axes, unless all values share a valid axis.
Panel A: workflow cases.
Panel B: metric evidence.
Panel C: telemetry/resource evidence.
Panel D: power/operational stages.
Important: if values use different units, use separate evidence cards and include "Different units; not a common axis".
Constraints: <safety block>.
Avoid: fake statistics, P50/P95/P99 unless measured, visual speedup claims without comparable baselines.
```

## Caption Pattern

```text
<Figure purpose>. The figure shows <observed/measured/architectural facts>. Values are <evidence level>. It should not be interpreted as <common overclaim>.
```
