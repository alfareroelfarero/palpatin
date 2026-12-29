# Independent primary-source scope cross-checks — 29 December 2026

Lead reread these public document excerpts using public web search on 29 December. Existing observation dates and statuses stay unchanged. These rechecks do not establish deployment, historical validity or private mechanisms.

1. **S-101 / O-087** — [Funnel batch pipelines, Live and replacement Funnel pipelines](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines), rendered lines 562–575. The document describes coexistence during preparation, followed by replacement after a successful run. It does not specify a universally atomic multi-store switch, a crash protocol or all reader-version guarantees. V05, I05/I06 distinguish this from C-009/U-02.
2. **S-052 / O-004** — [Apollo technical overview, Hubs and Spokes](https://www.palantir.com/docs/apollo/core/overview), rendered lines 179–195. Available releases, constraints and observed state bound plan selection; a single uniquely specified target state is not required. V19 and I22 keep the Foundry resource-release bridge opaque (C-019/U-10).
3. **S-113 / O-005** — [Ontology peering, Types of ontology data peering](https://www.palantir.com/docs/foundry/peer-manager/ontology-peering-overview), rendered lines 1397–1421. Source-data movement is one-way under the documented setup; action-data peering may be two-way, with eventual consistency and acknowledgement-based retries. The claim is not a general merge or atomicity guarantee. V20, I24–I26 separate directions and data types.

All are one vendor evidence root, not three independent witnesses of deployed behavior. These are document-scope checks, not vendor execution. The original source rows, claim graph and timestamps remain canonical.
