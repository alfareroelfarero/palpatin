# How to read PALPATINE / Руководство читателя

[Overview](../../../README.md) · [Atlas](../../ATLAS.md) · [Glossary](../../GLOSSARY.md) · [Repository map](../../REPOSITORY_MAP.md)

## The reader's question

How can a software platform connect a changing operational world to reliable decisions and effects, and how much of that architecture can outside researchers reconstruct from public traces?

Start with [figure 01](../../ATLAS.md#01--system-map), then [figure 13](../../ATLAS.md#13--three-research-layers). The latter prevents the main misreading: this is independent architectural research, not a reconstruction of copyrighted source code and not a deployed product.

## Illustrative example: a maintenance decision

This fictional scenario is an explanation of the model, not an observed Palantir deployment.

1. An equipment sensor reports a temperature and its timestamp.
2. A data pipeline converts that report into a source record. Semantic mapping relates it to an equipment object.
3. An operator or agent reads an authorized view of the object and proposes a maintenance decision.
4. An independent authority check evaluates the permitted operation, relevant versions and constraints. A proposal is not itself permission.
5. The accepted action may create a work order; an external outcome may later be observed and related back to the decision.

The four graphs illuminate the same example differently: resource identity identifies the object and tool; operational semantics describe equipment and work orders; dependency lineage tracks the measurement and transformation; execution records the proposal, authorization and effect.

This path is a **conceptual hypothesis/reference design**, not a claim that Palantir implements these specific events or guards. See [figures 01, 02, 06, 09](../../ATLAS.md).

## Three reading paths

| Reader | Route | Question answered |
|---|---|---|
| General audience | [README](../../../README.md) → [atlas 01–03](../../ATLAS.md#i-the-machine-as-a-whole--система-целиком) → example above | What kind of system is explored? |
| Architect / engineer | [Subsystems](../../ATLAS.md#ii-subsystem-boundaries--границы-подсистем) → [boundary model](../../../reconstruction/README.md) → [reference architecture](../../../architecture/README.md) → [contracts](../../../specs/README.md) | How may its responsibilities be decomposed, and what is our own rigorous design? |
| Researcher / skeptic | [EWTAR](../../../methodology/README.md) → [observations](../../../evidence/observations.json) → [claim register](../../../reconstruction/CLAIMS.json) → [unknowns](../../../reconstruction/UNKNOWNS.md) → [model replay](../../../research/REPRODUCTION.md) | Which assertions are evidence, and which remain falsifiable hypotheses? |

## Follow one claim end-to-end

- **Observation O-002:** public OSv2 documentation describes Funnel orchestration and indexing options.
- **Hypothesis C-009:** active and replacement representations may have independent versions.
- **Alternatives:** an atomic serving pointer, scoped dual routing, or phased cutover.
- **Unknown U-02:** crash consistency, ACK persistence and recovery.
- **Potential discriminator:** version-scoped public migration/recovery contracts that distinguish those possibilities.
- **Result:** remain uncertain; the observed contract does not prove a specific private implementation.

[Visual worked investigation](../../ATLAS.md#11--worked-hypothesis). Read the exact records instead of treating a persuasive diagram as proof.

## Что важно русскоязычному читателю

Пройдите общий маршрут, затем выберите интересующую подсистему. Каждая схема снабжена ссылками на реестры. Статус подписан на схеме. В атласе синим отмечены публичные интерфейсы, янтарным — гипотезы, серым — открытые вопросы, зелёным — метод и формальные модели. [Карта свидетельств](../../EVIDENCE_MAP.md) связывает эти выводы с документами. Данные из приватного исследовательского архива не входят в публичный релиз и не могут считаться здесь независимо проверенными источниками.
