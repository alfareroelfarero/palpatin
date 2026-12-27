# Palpatine / GitHub-native research design

> **Public atlas 1.1:** [13 presentation diagrams](ATLAS.md) are the primary visual entry for the investigation. The legacy assets described below remain available as independent reference-design diagrams; they are not vendor topology. Atlas source is [generate-atlas.py](../scripts/generate-atlas.py) and [figure register](atlas/index.json).

Palpatine uses a restrained neutral-and-blue palette, native system typography and a consistent 880-unit canvas with 28-unit figure margins. All four compositions have separate dark and light SVG versions, selected by GitHub-compatible picture tags. No external images, fonts, scripts, or animated dependencies.

The hero is an original conceptual seven-node geometric emblem, not a scientific figure or a franchise image. Figure 02 is the four-valued support model and a hypothetical historical sequence. Figure 01 displays the recorded grounded-retraction experiment; its bar axis is explicitly 0–20%, with the same denominator for the two algorithms. Figure 03 is a proposed transition architecture, not a deployed system.

| Role | Dark | Light |
|---|---|---|
| Background | `#0d1117` | `#ffffff` |
| Surface | `#151b23` | `#f6f8fa` |
| Border | `#3d444d` | `#d1d9e0` |
| Text | `#f0f6fc` | `#1f2328` |
| Muted | `#9198a1` | `#59636e` |
| Accent | `#58a6ff` | `#0969da` |

## Regeneration

```bash
node scripts/generate-readme-figures.mjs
```

The generator derives retraction counts and rates from [Replay 016](../research/unified-core-replay-016.json). Other illustrations are conceptual, with labels from the documented semantic design. Every asset carries a title and description; the README carries alternative text and equivalent textual explanations.

The assets were generated programmatically and checked for expected file structure and finite numeric output. Live GitHub rendering, manual theme overrides and mobile visual acceptance are separate checks.

[Research results](RESEARCH_RESULTS.md) · [README](../README.md)
