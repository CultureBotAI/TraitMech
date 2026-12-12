# Reductive TCA: reaction variants and experimental scope

- Review: 20261212T101242Z-rtca-reaction-variants-and-assay-scope
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T09:44:17Z
- Finished UTC: 2026-12-12T10:12:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate core rTCA acetyl-CoA synthesis, citrate-cleavage alternatives and downstream pyruvate assimilation. Correct the oxygen restriction, protein/activity identity and Aquifex assay overgeneralizations while retaining source limits and historical-stock uncertainty.

## Scope And Provenance

All 28 nodes and 44 edges, both current protein examples, record evidence, canonical examples, definition changes, preserved identity fields, provenance and affected generated products.

Selection: The single rTCA target was reviewed without sampling; related carbon-fixation traits remain separate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3be4a3c7fe727d7e945500da784eef1689bdeafa.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000021 | data/traits/metabolism/reductive_tca_cycle.yaml | maintained | reductive tricarboxylic acid cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000021 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000021 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000021 | Declared public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000021 | Rendered scientific fields, search record, definition indexes and unrelated protein-audit uses verified. |
| source-integrity | passed | True | traitmech:000021 | Twenty-five originals, immutable library objects, records and pending receipts verified. |
| candidate-science | passed | True | traitmech:000021 | Forty-eight source-exact excerpts, typed graph, selected ACL balance and assay boundaries checked. |
| focused-uniprot | passed | True | traitmech:000021 | Both current component examples passed live checks with zero findings. |

## Scientific And Domain Assessments

### Core cycle and downstream assimilation

graph: supported. Targets: traitmech:000021.

rtca_cycle outputs acetyl_coa and regenerates oxaloacetate through alternative cleavage routes. rtca_pfor_activity consumes that acetyl-CoA but is not asserted to be a core-cycle step. The C4 and citrate-forming aggregates retain secondary evidence and alternative enzyme/cofactor scope.

### Reference chemistry and conflicting proton notation

graph: supported. Targets: traitmech:000021.

rtca_acl_activity has three inputs and four outputs; selected ChEBI forms balance C37 H49 N12 O36 P6 S1 and charge -11 on each side. GO0003878 includes a proton absent from the UniProt/Rhea-linked equation. The graph records this discrepancy and uses balanced reference ions, not measured assay speciation.

### Assembled AclAB versus distinct CCS and CCL

graph: supported. Targets: traitmech:000021.

atp_citrate_lyase catalyzes an activity supported by paired-component reconstitution. rtca_ccs and rtca_ccl act sequentially through rtca_citryl_coa. CCS alone is not whole citrate cleavage, and neither ccl PCR detection nor homology establishes a complete active alternative route.

### Direct POR evidence and abstract-level OGOR report

graph: supported. Targets: traitmech:000021.

pfor-to-rtca_pfor_activity uses the full Hydrogenobacter coupled-assay study. ogor-to-rtca_ogor_activity uses the reported For/Kor primary abstract with an explicit limit on unseen kinetics and controls. OGOR-driven ferredoxin reduction in the POR assay recycles CO2 and is not net whole-system fixation. Other reaction edges project selected participants.

### Binding, electron transfer and oxygen experiments

evidence: supported. Targets: traitmech:000021.

The open discussion corrects the old Aquifex claim: oxidative OGOR coupling through Fd6/Fd7 was detected; PFOR-coupled MTZ activity was not. Fd7 pull-down is not separate Fd6 binding evidence, rate assignments conflict, and ferredoxin stability is distinct from extract-enzyme oxygen sensitivity. These results are not transferred into reductive Hydrogenobacter flux.

### Activities and current reference components

grounding: supported. Targets: traitmech:000021.

Five enzyme nodes remain explicitly reviewed label-only, with catalytic activities separate. GO0019164 no longer grounds the pfor protein. Both AclAB reference components pass live accession/taxon/version/proteome checks at entry119 sequence1; neither is a complete enzyme or authenticated 2006 stock. Maintained grounding proposes no changes.

### Oxygen scope and preserved concept

identity: supported. Targets: traitmech:000021.

The definition includes adapted aerobic implementations described by Berg. Enzyme sensitivity does not establish a universal anaerobic or microaerobic growth restriction. Identifier, hierarchy, synonyms, definition source, status and graph ID remain intact; species and strain examples retain their distinct evidence limits.

### Bounded evidence and completed validation

provenance: supported. Targets: traitmech:000021.

All 25 selected original/library objects and 48 excerpt occurrences were verified. Guarded mutation, append-only history, maintained regeneration, current component audits and exact-source QC passed. Native ACL balance is distinguished from incomplete carrier/proton projections; Drive publication and independent sign-off remain unclaimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1128/JB.00523-06; https://journals.asm.org/doi/10.1128/jb.00523-06 | supports | Publisher title, abstract, introduction, complete Methods/Results/Discussion, eight figure captions and Table 1 including footnotes, lines 74-246. Three unmodified web response calls retained. Native XML/PDF, figure pixels, cited prior experiments and raw assay data not inspected. Local library get failed without establishing remote absence; LBNL ladder HTTP403 and public JATS HTTP500 retained. |
| source-2 | DOI:10.1111/j.1462-2920.2006.01118.x; https://citeseerx.ist.psu.edu/document?doi=ad75d32a9ba3376a8b6611d0261cc18bbc515809&amp;repid=rep1&amp;type=pdf | supports | Cached text including main narrative, methods, five captions and two tables; publisher metadata cross-check. Native PDF and figure pixels unavailable; column order and symbols imperfect. Historical references not independently inspected. |
| source-3 | DOI:10.1111/j.1365-2958.2004.04009.x; https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2958.2004.04009.x | supports | Publisher main text, methods, captions and tables. Native PDF/XML, figure pixels and cited prior experiments not inspected; failed library and LBNL retrievals retained without claiming remote absence. |
| source-4 | DOI:10.1111/j.1365-2958.2004.04010.x; https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2958.2004.04010.x | supports | Publisher main text, methods, captions and tables. Native PDF/XML, figure pixels and cited prior experiments not inspected; failed library and LBNL retrievals retained without claiming remote absence. |
| source-5 | DOI:10.3390/life13030627; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10052474/fullTextXML | supports | Native JATS abstract, complete main Introduction/Methods/Results/Discussion, four captions and three main tables; selected references inspected as leads. Figure pixels, supplement ZIP and PXD040248 raw data not inspected. Shared-library retrieval failed without establishing remote absence. |
| source-6 | DOI:10.1111/j.1742-4658.2009.07506.x; https://febs.onlinelibrary.wiley.com/doi/10.1111/j.1742-4658.2009.07506.x | supports | Publisher abstract, complete main narrative and Methods, five captions and Table1; failed library/LBNL requests retained. Native PDF/XML, figure pixels and cited prior experiments not inspected. |
| source-7 | DOI:10.1007/s00792-009-0289-4; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19894084+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Europe PMC native publication identity and complete primary abstract only. Full-text access ladder and public PDF attempt failed; Methods, numerical kinetics, figures, controls and full Results not inspected. |
| source-8 | source:uniprot:Q8KDG1-json; https://rest.uniprot.org/uniprotkb/Q8KDG1.json | context_only | Native accession, unreviewed status, taxonomy, locus, sequence/version, proteome and annotation evidence; current component identity only. Database assertions do not identify the complete AclAB catalyst or authenticate a historical experimental stock. |
| source-9 | source:uniprot:Q8KDG2-json; https://rest.uniprot.org/uniprotkb/Q8KDG2.json | context_only | Native identity, active status, semantic entity type and declared metadata read; organism-specific experiments and actual graph chemistry are separate checks. |
| source-10 | source:ols:GO0019643-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019643 | context_only | Native identity, active status, semantic entity type and declared metadata read; organism-specific experiments and actual graph chemistry are separate checks. |
| source-11 | source:ols:GO0019164-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019164 | context_only | Native identity, active status, semantic entity type and declared metadata read; organism-specific experiments and actual graph chemistry are separate checks. |
| source-12 | source:ols:GO0003878-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003878 | context_only | Native identity, active status, semantic type, definition and reaction or molecular formula/charge inspected. Database annotations are separate from primary enzyme and physiological evidence. |
| source-13 | source:ols:CHEBI16947-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Cached native OLS term, active identity, C6H5O7 formula and charge-3; immutable object, record and pending receipt reverified. No measured assay protonation or complete reaction balance is implied. |
| source-14 | source:ols:CHEBI16452-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native reference identity, active status, formula, charge and definition inspected; immutable local original, library object, record and pending receipt reverified. No assay speciation or physiological flux inferred. |
| source-15 | source:ols:CHEBI57287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native reference identity, active status, formula, charge and definition inspected; immutable local original, library object, record and pending receipt reverified. No assay speciation or physiological flux inferred. |
| source-16 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native reference identity, active status, formula, charge and definition inspected; immutable local original, library object, record and pending receipt reverified. No assay speciation or physiological flux inferred. |
| source-17 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native reference identity, active status, formula, charge and definition inspected; immutable local original, library object, record and pending receipt reverified. No assay speciation or physiological flux inferred. |
| source-18 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native reference identity, active status, formula, charge and definition inspected; immutable local original, library object, record and pending receipt reverified. No assay speciation or physiological flux inferred. |
| source-19 | source:ols:CHEBI57292-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native reference identity, active status, formula, charge and definition inspected; immutable local original, library object, record and pending receipt reverified. No assay speciation or physiological flux inferred. |
| source-20 | source:ols:CHEBI16810-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16810 | context_only | Native identity, active status, semantic type, definition and reaction or molecular formula/charge inspected. Database annotations are separate from primary enzyme and physiological evidence. |
| source-21 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-22 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-23 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-24 | source:ols:CHEBI17513-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17513 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-25 | DOI:10.1128/AEM.02473-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/ | supports | Complete PMC narrative lines 64-233, abstract and all six figure captions read from retained line-numbered web text. Publisher abstract and initial CBB narrative independently corroborate identity and core text. Source images, linked papers and full native XML/PDF were not inspected; the original ladder body was a CAPTCHA and was rejected. |

## Limits And Additional Notes

- Composite mechanism; organisms and preparations are distinct.
- Yamamoto2010 is primary abstract only; numerical kinetics, full Methods and controls remain unverified.
- Most paper sources are retained publisher text or cached PDF text; figure pixels, supplementary experiments and raw data were not reanalyzed. Prioretti2023 uses native main JATS.
- Berg2011 is secondary evidence for grouped cycle sequences and oxygen scope, not newly inspected primary validation of every pathway variant.
- Native GO/UniProt ACL equations differ in a proton. Only the selected ChEBI reference reaction is fully balanced; other displayed reactions are participant projections, not a whole-cell energy or assay-speciation balance.
- Current protein examples are reference components, not exact historical stock authentication.
- Library imports are locally verified and pending Drive publication; not reported as shared.
- CBORG tools previously returned retained budget failures. No paid research, independent review, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101242Z-rtca-reaction-variants-and-assay-scope
kind: record
repository: culturebotai/TraitMech
title: 'Reductive TCA: reaction variants and experimental scope'
started_at: '2026-12-12T09:44:17Z'
finished_at: '2026-12-12T10:12:42Z'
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
summary: Separate core rTCA acetyl-CoA synthesis, citrate-cleavage alternatives and
  downstream pyruvate assimilation. Correct the oxygen restriction, protein/activity
  identity and Aquifex assay overgeneralizations while retaining source limits and
  historical-stock uncertainty.
source:
  git_revision: 3be4a3c7fe727d7e945500da784eef1689bdeafa
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 9d27b52376a6b983fa02a4f38aeba5f59ed1a74fed5d4dbe51c9f161c5e1baa6
    role: context
  - path: app/dashboard/priority.json
    sha256: eff301ca9a34ea36fb2603146aadfe9cf4672eede872f0dfc5529f68e6e6e67f
    role: context
  - path: app/discussions/data.js
    sha256: 1403ea97180bcf543dcc09792a6233d22d498d5bafd1017228f9733a5bb970e3
    role: context
  - path: data/traits/metabolism/reductive_tca_cycle.yaml
    sha256: f72071761fa3b0fb75f1922dd7cf94946ef3c83bf337f7f4d2f108582c3f1e82
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/reductive_tca_cycle/2026-12-12T094907Z-codex-a9b7bb.yaml
    sha256: 83a1913dcc4f1e9fdcdfaaad90b02ad34954591606ba6827ef1b1553b0fc15c3
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4edac65f4633fae0df48148571910916b526e5137137f49b05cc7034f6c8605b
    role: context
  - path: pages/category/metabolism.html
    sha256: 43f23aa1cfaac03d3ad0ca71ef3e6d826834c964d3d0f1bf0e56e3936143ca0c
    role: context
  - path: pages/data/traits.json
    sha256: b833132c0cdb0d972f60ad7c87e28c3bf542d715c3b3ae928ef936055bb25eff
    role: context
  - path: pages/traits/metabolism/reductive_tca_cycle.html
    sha256: 7e325a20b86497b015b9540220ca8ca0b22c6a085224f59f9927d8c56ee5d096
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 4a03f6c2235ce81e669e06a940a98a039829ce8348f3bd3ebacdc914e17d50ce
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ab66fc5950588d241982acd3e5c1916819da3154b8c056b298afd5c0f3d2d7ac
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 9654cb038259f436f5fc254f2bb478005b787540b6d44602522e200a37b72af9
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7ad87820d159d1202dfadd32e413c4dbbf45e0df09fac7ada5378e1e840b340c
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: aef1a224d06e7bdff832679d18dc5d147b3946e245e525f18d6f91dc6e98105a
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: a7c116aa2373cccb6c4b1f0f80925fc2da2fcd0f9ce2f3bc7157855525ee1ec5
    role: context
  - path: research/reductive-tca-causal-research-2026-12-12.md
    sha256: bba6bc495bd0ede2e39542bf5b9a4bb15b60e485b467c326c3f7fb1c1c6c1a92
    role: context
  - path: research/reductive-tca-causal-sources-2026-12-12.json
    sha256: 7092b375d712944b286c0b5b0596cebae1ae779c62d01beb56c5338998263dae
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000021
  path: data/traits/metabolism/reductive_tca_cycle.yaml
  label: reductive tricarboxylic acid cycle
  kind: maintained
  ownership_note: Authorized microbiology causal-graph curation; exact target path
    and identifier retained from the frozen inspection. Final review target uses the
    native review schema.
scope:
  description: All 28 nodes and 44 edges, both current protein examples, record evidence,
    canonical examples, definition changes, preserved identity fields, provenance
    and affected generated products.
  selection: The single rTCA target was reviewed without sampling; related carbon-fixation
    traits remain separate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000021
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Historical synonym source authentication
    reason: Synonyms, hierarchy and identifiers preserved; legacy synonym citations
      were not all newly authenticated.
  - target: Whole-cell flux, physiological ferredoxin regeneration and complete pathway
      energetic balance
    reason: These are not established by the selected enzyme experiments or database
      identities.
  - target: Yamamoto2010 full Methods, figure pixels and raw experimental data
    reason: The retained access and inspection scopes are explicit; the For/Kor primary
      source is abstract-only.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000021
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000021
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000021
  command: uv run --offline python .temp/causal-20261210/inspect_rtca_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields, search record, definition indexes and unrelated
    protein-audit uses verified.
  target_ids:
  - traitmech:000021
  command: uv run --offline python .temp/causal-20261210/verify_rtca_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty-five originals, immutable library objects, records and pending receipts
    verified.
  target_ids:
  - traitmech:000021
  command: uv run --offline python .temp/causal-20261210/prepare_rtca_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Forty-eight source-exact excerpts, typed graph, selected ACL balance and
    assay boundaries checked.
  target_ids:
  - traitmech:000021
  command: uv run --offline python .temp/causal-20261210/check_rtca_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both current component examples passed live checks with zero findings.
  target_ids:
  - traitmech:000021
  command: uv run --offline python .temp/causal-20261210/run_rtca_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1128/JB.00523-06
  locator: https://journals.asm.org/doi/10.1128/jb.00523-06
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Publisher title, abstract, introduction, complete Methods/Results/Discussion,
    eight figure captions and Table 1 including footnotes, lines 74-246. Three unmodified
    web response calls retained. Native XML/PDF, figure pixels, cited prior experiments
    and raw assay data not inspected. Local library get failed without establishing
    remote absence; LBNL ladder HTTP403 and public JATS HTTP500 retained.
  snapshot_sha256: 94687bda7f419944c410dff2c2888ff1667bcbbd57f47be451c1a63f3566d075
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1111/j.1462-2920.2006.01118.x
  locator: https://citeseerx.ist.psu.edu/document?doi=ad75d32a9ba3376a8b6611d0261cc18bbc515809&repid=rep1&type=pdf
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Cached text including main narrative, methods, five captions and two tables;
    publisher metadata cross-check. Native PDF and figure pixels unavailable; column
    order and symbols imperfect. Historical references not independently inspected.
  snapshot_sha256: b0244be2a1a0b785a87c6aa198b3439af8d1b8ec3d6c63ce0aca5c2e4a666b13
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1111/j.1365-2958.2004.04009.x
  locator: https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2958.2004.04009.x
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Publisher main text, methods, captions and tables. Native PDF/XML, figure
    pixels and cited prior experiments not inspected; failed library and LBNL retrievals
    retained without claiming remote absence.
  snapshot_sha256: 2deb077db269b348977cf6ddd7c9abaa22c7562bc96ccf056e1428efa30a2b98
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1111/j.1365-2958.2004.04010.x
  locator: https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2958.2004.04010.x
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Publisher main text, methods, captions and tables. Native PDF/XML, figure
    pixels and cited prior experiments not inspected; failed library and LBNL retrievals
    retained without claiming remote absence.
  snapshot_sha256: 8f44d66db319a72242ec17fbc62fe83bb57d230589ca28fe455e42e00c2d1958
- evidence_id: source-5
  kind: primary_source
  reference: DOI:10.3390/life13030627
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10052474/fullTextXML
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Native JATS abstract, complete main Introduction/Methods/Results/Discussion,
    four captions and three main tables; selected references inspected as leads. Figure
    pixels, supplement ZIP and PXD040248 raw data not inspected. Shared-library retrieval
    failed without establishing remote absence.
  snapshot_sha256: 7894a987e50be7bfcad4064f92c6c470f8cd7af55471f6c859279f78edda9618
- evidence_id: source-6
  kind: primary_source
  reference: DOI:10.1111/j.1742-4658.2009.07506.x
  locator: https://febs.onlinelibrary.wiley.com/doi/10.1111/j.1742-4658.2009.07506.x
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Publisher abstract, complete main narrative and Methods, five captions
    and Table1; failed library/LBNL requests retained. Native PDF/XML, figure pixels
    and cited prior experiments not inspected.
  snapshot_sha256: baff6b2f0462dbe4ae693c3e95731a513e58a52a35626e89951f28c101403d32
- evidence_id: source-7
  kind: primary_source
  reference: DOI:10.1007/s00792-009-0289-4
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19894084+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Europe PMC native publication identity and complete primary abstract only.
    Full-text access ladder and public PDF attempt failed; Methods, numerical kinetics,
    figures, controls and full Results not inspected.
  snapshot_sha256: 69697331f4b22ff2959c458f35fb15f0c7b9755f5ad0665d93287104749af2da
- evidence_id: source-8
  kind: database
  reference: source:uniprot:Q8KDG1-json
  locator: https://rest.uniprot.org/uniprotkb/Q8KDG1.json
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native accession, unreviewed status, taxonomy, locus, sequence/version,
    proteome and annotation evidence; current component identity only. Database assertions
    do not identify the complete AclAB catalyst or authenticate a historical experimental
    stock.
  snapshot_sha256: ab544422e791477793ccfa25da3be7a0bacaaeeeffebb0063019817621a93d7a
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Q8KDG2-json
  locator: https://rest.uniprot.org/uniprotkb/Q8KDG2.json
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native identity, active status, semantic entity type and declared metadata
    read; organism-specific experiments and actual graph chemistry are separate checks.
  snapshot_sha256: fb5bf1a5f333a0ac9f6ad50b4a3fdaf11356a152919de649ebf5d92281847826
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0019643-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019643
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native identity, active status, semantic entity type and declared metadata
    read; organism-specific experiments and actual graph chemistry are separate checks.
  snapshot_sha256: f58c448fbb91d1922ffcdf54c514f977d8aca5a2c0109b3f3bcdf2342d02c149
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0019164-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019164
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native identity, active status, semantic entity type and declared metadata
    read; organism-specific experiments and actual graph chemistry are separate checks.
  snapshot_sha256: 705c853f449b4c22ea5be031f3735ff9341b539fd57ee73ba91cdaa2df65cf4f
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0003878-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003878
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native identity, active status, semantic type, definition and reaction
    or molecular formula/charge inspected. Database annotations are separate from
    primary enzyme and physiological evidence.
  snapshot_sha256: e89d5d94eb0cff8e539cdaebbc6bf5dea55ce00d0328326f48ffc45b731ddd11
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI16947-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Cached native OLS term, active identity, C6H5O7 formula and charge-3; immutable
    object, record and pending receipt reverified. No measured assay protonation or
    complete reaction balance is implied.
  snapshot_sha256: 00a3da0b1ccaae9c6b9f3631b41b983b9bf6eb4fa486a50a42bfdb537c007e9d
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI16452-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference identity, active status, formula, charge and definition
    inspected; immutable local original, library object, record and pending receipt
    reverified. No assay speciation or physiological flux inferred.
  snapshot_sha256: 3dc8516ada5c6b10e66d1fd8b8220cf53e9edc2219c134a6549c376d308146b7
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI57287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference identity, active status, formula, charge and definition
    inspected; immutable local original, library object, record and pending receipt
    reverified. No assay speciation or physiological flux inferred.
  snapshot_sha256: 781e554ec3adfab8f3a7ba615f582ae8b066bbcb27a09f3fea4bfcf82d7d0dee
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference identity, active status, formula, charge and definition
    inspected; immutable local original, library object, record and pending receipt
    reverified. No assay speciation or physiological flux inferred.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference identity, active status, formula, charge and definition
    inspected; immutable local original, library object, record and pending receipt
    reverified. No assay speciation or physiological flux inferred.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference identity, active status, formula, charge and definition
    inspected; immutable local original, library object, record and pending receipt
    reverified. No assay speciation or physiological flux inferred.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI57292-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference identity, active status, formula, charge and definition
    inspected; immutable local original, library object, record and pending receipt
    reverified. No assay speciation or physiological flux inferred.
  snapshot_sha256: 19e8586651e118ab2a9713e6d8e1adeb560a063a465e96b3e322b1d5db937cc2
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI16810-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16810
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native identity, active status, semantic type, definition and reaction
    or molecular formula/charge inspected. Database annotations are separate from
    primary enzyme and physiological evidence.
  snapshot_sha256: f0b1c038e658e6456c8f91cf0f86d2bc49a53363faefb096372002890a8b757a
- evidence_id: source-21
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-22
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-24
  kind: database
  reference: source:ols:CHEBI17513-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17513
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: c9ae3f694b5ff67200210d85191823cc4455682cdf5b75a2853ea8588ae55306
- evidence_id: source-25
  kind: authority
  reference: DOI:10.1128/AEM.02473-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/
  accessed_at: '2026-12-12T09:44:47.828118Z'
  support: supports
  summary: Complete PMC narrative lines 64-233, abstract and all six figure captions
    read from retained line-numbered web text. Publisher abstract and initial CBB
    narrative independently corroborate identity and core text. Source images, linked
    papers and full native XML/PDF were not inspected; the original ladder body was
    a CAPTCHA and was rejected.
  snapshot_sha256: 9a39411e41c3648408867077381ef1f6cf6c583983bced1399d17b273471cce8
assessments:
- assessment_id: cycle-boundary
  area: graph
  topic: Core cycle and downstream assimilation
  outcome: supported
  summary: rtca_cycle outputs acetyl_coa and regenerates oxaloacetate through alternative
    cleavage routes. rtca_pfor_activity consumes that acetyl-CoA but is not asserted
    to be a core-cycle step. The C4 and citrate-forming aggregates retain secondary
    evidence and alternative enzyme/cofactor scope.
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-25
  - source-10
  - source-6
- assessment_id: acl-chemistry
  area: graph
  topic: Reference chemistry and conflicting proton notation
  outcome: supported
  summary: rtca_acl_activity has three inputs and four outputs; selected ChEBI forms
    balance C37 H49 N12 O36 P6 S1 and charge -11 on each side. GO0003878 includes
    a proton absent from the UniProt/Rhea-linked equation. The graph records this
    discrepancy and uses balanced reference ions, not measured assay speciation.
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-8
  - source-12
  - source-13
  - source-14
  - source-15
  - source-22
  - source-23
  - source-17
  - source-16
- assessment_id: cleavage-alternatives
  area: graph
  topic: Assembled AclAB versus distinct CCS and CCL
  outcome: supported
  summary: atp_citrate_lyase catalyzes an activity supported by paired-component reconstitution.
    rtca_ccs and rtca_ccl act sequentially through rtca_citryl_coa. CCS alone is not
    whole citrate cleavage, and neither ccl PCR detection nor homology establishes
    a complete active alternative route.
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-2
- assessment_id: reductive-carboxylation
  area: graph
  topic: Direct POR evidence and abstract-level OGOR report
  outcome: supported
  summary: pfor-to-rtca_pfor_activity uses the full Hydrogenobacter coupled-assay
    study. ogor-to-rtca_ogor_activity uses the reported For/Kor primary abstract with
    an explicit limit on unseen kinetics and controls. OGOR-driven ferredoxin reduction
    in the POR assay recycles CO2 and is not net whole-system fixation. Other reaction
    edges project selected participants.
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-6
  - source-7
  - source-11
  - source-10
  - source-24
- assessment_id: aquifex-boundary
  area: evidence
  topic: Binding, electron transfer and oxygen experiments
  outcome: supported
  summary: 'The open discussion corrects the old Aquifex claim: oxidative OGOR coupling
    through Fd6/Fd7 was detected; PFOR-coupled MTZ activity was not. Fd7 pull-down
    is not separate Fd6 binding evidence, rate assignments conflict, and ferredoxin
    stability is distinct from extract-enzyme oxygen sensitivity. These results are
    not transferred into reductive Hydrogenobacter flux.'
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-5
  - source-6
  - source-7
- assessment_id: protein-identity
  area: grounding
  topic: Activities and current reference components
  outcome: supported
  summary: Five enzyme nodes remain explicitly reviewed label-only, with catalytic
    activities separate. GO0019164 no longer grounds the pfor protein. Both AclAB
    reference components pass live accession/taxon/version/proteome checks at entry119
    sequence1; neither is a complete enzyme or authenticated 2006 stock. Maintained
    grounding proposes no changes.
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-8
  - source-9
  - source-1
  - source-11
  - source-12
- assessment_id: definition-and-scope
  area: identity
  topic: Oxygen scope and preserved concept
  outcome: supported
  summary: The definition includes adapted aerobic implementations described by Berg.
    Enzyme sensitivity does not establish a universal anaerobic or microaerobic growth
    restriction. Identifier, hierarchy, synonyms, definition source, status and graph
    ID remain intact; species and strain examples retain their distinct evidence limits.
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-25
  - source-1
  - source-8
  - source-9
- assessment_id: source-provenance
  area: provenance
  topic: Bounded evidence and completed validation
  outcome: supported
  summary: All 25 selected original/library objects and 48 excerpt occurrences were
    verified. Guarded mutation, append-only history, maintained regeneration, current
    component audits and exact-source QC passed. Native ACL balance is distinguished
    from incomplete carrier/proton projections; Drive publication and independent
    sign-off remain unclaimed.
  target_ids:
  - traitmech:000021
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-2
  - source-6
  - source-7
  - source-5
  - source-25
findings: []
actions: []
links:
- research/reductive-tca-causal-research-2026-12-12.md
- research/reductive-tca-causal-sources-2026-12-12.json
- history/records/reductive_tca_cycle/2026-12-12T094907Z-codex-a9b7bb.yaml
limitations:
- Composite mechanism; organisms and preparations are distinct.
- Yamamoto2010 is primary abstract only; numerical kinetics, full Methods and controls
  remain unverified.
- Most paper sources are retained publisher text or cached PDF text; figure pixels,
  supplementary experiments and raw data were not reanalyzed. Prioretti2023 uses native
  main JATS.
- Berg2011 is secondary evidence for grouped cycle sequences and oxygen scope, not
  newly inspected primary validation of every pathway variant.
- Native GO/UniProt ACL equations differ in a proton. Only the selected ChEBI reference
  reaction is fully balanced; other displayed reactions are participant projections,
  not a whole-cell energy or assay-speciation balance.
- Current protein examples are reference components, not exact historical stock authentication.
- Library imports are locally verified and pending Drive publication; not reported
  as shared.
- CBORG tools previously returned retained budget failures. No paid research, independent
  review, PR or merge is claimed.
tags:
- microbiology
- carbon-fixation
- reductive-tca
- reaction-chemistry
- primary-evidence
```
