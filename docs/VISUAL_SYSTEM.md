# Palpatine visual system

[Architecture atlas](ATLAS.md) · [Evidence map](EVIDENCE_MAP.md) · [English](../README.md) · [Русский](../README.ru.md)

The cover illustrates four graph views of one shared object. The three-dimensional illustration is conceptual. The asset positions and connections carry no measured quantities.

The two overviews follow one fictional maintenance request. The operational path and the Apollo deployment loop occupy separate lanes. The experiment figure depicts the first two-node cycle in the stored four-literal model. Its denominator counts only retractions. Within that figure, amber marks the deliberately weakened variant.

## Source and rendering

The [design source](../scripts/plates.mjs) generates 13 atlas diagrams in two themes, three overview illustrations in two languages and two themes, plus a readable evidence map. Text stays editable. SVG files use local geometry, font fallbacks and no remote scripts. Each picture has a light fallback and a dark variant selected by the browser's color preference. A manually selected GitHub theme can differ from the operating system preference.

The [figure index](atlas/index.json) identifies public observations, hypothesis IDs and open questions. Colors support the written status labels. Source IDs lead to the relevant documentation and records in the evidence map. The model experiment reads its counts from the [public replay](../evidence/model-replay-local.json).

## Regeneration

Use Node.js 24 and Python 3.10 or later.

```sh
node scripts/plates.mjs
python3 scripts/validate-atlas.py
```

The Python entry point `python3 scripts/generate-atlas.py` also runs the generator. The validator regenerates in a temporary directory, compares bytes and checks relative paths, publication entry point anchors, figure references and accessibility metadata. The [older reference-design assets](assets/) retain their [original generator](../scripts/generate-readme-figures.mjs).

The original overview map plates preserve the historical maintenance example; the reader’s current path uses [CARTON-DEMO](reader-paths/scenario.md). The art is not relabelled as a different case.
