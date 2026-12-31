# EWTAR 2.0 — experimental executable research method

[Overview / EN](../../README.md) · [Обзор / RU](../../README.ru.md) · [Repository map / Карта](../../docs/REPOSITORY_MAP.md) · [Methodology / Методология](../README.md) · [Русский](#зачем-это-нужно)

**Scope:** generic civilian software reconstruction from lawfully available evidence and finite synthetic tests, not a reconstruction oracle, a live vendor probe, or a production service. Existing EWTAR specification and [Marquez control](../benchmark-control/benchmark_report.md) remain unchanged. No source or claim is promoted by this module.

**From a question to a conditional result.** A reviewer supplies a declared finite set of alternatives, admits scoped observations and declares a budget. Separate local algorithms compute which alternatives remain, which roots support signed conclusions, and what check can best reduce the remaining ambiguity under that budget.

**Example:** the [synthetic two-world packet](demo_packet.json) asks whether a toy document contains a statement. Its admitted positive observation resolves the property only within the declared catalogue; an unavailable read would not eliminate alternatives. The method is deliberately conditional, not a test of the vendor.

[Run the example](#26-input-and-compute-guards) · [Mathematics](#mathematical-specification) · [Exact planner contract](#28-exact-policy-contract-continuation-versus-replanning) · [Reproduce](#reproduce) · [Results and limits](#results-and-limitations-of-the-first-pilot)

## Зачем это нужно

EWTAR — метод исследования, а не работающая бизнес-платформа. Его прежняя редакция проверяла и классифицировала уже собранные сведения. Новая экспериментальная редакция дополнительно решает, **какую следующую проверку выгодно провести**, если доступных материалов много, а бюджет ограничен.

1. Исследователь формулирует проверяемые альтернативы, включая неизвестный вариант.
2. Допускаются только проверенные свидетельства соответствующей версии, времени и контекста.
3. Несовместимые модели исключаются; дубликаты не размножают основания, отзыв исходного корня пересчитывает результат.
4. Планировщик выбирает проверки, минимизирующие остаточную неопределённость в худшем случае при заданном бюджете.
5. Если допустимые альтернативы расходятся, ответ остаётся UNKNOWN. Даже единогласный вывод в закрытой модели условен относительно самой модели, а не является фактом о закрытой системе.

## What is new

| File | Role |
|---|---|
| [temporal.py](temporal.py) | Bitemporal admission with witnessed revision, availability, validity, review horizon and exact typed scope |
| [core.py](core.py) | Immutable finite worlds, explicit open OTHER, scoped reviewed-event ledger, separate row/root withdrawal and conflicts, conditional unanimity |
| [grounded.py](grounded.py) | Finite signed conjunctive Horn least fixed point and minimal root support witnesses |
| [planner.py](planner.py) | Bounded two-phase exact minimax planning (residual first, worst cost second); explicit nonoptimal fallback |
| [root_sensitivity.py](root_sensitivity.py) | Bounded search for smallest sets of declared roots whose withdrawal changes an issued finite-model conclusion |
| [alternative_controls.py](alternative_controls.py) | Counterexamples to falsely mutually exclusive hypotheses |
| [benchmark.py](benchmark.py) | Replays registered finite matrices against strong transparent comparators |
| [integration_check.py](integration_check.py) | Exercises the actual CLI with ledger and planner across 24 finite branch runs and two policy-contract regressions |
| [oss_pilot.md](oss_pilot.md) | Separate exact-version observable-contract pilot on CPython queue, SQLite and Git (shared author, not blind) |
| [HYPOTHESES.md](HYPOTHESES.md) | 30 candidate ideas with falsifiers and tested vs proposed status |
| [PRIOR_ART.md](PRIOR_ART.md) | Primary literature comparison and future OSS-control sources |

The typed temporal guard, finite model and signed logic are separate mechanisms. Human/source review must establish the admissibility and mapping before making an input record. There is deliberately **no automatic importer** from the old observation registry and no automatic source fetcher. A contradiction in signed logic gives BOTH for the conflicted atom, not explosion; downstream one-polarity conclusions are derivability under supplied premises, not conflict-free warrant. Core is stricter: conflicting reports quarantine the query and withhold the overall conclusion. Neither mode certifies vendor behavior.

## Mathematical specification

Let the caller specify a finite set of candidate worlds W, exact scope and query context K, and each legal source check q with positive integer cost c(q). For each candidate w define a nonempty set P(q,w) of possible declared outcomes (not probabilities); a world with missing prediction permits the whole declared alphabet. Allow explicit no-result outcomes where appropriate, compatible with every world. A query failure never supplies a negative fact. By default an unconstrained OTHER world remains, so an open catalogue does not establish a unique hidden mechanism.

For admitted, active observations (q,y) intersect the compatible sets:

    W(E) = { w ∈ W : for every eligible observation (q,y), y ∈ P(q,w) }

Distinct copies of one observation cannot increase support; roots are reviewed *labels*, not guaranteed independent experiments. If scoped reports disagree, hold UNKNOWN; if no candidate remains, hold UNKNOWN/inconsistency, not vacuous truth. An output predicate can be issued only if all surviving worlds give the same determinate value. With no observations, this may be pure prior model entailment. With an open unconstrained OTHER, a hidden Boolean remains unresolved.

Signed inference separately computes the smallest closure seeded by admitted grounds. Rules require conjunctions of signed literals, store subset-minimal unions of declared supporting roots, and recompute from active observations after withdrawal. Unsupported cycles cannot seed facts. This is finite Horn derivability, not arbitrary first-order theorem proving.

For planning, D(S) is either surviving-world count or number of unordered pairs with different target labels in a finite complete labelled catalogue. Each query may be used once; all possible outcome branches are included.

    V(S,Q,b) = min(
      D(S),
      min_{q∈Q, c(q)≤b} max_{y with S(q,y)≠∅}
        V(S(q,y),Q\{q},b-c(q))
    )

First minimize worst residual V, then minimize worst total acquisition cost subject to that global residual bound throughout the policy. Local tie-breaking at every branch is insufficient; the two-pass optimizer includes regressions for that defect. The memoized state space is exponential in the general case. A cap produces a marked fallback rather than pretending optimality. The exact core adapter uses world-count objective; standalone planner can use the target-pair objective. Neither objective alone maximizes issue rate, and outcome dependence beyond the declared model must be encoded in expanded worlds or constraints.

For a determinate conditional target result a, define the minimum declared-root cut as the smallest subset R of active root labels for which reassessment with explicit root revocation returns a different answer (including UNKNOWN). This is a finite perturbation measure, not a posterior probability, independence test or truth certificate.

## 2.8 exact policy contract: continuation versus replanning

The exact adapter retains its explicit numerical objective, `surviving_world_count`. A separate input field selects whether to initiate that survey when a Boolean target is already determinate:

| `exact_goal` (when strategy is `exact`) | Behavior at the start of this call |
|---|---|
| `target_gated_world_count` (default, backward compatible) | Do not initiate another policy if the conditional Boolean answer is already determinate. Otherwise optimize world count. |
| `survey_world_count` | Explicitly optimize world count even if the Boolean answer is already determinate. |

Both modes stop without a policy for contested or inconsistent evidence, and neither optimizes Boolean target-pair loss (the standalone planner supports declared differing-label pairs). An issued Boolean answer stays conditional on the declared finite catalogue. The default gate is applied at **API invocation**, not at every child of an already returned world-count policy. Following the policy instead of gating early is a deliberate survey of the model's surviving alternatives.

The CLI/API now returns `selection.goal`, `selection.bounds_scope` and `selection.replan_inherits_bounds` alongside the existing objective, status, costs and policy. A planned result has `bounds_scope="RETURNED_POLICY_ONLY"`; its `worst_residual` and `worst_cost` apply only to executing **that** returned contingent tree under its original model, declared outcomes and budget. A gate/conflict/inconsistency without a policy has `bounds_scope="CURRENT_STATE_NOT_PLANNED"`, `optimal=null` / `None`; residual is the current survivor count and cost is zero new acquisition, not an optimal future guarantee. Capped policy remains explicitly nonoptimal.

To continue a fixed global policy:

1. Record the selected query outcome in the ledger after source admission; charge its cost against remaining budget.
2. Select the corresponding child in the **stored** policy's outcome branches. Re-assess evidence independently and compare current survivors with that child; if a result is undeclared, evidence is changed or contradictory, or assumptions no longer match, the original bounds no longer apply. Abstain or deliberately replan without claiming the old bounds.
3. At a STOP leaf, stop. Do not select another query merely because budget remains. Use the fixed tree's query IDs until that leaf to realize its declared global thresholds.

Alternatively, ask the kernel for a new plan after each observation. This is a new optimization of the current state; `replan_inherits_bounds=false` is explicit. It may stop after Boolean determination with more worlds than the initial tree predicted, or improve a favorable branch beyond the old global residual threshold at greater cumulative cost than the original policy promised (still respecting the remaining budget). Set `exact_goal="survey_world_count"` in an exact packet if a fresh survey after target resolution is wanted; this still does not inherit the original threshold.

The separate CLI regressions reproduce both distinctions: a four-world two-bit fixture (fixed tree residual 1, fresh target-gated STOP residual 2) and a five-world two-query fixture (fixed tree worst cost 1, deliberate new plan total cost 2 with budget 2). They also exercise the explicit survey mode, policy continuation, and independent current assessments. The existing frozen benchmark and its results are unchanged.

For package consumers, root withdrawal and the core now import together from the repository root; the existing direct-script entry points remain available.

```python
from methodology.ewtar2.core import Kernel
from methodology.ewtar2.root_sensitivity import root_sensitivity
```

## 2.6 input and compute guards

The kernel, signed rules and temporal admission share the same exact-key validator. Floating labels such as CURRENT, LATEST, UNKNOWN and wildcard are rejected; named illustrative keys still require caller scope witnesses. The CLI rejects unknown packet properties; for new packets declare schema_version EWTAR-PACKET/1 (legacy packets without that key remain accepted). Grounded derivation has a default abstract work cap of 10,000,000 and antichain-size cap of 16,384 across all literals; `ClosureLimitExceeded.status == "NOT_EVALUATED_CAP"` means no complete closure returned. Never use partial evidence as a negative or verified fact. Bounds count operation units, not measured wall time or memory.

Minimal demonstration of the JSON entry point, explicitly synthetic and closed:

```sh
python3 -B methodology/ewtar2/core.py methodology/ewtar2/demo_packet.json
```

The example shows one reviewed positive document statement in a declared two-world toy model; output is conditional, not a claim about a hidden system. It also demonstrates explicit admission and the packet schema version.

## Reproduce

From repository root, no network or new packages are needed for finite controls:

```sh
python3 -B methodology/ewtar2/validate.py
```

The previous [frozen Marquez comparator](../benchmark-control/benchmark_report.md) is not overwritten. New [registered matrix design](preregistration.md), [frozen inputs](benchmark_freeze.json) and [raw results](benchmark_results.json) remain separate. The constructed catalogue counterexample shows 3 → 2 worst-case compatible worlds at budget 20; it does not demonstrate global higher coverage. In that case the minimax strategy can make fewer fully specific assertions than the comparators. An exact minimax reduction is a conditional mathematical guarantee on the supplied catalogues, not a performance result on a vendor. All comparators start from the same declared matrices, available queries and budgets; actual acquired observations may differ by policy. See [benchmark revision](benchmark_revision.md) for the frozen original and separately registered post-pilot stress case.

## Results and limitations of the first pilot

The complete new policy replay evaluates 5 finite cases (4 initial families and one separately registered post-pilot unavailable-outcome stress case), 5 arms and 112 terminal branches. The final planner matched the independent reference in 58 visited comparisons across 25 unique states, including the primary residual and secondary worst-cost objectives; zero mismatches. In the constructed 8-world case the fixed/greedy/static arms issue 2/8 exact identities and the minimax policy issues 0/8 while reducing the worst remaining set from 3 to 2; actual maximum cost 18 versus 20 with budget 20. Both strategies can abstain without error. In the unavailable stress case the fixed arm resolves available replies but abstains for unavailable branches; the robust planner spends zero because no result is guaranteed. These are objective trade-offs, not general superiority.

The actual CLI integration enumerates 24 branch runs/72 intermediate packet assessments plus six safeguards. An independently specified Boolean target in the same eight-world fixture is resolved correctly in all 8 exact-policy branches under declared readable outcomes, while identity remains ambiguous. The original 2.5 release recorded 75 unit tests; 2.7 validation executed 80. The 2.8 suite executes 82 unit tests, including namespace-package import and explicit exact-goal guards; the two separate CLI policy-contract regressions add seven packet assessments outside the historical branch runs. The unit tests retain 5,832 finite planner/oracle comparisons and 648 world-filter/oracle comparisons; the additional alternative generator checks 48 truth/prefix combinations. These counts have different denominators and are not additive accuracy figures.

**Separate real open-source pilot.** [Exact installed contracts](oss_pilot.md) were frozen before runtime tests across CPython queue, SQLite and Git. Both the shared-author cautious baseline and the actual manually encoded grounded solver issued 9/12 correct responses, three justified abstentions and zero wrong (75% exact yield). Both used the same fixed instrument packet. This is observable-contract conformance, not hidden architecture recovery. No gain, no independent blindness, no equal metered authoring budget. The immutable input and original results are retained; original replay requires the exact 2.5 checkout and installed versions. See the [pilot notes](oss_pilot.md); the 2.6 guarded solver is a new revision.

## Epistemic status and next research

The 30 ideas are hypotheses. Finite tests verify declared state transitions and algorithms only. Independent blind real-OSS architecture reconstruction, external reviewer isolation, statistical calibration, and a representative population of systems are not established. A genuine control requires separate curator, hidden truth key, identical frozen packets/costs, version-matched docs, preregistered metrics and independent scoring; see [prior art and control shortlist](PRIOR_ART.md). Do not combine old Marquez, synthetic tests, and future real controls into one accuracy percentage. No personal profiling, nonpublic access, active system attack, or military use is part of this method.

## Specialist coverage and internal review

26 distinct specialist assignments were completed in waves of agents (not 26 human experts; not external peer review). Role outputs were synthesized into the code, hypothesis register, provenance rules, and validation; no redundant agent-report directory is included.

| Roles | Delivered |
|---|---|
| 01–08 Technical detective, public-source researcher, patent archaeologist, code archaeologist, historian, publication-network analyst, contradiction detective, provenance investigator | Source-admission boundaries, exact revision/cutoff, duplicate/withdrawal and counterexample review |
| 09–13 Hypothesis generator, interdisciplinary synthesizer, alternative-architecture engineer, anomaly hunter, falsifier | 30 falsifiable candidates; hybrid/OTHER counterexamples; objective and cost defects exposed |
| 14–21 Epistemologist, formal logician, Bayesian statistician, information theorist, graph scientist, causal/abductive analyst, temporal modeler, systems architect | Conditional evidence semantics, finite signed rules, exact robust planner, perturbation metric, bitemporal guard, CLI integration |
| 22–26 Algorithm engineer, implementation engineer, verification engineer, benchmark engineer, independent review agent | Executable modules, matched-cost comparisons, exact-version contract pilot, negative controls and independent replay |

Internal review reproduced and corrected: scope placeholders admitting false determinate results; mutable model configuration; unbounded depth fallback; local rather than global secondary cost minimization; ambiguous JSON; missing explicit admission at packet entry; CLI/benchmark disconnection. The final review agent independently compared 500 random finite planner instances against a Pareto-frontier oracle (both worst residual and worst cost matched). No remaining blocking defect was found in the reviewed finite scope. This is supplementary internal evidence, not a population-wide statistical guarantee or independent external certification.
