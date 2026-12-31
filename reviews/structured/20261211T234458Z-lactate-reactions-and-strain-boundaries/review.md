# Lactate fermentation: L-LDH reaction and strain-specific evidence

- Review: 20261211T234458Z-lactate-reactions-and-strain-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T21:24:24Z
- Finished UTC: 2026-12-11T23:44:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate L-LDH family and activity nodes encode the selected pyruvate-to-L-lactate redox reaction, with assay FBP response and a distinct glucose/lactate culture branch. MG1363 experiments and IL1403 abstract/reference context remain distinct.

## Scope And Provenance

One graph with 11 nodes, 11 edges, two current protein examples, three new record-evidence entries, one qualified canonical note, one OPEN discussion, both histories and affected products.

Selection: Existing microbial lactic-acid fermentation record; one full primary study, two complete author abstracts and eleven native database responses. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 05107401debf41082cf18098881ab7df422d0bc1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000026 | data/traits/metabolism/lactic_acid_fermentation.yaml | maintained | lactic acid fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000026 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000026 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000026 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | traitmech:000026 | Rendered scientific fields and the search entry equal the record; other changed pages differ only by corpus timestamp. |
| source-canary | passed | True | traitmech:000026 | All 16 selected excerpt occurrences match native primary text after Unicode and whitespace normalization, with at most 25 quoted words per source. One unchanged inherited missing snippet matches the existing baseline. |
| native-identities | passed | True | traitmech:000026 | Candidate verification checks seven selected OLS identities, the independently assessed InterPro family and current strain-specific reference metadata; these are separate from primary experimental interpretation. |
| focused-uniprot | passed | True | traitmech:000026 | Both current reference-accession audits passed with zero findings. |

## Scientific And Domain Assessments

### Edges 0-6: L-LDH protein and redox activity

graph: supported. Targets: traitmech:000026.

Purified tagged MG1363 LDH supports both measured directions. Forward pyruvate/NADH chemistry produces L-lactate and oxidized NAD; the independently checked activity supplies formal hydron balance. These assays neither directly generate ATP nor quantify complete cellular carrier pools.

### Edge 7: experimental FBP response

graph: supported. Targets: traitmech:000026.

Added fructose 1,6-bisphosphate stimulates purified-enzyme activity under specified assay conditions. The treatment is distinct from a consumed reaction substrate, universal cellular concentration, exclusive forward regulation or ATP-generating step.

### Edges 8-10 and the IL1403 example

graph: supported. Targets: traitmech:000026.

MG1363 HPLC time courses show glucose consumption and lactate accumulation, followed by lactate utilization under respiratory conditions. HPLC alone does not resolve all stereoisomers; oxygen wording remains inconsistent. The IL1403 homolactic phenotype is supported separately at author-abstract level, without adopting unavailable Methods or flux-control details.

### Separate current MG1363 and IL1403 references

graph: supported. Targets: traitmech:000026.

Current A2RKA4 matches MG1363 ldh by strain, locus and both translated reported primer termini; full tagged-construct equality is not established. Reviewed Q01462 links the IL1403 primary sequence study, assessed only as a complete author abstract. Neither reference is substituted for the other strain or claimed as an independently purified IL1403 assay.

### Family, activity and chemical separation

grounding: supported. Targets: traitmech:000026.

IPR011304 provides a taxon-agnostic L-LDH family, distinct from its broader LDH/MDH parent. GO:0004459 provides the selected L-lactate-specific reversible function, while generic GO:0004457 is rejected as a protein identity. Six selected chemical identities support reference reaction and culture participants without claiming measured cellular protonation.

### Additional routes and physiological limits remain OPEN

graph: supported. Targets: traitmech:000026.

The selected graph covers the L-LDH branch while keeping D-lactate, heterolactic coproduct routes, upstream ATP coupling and general pathogen inhibition unresolved. Failed gene inactivation is not necessity evidence; two intracellular extracts from one batch are not independent biological cultures, and undetected pyruvate is not proof of absence.

### Source scope, registration and exact-source validation

provenance: supported. Targets: traitmech:000026.

Fourteen originals and their library object/metadata/receipt hashes were verified, including four reused chemical sources. Full-text access failures remain separate from scientific evidence; Drive publication is pending. Both histories, maintained regeneration, focused accession checks and exact-source QC cover the completed change.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.fob.2013.08.005; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3821033/fullTextXML | supports | All native main prose, Methods, Results, Discussion, Tables 1-5 and figure captions 1-6 were read. Figure pixels, raw data, complete expression constructs and cited prior studies remain unassessed. The paper supports a specific L-lactate branch, not complete coverage of D-lactate or heterolactic fermentation. |
| source-2 | doi:10.1128/JB.183.13.3817-3824.2001; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11395443%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json | supports | Full-text attempts returned inaccessible or error content; those responses are retained separately and excluded as scientific evidence. Only bibliographic identity and the complete author abstract were assessed. No tables, figures, full Methods or new whole-culture yields are claimed. |
| source-3 | doi:10.1099/00221287-140-6-1301; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8081494%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json | supports | Only bibliographic identity and the complete author abstract were assessed. The LBNL ladder found no usable full text and the linked public publisher endpoint returned HTTP403. These failures are retained as access evidence, not proof the paper lacks supporting data. |
| source-4 | source:uniprot:Q01462-json; https://rest.uniprot.org/uniprotkb/Q01462.json | context_only | Reviewed 325-residue IL1403 Ldh1 reference entry183/sequence3, locusLL1331, proteomeUP000002196. NAD-dependent L-lactate chemistry and FBP regulation carry HAMAP inference codes and do not replace primary assays. References include multiple historical strains; none turns the MG1363 His-tagged enzyme of Zhao2013 into Q01462. Native reaction candidates CHEBI16651 and GO0004459 require separate ontology checks; the source links Swindell1994 as an IL1403 sequence study. |
| source-5 | source:ols:GO0004457-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004457 | context_only | Active broad NAD-dependent lactate-dehydrogenase molecular-function term; not obsolete and not a protein-family identity. Its definition does not specify lactate stereochemistry. The inspected L-lactate experiments motivate checking the more specific GO:0004459 before selecting final activity grounding. |
| source-6 | source:uniprot:A2RKA4-json; https://rest.uniprot.org/uniprotkb/A2RKA4.json | context_only | Unreviewed 325-residue MG1363 ldh/llmg_1120 reference, entry124/sequence1, taxon416870, proteomeUP000000364, EMBL AM406671/CAL97714.1. Zhao2013 names the same strain/gene; translated complete forward-primer codons match MADKQRKK and the reverse-complement coding frame matches EFASAVKN at the reference termini. This supports reference mapping, not complete sequence equality of the C-terminal His-tagged construct. Automated function, FBP and pathway annotations are not independent experiments; the unrelated mouse-virulence suggestion and conserved-residue caution are not adopted as mechanism claims. Primary Zhao assays establish the selected role independently. |
| source-7 | source:ols:GO0004459-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004459 | context_only | Active L-lactate-specific NAD-dependent molecular function, Rhea23444/EC1.1.1.27. This reversible activity is separate from the LDH protein family; primary enzyme assays select the pyruvate-reducing direction. Neither activity identity nor formal hydron balance measures cellular pools or ATP formation. |
| source-8 | source:ols:CHEBI16651-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16651 | context_only | Active stereospecific (S)-lactate conjugate-base identity, C3H5O3 charge-1. This is the L-LDH reaction reference product, not D-lactate or an assertion that culture HPLC independently resolves every stereoisomer/protonation state. |
| source-9 | source:ols:CHEBI17234-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17234 | context_only | Active broad glucose identity, C6H12O6 neutral. It represents the supplied and HPLC-measured culture substrate without imposing an unchecked anomer or exact transport mechanism. |
| source-10 | source:interpro:IPR011304-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011304/ | context_only | Native InterPro family IPR011304, L-lactate dehydrogenase, distinguishes the NAD-dependent L-LDH family from broader LDH/MDH parent IPR001557 and overlapping domains. Both inspected lactococcal reference entries link this family. The family is a suitable taxon-agnostic protein identity; its descriptive pathway generalization is not proof of exclusive substrate use, anaerobic necessity or every member phenotype. |
| source-11 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active native NADH(2-) identity and reference charge/formula rechecked for the lactate reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-12 | source:ols:CHEBI57540-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540 | context_only | Active native NAD(1-) identity and reference charge/formula rechecked for the lactate reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-13 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361 | context_only | Active native pyruvate identity and reference charge/formula rechecked for the lactate reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-14 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Active native hydron identity and reference charge/formula rechecked for the lactate reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |

## Limits And Additional Notes

- MG1363 tagged recombinant LDH assays, culture HPLC and IL1403 author-abstract sequence/phenotype context are distinct evidence tiers. Primer-terminal correspondence does not establish full experimental construct equality.
- The L-LDH reaction does not directly generate ATP. Formal hydron/NAD balance is not a membrane flux, acidification rate, complete intracellular pool measurement or glycolytic energy yield.
- Culture HPLC does not independently assign all lactate stereoisomers. The main text and Figure1 fermentation comparator differ in oxygen wording; no universal oxygen condition is inferred.
- Failed attempted ldh inactivation does not establish native necessity or exclusive flux control. D-lactate, heterolactic branches and general pathogen inhibition remain outside the assessed graph.
- All fourteen sources are locally registered with verified original objects, metadata hashes and pending receipts. Remote publication remains pending and generic get failures leave remote availability unverified.
- Sixteen selected excerpt occurrences match native text, within 25 words per primary source. One inherited missing-snippet warning remains within the unchanged baseline.
- Zhao main prose, Methods, Tables1-5 and captions1-6 were assessed; figure pixels, raw data, cited prior experiments and complete constructs were not. Even and Swindell are complete author-abstract evidence only, with failed full-text acquisitions retained.
- Definition, hierarchy, graph ID, canonical taxon identifiers/references, REVIEWED status and earlier history are preserved. The IL1403 canonical note is qualified. Author self-review is not independent scientific sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T234458Z-lactate-reactions-and-strain-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Lactate fermentation: L-LDH reaction and strain-specific evidence'
started_at: '2026-12-11T21:24:24Z'
finished_at: '2026-12-11T23:44:58Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Separate L-LDH family and activity nodes encode the selected pyruvate-to-L-lactate
  redox reaction, with assay FBP response and a distinct glucose/lactate culture branch.
  MG1363 experiments and IL1403 abstract/reference context remain distinct.
source:
  git_revision: 05107401debf41082cf18098881ab7df422d0bc1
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: cfe5bdc96b3fc3a2936bf993120a970200e7df674d2c8740ba52c6b09476bda2
    role: context
  - path: app/dashboard/priority.json
    sha256: 1e64e4b0be0577b4dc94ba388882b5f1cd9fda90243b24d8671198f26c9e687e
    role: context
  - path: app/discussions/data.js
    sha256: 0031b344f95846aa31482d83b8e576dc44320d8acbdb840f5cda864130d02ed2
    role: context
  - path: data/traits/metabolism/ethanol_fermentation.yaml
    sha256: b89f3b7c191ebd2cd31a1304c332ce391659096e6a302b2c589c44f02889e04f
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 9cf0339d8854fac011b7c10de38a819cc88f1c4cf63ced68c7c34ffae4d294c2
    role: context
  - path: data/traits/metabolism/lactic_acid_fermentation.yaml
    sha256: 6e521c9ca0cb321bce1961b14e00b3858648828d9c7fa57287a6a3ecc875fcee
    role: target
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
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
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: history/records/lactic_acid_fermentation/2026-12-11T231749Z-codex-a27fa4.yaml
    sha256: e2f0105d2cc212cd80df2945313305db324172cc5bfcf0a81580498236999953
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 3f48428d270231b551388aa7817f22794e183e2a60c9601b7c3daf910fe13273
    role: context
  - path: pages/traits/metabolism/ethanol_fermentation.html
    sha256: aed5de4eae695ac44835befdbee6ea584c0cc1ce973f3a3729752cdfd9d995ae
    role: context
  - path: pages/traits/metabolism/lactic_acid_fermentation.html
    sha256: b05a949406e2dc3a194e6c06406d2987b3abe7b294522dc2990fc63868d73d97
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: d9463ff599bf4cdf79edea8e74438d77e9133a1b15ac903c952f5d64a3f8e99c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2aaa6eed2373582cf730f5f69b416f4380f301cc28dc488f143a67a1c274e1e0
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 7bca2e53b615e738b71b1831dd8e6888a2bf405393648e69404e3fc1ac77038f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 8ca7b057ee21b0c2abaa188f1f6e5504ca4afcc98a61751510c64da10b55fefd
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: b877e721df68cf803f696279a62bdc0265a37b752a5cb491952468d7c7010765
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9391e0806ca13434b2cf078bf7ef220f2a18701fd67d8a63ae0c7cea162ab118
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5757e50e442f64bbd471927ba0f2a9788db6053316d64cd37c04bc22ea4d5b5e
    role: context
  - path: research/lactate-causal-research-2026-12-11.md
    sha256: ca1ef4ebbd9b4f7fc220af3701620b5c2e2fc17fe7747c1d08cedd385f401a9d
    role: context
  - path: research/lactate-causal-sources-2026-12-11.json
    sha256: eda359c738a661ea7c1f7d8a0385103fca816a621e67c8de1ff9093e7c2088e9
    role: context
  - path: research/traits/metabolism/ethanol_fermentation-deep-research-falcon.md
    sha256: ee04376596c507f44a6440519100f9ab9b5c4dd5a0165766fee230847e40f8be
    role: context
  - path: research/traits/metabolism/ethanol_fermentation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: aa9dbb10392003ad5e02e2e462816e6c58ee85248de650349d61c114a6cf5970
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-deep-research-falcon.md
    sha256: 6d81b4c007d634a2e920a3e4de6ce87c3ae18dbb528f935377695fecc24a46c9
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: ab87b8d6c4d8c94bf423a88c293e41be0aa140cfcbb47d2e29dec966425f7b59
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000026
  path: data/traits/metabolism/lactic_acid_fermentation.yaml
  label: lactic acid fermentation
  kind: maintained
  ownership_note: Read-only assessment; later changes require guarded writer and both
    history layers.
scope:
  description: One graph with 11 nodes, 11 edges, two current protein examples, three
    new record-evidence entries, one qualified canonical note, one OPEN discussion,
    both histories and affected products.
  selection: Existing microbial lactic-acid fermentation record; one full primary
    study, two complete author abstracts and eleven native database responses. No
    paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000026
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, canonical taxon identifiers/references, REVIEWED
      status and earlier history
    reason: Preserved; inherited overview citations and earlier species-level example
      were not newly assessed in full.
  - target: D-lactate and heterolactic mechanisms, complete glycolytic ATP coupling,
      general pathogen inhibition
    reason: Explicit unresolved boundaries beyond the selected L-lactate branch.
  - target: Zhao figure pixels, raw data and complete constructs; Even and Swindell
      full text
    reason: Unassessed; the complete source scopes and access failures are retained
      in the manifest.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just audit-uniprot --merge-existing --accession A2RKA4 --accession Q01462
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000026
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000026
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - traitmech:000026
  command: uv run --offline python .temp/causal-20261210/inspect_lactate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the record; other
    changed pages differ only by corpus timestamp.
  target_ids:
  - traitmech:000026
  command: uv run --offline python .temp/causal-20261210/verify_lactate_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 16 selected excerpt occurrences match native primary text after Unicode
    and whitespace normalization, with at most 25 quoted words per source. One unchanged
    inherited missing snippet matches the existing baseline.
  target_ids:
  - traitmech:000026
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_lactate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Candidate verification checks seven selected OLS identities, the independently
    assessed InterPro family and current strain-specific reference metadata; these
    are separate from primary experimental interpretation.
  target_ids:
  - traitmech:000026
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_lactate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both current reference-accession audits passed with zero findings.
  target_ids:
  - traitmech:000026
  command: uv run --offline python .temp/causal-20261210/run_lactate_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.fob.2013.08.005
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3821033/fullTextXML
  accessed_at: '2026-12-11T22:16:29.560999Z'
  support: supports
  summary: All native main prose, Methods, Results, Discussion, Tables 1-5 and figure
    captions 1-6 were read. Figure pixels, raw data, complete expression constructs
    and cited prior studies remain unassessed. The paper supports a specific L-lactate
    branch, not complete coverage of D-lactate or heterolactic fermentation.
  snapshot_sha256: f2d69ebc21d0e2cbef71d4380146b4d1f6838e50ab39f9e06775be9c3c566174
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/JB.183.13.3817-3824.2001
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11395443%20AND%20SRC%3AMED&resultType=core&format=json
  accessed_at: '2026-12-11T22:29:35.774612Z'
  support: supports
  summary: Full-text attempts returned inaccessible or error content; those responses
    are retained separately and excluded as scientific evidence. Only bibliographic
    identity and the complete author abstract were assessed. No tables, figures, full
    Methods or new whole-culture yields are claimed.
  snapshot_sha256: fd719aa98fab51ef5f2a854ca660c08252070a9da9b05b130f0abfbed912c0bb
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1099/00221287-140-6-1301
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8081494%20AND%20SRC%3AMED&resultType=core&format=json
  accessed_at: '2026-12-11T22:54:43.282085Z'
  support: supports
  summary: Only bibliographic identity and the complete author abstract were assessed.
    The LBNL ladder found no usable full text and the linked public publisher endpoint
    returned HTTP403. These failures are retained as access evidence, not proof the
    paper lacks supporting data.
  snapshot_sha256: 8317b1236cc8b0eca1c81804a86d863676b942132ecc7bb60f049aa521feecef
- evidence_id: source-4
  kind: database
  reference: source:uniprot:Q01462-json
  locator: https://rest.uniprot.org/uniprotkb/Q01462.json
  accessed_at: '2026-12-11T22:23:46.365899Z'
  support: context_only
  summary: Reviewed 325-residue IL1403 Ldh1 reference entry183/sequence3, locusLL1331,
    proteomeUP000002196. NAD-dependent L-lactate chemistry and FBP regulation carry
    HAMAP inference codes and do not replace primary assays. References include multiple
    historical strains; none turns the MG1363 His-tagged enzyme of Zhao2013 into Q01462.
    Native reaction candidates CHEBI16651 and GO0004459 require separate ontology
    checks; the source links Swindell1994 as an IL1403 sequence study.
  snapshot_sha256: f01aa07b446b1825e24cf41fa0c989a7a695ebbf01a271ed01f80c084e9a6741
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0004457-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004457
  accessed_at: '2026-12-11T22:31:50.118959Z'
  support: context_only
  summary: Active broad NAD-dependent lactate-dehydrogenase molecular-function term;
    not obsolete and not a protein-family identity. Its definition does not specify
    lactate stereochemistry. The inspected L-lactate experiments motivate checking
    the more specific GO:0004459 before selecting final activity grounding.
  snapshot_sha256: 93a14e4c51e2a6a9d20e1ee66e318f3daaff857234ceaae1550628abb696247b
- evidence_id: source-6
  kind: database
  reference: source:uniprot:A2RKA4-json
  locator: https://rest.uniprot.org/uniprotkb/A2RKA4.json
  accessed_at: '2026-12-11T22:53:37.638724Z'
  support: context_only
  summary: Unreviewed 325-residue MG1363 ldh/llmg_1120 reference, entry124/sequence1,
    taxon416870, proteomeUP000000364, EMBL AM406671/CAL97714.1. Zhao2013 names the
    same strain/gene; translated complete forward-primer codons match MADKQRKK and
    the reverse-complement coding frame matches EFASAVKN at the reference termini.
    This supports reference mapping, not complete sequence equality of the C-terminal
    His-tagged construct. Automated function, FBP and pathway annotations are not
    independent experiments; the unrelated mouse-virulence suggestion and conserved-residue
    caution are not adopted as mechanism claims. Primary Zhao assays establish the
    selected role independently.
  snapshot_sha256: 308690b1202a355a7cf23a87aa0bc1c3448d1c668a429cb5fa4a87925627ec4d
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0004459-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004459
  accessed_at: '2026-12-11T22:53:37.639850Z'
  support: context_only
  summary: Active L-lactate-specific NAD-dependent molecular function, Rhea23444/EC1.1.1.27.
    This reversible activity is separate from the LDH protein family; primary enzyme
    assays select the pyruvate-reducing direction. Neither activity identity nor formal
    hydron balance measures cellular pools or ATP formation.
  snapshot_sha256: 564c07183c418cf607dd6195664488663daeef2bfbd5535633752d3aaf12ae3a
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI16651-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16651
  accessed_at: '2026-12-11T22:53:37.640459Z'
  support: context_only
  summary: Active stereospecific (S)-lactate conjugate-base identity, C3H5O3 charge-1.
    This is the L-LDH reaction reference product, not D-lactate or an assertion that
    culture HPLC independently resolves every stereoisomer/protonation state.
  snapshot_sha256: dd8c8a5ee1e3be9ade047661f5333752d9270ca62a34364fb7029f71b5bc1f85
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI17234-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17234
  accessed_at: '2026-12-11T22:53:37.641065Z'
  support: context_only
  summary: Active broad glucose identity, C6H12O6 neutral. It represents the supplied
    and HPLC-measured culture substrate without imposing an unchecked anomer or exact
    transport mechanism.
  snapshot_sha256: 6c9b90fa57e962ef6c9c0bbaf6b4550d25ab2c6926477bd66652537dfe9b0ac1
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR011304-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011304/
  accessed_at: '2026-12-11T22:53:37.642716Z'
  support: context_only
  summary: Native InterPro family IPR011304, L-lactate dehydrogenase, distinguishes
    the NAD-dependent L-LDH family from broader LDH/MDH parent IPR001557 and overlapping
    domains. Both inspected lactococcal reference entries link this family. The family
    is a suitable taxon-agnostic protein identity; its descriptive pathway generalization
    is not proof of exclusive substrate use, anaerobic necessity or every member phenotype.
  snapshot_sha256: 78bb5424a29fc6e2a1433fcf07647740fcfc840ad212c527f470129803f72a17
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-11T22:56:24.467983Z'
  support: context_only
  summary: Active native NADH(2-) identity and reference charge/formula rechecked
    for the lactate reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI57540-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540
  accessed_at: '2026-12-11T22:56:24.467983Z'
  support: context_only
  summary: Active native NAD(1-) identity and reference charge/formula rechecked for
    the lactate reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: 5a66b395c6a736017de3014d8bee86815110d2aa044d4e4d9df0a2683a3cf9c0
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361
  accessed_at: '2026-12-11T22:56:24.467983Z'
  support: context_only
  summary: Active native pyruvate identity and reference charge/formula rechecked
    for the lactate reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-11T22:56:24.467983Z'
  support: context_only
  summary: Active native hydron identity and reference charge/formula rechecked for
    the lactate reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
assessments:
- assessment_id: ldh-reaction
  area: graph
  topic: 'Edges 0-6: L-LDH protein and redox activity'
  outcome: supported
  summary: Purified tagged MG1363 LDH supports both measured directions. Forward pyruvate/NADH
    chemistry produces L-lactate and oxidized NAD; the independently checked activity
    supplies formal hydron balance. These assays neither directly generate ATP nor
    quantify complete cellular carrier pools.
  target_ids:
  - traitmech:000026
  evidence_ids:
  - source-1
  - source-7
- assessment_id: fbp-response
  area: graph
  topic: 'Edge 7: experimental FBP response'
  outcome: supported
  summary: Added fructose 1,6-bisphosphate stimulates purified-enzyme activity under
    specified assay conditions. The treatment is distinct from a consumed reaction
    substrate, universal cellular concentration, exclusive forward regulation or ATP-generating
    step.
  target_ids:
  - traitmech:000026
  evidence_ids:
  - source-1
- assessment_id: culture-branch
  area: graph
  topic: Edges 8-10 and the IL1403 example
  outcome: supported
  summary: MG1363 HPLC time courses show glucose consumption and lactate accumulation,
    followed by lactate utilization under respiratory conditions. HPLC alone does
    not resolve all stereoisomers; oxygen wording remains inconsistent. The IL1403
    homolactic phenotype is supported separately at author-abstract level, without
    adopting unavailable Methods or flux-control details.
  target_ids:
  - traitmech:000026
  evidence_ids:
  - source-1
  - source-2
- assessment_id: protein-references
  area: graph
  topic: Separate current MG1363 and IL1403 references
  outcome: supported
  summary: Current A2RKA4 matches MG1363 ldh by strain, locus and both translated
    reported primer termini; full tagged-construct equality is not established. Reviewed
    Q01462 links the IL1403 primary sequence study, assessed only as a complete author
    abstract. Neither reference is substituted for the other strain or claimed as
    an independently purified IL1403 assay.
  target_ids:
  - traitmech:000026
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-6
- assessment_id: grounding
  area: grounding
  topic: Family, activity and chemical separation
  outcome: supported
  summary: IPR011304 provides a taxon-agnostic L-LDH family, distinct from its broader
    LDH/MDH parent. GO:0004459 provides the selected L-lactate-specific reversible
    function, while generic GO:0004457 is rejected as a protein identity. Six selected
    chemical identities support reference reaction and culture participants without
    claiming measured cellular protonation.
  target_ids:
  - traitmech:000026
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
- assessment_id: bounded-completeness
  area: graph
  topic: Additional routes and physiological limits remain OPEN
  outcome: supported
  summary: The selected graph covers the L-LDH branch while keeping D-lactate, heterolactic
    coproduct routes, upstream ATP coupling and general pathogen inhibition unresolved.
    Failed gene inactivation is not necessity evidence; two intracellular extracts
    from one batch are not independent biological cultures, and undetected pyruvate
    is not proof of absence.
  target_ids:
  - traitmech:000026
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: provenance-and-products
  area: provenance
  topic: Source scope, registration and exact-source validation
  outcome: supported
  summary: Fourteen originals and their library object/metadata/receipt hashes were
    verified, including four reused chemical sources. Full-text access failures remain
    separate from scientific evidence; Drive publication is pending. Both histories,
    maintained regeneration, focused accession checks and exact-source QC cover the
    completed change.
  target_ids:
  - traitmech:000026
  evidence_ids:
  - source-1
  - source-2
  - source-3
findings: []
actions: []
links:
- research/lactate-causal-research-2026-12-11.md
- research/lactate-causal-sources-2026-12-11.json
- history/records/lactic_acid_fermentation/2026-12-11T231749Z-codex-a27fa4.yaml
limitations:
- MG1363 tagged recombinant LDH assays, culture HPLC and IL1403 author-abstract sequence/phenotype
  context are distinct evidence tiers. Primer-terminal correspondence does not establish
  full experimental construct equality.
- The L-LDH reaction does not directly generate ATP. Formal hydron/NAD balance is
  not a membrane flux, acidification rate, complete intracellular pool measurement
  or glycolytic energy yield.
- Culture HPLC does not independently assign all lactate stereoisomers. The main text
  and Figure1 fermentation comparator differ in oxygen wording; no universal oxygen
  condition is inferred.
- Failed attempted ldh inactivation does not establish native necessity or exclusive
  flux control. D-lactate, heterolactic branches and general pathogen inhibition remain
  outside the assessed graph.
- All fourteen sources are locally registered with verified original objects, metadata
  hashes and pending receipts. Remote publication remains pending and generic get
  failures leave remote availability unverified.
- Sixteen selected excerpt occurrences match native text, within 25 words per primary
  source. One inherited missing-snippet warning remains within the unchanged baseline.
- Zhao main prose, Methods, Tables1-5 and captions1-6 were assessed; figure pixels,
  raw data, cited prior experiments and complete constructs were not. Even and Swindell
  are complete author-abstract evidence only, with failed full-text acquisitions retained.
- Definition, hierarchy, graph ID, canonical taxon identifiers/references, REVIEWED
  status and earlier history are preserved. The IL1403 canonical note is qualified.
  Author self-review is not independent scientific sign-off.
tags:
- microbiology
- fermentation
- lactate
- primary-evidence
```
