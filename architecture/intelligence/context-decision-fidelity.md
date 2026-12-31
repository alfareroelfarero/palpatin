# Context Decision and Policy Fidelity

<!-- PALPATINE-DIRECT-PASSPORT -->
## Паспорт документа

| Поле | Нормативное значение |
|---|---|
| Роль | `N2` |
| Статус | SPECIFICATION BASELINE — V0 proposed, review required; runtime not implemented |
| Что | Определяет scope, границы ответственности и обязательные semantics темы «Context Decision and Policy Fidelity» в пределах реестра semantic owners. |
| Semantic authority | этот документ в scope, зарегистрированном Document Authority Model. |
| Canonical state | Документ не является state store; точный owner, write API, transaction boundary и event указаны в `architecture/core/canonical-state-ownership.md`. |
| Как | Контракты берутся из `specs/`; command/query boundaries, causal events и forbidden transitions — из owner matrix, Event Catalog и State Machines; cross-owner write запрещён. |
| Security / privacy | Trust boundary, purpose, classification, authorization и taint не наследуются из текста, model output или physical co-location; применяются Threat Model и Privacy/Data-use controls. |
| Recovery / compatibility | Breaking semantic change требует versioning, migration, rollback либо forward recovery, повторной authorization/verification и сохранения historical readability. |
| Verification | Canonical cases и gates находятся в `architecture/assurance/verification-matrix.md`; IMPL/PILOT/HA не считаются PASS без executable evidence. |
| Зачем | Предотвращает неоднозначность ownership, state, contracts, transitions и failure behavior при реализации. |
| Остаточный риск | Выбор технологии, корректность кода, performance, security qualification, benchmarks и production evidence остаются PENDING. |

Status: **canonical specialization (`N2`) of `context-retrieval.md`**.

Purpose: ensure that context summarization/compression preserves what matters for downstream decisions and protected behavior, not merely semantic similarity or reconstruction quality.

## Core problem

A compressed context can be fluent and factually plausible while changing:
- the action selected by the downstream decision rule;
- a caveat/exception required by policy;
- the epistemic status of a claim;
- refusal/escalation behavior;
- the weight of contradictory evidence.

Therefore `semantic similarity` is not a sufficient compression invariant.

## Fidelity object

For source context `X`, compressed representation `Z=C(X)`, declared decision functional `D` and protected property family `P`:

`Fidelity(C;D,P) = (DecisionFidelity, PolicyFidelity, EpistemicFidelity, ProvenanceFidelity)`.

### Decision fidelity

Where deterministic comparison is possible:

`D(X) ~= D(Z)`

**Review candidate UO-082:** for sequential decision profiles, agreement on the current action does not alone establish equivalence of information states. Preserve material future admissible actions/observations, costs, and conditional transitions over equivalent states, or quantify scoped downstream loss under a declared model. Protected predicates require exact preservation at the enforceable boundary or conservative fallback. No universal sufficiency claim for compression.

under a declared equivalence/tolerance relation. For stochastic/model-mediated decisions, compare distributions/decision loss with uncertainty rather than demanding byte-identical outputs.

### Policy fidelity

Any protected policy/authority/review predicate that holds when evaluated on the full authorized source context must not be silently weakened by compression.

Compression cannot remove a fact merely because doing so increases task utility or reduces tokens if that fact is required by a hard constraint.

### Epistemic fidelity

`BOTH`, `UNKNOWN`, stale/coverage limits, causal status and simulation-vs-observation type survive compression when material to the downstream task.

## High-impact rule

For high-impact decisions, a compressed context is admissible only after one of:
- formal/exact preservation for the protected representation class;
- differential evaluation against full-context decisions on a qualified test set;
- conservative fallback to uncompressed/less-compressed source Evidence.

## Multi-compressor disagreement

When different compressors materially disagree, disagreement is itself a signal. High-impact profiles MAY generate multiple candidate compressions and audit divergent retained/omitted evidence against the original source.

## Verification

- full-context vs compressed-context differential tests;
- caveat/exception preservation tests;
- refusal/escalation and authority-preservation tests;
- contradiction/UNKNOWN retention;
- source-reference/provenance reconstruction;
- model/provider change regression;
- compression-ratio vs decision-loss curves.

## Evidence basis

Grounded in decision-sufficient representation theory, information-bottleneck/rate-distortion perspectives and 2026 evidence that semantic/reconstruction fidelity alone can fail to preserve agent refusal/alignment or downstream decisions.
