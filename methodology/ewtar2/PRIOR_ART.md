# Prior art and source-admission boundaries

This is a scoped method comparison based on identified academic primary sources and official specifications, not a systematic literature review or a novelty claim. A publisher abstract establishes its stated subject, not a complete theorem proof; the prototype independently tests finite claims.

| Family | Primary reference | Relationship to this candidate |
|---|---|---|
| Truth maintenance | [J. de Kleer, An assumption-based TMS (1986)](https://doi.org/10.1016/0004-3702(86)90080-9) | Assumption-labelled derivations and competing contexts predate this research; the signed finite closure is a narrow educational implementation, not a full ATMS. |
| Evidence functions | [G. Shafer, A Mathematical Theory of Evidence (1976)](https://press.princeton.edu/books/paperback/9780691100425/a-mathematical-theory-of-evidence) | Multiple compatible worlds are not a new uncertainty primitive. No belief mass or independence probability is assigned by this candidate. |
| Active identification | [R. Nowak, Generalized Binary Search](https://nowak.ece.wisc.edu/gbs.pdf) | Hypothesis splitting is established; compare to static and greedy selection, not naive source voting. |
| Adaptive optimization | [D. Golovin and A. Krause, Adaptive Submodularity](https://arxiv.org/abs/1003.3967) | Greedy guarantees hold under specified assumptions; the finite minimax objective here makes no such general claim. |
| Bayesian active learning | [Golovin et al., Near-Optimal Bayesian Active Learning with Noisy Observations (2010)](https://proceedings.neurips.cc/paper_files/paper/2010/hash/1e6e0a04d20f50967c64dac2d639a577-Abstract.html) | Bayesian design is an alternative under justified priors and noise models, not used as a fabricated confidence score. |
| Decision tree complexity | [Hyafil and Rivest (1976)](https://doi.org/10.1016/0020-0190(76)90095-8) | Optimal binary decision trees have established complexity barriers. The local bounded exact planner makes only finite-model optimality claims. |
| Provenance | [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) | Distinguish citation, derivation, quotation, revision and primary source. A graph edge is not automatically proof. |
| Patent-family provenance | [EPO patent families](https://www.epo.org/en/searching-for-patents/helpful-resources/first-time-here/patent-families), [WIPO PCT art. 21](https://www.wipo.int/en/web/pct-system/texts/articles/a21), [USPTO patent policy](https://www.uspto.gov/ip-policy/patent-policy/patents) | Family and priority, filing, public disclosure and grant dates are distinct. Disclosure and grant do not establish deployment. |
| Publication graph | [Kessler (1963)](https://doi.org/10.1002/asi.5090140103), [Small (1973)](https://doi.org/10.1002/asi.4630240406) | Bibliographic coupling and co-citation are discovery signals; not new independent observations. |
| Versioning | [git-commit-tree](https://git-scm.com/docs/git-commit-tree), [git-merge-base](https://git-scm.com/docs/git-merge-base), [git-diff options](https://git-scm.com/docs/diff-options) | A timestamp does not certify publication or deployment. A commit ancestor does not prove a feature survives a later revert. Rename similarity is heuristic. |

## Guard against evidence laundering

Review only authorized public technical artifacts. Keep immutable bytes/version and locus, publication, revision, acquisition, review and valid-time separate. A publication relation (citations, author attribution) can prioritize reading but cannot promote an assertion or supply an independent observation. Do not collect personal profiles or infer private organizational ownership. Preserve exact prior statuses and treat unknown root dependence conservatively.

## Prospective real-system control (not executed here)

Candidate public software: [Airflow 2.10.5](https://airflow.apache.org/docs/apache-airflow/2.10.5/core-concepts/overview.html) (source revision b93c3db6b1641b0840bd15ac7d05bc58ff2cccbf), [PostgreSQL 17 logical replication](https://www.postgresql.org/docs/17/logical-replication-architecture.html) (17.9 source 6d396980fc5aed4f1a525e0bd75cb16b25ed40ca), [SQLite WAL](https://sqlite.org/wal.html) (3.46.0 source bebe2d8be8acfd02592c4972f4ba32c3b4e4a33f), [Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) (7.2.7 source ba181057223b04aba580a01b1b36662430aea4a0). Moving documentation must be version-matched and frozen before admission; source commits alone do not prove that match. Use separate curator, truth-key keeper and isolated reconstruction context, freeze keys and output chronology, compare matched time/tokens/query costs, and retain all results. This shortlist is not external validation.
