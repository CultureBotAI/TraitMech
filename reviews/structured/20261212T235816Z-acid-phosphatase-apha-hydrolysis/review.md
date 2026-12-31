# Acid phosphatase: representative AphA hydrolysis

- Review: 20261212T235816Z-acid-phosphatase-apha-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T23:05:06Z
- Finished UTC: 2026-12-12T23:58:16Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the complete representative bacterial AphA mechanism and its chemical and organismal scope, while retaining separate SapM and soil-isolate phenotype evidence, source-access limits and the substrate-summary disagreement.

## Scope And Provenance

Complete record and its six graph edges, source evidence, protein reference, discussions, history and affected generated products.

Selection: One complete trait record; no sampled-edge or whole-family completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ebbb1c39a00602e7f9a35cc9f0935a12b1ea5789.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000142 | data/traits/physiology/acid_phosphatase_activity.yaml | maintained | acid phosphatase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000142 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000142 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000142 | Public inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000142 | Record and rendered scientific fields agree; unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000142 | Fourteen selected originals and immutable local library records verify; thirteen exact quotations checked. Pending is not shared. |
| candidate-science | passed | True | traitmech:000142 | The repaired candidate passes graph, predicate, snippet, anchor, closed-schema and grounding checks; initial failed canary retained. |
| focused-uniprot | passed | True | traitmech:000142 | P0AE22 passed the native audit for accession, taxon, status, entry/sequence versions and proteome. |

## Scientific And Domain Assessments

### Phenotype versus molecular function

identity: supported. Targets: traitmech:000142.

The physiological phenotype remains a child of phenotype and retains its PROPOSED identifier. GO0003993 describes a molecular function and is not asserted as an exact TraitRecord xref. The retained SapM example is supported at abstract scope; the canonical M. tuberculosis taxon is not reassigned.

### AphA family and activity

graph: supported. Targets: traitmech:000142.

Node0 and edge0 connect the taxon-agnostic AphA family to phosphomonoester hydrolysis. The native InterPro family differs from the broader class-B-like/HAD parents. Primary biochemical activity, rather than sequence membership alone, supports the edge. The mechanism is representative, not a universal acid-phosphatase protein requirement.

### AMP hydrolysis inputs and products

graph: supported. Targets: traitmech:000142.

Edges1–4 represent AMP and water inputs and adenosine and phosphate outputs. Table2/HPLC support AMP-to-adenosine conversion; the phosphate assay is distinct. Water participation is the chemical interpretation of hydrolysis, not an independent water-consumption measurement. AMP(2-) plus water balances adenosine plus HPO4(2-) as reference forms; actual protonation mixtures at pH6 were not measured.

### Conditional biochemical readout

evidence: supported. Targets: traitmech:000142.

Edge5 links the represented acidic enzyme activity to the phenotype. Purified recombinant AphA was assayed at pH6/37C; HPLC standards and zero-time blanks support product identification. Three independent measurements are stated, without establishing independent culture replication. Negative substrates remain assay-bounded; docking, native metal identity and nutritional benefit are not direct graph edges.

### Demerge, source strain and expression host

grounding: supported. Targets: traitmech:000142.

P32697 is inactive/demerged. P0AE22 entry148/sequence1 is the current reviewed E. coli K12 reference with MG1655 primary citations and a reference-proteome link; P0AE23 is Shigella and is excluded despite identical listed sequences. MG1655 gene source, DH5alpha(pATac) expression host, 237-residue precursor and purified protein are distinguished. Exact experimental-stock sequence authentication is not claimed.

### SapM and selected soil isolates

evidence: supported. Targets: traitmech:000142.

SapM culture-filtrate localization is supported by the complete native abstract; the replacement quotation matches it. Soil Methods2.8/Results3.3/Table2 support API ZYM acid-phosphatase positivity in three isolates selected for high urease activity. This does not identify AphA or establish active secretion. Conflicting nearest-relative percentages prevent exact taxon expansion. Source JATS says is-retracted=no, without an exhaustive retraction audit.

### Physiological role and source conflict

completeness: supported. Targets: traitmech:000142.

All six represented edges have source-scoped evidence. The representative-mechanism gap is resolved while the trait-level ontology gap remains open. Native nucleotide-scavenging benefit relative to CpdB/UshA is unresolved. UniProt states no glucose-6-phosphate activity whereas primary Table1 gives low nonzero activity; the contradiction remains explicit and the graph does not adopt that blanket negative.

### Sources, guarded mutation and complete checks

provenance: supported. Targets: traitmech:000142.

Fourteen source objects and immutable library records plus thirteen exact evidence occurrences accompany the guarded curation event and append-only history. The initial canary findings were corrected and the fresh canary, native protein audit, maintained regeneration, product verification and committed-source QC passed. Publication receipts remain pending. No paid calls, independent sign-off or status promotion occurred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:P32697-json; https://rest.uniprot.org/uniprotkb/P32697.json | context_only | Complete native237-byte inactive entry inspected. P32697 is DEMERGED to P0AE22 and P0AE23; no current protein sequence, entry version or taxon is supplied by this object. |
| source-2 | source:uniprot:P0AE22-json; https://rest.uniprot.org/uniprotkb/P0AE22.json | context_only | Native identity, versions, organism, sequence and processing annotations, function/catalytic/cofactor context, selected study strain links and family/proteome references inspected. No new primary validation of residue mechanisms or all linked structural papers. |
| source-3 | source:uniprot:P0AE23-json; https://rest.uniprot.org/uniprotkb/P0AE23.json | context_only | Native identity, versions, organism, sequence and processing annotations, function/catalytic/cofactor context, selected study strain links and family/proteome references inspected. No new primary validation of residue mechanisms or all linked structural papers. |
| source-4 | source:ols:GO0003993-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003993 | context_only | Complete native OLS term object inspected, including active identity, reaction definition and database cross-references. |
| source-5 | source:interpro:IPR010025-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010025/ | context_only | Full native family entry, hierarchy, annotation and citation list read; P0AE22 membership checked. This is curated family identity, not new primary experimental evidence for every family member. |
| source-6 | source:chebi:CHEBI16027-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/16027/ | context_only | Native released identity, definition, formula, formal charge, beta-D ribose stereochemistry and full InChI inspected. Registry reference forms are not a measurement of protonation states at assay pH6. |
| source-7 | source:chebi:CHEBI16335-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/16335/ | context_only | Native released identity, definition, formula, formal charge, beta-D ribose stereochemistry and full InChI inspected. Registry reference forms are not a measurement of protonation states at assay pH6. |
| source-8 | source:chebi:CHEBI456215-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/456215/ | context_only | Native released identity, definition, formula, formal charge, beta-D ribose stereochemistry and full InChI inspected. Registry reference forms are not a measurement of protonation states at assay pH6. |
| source-9 | doi:10.1111/j.1574-6968.1997.tb10192.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9011040+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native abstract and bibliographic metadata read. Cloning/expression links the MG1655 aphA gene to phosphomonoesterase activity. Full Methods, figures and original construct sequence were not acquired. |
| source-10 | doi:10.1128/jb.182.23.6850-6853.2000; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11073936+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native abstract and relevant bibliographic metadata read. Supports the culture-filtrate SapM example and acid-phosphatase identity. The fullTextXML attempt failed with HTTP500; detailed Methods and original figures remain uninspected. |
| source-11 | doi:10.1155/2021/8888641; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML | supports | Native JATS identity, license, abstract, Methods, Results including Table2, selection and taxonomic comparison inspected. Relevant Results were reread after a truncated whole-body display. Original figure pixels and underlying isolate data not inspected. |
| source-12 | source:web:acph-apha2006-repository-pdf-extraction; https://hdl.handle.net/2108/37930#page=1 | supports | Two actual cached article responses cover extracted lines0-263; main text, Methods, Results, Discussion, all three tables and figure captions were read. One distinct repository landing response supplies metadata. Native PDF bytes, original figure pixels and raw data remain unavailable. |
| source-13 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native identity, definition, formula, charge and full InChI inspected. Water and hydrogenphosphate are reference forms; AMP hydrolysis consumes water by chemical interpretation, not an independent solvent-consumption assay. Phosphate protonation at assay pH6 was not measured. |
| source-14 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native identity, definition, formula, charge and full InChI inspected. Water and hydrogenphosphate are reference forms; AMP hydrolysis consumes water by chemical interpretation, not an independent solvent-consumption assay. Phosphate protonation at assay pH6 was not measured. |

## Limits And Additional Notes

- Author self-review, not independent or human scientific sign-off. No paid research, agents, PRs, merges or mapping-status promotion.
- One representative enzyme mechanism does not establish AphA dependence in every acid-phosphatase-positive microbe. SapM and selected soil isolates remain separate phenotype evidence.
- The 2006 primary article was inspected as retained cached article text including Methods, Results, Tables1–3 and Discussion. Both native PDF routes returned403. Original figure pixels, raw measurements and supplemental material were not acquired; generated visual descriptions were not treated as primary quotations.
- The 1997 gene-identification abstract supports MG1655 AphA identity. The later biochemical enzyme was recombinantly expressed in DH5alpha(pATac). Reviewed K12 P0AE22 is a sequence reference, not authentication of the experimental stock. P32697 is inactive/demerged; its Shigella successor P0AE23 is not an E. coli example.
- Assays at pH6 and37C use HPLC standards and zero-time blanks; phosphate and p-nitrophenol assays have distinct readouts. Three independent measurements are not stated independent cultures. Kinetic efficiency and turnover are distinct. Negative-substrate results are bounded by tested conditions.
- AMP(2-)+H2O -&gt; adenosine+HPO4(2-) is balanced as reference chemistry. Protonation distributions, exact native metal occupancy and a water-consumption measurement are not established. Docking and physiological nucleotide scavenging remain unresolved. Transphosphorylation is not represented as hydrolysis.
- P0AE22 entry148 states no glucose-6-phosphate activity; primary Table1 reports a low nonzero value. The graph uses the supported AMP reaction and retains this disagreement explicitly.
- SapM fullTextXML retrieval failed with HTTP500. The complete abstract supports the existing culture-filtrate example; the record quotation now matches that abstract. Detailed SapM Methods and figures remain uninspected.
- The soil-isolate paper was inspected as native JATS with Methods and relevant Results/Table2. Three isolates were selected for high urease activity from20 screened isolates, themselves selected from153 colonies. API ZYM positivity does not identify an enzyme or establish active secretion. Conflicting nearest-relative percentages preclude exact species reassignment. JATS says is-retracted=no; no exhaustive retraction-registry audit is claimed.
- All14 selected source objects and immutable local library records verify. Their current receipts show publication pending, not confirmed sharing. Water provider acquisition time is unknown and is not replaced by library import time. Empty catalog results and failed remote gets do not establish remote absence. Recorded CBORG budget failures and Elsevier429 were respected without new retries.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T235816Z-acid-phosphatase-apha-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Acid phosphatase: representative AphA hydrolysis'
started_at: '2026-12-12T23:05:06Z'
finished_at: '2026-12-12T23:58:16Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess the complete representative bacterial AphA mechanism and its chemical
  and organismal scope, while retaining separate SapM and soil-isolate phenotype evidence,
  source-access limits and the substrate-summary disagreement.
source:
  git_revision: ebbb1c39a00602e7f9a35cc9f0935a12b1ea5789
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 5bf51f9e83e0f5a0943f49c455beb0a7fb080f7e57841ac5d569a2822be380a3
    role: context
  - path: app/dashboard/priority.json
    sha256: 7841bf2f1901f1002d85c89d6cc512023e57fd3583c71be7bed7657d375c06a5
    role: context
  - path: app/discussions/data.js
    sha256: a13f4ef659feb7144182e5c795f6366c4ebd5de772fad199545a16044dff46ac
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/acid_phosphatase_activity.yaml
    sha256: 46b352bd695c358c3ad5a966ac51a5796b64c749ddc50d42a534834f22cfe81f
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/acid_phosphatase_activity/2026-12-12T233932Z-codex-b719da.yaml
    sha256: 3fcdeceee110d231d8f90360f4835ccb23c8eabd9ff34aca9b8639b2f58d8549
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 2335e6a5a2e7aad89e7e1721a51f9e2e31f4adb20b7c41b0cae37c01b8f20327
    role: context
  - path: pages/category/physiology.html
    sha256: c666728745353f7e0be3a4f75b4b493ed3ed025e23c66290725ea9c9fea47b8c
    role: context
  - path: pages/data/traits.json
    sha256: c72d1b00eec1b82d9a2b09e81137d378f859cfeba735f7b73ac32d86e6632f4c
    role: context
  - path: pages/traits/physiology/acid_phosphatase_activity.html
    sha256: a15155e762d1abefd60a45a5701ef5c11fd225980ae1365c7381a1b2baaa5a61
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 46893da0a04ca4d6b352c57fd15dbbec1f4ca5af407ca59dbbb401bef0ad88d1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 51e42b3b4415192a063fee551ccbea5478d4540ffabbe92e4643b3f336d2a6d7
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 28aff479159b60189994f6d9391b93197b50eaf32e0978d3407fb6b0a57f7b53
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ee61d5bd2adc22228943623324d53911ade9d3bfa15b09165d7f2818150b01de
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 1c45e115fd649c32207cdcdbf786c15ba9fa805f0d95f63bd7cc5a459a5bf74d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b2b3454441d6bab0847f945be5911ed1c56474f43ac18351c518484b10a96d14
    role: context
  - path: research/acid_phosphatase_activity-causal-research-2026-12-12.md
    sha256: fae0028cede680a0969fc256209260720f3806e351f11c267b5b03a519d59f70
    role: context
  - path: research/acid_phosphatase_activity-causal-sources-2026-12-12.json
    sha256: 5fd95bf71d587e98884319e55e69487fe04ef8e715f57eae25d2cc6430ed95df
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000142
  path: data/traits/physiology/acid_phosphatase_activity.yaml
  label: acid phosphatase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record. Definition, identifier,
    parent and PROPOSED status retained.
scope:
  description: Complete record and its six graph edges, source evidence, protein reference,
    discussions, history and affected generated products.
  selection: One complete trait record; no sampled-edge or whole-family completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000142
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other acid-phosphatase enzyme families
    reason: The AphA realization is representative; it is not assigned to SapM, PhoN
      or the selected soil isolates.
  - target: Uninspected source material
    reason: AphA original PDF pixels and raw measurements; full 1997 and SapM articles.
      Cached primary text and native abstracts retain their distinct access scopes.
  - target: Global mapping owners and parent mechanisms
    reason: Identity context checked; shared mappings and the parent record are preserved
      without a new scientific reassessment of the parent graph.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000142
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000142
  command: uv run --offline python .temp/causal-20261210/inspect_acph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Record and rendered scientific fields agree; unrelated protein uses, mapping
    owners and ontology lock are preserved.
  target_ids:
  - traitmech:000142
  command: uv run --offline python .temp/causal-20261210/verify_acph_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen selected originals and immutable local library records verify;
    thirteen exact quotations checked. Pending is not shared.
  target_ids:
  - traitmech:000142
  command: uv run --offline python .temp/causal-20261210/verify_acph_sources_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: The repaired candidate passes graph, predicate, snippet, anchor, closed-schema
    and grounding checks; initial failed canary retained.
  target_ids:
  - traitmech:000142
  command: uv run --offline python .temp/causal-20261210/check_acph_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P0AE22 passed the native audit for accession, taxon, status, entry/sequence
    versions and proteome.
  target_ids:
  - traitmech:000142
  command: uv run --offline python .temp/causal-20261210/run_acph_protein_check_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:P32697-json
  locator: https://rest.uniprot.org/uniprotkb/P32697.json
  accessed_at: '2026-12-12T23:16:56.027649Z'
  support: context_only
  summary: Complete native237-byte inactive entry inspected. P32697 is DEMERGED to
    P0AE22 and P0AE23; no current protein sequence, entry version or taxon is supplied
    by this object.
  snapshot_sha256: a4d7f5d96eeac4a1072d8ccd22103971b2fd3591f772025738710fbba5624570
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P0AE22-json
  locator: https://rest.uniprot.org/uniprotkb/P0AE22.json
  accessed_at: '2026-12-12T23:19:21.428179Z'
  support: context_only
  summary: Native identity, versions, organism, sequence and processing annotations,
    function/catalytic/cofactor context, selected study strain links and family/proteome
    references inspected. No new primary validation of residue mechanisms or all linked
    structural papers.
  snapshot_sha256: 534c075289009d1a46cf729d400205de16847fe5973a6f91e0556f4ee49b2eff
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P0AE23-json
  locator: https://rest.uniprot.org/uniprotkb/P0AE23.json
  accessed_at: '2026-12-12T23:19:21.747014Z'
  support: context_only
  summary: Native identity, versions, organism, sequence and processing annotations,
    function/catalytic/cofactor context, selected study strain links and family/proteome
    references inspected. No new primary validation of residue mechanisms or all linked
    structural papers.
  snapshot_sha256: ac0007a2f35ad3bee027d0250f0603aa50e87c93327d6ffa64dde6b21b9d3f46
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0003993-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003993
  accessed_at: '2026-12-12T23:16:56.430352Z'
  support: context_only
  summary: Complete native OLS term object inspected, including active identity, reaction
    definition and database cross-references.
  snapshot_sha256: a7b7fdbf10aa6da84ac7bc3ab5cbdaaa38013b89b1d2ee8327ae7779e41c0b62
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR010025-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010025/
  accessed_at: '2026-12-12T23:27:39.335619Z'
  support: context_only
  summary: Full native family entry, hierarchy, annotation and citation list read;
    P0AE22 membership checked. This is curated family identity, not new primary experimental
    evidence for every family member.
  snapshot_sha256: 43cb9f620b05d7892977143d9e8519344effc8cfc22704979df181a43e4ee6ee
- evidence_id: source-6
  kind: database
  reference: source:chebi:CHEBI16027-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/16027/
  accessed_at: '2026-12-12T23:27:39.766297Z'
  support: context_only
  summary: Native released identity, definition, formula, formal charge, beta-D ribose
    stereochemistry and full InChI inspected. Registry reference forms are not a measurement
    of protonation states at assay pH6.
  snapshot_sha256: 99075fb65f29d2cee194d5936222b7be78845bca51baad3fb9c38f3c844977f1
- evidence_id: source-7
  kind: database
  reference: source:chebi:CHEBI16335-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/16335/
  accessed_at: '2026-12-12T23:27:40.211769Z'
  support: context_only
  summary: Native released identity, definition, formula, formal charge, beta-D ribose
    stereochemistry and full InChI inspected. Registry reference forms are not a measurement
    of protonation states at assay pH6.
  snapshot_sha256: 0160c3a351ad73ba01e5a062a300a428f7faad84127ea24ae3783b9ba56b16c8
- evidence_id: source-8
  kind: database
  reference: source:chebi:CHEBI456215-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/456215/
  accessed_at: '2026-12-12T23:27:40.674887Z'
  support: context_only
  summary: Native released identity, definition, formula, formal charge, beta-D ribose
    stereochemistry and full InChI inspected. Registry reference forms are not a measurement
    of protonation states at assay pH6.
  snapshot_sha256: ec01487109d88750bc1c0b149f750bf93fe7f44f5c519711641f2579942da36c
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1111/j.1574-6968.1997.tb10192.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9011040+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T23:27:41.124945Z'
  support: supports
  summary: Complete native abstract and bibliographic metadata read. Cloning/expression
    links the MG1655 aphA gene to phosphomonoesterase activity. Full Methods, figures
    and original construct sequence were not acquired.
  snapshot_sha256: 1da05db19cbaf745c6e597c34934ee10663ef98892f98659b8c3a6e01871f9f3
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1128/jb.182.23.6850-6853.2000
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11073936+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T23:29:11.404879Z'
  support: supports
  summary: Complete native abstract and relevant bibliographic metadata read. Supports
    the culture-filtrate SapM example and acid-phosphatase identity. The fullTextXML
    attempt failed with HTTP500; detailed Methods and original figures remain uninspected.
  snapshot_sha256: 3bf0620a5e55e93db8f38d3933626db5f885ab8fb661c4428144d5397b712cc1
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1155/2021/8888641
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML
  accessed_at: '2026-12-12T23:27:41.540748Z'
  support: supports
  summary: Native JATS identity, license, abstract, Methods, Results including Table2,
    selection and taxonomic comparison inspected. Relevant Results were reread after
    a truncated whole-body display. Original figure pixels and underlying isolate
    data not inspected.
  snapshot_sha256: 233c3e19323c48ff662ae8b0a73996106c27a0e6f6a0aaef0b69a1ab227eb1fc
- evidence_id: source-12
  kind: primary_source
  reference: source:web:acph-apha2006-repository-pdf-extraction
  locator: https://hdl.handle.net/2108/37930#page=1
  accessed_at: '2026-12-12T23:36:04.649348Z'
  support: supports
  summary: Two actual cached article responses cover extracted lines0-263; main text,
    Methods, Results, Discussion, all three tables and figure captions were read.
    One distinct repository landing response supplies metadata. Native PDF bytes,
    original figure pixels and raw data remain unavailable.
  snapshot_sha256: f76b6f680d636c3c2fc8a460559083ab6627c59c5ab1e15cf51e1e9517264733
- evidence_id: source-13
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T23:36:04.649947Z'
  support: context_only
  summary: Native identity, definition, formula, charge and full InChI inspected.
    Water and hydrogenphosphate are reference forms; AMP hydrolysis consumes water
    by chemical interpretation, not an independent solvent-consumption assay. Phosphate
    protonation at assay pH6 was not measured.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T23:36:04.650509Z'
  support: context_only
  summary: Native identity, definition, formula, charge and full InChI inspected.
    Water and hydrogenphosphate are reference forms; AMP hydrolysis consumes water
    by chemical interpretation, not an independent solvent-consumption assay. Phosphate
    protonation at assay pH6 was not measured.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
assessments:
- assessment_id: identity
  area: identity
  topic: Phenotype versus molecular function
  outcome: supported
  summary: The physiological phenotype remains a child of phenotype and retains its
    PROPOSED identifier. GO0003993 describes a molecular function and is not asserted
    as an exact TraitRecord xref. The retained SapM example is supported at abstract
    scope; the canonical M. tuberculosis taxon is not reassigned.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-10
  - source-4
- assessment_id: enzyme-function
  area: graph
  topic: AphA family and activity
  outcome: supported
  summary: Node0 and edge0 connect the taxon-agnostic AphA family to phosphomonoester
    hydrolysis. The native InterPro family differs from the broader class-B-like/HAD
    parents. Primary biochemical activity, rather than sequence membership alone,
    supports the edge. The mechanism is representative, not a universal acid-phosphatase
    protein requirement.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-5
  - source-9
  - source-12
  - source-4
- assessment_id: chemical-participants
  area: graph
  topic: AMP hydrolysis inputs and products
  outcome: supported
  summary: Edges1–4 represent AMP and water inputs and adenosine and phosphate outputs.
    Table2/HPLC support AMP-to-adenosine conversion; the phosphate assay is distinct.
    Water participation is the chemical interpretation of hydrolysis, not an independent
    water-consumption measurement. AMP(2-) plus water balances adenosine plus HPO4(2-)
    as reference forms; actual protonation mixtures at pH6 were not measured.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-12
  - source-8
  - source-6
  - source-7
  - source-13
  - source-14
- assessment_id: assay-and-phenotype
  area: evidence
  topic: Conditional biochemical readout
  outcome: supported
  summary: Edge5 links the represented acidic enzyme activity to the phenotype. Purified
    recombinant AphA was assayed at pH6/37C; HPLC standards and zero-time blanks support
    product identification. Three independent measurements are stated, without establishing
    independent culture replication. Negative substrates remain assay-bounded; docking,
    native metal identity and nutritional benefit are not direct graph edges.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-12
- assessment_id: protein-identity
  area: grounding
  topic: Demerge, source strain and expression host
  outcome: supported
  summary: P32697 is inactive/demerged. P0AE22 entry148/sequence1 is the current reviewed
    E. coli K12 reference with MG1655 primary citations and a reference-proteome link;
    P0AE23 is Shigella and is excluded despite identical listed sequences. MG1655
    gene source, DH5alpha(pATac) expression host, 237-residue precursor and purified
    protein are distinguished. Exact experimental-stock sequence authentication is
    not claimed.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-9
  - source-12
- assessment_id: existing-phenotype-evidence
  area: evidence
  topic: SapM and selected soil isolates
  outcome: supported
  summary: SapM culture-filtrate localization is supported by the complete native
    abstract; the replacement quotation matches it. Soil Methods2.8/Results3.3/Table2
    support API ZYM acid-phosphatase positivity in three isolates selected for high
    urease activity. This does not identify AphA or establish active secretion. Conflicting
    nearest-relative percentages prevent exact taxon expansion. Source JATS says is-retracted=no,
    without an exhaustive retraction audit.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-10
  - source-11
- assessment_id: remaining-gaps
  area: completeness
  topic: Physiological role and source conflict
  outcome: supported
  summary: All six represented edges have source-scoped evidence. The representative-mechanism
    gap is resolved while the trait-level ontology gap remains open. Native nucleotide-scavenging
    benefit relative to CpdB/UshA is unresolved. UniProt states no glucose-6-phosphate
    activity whereas primary Table1 gives low nonzero activity; the contradiction
    remains explicit and the graph does not adopt that blanket negative.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-12
  - source-2
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Sources, guarded mutation and complete checks
  outcome: supported
  summary: Fourteen source objects and immutable library records plus thirteen exact
    evidence occurrences accompany the guarded curation event and append-only history.
    The initial canary findings were corrected and the fresh canary, native protein
    audit, maintained regeneration, product verification and committed-source QC passed.
    Publication receipts remain pending. No paid calls, independent sign-off or status
    promotion occurred.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - source-12
  - source-9
  - source-10
  - source-11
  - source-2
findings: []
actions: []
links:
- research/acid_phosphatase_activity-causal-sources-2026-12-12.json
- research/acid_phosphatase_activity-causal-research-2026-12-12.md
- history/records/acid_phosphatase_activity/2026-12-12T233932Z-codex-b719da.yaml
limitations:
- Author self-review, not independent or human scientific sign-off. No paid research,
  agents, PRs, merges or mapping-status promotion.
- One representative enzyme mechanism does not establish AphA dependence in every
  acid-phosphatase-positive microbe. SapM and selected soil isolates remain separate
  phenotype evidence.
- The 2006 primary article was inspected as retained cached article text including
  Methods, Results, Tables1–3 and Discussion. Both native PDF routes returned403.
  Original figure pixels, raw measurements and supplemental material were not acquired;
  generated visual descriptions were not treated as primary quotations.
- The 1997 gene-identification abstract supports MG1655 AphA identity. The later biochemical
  enzyme was recombinantly expressed in DH5alpha(pATac). Reviewed K12 P0AE22 is a
  sequence reference, not authentication of the experimental stock. P32697 is inactive/demerged;
  its Shigella successor P0AE23 is not an E. coli example.
- Assays at pH6 and37C use HPLC standards and zero-time blanks; phosphate and p-nitrophenol
  assays have distinct readouts. Three independent measurements are not stated independent
  cultures. Kinetic efficiency and turnover are distinct. Negative-substrate results
  are bounded by tested conditions.
- AMP(2-)+H2O -> adenosine+HPO4(2-) is balanced as reference chemistry. Protonation
  distributions, exact native metal occupancy and a water-consumption measurement
  are not established. Docking and physiological nucleotide scavenging remain unresolved.
  Transphosphorylation is not represented as hydrolysis.
- P0AE22 entry148 states no glucose-6-phosphate activity; primary Table1 reports a
  low nonzero value. The graph uses the supported AMP reaction and retains this disagreement
  explicitly.
- SapM fullTextXML retrieval failed with HTTP500. The complete abstract supports the
  existing culture-filtrate example; the record quotation now matches that abstract.
  Detailed SapM Methods and figures remain uninspected.
- The soil-isolate paper was inspected as native JATS with Methods and relevant Results/Table2.
  Three isolates were selected for high urease activity from20 screened isolates,
  themselves selected from153 colonies. API ZYM positivity does not identify an enzyme
  or establish active secretion. Conflicting nearest-relative percentages preclude
  exact species reassignment. JATS says is-retracted=no; no exhaustive retraction-registry
  audit is claimed.
- All14 selected source objects and immutable local library records verify. Their
  current receipts show publication pending, not confirmed sharing. Water provider
  acquisition time is unknown and is not replaced by library import time. Empty catalog
  results and failed remote gets do not establish remote absence. Recorded CBORG budget
  failures and Elsevier429 were respected without new retries.
tags:
- microbiology
- acid-phosphatase
- apha
- enzyme-function
- protein-identity
- assay-scope
```
