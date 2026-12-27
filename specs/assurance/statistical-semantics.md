# Контракты математической корректности

<!-- PALPATINE-DIRECT-PASSPORT -->
## Нормативный паспорт контракта

| Поле | Норма для `Контракты математической корректности` |
|---|---|
| Status | CANONICAL assurance contracts. |
| Semantic owner | architecture/data/formal-mathematical-foundations.md и architecture/assurance/mathematical-assurance.md по declared scope |
| Canonical state owner | Evidence Assurance Registry; Evaluation Service; Calibration Service. |
| Thin-waist role | NO. |
| Schema / version | Каждый durable/exchanged object имеет stable ID, `schema_version` и object/version reference; stale write даёт typed `CONFLICT`, semantic change требует migration. |
| Common identity envelope | Применимый subset: `id, schema_version, object_version, actor_ref, purpose_ref, classification_ref, provenance_refs, trace_ref, causation_ref, correlation_ref, content_hash, lifecycle_state`; неприменимость поля должна быть явной. |
| Time | evaluation/observation window и system_time фиксируются; изменение population, assumptions или evidence invalidates result where declared. |
| Provenance | Derived/result objects сохраняют input, transform/model/tool/policy/configuration versions и ultimate source roots where applicable; hash без retained content не доказывает replayability. |
| Authority / purpose | Possession, prompt, source, model output, ToolResult, entitlement или utility не предоставляют authority; consequential command требует local PolicyDecision/DataUseDecision и purpose binding. |
| Classification / privacy | Classification и obligations распространяются на projections, context, export, memory, logs и derived artifacts; downgrade, repurposing и incomplete deletion являются typed failures. |
| Epistemic / uncertainty | Только typed logical support, probability/distribution, credal set, heuristic score, calibration support, causal status или measurement uncertainty; universal confidence запрещён. |
| Lifecycle | Разрешены только локально перечисленные transitions; неуказанный переход запрещён. Если lifecycle не объявлен, committed object immutable и заменяется новой версией, а не silent overwrite. |
| Typed failures | Минимально различаются `INVALID, DENIED, CONFLICT, FAILED, TIMED_OUT, CANCELLED, BUDGET_EXHAUSTED, INSUFFICIENT_SUPPORT, DEGRADED`; `EFFECT_UNKNOWN` используется только при возможном внешнем effect. |
| Idempotency / retry | Command объявляет idempotency scope; duplicate delivery не создаёт второй logical transition. Retry разрешён только при доказанной safety/idempotency или после reconciliation. |
| Trace / audit | Material transition сохраняет trace, causation, actor/policy/configuration refs и canonical owner event; consequential record не полагается на sampled telemetry. |
| Compatibility / recovery | Additive fields допустимы только при safe-ignore/reject rule; owner/state/meaning/order/failure changes breaking. Нужны compatibility test, migration и rollback либо forward recovery. |
| Verification | MAT-01..MAT-05, CAL-01..CAL-02, EVAL-01..EVAL-03.; полный fault oracle и gate — `architecture/assurance/verification-matrix.md`. |

Status: **CANONICAL assurance contracts**.  
Semantic owners: `architecture/data/formal-mathematical-foundations.md` and `architecture/assurance/mathematical-assurance.md` by declared scope.  
State owners: Evidence Assurance Registry; Evaluation Service; Calibration Service.  
Thin-waist role: NO.  
Conforms to: `../contract-standard.md`.
Verification references: MAT-01..MAT-05, CAL-01..CAL-02, EVAL-01..EVAL-03.

## `EvidenceDependency`

Поля: `dependency_id`, `from_evidence_or_artifact_ref`, `to_ref`, `dependency_type`, `ultimate_origin_refs`, `strength_or_status`, `method_version`, `assumptions`, `valid_time`, `system_time`, `review_ref?`.

## `FusionAssessment`

Поля: `fusion_assessment_id`, `target_claim_ref`, `input_refs`, `dependency_graph_version`, `n_raw`, `n_unique_origins`, `effective_sample_size_ref?`, `method_version`, `assumptions`, `support_result_ref`, `limitations`, `created_at`.

## `EffectiveSampleSizeAssessment`

Поля: `ess_id`, `estimand_ref`, `input_unit_refs`, `n_raw`, `n_unique_origins`, `estimator_type`, `weights_ref?`, `correlation_or_cluster_model_ref?`, `assumptions`, `n_effective_or_interval`, `uncertainty`, `method_version`, `created_at`.

## `TypedUncertaintyAssessment`

Поля: `assessment_id`, `uncertainty_type`, `target_definition`, `conditioning_information_ref`, `population_or_reference_class`, `method_version`, `horizon?`, `base_rate?`, `sample_manifest_ref?`, `dependency_assumptions`, `estimate_or_distribution`, `interval_or_uncertainty`, `calibration_cohort_ref?`, `applicability_scope`, `limitations`.

## `CoverageAssertion`

Поля: `coverage_assertion_id`, `target_universe_ref_and_version`, `observation_unit`, `scope`, `time_range`, `collection_mechanism`, `inclusion_exclusion`, `denominator_or_completeness_interval`, `known_blind_spots`, `missingness_categories`, `negative_inference_allowed`, `method_version`, `temporal_version`.

## `DecisionProblem`

Поля: `decision_problem_id`, `world_read_fence_ref`, `alternatives`, `state_or_parameter_model_ref`, `utility_or_loss_definition`, `risk_constraints`, `decision_owner`, `horizon`, `model_validity_scope`.

## `AcquisitionDecision`

Поля: `acquisition_decision_id`, `decision_problem_ref`, `candidate_set`, `feasible_set_after_policy`, `selection_method`, `evsi_or_heuristic_score_refs`, `selection_propensity_or_reason`, `cost_budget_refs`, `stop_rule`, `failed_attempt_refs`, `chosen_action_or_stop`, `created_at`.

## `EvaluationDatasetManifest`

Поля: `dataset_manifest_id`, `case_refs`, `ultimate_root_clusters`, `time_range`, `population_scope`, `selection_policy`, `label_definition_ref`, `censoring_missingness`, `integrity_digest`, `created_at`.

## `SplitManifest`

Поля: `split_manifest_id`, `train_manifest_ref`, `replay_manifest_ref`, `held_out_manifest_ref`, `adversarial_manifest_ref`, `grouping_root`, `temporal_boundary`, `non_overlap_proof_ref`, `contamination_check_ref`, `owner_ref`, `digest`.

## Инварианты

- UNKNOWN dependence не считается independent.
- Estimator и assumptions обязательны; одно поле `confidence` запрещено как универсальное.
- Coverage относится к versioned universe и времени.
- Authority/policy исключают acquisition из feasible set, а не уменьшают score.
- Splits не делят один ultimate information root между train и test.
