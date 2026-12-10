# Sulfur-globule formation and compartment architecture review

- Review: 20261210T163720Z-sulfur-globule-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T15:47:47Z
- Finished UTC: 2026-12-10T16:37:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative graph distinguishes SQR-driven cytoplasmic S8 formation from native SgpD association with periplasmic globules, with exact chemical identity and explicit experimental boundaries.

## Scope And Provenance

All ten nodes and nine edges of sulfur_globule_sulfur_oxidation_intermediate, native SgpD reference, added canonical contexts and explicit mobilization/lineage gaps. Existing definition, hierarchy, mapping status and record-level evidence are preserved.

Selection: A microbiological inclusion record whose generic graph mixed reaction products, trait identity and unlike organism contexts.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 21019eebece6efdd0917bac2d3304bf2abfeb03e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000069 | data/traits/morphology/sulfur_globule.yaml | maintained | sulfur globule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000069 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000069 | All eleven new excerpts match inspected original text or a native API field. Graph, predicate, protein and unapplied-grounding checks pass. One unchanged record-level missing snippet is explicitly retained and asserted identical to the baseline. |
| Full repository QC | passed | True | traitmech:000069 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### SQR-dependent formation in an explicitly engineered context

graph: supported. Targets: traitmech:000069.

sulfur_sqr_protein enables sulfur_sqr_activity, which outputs sulfur_inorganic_polysulfides. The donor is C. pinatubonensis JMP134 and the engineered host is E. coli MG1655. Empty-vector comparisons and membrane-fraction chemistry support the represented branch. Native C. vitaeruminis DSM20294 supplies a separate observed granule context without individual SQR paralog assignment. The membrane fraction is not purified enzyme, and neither a strain-independent sufficiency claim nor native donor globule formation follows.

### Net polysulfide-to-S8 chemistry and inclusion identity

graph: supported. Targets: traitmech:000069.

sulfur_s8_production takes inorganic polysulfides as input and yields sulfur_cyclooctasulfur, which is located in sulfur_cytoplasmic_inclusion and realizes sulfur_globule_trait. Chemical time courses and reverse mixing support the net model; alternative spontaneous chain-extension scenarios are not individually demonstrated. Alkylation changes recovered chain distributions. S8 is not all cellular sulfane sulfur. GSH-dependent experiments do not establish the native Corynebacterium mycothiol mechanism. TEM, sulfur mapping and fluorescence accessibility support intracellular deposits; carbon at the edge does not identify a specific protein coat. Growth lag does not isolate a globule-specific fitness effect.

### SgpD association and periplasmic architecture without necessity inflation

graph: supported. Targets: traitmech:000069.

sulfur_sgpd_protein is located at sulfur_periplasmic_inclusion, whose periplasmic location and structure-to-trait relation form a distinct branch. The study uses Rif50, a DSM180 derivative, strong-promoter fusion expression and a sgpD deletion background. Full-length fusion rings and isolated globules differ from broadly distributed signal-peptide-only mCherry. Deletion retains globule formation, consumption, number and size under tested conditions. No essentiality or catalysis edge is asserted. Predicted promoter/terminator features do not experimentally exclude every polar effect. Oxygen exposure matures the reporter after anaerobic growth. Conflicting dose and localization wording in figure legends is not propagated.

### Excluded proposed PDO mobilization route and corrected reaction direction

scope: supported. Targets: traitmech:000069.

The former PDO oxidizes sulfite edge reversed substrate/product and linked unlike experimental contexts. Rudenko recombinant oxygen uptake with GSH/S8, structural comparison, proteomics and qPCR do not establish a native globule-to-GSSH transport/mobilization route or PDO necessity. The paper explicitly proposes that route. Sulfite nondetection and SoeABC proteomic nondetection cannot establish exclusive pathway flux. Sulfur reaccumulation and delayed Sox expression also do not prove the full cycle. Starvation medium contains sulfate, nitrate and trace supplements. The unsupported formation branch is removed, and the unresolved mobilization mechanism is retained as an explicit gap.

### Protein family, activity, chemistry and native component references

grounding: supported. Targets: traitmech:000069.

IPR015904 is a family linked in the native donor archive; GO:0070224 is a molecular activity, not the whole protein. CHEBI:29385 is S8, while former CHEBI:26833 is an atom. D3RP35 is active unreviewed Alvin_2515 from taxon 572477, reference proteome UP000001441, entry 53/sequence 1. The paper explicitly identifies SgpD and that locus; the reference is not the mCherry construct. Its inspected cross-references do not supply an exact whole-protein family identifier, so its label-only disposition is bounded and justified. AlphaFold/repeat predictions are not experimental structure evidence.

### Archived donor identity and no silent strain substitution

evidence: supported. Targets: traitmech:000069.

Q46V88 is deleted because its proteome is not reference. UniSave 123/sequence 1 and UniParc UPI000045FA0F identify native JMP134 Reut_B3588/AAZ62946.1, taxon 264198; all 558 archived residues match the UniParc sequence. Selected Xin 2020 Results/Figure 1 identity context independently names AAZ62946.1 as SQR. The archived native entry is not inserted as an active example. Beggiatoa current D401 and archived D402 references share a sequence but not strain identity and are not interchanged. Empty Cp-sqr and ALG68607 searches are bounded outcomes, not global absence. The Cv candidate query does not establish which paralog catalyzes the native phenotype.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3390/microorganisms11071792; https://pmc.ncbi.nlm.nih.gov/articles/PMC10386293/ | supports | Main methods, results and discussion inspected for reporter controls, native compartment identity and sgpD deletion limits.; Original PMC article HTML |
| source-2 | doi:10.1128/aem.01941-21; https://pmc.ncbi.nlm.nih.gov/articles/PMC8824267/ | supports | Main methods, results and discussion inspected for native versus engineered contexts, chemical detection and proposed chain-extension steps.; Original PMC article HTML |
| source-3 | doi:10.3390/ijms252010962; https://www.mdpi.com/1422-0067/25/20/10962/pdf?version=1728654052 | supports | Main scientific text inspected, using rendered pages to resolve an overlapping text layer. Recombinant PDO activity and native expression do not establish the proposed stored-globule mobilization route. Figures are inspected as part of the PDF; supplements/raw data were not reanalyzed.; Original publisher PDF |
| source-4 | source:pmc:kumpel2023-microorganisms-11-01792-g001-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad46/10386293/0ddceb356dd4/microorganisms-11-01792-g001.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.; Original PMC figure image |
| source-5 | source:pmc:kumpel2023-microorganisms-11-01792-g002-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad46/10386293/23593106bb93/microorganisms-11-01792-g002.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.; Original PMC figure image |
| source-6 | source:pmc:kumpel2023-microorganisms-11-01792-g006-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad46/10386293/9c033d2e3646/microorganisms-11-01792-g006.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.; Original PMC figure image |
| source-7 | source:pmc:wang2022-aem.01941-21-f001-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/088bea92947c/aem.01941-21-f001.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.; Original PMC figure image |
| source-8 | source:pmc:wang2022-aem.01941-21-f004-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/d4b50b8d25d2/aem.01941-21-f004.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.; Original PMC figure image |
| source-9 | source:pmc:wang2022-aem.01941-21-f006-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/051db3b2763c/aem.01941-21-f006.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.; Original PMC figure image |
| source-10 | source:uniprot:Cv-sqr-search-json; https://rest.uniprot.org/uniprotkb/search?query=organism_name%3A%22Corynebacterium+vitaeruminis%22+AND+%28protein_name%3Aquinone+OR+gene%3Asqr%29&amp;format=json&amp;size=30 | context_only | Current accession status, native locus/taxon/proteome or bounded query inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries are not presented as active exact examples.; Original UniProt API response |
| source-11 | source:uniprot:Cp-sqr-search-json; https://rest.uniprot.org/uniprotkb/search?query=organism_name%3A%22Cupriavidus+pinatubonensis%22+AND+gene%3Asqr&amp;format=json&amp;size=30 | context_only | Current accession status, native locus/taxon/proteome or bounded query inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries are not presented as active exact examples.; Original UniProt API response |
| source-12 | source:uniprot:Bg-PDO-search-json; https://rest.uniprot.org/uniprotkb/search?query=ALG68607&amp;format=json&amp;size=30 | context_only | Current accession status, native locus/taxon/proteome or bounded query inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries are not presented as active exact examples.; Original UniProt API response |
| source-13 | source:uniprot:Q46V88-json; https://rest.uniprot.org/uniprotkb/Q46V88.json | context_only | Current accession status, native locus/taxon/proteome or bounded query inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries are not presented as active exact examples.; Original UniProt API response |
| source-14 | source:uniprot:D3RP35-json; https://rest.uniprot.org/uniprotkb/D3RP35.json | context_only | Current accession status, native locus/taxon/proteome or bounded query inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries are not presented as active exact examples.; Original UniProt API response |
| source-15 | source:uniprot-uniparc:UPI000706C17D-json; https://rest.uniprot.org/uniparc/UPI000706C17D.json | context_only | Native sequence/locus relationships inspected. CpSQR has only an inactive UniProt reference in this response; Beggiatoa active D401 and archived D402 references are not silently interchanged.; Original UniParc sequence identity response |
| source-16 | source:uniprot-uniparc:UPI000045FA0F-json; https://rest.uniprot.org/uniparc/UPI000045FA0F.json | context_only | Native sequence/locus relationships inspected. CpSQR has only an inactive UniProt reference in this response; Beggiatoa active D401 and archived D402 references are not silently interchanged.; Original UniParc sequence identity response |
| source-17 | source:uniprot-unisave:Q46V88-history-json; https://rest.uniprot.org/unisave/Q46V88?format=json | context_only | Historical CpSQR accession, locus and version inspected; full archived sequence matches UniParc. The archived entry is not represented as active.; Original UniSave archive response |
| source-18 | source:uniprot-unisave:Q46V88-v123-txt; https://rest.uniprot.org/unisave/Q46V88?format=txt&amp;versions=123 | context_only | Historical CpSQR accession, locus and version inspected; full archived sequence matches UniParc. The archived entry is not represented as active.; Original UniSave archive response |
| source-19 | source:uniprot-proteomes:UP000001441-json; https://rest.uniprot.org/proteomes/UP000001441.json | context_only | Current accession status, native locus/taxon/proteome or bounded query inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries are not presented as active exact examples.; Original UniProt API response |
| source-20 | source:quickgo:sulfur-sqr-activity-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0070224 | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function.; Original ontology API response |
| source-21 | source:ols4:CHEBI-26833-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_26833 | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function.; Original ontology API response |
| source-22 | source:ols4:CHEBI-29385-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_29385 | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function.; Original ontology API response |
| source-23 | source:quickgo:sulfur-periplasm-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0042597 | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function.; Original ontology API response |
| source-24 | source:interpro:IPR015904-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR015904/ | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function.; Original ontology API response |
| source-25 | source:web-extract:cp2020-identity-capture-json; https://pmc.ncbi.nlm.nih.gov/articles/PMC7642071/ | context_only | Xin2020 Results/figure1 legend identify CpSQR AAZ62946.1. Only selected donor identity context is used; this is not a complete review of the study. Remote acquisition time is unknown; saved_at is local capture time.; Web-extracted primary article identity context; not original HTML bytes Access timestamp records local capture inspection; remote acquisition time is unknown and local capture time is separately preserved. |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide completion is implied.
- A representative chemical formation branch and a distinct structural branch are supported; they are not asserted to form one pathway in every organism. Precise spontaneous chain-extension reactions, native Corynebacterium paralog roles and stored-sulfur mobilization remain unresolved.
- Kumpel and Wang main methods/results/discussion and six original figures were inspected. Rudenko main scientific text and PDF figures were inspected, using rendered pages where the text layer overlaps. Supplements and raw measurements were not independently reanalyzed.
- Prange 2004 is abstract-only and supports no new detailed SgpABC genetics edge. Xin 2020 is used only for selected donor-identity context, preserved as a labeled web extraction rather than original HTML.
- Twenty-five selected source objects have verified hashes and receipts: twenty-four originals and one labeled extraction. 1 are shared through Drive; 24 are durable imports with publication pending. Capture assembly and remote acquisition timestamps remain distinct.
- The deleted native donor accession is preserved in archive provenance. Current D401 and archived D402 PDO references are not silently interchanged. Limited empty queries and database annotation do not establish global absence or independent experimental function.
- One unchanged Greening/Lithgow record-level evidence item lacks a snippet and remains explicitly reported by the isolated audit. All eleven new graph/protein excerpts are verified; the unchanged legacy definition and record-level references are outside the new mechanism evidence.
- No paid research, author contact or access-control bypass was used. Invalid challenge responses are excluded from evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T163720Z-sulfur-globule-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Sulfur-globule formation and compartment architecture review
started_at: '2026-12-10T15:47:47Z'
finished_at: '2026-12-10T16:37:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; it is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The representative graph distinguishes SQR-driven cytoplasmic S8 formation
  from native SgpD association with periplasmic globules, with exact chemical identity
  and explicit experimental boundaries.
source:
  git_revision: 21019eebece6efdd0917bac2d3304bf2abfeb03e
  state: git_commit
  inputs:
  - path: data/traits/morphology/sulfur_globule.yaml
    sha256: 848b79d7f47bd3a668e9c31c53600933300b4f72f1520705ec13dbfbd4a0215e
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: history/records/sulfur_globule/2026-12-10T162156Z-codex-eaf83d.yaml
    sha256: 4217b2a91b1d4b0393e74ab1ec7ba32e41a8c42f0a0a8b02b8b6a06d17d92502
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/sulfur_globule-causal-curation-2026-12-10.md
    sha256: e5dd5eb0b9616135a2681dcc2f013aa31f1042f8c6ede748bb8a45e0227650d1
    role: context
  - path: research/sulfur_globule-causal-sources-2026-12-10.json
    sha256: 60ce630d4c0995abe09afc0f9e96c40a78d4f5431cd45e639589745963cd7f8c
    role: context
  - path: research/traits/morphology/sulfur_globule-deep-research-falcon.md
    sha256: 989fc28727c9d1f4ef8c7a8b6e1b7505b9b9b174ff5a1ebf9cf882554f30571a
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All ten nodes and nine edges of sulfur_globule_sulfur_oxidation_intermediate,
    native SgpD reference, added canonical contexts and explicit mobilization/lineage
    gaps. Existing definition, hierarchy, mapping status and record-level evidence
    are preserved.
  selection: A microbiological inclusion record whose generic graph mixed reaction
    products, trait identity and unlike organism contexts.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000069
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other records and independent validation of the unchanged definition/legacy
      record-level sources
    reason: Outside this graph-focused observation.
targets:
- target_id: traitmech:000069
  path: data/traits/morphology/sulfur_globule.yaml
  label: sulfur globule
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/sulfur_globule.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just audit-uniprot --merge-existing --accession D3RP35
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000069
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: All eleven new excerpts match inspected original text or a native API field.
    Graph, predicate, protein and unapplied-grounding checks pass. One unchanged record-level
    missing snippet is explicitly retained and asserted identical to the baseline.
  target_ids:
  - traitmech:000069
  command: uv run python .temp/causal-20261210/check_sulfur_globule_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000069
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3390/microorganisms11071792
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10386293/
  accessed_at: '2026-12-10T15:49:50Z'
  support: supports
  summary: Main methods, results and discussion inspected for reporter controls, native
    compartment identity and sgpD deletion limits.; Original PMC article HTML
  snapshot_sha256: 17317c66b8a4c995f3be90e8cf22d1e719bacd618e697de1add96bdf3e17ca6b
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/aem.01941-21
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8824267/
  accessed_at: '2026-12-10T15:49:51Z'
  support: supports
  summary: Main methods, results and discussion inspected for native versus engineered
    contexts, chemical detection and proposed chain-extension steps.; Original PMC
    article HTML
  snapshot_sha256: f536b8e55497c29ac4fe176efea889e1b7ad56a86105847dac597ff8fc06ca2f
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3390/ijms252010962
  locator: https://www.mdpi.com/1422-0067/25/20/10962/pdf?version=1728654052
  accessed_at: '2026-12-10T15:51:04Z'
  support: supports
  summary: Main scientific text inspected, using rendered pages to resolve an overlapping
    text layer. Recombinant PDO activity and native expression do not establish the
    proposed stored-globule mobilization route. Figures are inspected as part of the
    PDF; supplements/raw data were not reanalyzed.; Original publisher PDF
  snapshot_sha256: bf29d392dd3c2b329dc2180ae20e43d4eb7f0ad57690de9bb85bec69467b1684
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:kumpel2023-microorganisms-11-01792-g001-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad46/10386293/0ddceb356dd4/microorganisms-11-01792-g001.jpg
  accessed_at: '2026-12-10T15:54:12Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.;
    Original PMC figure image'
  snapshot_sha256: 1dd21d6083a3cff2c6ac126e816dc8b19c1dfa5597cdcdbcde4be2b0220d94da
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:kumpel2023-microorganisms-11-01792-g002-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad46/10386293/23593106bb93/microorganisms-11-01792-g002.jpg
  accessed_at: '2026-12-10T15:54:24Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.;
    Original PMC figure image'
  snapshot_sha256: 1d4203b0f7ec2021bc4e1b2c8cf972fe7dd93537d67ea57b1903afe0bf72ee64
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:kumpel2023-microorganisms-11-01792-g006-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad46/10386293/9c033d2e3646/microorganisms-11-01792-g006.jpg
  accessed_at: '2026-12-10T15:54:38Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.;
    Original PMC figure image'
  snapshot_sha256: 44a260d64e6574793ed7ef8f6d13040ae6e78e22d81edd20e0f0b40b3ccc2895
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:wang2022-aem.01941-21-f001-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/088bea92947c/aem.01941-21-f001.jpg
  accessed_at: '2026-12-10T15:54:54Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.;
    Original PMC figure image'
  snapshot_sha256: f09e66f6634b6103b385c947cddb36ed36fcc31d8114d76aea0162b8dcfd546c
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:wang2022-aem.01941-21-f004-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/d4b50b8d25d2/aem.01941-21-f004.jpg
  accessed_at: '2026-12-10T15:55:09Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.;
    Original PMC figure image'
  snapshot_sha256: e3708adb40cb174da42e5796ff72d877b5c84126072e1a873260d03ddab72d8d
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:wang2022-aem.01941-21-f006-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/051db3b2763c/aem.01941-21-f006.jpg
  accessed_at: '2026-12-10T15:55:24Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.;
    Original PMC figure image'
  snapshot_sha256: 269a18c5bde6272e2d3c38880a98fad603eaa2f62ab81bf5a94066badae808d0
- evidence_id: source-10
  kind: database
  reference: source:uniprot:Cv-sqr-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_name%3A%22Corynebacterium+vitaeruminis%22+AND+%28protein_name%3Aquinone+OR+gene%3Asqr%29&format=json&size=30
  accessed_at: '2026-12-10T15:55:02Z'
  support: context_only
  summary: Current accession status, native locus/taxon/proteome or bounded query
    inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries
    are not presented as active exact examples.; Original UniProt API response
  snapshot_sha256: 53fb5e6ffe1bb6d3316ce688b38043f28462d686ee0818c8770725e4cfa868f3
- evidence_id: source-11
  kind: database
  reference: source:uniprot:Cp-sqr-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_name%3A%22Cupriavidus+pinatubonensis%22+AND+gene%3Asqr&format=json&size=30
  accessed_at: '2026-12-10T15:55:18Z'
  support: context_only
  summary: Current accession status, native locus/taxon/proteome or bounded query
    inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries
    are not presented as active exact examples.; Original UniProt API response
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-12
  kind: database
  reference: source:uniprot:Bg-PDO-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=ALG68607&format=json&size=30
  accessed_at: '2026-12-10T15:55:32Z'
  support: context_only
  summary: Current accession status, native locus/taxon/proteome or bounded query
    inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries
    are not presented as active exact examples.; Original UniProt API response
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-13
  kind: database
  reference: source:uniprot:Q46V88-json
  locator: https://rest.uniprot.org/uniprotkb/Q46V88.json
  accessed_at: '2026-12-10T15:58:50Z'
  support: context_only
  summary: Current accession status, native locus/taxon/proteome or bounded query
    inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries
    are not presented as active exact examples.; Original UniProt API response
  snapshot_sha256: 043ba056649a2b27961d6de6028dba8139b67ad988bb6e133a09c1aaae77e87c
- evidence_id: source-14
  kind: database
  reference: source:uniprot:D3RP35-json
  locator: https://rest.uniprot.org/uniprotkb/D3RP35.json
  accessed_at: '2026-12-10T15:59:07Z'
  support: context_only
  summary: Current accession status, native locus/taxon/proteome or bounded query
    inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries
    are not presented as active exact examples.; Original UniProt API response
  snapshot_sha256: 363fb02e3b75d1177e5ee6307c16989d1370a084c1f3e4d38e1d878786954b3f
- evidence_id: source-15
  kind: database
  reference: source:uniprot-uniparc:UPI000706C17D-json
  locator: https://rest.uniprot.org/uniparc/UPI000706C17D.json
  accessed_at: '2026-12-10T15:59:24Z'
  support: context_only
  summary: Native sequence/locus relationships inspected. CpSQR has only an inactive
    UniProt reference in this response; Beggiatoa active D401 and archived D402 references
    are not silently interchanged.; Original UniParc sequence identity response
  snapshot_sha256: d3011d9e128f3408c8086cf88b7a995ca148da56376a29377638d301e56060aa
- evidence_id: source-16
  kind: database
  reference: source:uniprot-uniparc:UPI000045FA0F-json
  locator: https://rest.uniprot.org/uniparc/UPI000045FA0F.json
  accessed_at: '2026-12-10T16:00:15Z'
  support: context_only
  summary: Native sequence/locus relationships inspected. CpSQR has only an inactive
    UniProt reference in this response; Beggiatoa active D401 and archived D402 references
    are not silently interchanged.; Original UniParc sequence identity response
  snapshot_sha256: 60b3540bc87eda6fd88fd733fe7c0681524c230c5b0bb178661eca972c1214a9
- evidence_id: source-17
  kind: database
  reference: source:uniprot-unisave:Q46V88-history-json
  locator: https://rest.uniprot.org/unisave/Q46V88?format=json
  accessed_at: '2026-12-10T16:00:31Z'
  support: context_only
  summary: Historical CpSQR accession, locus and version inspected; full archived
    sequence matches UniParc. The archived entry is not represented as active.; Original
    UniSave archive response
  snapshot_sha256: dd4db5bb75436c76cabb6157a9770cc9f71e0b63c129c3d868373bc575e92bc1
- evidence_id: source-18
  kind: database
  reference: source:uniprot-unisave:Q46V88-v123-txt
  locator: https://rest.uniprot.org/unisave/Q46V88?format=txt&versions=123
  accessed_at: '2026-12-10T16:01:50Z'
  support: context_only
  summary: Historical CpSQR accession, locus and version inspected; full archived
    sequence matches UniParc. The archived entry is not represented as active.; Original
    UniSave archive response
  snapshot_sha256: c77722c50cf8046ed5ea70c3e51668730903c42c095b1e6939041bde040f489c
- evidence_id: source-19
  kind: database
  reference: source:uniprot-proteomes:UP000001441-json
  locator: https://rest.uniprot.org/proteomes/UP000001441.json
  accessed_at: '2026-12-10T16:02:05Z'
  support: context_only
  summary: Current accession status, native locus/taxon/proteome or bounded query
    inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries
    are not presented as active exact examples.; Original UniProt API response
  snapshot_sha256: 8ae9a812e34882965cadc7ba4784200349f1e9e3ec889288772e3f6c5b03e47e
- evidence_id: source-20
  kind: database
  reference: source:quickgo:sulfur-sqr-activity-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0070224
  accessed_at: '2026-12-10T16:02:53Z'
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.; Original ontology API response'
  snapshot_sha256: 77d92b443a2ceca28074a63090e9da2d1d9ed5d4e07de561aee3b5a3241dc46b
- evidence_id: source-21
  kind: database
  reference: source:ols4:CHEBI-26833-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_26833
  accessed_at: '2026-12-10T16:03:09Z'
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.; Original ontology API response'
  snapshot_sha256: 777cfeb9ebab10f6327b708614584b10dee72062f509c0e577601bfb3e3d0db2
- evidence_id: source-22
  kind: database
  reference: source:ols4:CHEBI-29385-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_29385
  accessed_at: '2026-12-10T16:03:22Z'
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.; Original ontology API response'
  snapshot_sha256: 74555fb204449402227ae11233d8a033c5d7f3144155bb72ba3563ce9c95f800
- evidence_id: source-23
  kind: database
  reference: source:quickgo:sulfur-periplasm-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0042597
  accessed_at: '2026-12-10T16:07:01Z'
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.; Original ontology API response'
  snapshot_sha256: 8c278f36553cf57fa044d1bc975378c8e74ec344bb8426d2807cf5f350b9b645
- evidence_id: source-24
  kind: database
  reference: source:interpro:IPR015904-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR015904/
  accessed_at: '2026-12-10T16:07:48Z'
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.; Original ontology API response'
  snapshot_sha256: c57fc38b49e354c2fa04510960d495da5c6df60289b9e57317676b1a01ced491
- evidence_id: source-25
  kind: primary_source
  reference: source:web-extract:cp2020-identity-capture-json
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7642071/
  accessed_at: '2026-12-10T16:37:20Z'
  support: context_only
  summary: Xin2020 Results/figure1 legend identify CpSQR AAZ62946.1. Only selected
    donor identity context is used; this is not a complete review of the study. Remote
    acquisition time is unknown; saved_at is local capture time.; Web-extracted primary
    article identity context; not original HTML bytes Access timestamp records local
    capture inspection; remote acquisition time is unknown and local capture time
    is separately preserved.
  snapshot_sha256: 04f02d215389607da73ade97957b2c4d964508ebfc893f9e7290bcc2a0cc6a96
assessments:
- assessment_id: formation
  area: graph
  topic: SQR-dependent formation in an explicitly engineered context
  outcome: supported
  summary: sulfur_sqr_protein enables sulfur_sqr_activity, which outputs sulfur_inorganic_polysulfides.
    The donor is C. pinatubonensis JMP134 and the engineered host is E. coli MG1655.
    Empty-vector comparisons and membrane-fraction chemistry support the represented
    branch. Native C. vitaeruminis DSM20294 supplies a separate observed granule context
    without individual SQR paralog assignment. The membrane fraction is not purified
    enzyme, and neither a strain-independent sufficiency claim nor native donor globule
    formation follows.
  target_ids:
  - traitmech:000069
  evidence_ids:
  - source-2
  - source-7
  - source-9
- assessment_id: chemistry
  area: graph
  topic: Net polysulfide-to-S8 chemistry and inclusion identity
  outcome: supported
  summary: sulfur_s8_production takes inorganic polysulfides as input and yields sulfur_cyclooctasulfur,
    which is located in sulfur_cytoplasmic_inclusion and realizes sulfur_globule_trait.
    Chemical time courses and reverse mixing support the net model; alternative spontaneous
    chain-extension scenarios are not individually demonstrated. Alkylation changes
    recovered chain distributions. S8 is not all cellular sulfane sulfur. GSH-dependent
    experiments do not establish the native Corynebacterium mycothiol mechanism. TEM,
    sulfur mapping and fluorescence accessibility support intracellular deposits;
    carbon at the edge does not identify a specific protein coat. Growth lag does
    not isolate a globule-specific fitness effect.
  target_ids:
  - traitmech:000069
  evidence_ids:
  - source-2
  - source-8
  - source-9
  - source-22
  - source-21
- assessment_id: architecture
  area: graph
  topic: SgpD association and periplasmic architecture without necessity inflation
  outcome: supported
  summary: sulfur_sgpd_protein is located at sulfur_periplasmic_inclusion, whose periplasmic
    location and structure-to-trait relation form a distinct branch. The study uses
    Rif50, a DSM180 derivative, strong-promoter fusion expression and a sgpD deletion
    background. Full-length fusion rings and isolated globules differ from broadly
    distributed signal-peptide-only mCherry. Deletion retains globule formation, consumption,
    number and size under tested conditions. No essentiality or catalysis edge is
    asserted. Predicted promoter/terminator features do not experimentally exclude
    every polar effect. Oxygen exposure matures the reporter after anaerobic growth.
    Conflicting dose and localization wording in figure legends is not propagated.
  target_ids:
  - traitmech:000069
  evidence_ids:
  - source-1
  - source-4
  - source-5
  - source-6
  - source-23
- assessment_id: pdo-boundary
  area: scope
  topic: Excluded proposed PDO mobilization route and corrected reaction direction
  outcome: supported
  summary: The former PDO oxidizes sulfite edge reversed substrate/product and linked
    unlike experimental contexts. Rudenko recombinant oxygen uptake with GSH/S8, structural
    comparison, proteomics and qPCR do not establish a native globule-to-GSSH transport/mobilization
    route or PDO necessity. The paper explicitly proposes that route. Sulfite nondetection
    and SoeABC proteomic nondetection cannot establish exclusive pathway flux. Sulfur
    reaccumulation and delayed Sox expression also do not prove the full cycle. Starvation
    medium contains sulfate, nitrate and trace supplements. The unsupported formation
    branch is removed, and the unresolved mobilization mechanism is retained as an
    explicit gap.
  target_ids:
  - traitmech:000069
  evidence_ids:
  - source-3
  - source-15
- assessment_id: identity
  area: grounding
  topic: Protein family, activity, chemistry and native component references
  outcome: supported
  summary: IPR015904 is a family linked in the native donor archive; GO:0070224 is
    a molecular activity, not the whole protein. CHEBI:29385 is S8, while former CHEBI:26833
    is an atom. D3RP35 is active unreviewed Alvin_2515 from taxon 572477, reference
    proteome UP000001441, entry 53/sequence 1. The paper explicitly identifies SgpD
    and that locus; the reference is not the mCherry construct. Its inspected cross-references
    do not supply an exact whole-protein family identifier, so its label-only disposition
    is bounded and justified. AlphaFold/repeat predictions are not experimental structure
    evidence.
  target_ids:
  - traitmech:000069
  evidence_ids:
  - source-1
  - source-14
  - source-19
  - source-24
  - source-20
  - source-22
  - source-21
- assessment_id: archive
  area: evidence
  topic: Archived donor identity and no silent strain substitution
  outcome: supported
  summary: Q46V88 is deleted because its proteome is not reference. UniSave 123/sequence
    1 and UniParc UPI000045FA0F identify native JMP134 Reut_B3588/AAZ62946.1, taxon
    264198; all 558 archived residues match the UniParc sequence. Selected Xin 2020
    Results/Figure 1 identity context independently names AAZ62946.1 as SQR. The archived
    native entry is not inserted as an active example. Beggiatoa current D401 and
    archived D402 references share a sequence but not strain identity and are not
    interchanged. Empty Cp-sqr and ALG68607 searches are bounded outcomes, not global
    absence. The Cv candidate query does not establish which paralog catalyzes the
    native phenotype.
  target_ids:
  - traitmech:000069
  evidence_ids:
  - source-13
  - source-17
  - source-18
  - source-16
  - source-25
  - source-15
  - source-10
  - source-11
  - source-12
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide completion
  is implied.
- A representative chemical formation branch and a distinct structural branch are
  supported; they are not asserted to form one pathway in every organism. Precise
  spontaneous chain-extension reactions, native Corynebacterium paralog roles and
  stored-sulfur mobilization remain unresolved.
- Kumpel and Wang main methods/results/discussion and six original figures were inspected.
  Rudenko main scientific text and PDF figures were inspected, using rendered pages
  where the text layer overlaps. Supplements and raw measurements were not independently
  reanalyzed.
- Prange 2004 is abstract-only and supports no new detailed SgpABC genetics edge.
  Xin 2020 is used only for selected donor-identity context, preserved as a labeled
  web extraction rather than original HTML.
- 'Twenty-five selected source objects have verified hashes and receipts: twenty-four
  originals and one labeled extraction. 1 are shared through Drive; 24 are durable
  imports with publication pending. Capture assembly and remote acquisition timestamps
  remain distinct.'
- The deleted native donor accession is preserved in archive provenance. Current D401
  and archived D402 PDO references are not silently interchanged. Limited empty queries
  and database annotation do not establish global absence or independent experimental
  function.
- One unchanged Greening/Lithgow record-level evidence item lacks a snippet and remains
  explicitly reported by the isolated audit. All eleven new graph/protein excerpts
  are verified; the unchanged legacy definition and record-level references are outside
  the new mechanism evidence.
- No paid research, author contact or access-control bypass was used. Invalid challenge
  responses are excluded from evidence.
links:
- research/sulfur_globule-causal-curation-2026-12-10.md
- research/sulfur_globule-causal-sources-2026-12-10.json
- history/records/sulfur_globule/2026-12-10T162156Z-codex-eaf83d.yaml
tags:
- microbiology
- sulfur-globule
- sulfur-oxidation
- causal-graphs
```
