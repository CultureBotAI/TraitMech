# DMSO respiration: native genetic contributions and membrane-assay context

- Review: 20261211T110924Z-dmso-native-genetics-membrane-activity
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T10:13:50Z
- Finished UTC: 2026-12-11T11:09:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The mixed DMSO sketch is separated into a native MR-1 protein mechanism and a Moorella growth/activity context without an experimentally assigned causal protein system. Three semantic mismatches are corrected and three MR-1 protein references have explicit locus/sequence and study-primer support. Proposed electron flow, complete architecture and energy coupling remain unresolved.

## Scope And Provenance

Both graphs: eleven node occurrences, ten edges, three protein examples, revised canonical and discussion notes, record/repository histories and affected generated products. Inherited overview identity/evidence are preserved outside comprehensive revalidation.

Selection: One existing microbiology metabolism record selected after tetrathionate respiration. Native primary sources and current identity records were inspected; no paid provider, batch research expansion or agent delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2b171022024a14dae92a35a8de3b04f8260d8220.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000201 | data/traits/metabolism/dimethyl_sulfoxide_respiration.yaml | maintained | dimethyl sulfoxide respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| audit-graphs | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| audit-graph-protein-taxa | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| audit-predicate-domains | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| audit-snippets | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| audit-uniprot | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| ground-nodes | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| ground-predicates | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| audit-proposals | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| check-biolink-coverage | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| gen-pages | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| gen-priority-dashboard | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| gen-discussions-data | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| validate-history | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| validate-products | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| audit-writers | passed | True | traitmech:000201 | Maintained validation or regeneration command passed for the curated record and affected products. |
| qc | passed | True | traitmech:000201 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000201 | Every declared public input hash equals its committed blob. |
| derived-products | passed | True | traitmech:000201 | The search entry and both rendered graph scientific fields match the maintained record; other pages changed only their corpus timestamp. |
| source-identity-canary | passed | True | traitmech:000201 | Schema, graph, predicate, snippet and protein checks passed. All13 excerpts match retained native papers; native identities, complete genomic translations and two study-primer matches were checked. |

## Scientific And Domain Assessments

### Graph0 edges0–3: DmsAB, assay input, growth and trait

graph: supported. Targets: traitmech:000201.

Native dmsB and polar dmsE::Km defects, sequence-based subunit assignments and artificial-donor cell/lysate assays support the terminal system. Tagged DmsB partially rescues growth; untagged rescue is data not shown. These are distinct from purified subunit activity, direct DMS balance or measured ATP/proton coupling. Duplicate-culture ranges and inaccessible supplemental fumarate controls qualify the readout.

### Graph0 edges4–5: partial DmsE and secretion contributions

graph: supported. Targets: traitmech:000201.

The nonpolar dmsE mutant retains growth despite elevated dmsFAB transcription and artificial-donor activity. gspE/gspJ/pilD mutants likewise retain growth at reduced capacity. These are conditional contributions, not universal absolute requirements or direct measurements of the proposed CymA–DmsE–DmsAB electron path.

### Graph0 DmsAB description and scope; independent localization evidence

graph: supported. Targets: traitmech:000201.

Immunogold microscopy measures constitutively expressed C-terminal 3xHA-tagged DmsB in a deletion strain, with heterogeneous anaerobic labeling and incomplete functional rescue. DmsA and intact-complex localization are inferred; no paired secretion-mutant localization assay is shown. Protease resistance and Figure5 electron-flow architecture are not independent direct proofs of those steps.

### Graph1 edges0–3: DMSO input, activity induction and growth

graph: supported. Targets: traitmech:000201.

DSM521 DMSO supplementation produces conditional growth stimulation and induces membrane reductase activity. Reduced BV/MV/AQDS are artificial donors; the physiological donor is unknown. HPLC measures DMSO disappearance and metabolic profiles without a shown direct DMS balance. Omics associations do not assign a necessary dmsAB pair, so this graph remains NONMECHANISTIC.

### Graph1 scope and quantitative exclusions

evidence: supported. Targets: traitmech:000201.

Membrane/cytoplasm percentages conflict with the stated total activities; the reported OD-relative increase is arithmetically inconsistent with its endpoints. Qualitative growth and membrane enrichment are retained. DmsC mass, chaperone-locus and method-wording discrepancies prevent precise subunit assignment from prose. Biological replication differs across growth, metabolite and membrane assays; raw data are not reanalyzed.

### DMSO, activity, growth-process and module identities

grounding: supported. Targets: traitmech:000201.

CHEBI28262 remains neutral DMSO. GO0009388 is obsolete antisense RNA and is retracted. Candidate MF GO0009389 specifies a menaquinol-linked reaction; the artificial-donor activities remain reviewed labels because physiological donation was not measured. GO0019645 is an anaerobic electron transport chain, not assay-scoped growth. IPR011888 is a DmsA/YnfE family, not a whole complex; the DmsAB module remains a reviewed label. IPR020015 family metadata and the Q8EH05 cross-reference identify DmsE without using description prose as experimental proof.

### Three qualified MR-1 protein references and excluded DmsF assignment

grounding: supported. Targets: traitmech:000201.

Four native DmsABEF CDS translations in AE014299.2 equal the complete UniProt sequences. The DmsB-HA cloning primers match SO_1430 uniquely after removing restriction-site prefixes. The three used entries retain PE3/PE4 status; Gralnick is not indexed in their native citations, so study-locus/primer plus genomic mapping supplies the identity rationale. This is not stock sequencing or complete construct reconstruction; DmsF remains context only.

### Eleven selected assets, thirteen excerpts, histories and generated products

provenance: supported. Targets: traitmech:000201.

Native originals, library objects/records and receipt states were hash-verified. Five Gralnick and seven Rosenbaum main figures were assessed. Interstitials and failed PDF access are excluded; native figure packaging is task-created, not a publisher archive. Pending publication is not reported as sharing. Guarded curation history and append-only repository history accompany regenerated products and exact-commit QC.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.0505959103; https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/ | supports | Native PMC1450229 HTML title/DOI/article structure verified; main Results, Discussion, Methods, Table1 and captions assessed. Native main/supplemental image assessment is separate. Tagged DmsB localization, partial genetic defects, artificial-donor assays and predicted electron-transfer models are distinguished. No direct DmsA localization, intact-complex architecture, ATP yield or DMS product balance is certified. A PMC download interstitial and failed Caltech PDF retrieval are excluded as paper evidence. |
| source-2 | doi:10.1111/1462-2920.15971; https://publikationen.ub.uni-frankfurt.de/files/76122/Environmental_Microbiology-2022-Rosenbaum.pdf | supports | Native13-page institutional PDF title/DOI/authors and CC BY statement verified; scientific text/Methods throughpage10, Tables1–2 and all7mainfigures assessed. DSM521 growth/HPLC/membrane activity/omics remain distinct. Numerical percent and annotation inconsistencies are retained; no precise87percent membrane fraction, autonomous dms-subunit catalysis, direct product/ATP balance or measured proton coupling is asserted. Supplements, raw omics and full bibliography are unassessed. Repositorymetadata specifies CC BY4.0. |
| source-3 | source:ols:CHEBI28262-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28262 | context_only | Native neutral dimethyl sulfoxide identity, formula C2H6OS and charge0, checked. Chemical identity context, not evidence of a biological reaction. |
| source-4 | source:ols:GO0009388-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009388 | context_only | Native obsolete antisense RNA identity; rejects the previous reductase activity mapping. This is a specific mismatched identifier, not a claim that no correct term exists. |
| source-5 | source:ols:GO0019645-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019645 | context_only | Native anaerobic electron transport chain identity; the former generic anaerobic respiration/growth label is not an exact semantic match. No measured transmembrane electrochemical gradient is inferred from this ontology definition. |
| source-6 | source:ols:GO0009389-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009389 | context_only | Native nonobsolete dimethyl sulfoxide reductase activity term specifies a menaquinol-linked reaction. It is a candidate checked and excluded as an exact grounding for these artificial-donor assays because physiological electron donation was not demonstrated. The activities remain reviewed labels. |
| source-7 | source:interpro:IPR011888-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011888/ | context_only | Native family Anaerobic dimethyl sulphoxide reductase, subunit A, DmsA/YnfE. A subunit family is not the full DmsAB or DmsEFAB assembly; the previous complex mapping is retracted. |
| source-8 | source:interpro:IPR020015-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020015/ | context_only | Native DmsE family metadata and Q8EH05 cross-reference identify the protein family. Description text, if automated, is not used as experimental evidence; native deletion physiology supplies the functional claim. |
| source-9 | source:uniprot:dmso-mr1-dmsabef-search-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28gene_exact%3AdmsA+OR+gene_exact%3AdmsB+OR+gene_exact%3AdmsE+OR+gene_exact%3AdmsF%29&amp;format=json&amp;size=500 | context_only | Native four-entry MR-1 DmsABEF reference query, release2026_04. Complete AE014299.2 CDS translations equal all four UniProt sequences; study DmsB-HA primers match SO_1430 uniquely after removal of cloning prefixes. Three qualified examples are used: DmsA Q8EH03 PE3, DmsB Q8EH02 PE4, DmsE Q8EH05 PE4. DmsF Q8EH04 PE4 remains context only. Gralnick is not indexed among the native entry citations; study locus/primer plus genomic-reference mapping supplies identity. No experimental-stock or autonomous-catalysis certification. |
| source-10 | source:pmc:PMC1450229-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/ | supports | Five unchanged native PMC1450229 main-figure images, all visually assessed, in a task-created ZIP with manifest. Figure1 is gene-cluster comparison, Figures2/3 conditional expression/growth with partial mutant defects, Figure4 tagged DmsB microscopy, Figure5 a proposed electron-flow model. Six observed supplemental URLs returned download interstitials despite HTTP200; failed bodies are retained privately and excluded from ZIP evidence. Supplemental plots and tables remain unassessed. No raw-data or image-integrity assessment. |
| source-11 | source:ncbi:AE014299-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AE014299&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native complete MR-1 genome AE014299.2 used for a bounded identity check. All six Burns2009 Table2 RT-PCR primers match uniquely, in expected orientations, within SO_4062/SO_4061/SO_4060 (currently phsABC). SO_4062 CDS AAN57036.1 and its independently translated sequence exactly equal760aa Q8EA47. This resolves the historical PsrA name and excludes TetR regulator Q8EE94/SO_2493. It is not complete genome annotation review, experimental-stock resequencing, construct reconstruction or proof of enzyme chemistry. Two ENA read timeouts preceded successful NCBI retrieval. Reuse: Native MR-1 AE014299.2 genome reused for four complete DmsABEF reference translations and two DmsB-HA study-primer matches. The prior sulfur-locus inspection is distinct; this is not experimental-stock resequencing or proof of every protein annotation. |

## Limits And Additional Notes

- MR-1 native genetics, tagged-DmsB localization and artificial-donor assays are distinct from Moorella DSM521 growth, membrane activity and omics.
- DmsE and secretion mutants retain growth. The DmsB tag partially rescues growth; direct DmsA or intact-complex localization and secretion-mutant localization are not established.
- Physiological partner-to-partner electron transfer, complete reductase architecture, direct DMS/ATP balances and proton stoichiometry remain unresolved.
- Moorella dmsAB expression and proteomic associations do not establish the necessary catalytic system. Numerical percentage, annotation and method-wording inconsistencies are retained rather than silently corrected.
- Native MR-1 reference CDS/protein sequence equality and study-primer matches do not certify experimental stocks or full constructs. UniProt evidence levels remain PE3/PE4, and the selected paper is not indexed among those native citations.
- Five Gralnick and seven Rosenbaum main figures were viewed; six Gralnick supplement links returned rejected interstitials. Rosenbaum supplements, raw data, full bibliographies and image-integrity analysis remain unassessed.
- Shared-library receipt states are exact last-attempt states; durable local ingestion is not verified Drive publication. Failed acquisition bodies remain private and are excluded from selected evidence.
- Inherited definition, hierarchy, overview evidence and PROPOSED status remain outside comprehensive revalidation. Author self-review is not independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T110924Z-dmso-native-genetics-membrane-activity
kind: record
repository: culturebotai/TraitMech
title: 'DMSO respiration: native genetic contributions and membrane-assay context'
started_at: '2026-12-11T10:13:50Z'
finished_at: '2026-12-11T11:09:24Z'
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
summary: The mixed DMSO sketch is separated into a native MR-1 protein mechanism and
  a Moorella growth/activity context without an experimentally assigned causal protein
  system. Three semantic mismatches are corrected and three MR-1 protein references
  have explicit locus/sequence and study-primer support. Proposed electron flow, complete
  architecture and energy coupling remain unresolved.
source:
  git_revision: 2b171022024a14dae92a35a8de3b04f8260d8220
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
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 01547948752992341d9ae8d6973e8e091358b689f24521822b2b9538fed918fd
    role: context
  - path: app/dashboard/priority.json
    sha256: cbd0c63a0e322072cee577f34648619ec7f61c09492e564655cb0de9b953e338
    role: context
  - path: app/discussions/data.js
    sha256: 91787e7c04f35cd3ddd2cbc38c77aae4095240fcd38d9bcb6317a2049c199607
    role: context
  - path: data/traits/metabolism/dimethyl_sulfoxide_respiration.yaml
    sha256: 9b0217375b50a89f81320d9446f5a144a9906eaa956e4c48c17d35dc0dfc6ef9
    role: target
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
  - path: history/records/dimethyl_sulfoxide_respiration/2026-12-11T104728Z-codex-2b5db5.yaml
    sha256: d3f2c0005ca336341c6141d04bc5de7eaaacd18b40e4e7b90b408899fae7256e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: ba380ade68facfd51265a65c8fea6f7903ae61a29f7455439d6f6ddeb6e28a0d
    role: context
  - path: pages/traits/metabolism/dimethyl_sulfoxide_respiration.html
    sha256: 5913455b711e4955ae25bf88f4fd0480e7e195f5c8d3aefc9dd0dfbfd809652d
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1f1d25cec56a3acfe6d1bd528a9a4c854258e3bb067f55547b555af387b7527c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8532b6fd236cea9cf6e1a3059bdf359d1362e9e002649fb5ed801325f2ccc719
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ca9b87dacd9d8d00928c07ce3b4698abb1096be1ddd5522e9e7233f978bb561e
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: dbb868b815c652e13941399e1b39092201eb5093335cf50fe19c83dac9e4f512
    role: context
  - path: research/dmso-causal-research-2026-12-11.md
    sha256: ce50fc2a6b01afad8b483c3ac1146f86e2f4f2502d990f0c8eb3f45d4fcb6066
    role: context
  - path: research/dmso-causal-sources-2026-12-11.json
    sha256: 586fb7843e57f0f284827f0540bda8e39f81238288ab5424b9da2af524f45ffa
    role: context
  - path: research/sulfur-respiration-causal-sources-2026-12-11.json
    sha256: aec4842e339410f2a26cabc7362bbaa145f013a1a4bcd37c0d9003ccf0c6da66
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_dimethyl_sulfoxide_respiration_trait.py
    sha256: 264f3f634794ada4222faa9bf79507af9785585451c9b0f60a9dcb972de880aa
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000201
  path: data/traits/metabolism/dimethyl_sulfoxide_respiration.yaml
  label: dimethyl sulfoxide respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: 'Both graphs: eleven node occurrences, ten edges, three protein examples,
    revised canonical and discussion notes, record/repository histories and affected
    generated products. Inherited overview identity/evidence are preserved outside
    comprehensive revalidation.'
  selection: One existing microbiology metabolism record selected after tetrathionate
    respiration. Native primary sources and current identity records were inspected;
    no paid provider, batch research expansion or agent delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000201
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, synonym, hierarchy, PROPOSED status and overview
      evidence
    reason: Preserved outside this bounded graph assessment.
  - target: Direct DmsA localization, complete DmsEFAB architecture, physiological
      electron transfer and direct DMS/ATP or proton balances
    reason: Not resolved by the selected native experiments; OPEN research gap retained.
  - target: Supplemental figures/tables, raw omics, complete bibliography, image integrity
      and experimental-stock sequencing
    reason: Not assessed; inaccessible Gralnick supplement responses were rejected.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just audit-uniprot --merge-existing --accession Q8EH03 --accession Q8EH02
    --accession Q8EH05
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and affected products.
  target_ids:
  - traitmech:000201
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000201
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input hash equals its committed blob.
  target_ids:
  - traitmech:000201
  command: uv run --offline python .temp/causal-20261210/inspect_dmso_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The search entry and both rendered graph scientific fields match the maintained
    record; other pages changed only their corpus timestamp.
  target_ids:
  - traitmech:000201
  command: uv run --offline python .temp/causal-20261210/verify_dmso_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Schema, graph, predicate, snippet and protein checks passed. All13 excerpts
    match retained native papers; native identities, complete genomic translations
    and two study-primer matches were checked.
  target_ids:
  - traitmech:000201
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_dmso_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.0505959103
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/
  accessed_at: '2026-12-11T10:17:25.201691Z'
  support: supports
  summary: Native PMC1450229 HTML title/DOI/article structure verified; main Results,
    Discussion, Methods, Table1 and captions assessed. Native main/supplemental image
    assessment is separate. Tagged DmsB localization, partial genetic defects, artificial-donor
    assays and predicted electron-transfer models are distinguished. No direct DmsA
    localization, intact-complex architecture, ATP yield or DMS product balance is
    certified. A PMC download interstitial and failed Caltech PDF retrieval are excluded
    as paper evidence.
  snapshot_sha256: 73e98040568bf1ddfc3a40f6698f4ad3b33509fc7a24c94583dba093102b2aa4
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/1462-2920.15971
  locator: https://publikationen.ub.uni-frankfurt.de/files/76122/Environmental_Microbiology-2022-Rosenbaum.pdf
  accessed_at: '2026-12-11T10:18:17.590845Z'
  support: supports
  summary: Native13-page institutional PDF title/DOI/authors and CC BY statement verified;
    scientific text/Methods throughpage10, Tables1–2 and all7mainfigures assessed.
    DSM521 growth/HPLC/membrane activity/omics remain distinct. Numerical percent
    and annotation inconsistencies are retained; no precise87percent membrane fraction,
    autonomous dms-subunit catalysis, direct product/ATP balance or measured proton
    coupling is asserted. Supplements, raw omics and full bibliography are unassessed.
    Repositorymetadata specifies CC BY4.0.
  snapshot_sha256: 5e1db8796944286d89c0cc5c9c0345e2a5ea6415b4a46429a8a0e56cc93a58bb
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI28262-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28262
  accessed_at: '2026-12-11T10:20:51.472310Z'
  support: context_only
  summary: Native neutral dimethyl sulfoxide identity, formula C2H6OS and charge0,
    checked. Chemical identity context, not evidence of a biological reaction.
  snapshot_sha256: 0b338f9061991f4f53a42ec0e535911b4edf5cc427992889bc17a292cd83562d
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0009388-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009388
  accessed_at: '2026-12-11T10:24:17.305524Z'
  support: context_only
  summary: Native obsolete antisense RNA identity; rejects the previous reductase
    activity mapping. This is a specific mismatched identifier, not a claim that no
    correct term exists.
  snapshot_sha256: 830e0f3de4eaa9586d782436ec8936749c322f17c7cf3266004e1432d9dd2098
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0019645-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019645
  accessed_at: '2026-12-11T10:24:18.226240Z'
  support: context_only
  summary: Native anaerobic electron transport chain identity; the former generic
    anaerobic respiration/growth label is not an exact semantic match. No measured
    transmembrane electrochemical gradient is inferred from this ontology definition.
  snapshot_sha256: 4f7a77c12f60916491bd485d7849be22488dc323f3cc84df7a0a994e3998a569
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0009389-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009389
  accessed_at: '2026-12-11T10:40:01.897639Z'
  support: context_only
  summary: Native nonobsolete dimethyl sulfoxide reductase activity term specifies
    a menaquinol-linked reaction. It is a candidate checked and excluded as an exact
    grounding for these artificial-donor assays because physiological electron donation
    was not demonstrated. The activities remain reviewed labels.
  snapshot_sha256: 38e104c8e113634844beaffee78a2d33e3667b22ac3b1b0896d25b4e057e5162
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR011888-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011888/
  accessed_at: '2026-12-11T10:24:18.948075Z'
  support: context_only
  summary: Native family Anaerobic dimethyl sulphoxide reductase, subunit A, DmsA/YnfE.
    A subunit family is not the full DmsAB or DmsEFAB assembly; the previous complex
    mapping is retracted.
  snapshot_sha256: f6f0ac11257fb53db5a14907af9c7053aafe4acddc42c9724c920e59a6f392e2
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR020015-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020015/
  accessed_at: '2026-12-11T10:41:06.238993Z'
  support: context_only
  summary: Native DmsE family metadata and Q8EH05 cross-reference identify the protein
    family. Description text, if automated, is not used as experimental evidence;
    native deletion physiology supplies the functional claim.
  snapshot_sha256: 2fbc2fc62ab2f4057c7890633be892c1b92786eac9b2a26fc25dfa3807cd44a7
- evidence_id: source-9
  kind: database
  reference: source:uniprot:dmso-mr1-dmsabef-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28gene_exact%3AdmsA+OR+gene_exact%3AdmsB+OR+gene_exact%3AdmsE+OR+gene_exact%3AdmsF%29&format=json&size=500
  accessed_at: '2026-12-11T10:24:19.645814Z'
  support: context_only
  summary: 'Native four-entry MR-1 DmsABEF reference query, release2026_04. Complete
    AE014299.2 CDS translations equal all four UniProt sequences; study DmsB-HA primers
    match SO_1430 uniquely after removal of cloning prefixes. Three qualified examples
    are used: DmsA Q8EH03 PE3, DmsB Q8EH02 PE4, DmsE Q8EH05 PE4. DmsF Q8EH04 PE4 remains
    context only. Gralnick is not indexed among the native entry citations; study
    locus/primer plus genomic-reference mapping supplies identity. No experimental-stock
    or autonomous-catalysis certification.'
  snapshot_sha256: d7b228a98f688090d5457561f48041f1435b2fd6d6a7b3188a3171dea11929ca
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC1450229-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/
  accessed_at: '2026-12-11T10:25:04.782395Z'
  support: supports
  summary: Five unchanged native PMC1450229 main-figure images, all visually assessed,
    in a task-created ZIP with manifest. Figure1 is gene-cluster comparison, Figures2/3
    conditional expression/growth with partial mutant defects, Figure4 tagged DmsB
    microscopy, Figure5 a proposed electron-flow model. Six observed supplemental
    URLs returned download interstitials despite HTTP200; failed bodies are retained
    privately and excluded from ZIP evidence. Supplemental plots and tables remain
    unassessed. No raw-data or image-integrity assessment.
  snapshot_sha256: 55fef944dcda108a0472ee419495cbba6688d1630cec1ccbf2ba667714607398
- evidence_id: source-11
  kind: database
  reference: source:ncbi:AE014299-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AE014299&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T09:35:41.414991Z'
  support: context_only
  summary: 'Native complete MR-1 genome AE014299.2 used for a bounded identity check.
    All six Burns2009 Table2 RT-PCR primers match uniquely, in expected orientations,
    within SO_4062/SO_4061/SO_4060 (currently phsABC). SO_4062 CDS AAN57036.1 and
    its independently translated sequence exactly equal760aa Q8EA47. This resolves
    the historical PsrA name and excludes TetR regulator Q8EE94/SO_2493. It is not
    complete genome annotation review, experimental-stock resequencing, construct
    reconstruction or proof of enzyme chemistry. Two ENA read timeouts preceded successful
    NCBI retrieval. Reuse: Native MR-1 AE014299.2 genome reused for four complete
    DmsABEF reference translations and two DmsB-HA study-primer matches. The prior
    sulfur-locus inspection is distinct; this is not experimental-stock resequencing
    or proof of every protein annotation.'
  snapshot_sha256: 24867620ed19ec41ecc65c2cadc102116af035f94a76adbfe54b61bba78fb308
assessments:
- assessment_id: mr1-terminal-system
  area: graph
  topic: 'Graph0 edges0–3: DmsAB, assay input, growth and trait'
  outcome: supported
  summary: Native dmsB and polar dmsE::Km defects, sequence-based subunit assignments
    and artificial-donor cell/lysate assays support the terminal system. Tagged DmsB
    partially rescues growth; untagged rescue is data not shown. These are distinct
    from purified subunit activity, direct DMS balance or measured ATP/proton coupling.
    Duplicate-culture ranges and inaccessible supplemental fumarate controls qualify
    the readout.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-1
  - source-10
- assessment_id: dmse-secretion
  area: graph
  topic: 'Graph0 edges4–5: partial DmsE and secretion contributions'
  outcome: supported
  summary: The nonpolar dmsE mutant retains growth despite elevated dmsFAB transcription
    and artificial-donor activity. gspE/gspJ/pilD mutants likewise retain growth at
    reduced capacity. These are conditional contributions, not universal absolute
    requirements or direct measurements of the proposed CymA–DmsE–DmsAB electron path.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-1
  - source-10
- assessment_id: localization-boundary
  area: graph
  topic: Graph0 DmsAB description and scope; independent localization evidence
  outcome: supported
  summary: Immunogold microscopy measures constitutively expressed C-terminal 3xHA-tagged
    DmsB in a deletion strain, with heterogeneous anaerobic labeling and incomplete
    functional rescue. DmsA and intact-complex localization are inferred; no paired
    secretion-mutant localization assay is shown. Protease resistance and Figure5
    electron-flow architecture are not independent direct proofs of those steps.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-1
  - source-10
- assessment_id: moorella-interventions
  area: graph
  topic: 'Graph1 edges0–3: DMSO input, activity induction and growth'
  outcome: supported
  summary: DSM521 DMSO supplementation produces conditional growth stimulation and
    induces membrane reductase activity. Reduced BV/MV/AQDS are artificial donors;
    the physiological donor is unknown. HPLC measures DMSO disappearance and metabolic
    profiles without a shown direct DMS balance. Omics associations do not assign
    a necessary dmsAB pair, so this graph remains NONMECHANISTIC.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-2
- assessment_id: moorella-reporting-limits
  area: evidence
  topic: Graph1 scope and quantitative exclusions
  outcome: supported
  summary: Membrane/cytoplasm percentages conflict with the stated total activities;
    the reported OD-relative increase is arithmetically inconsistent with its endpoints.
    Qualitative growth and membrane enrichment are retained. DmsC mass, chaperone-locus
    and method-wording discrepancies prevent precise subunit assignment from prose.
    Biological replication differs across growth, metabolite and membrane assays;
    raw data are not reanalyzed.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-2
- assessment_id: chemical-function-family
  area: grounding
  topic: DMSO, activity, growth-process and module identities
  outcome: supported
  summary: CHEBI28262 remains neutral DMSO. GO0009388 is obsolete antisense RNA and
    is retracted. Candidate MF GO0009389 specifies a menaquinol-linked reaction; the
    artificial-donor activities remain reviewed labels because physiological donation
    was not measured. GO0019645 is an anaerobic electron transport chain, not assay-scoped
    growth. IPR011888 is a DmsA/YnfE family, not a whole complex; the DmsAB module
    remains a reviewed label. IPR020015 family metadata and the Q8EH05 cross-reference
    identify DmsE without using description prose as experimental proof.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-3
  - source-4
  - source-6
  - source-5
  - source-7
  - source-8
- assessment_id: protein-genomic-identity
  area: grounding
  topic: Three qualified MR-1 protein references and excluded DmsF assignment
  outcome: supported
  summary: Four native DmsABEF CDS translations in AE014299.2 equal the complete UniProt
    sequences. The DmsB-HA cloning primers match SO_1430 uniquely after removing restriction-site
    prefixes. The three used entries retain PE3/PE4 status; Gralnick is not indexed
    in their native citations, so study-locus/primer plus genomic mapping supplies
    the identity rationale. This is not stock sequencing or complete construct reconstruction;
    DmsF remains context only.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-1
  - source-9
  - source-11
- assessment_id: provenance-products
  area: provenance
  topic: Eleven selected assets, thirteen excerpts, histories and generated products
  outcome: supported
  summary: Native originals, library objects/records and receipt states were hash-verified.
    Five Gralnick and seven Rosenbaum main figures were assessed. Interstitials and
    failed PDF access are excluded; native figure packaging is task-created, not a
    publisher archive. Pending publication is not reported as sharing. Guarded curation
    history and append-only repository history accompany regenerated products and
    exact-commit QC.
  target_ids:
  - traitmech:000201
  evidence_ids:
  - source-1
  - source-2
  - source-10
  - source-9
  - source-11
findings: []
actions: []
links:
- research/dmso-causal-research-2026-12-11.md
- research/dmso-causal-sources-2026-12-11.json
- history/records/dimethyl_sulfoxide_respiration/2026-12-11T104728Z-codex-2b5db5.yaml
limitations:
- MR-1 native genetics, tagged-DmsB localization and artificial-donor assays are distinct
  from Moorella DSM521 growth, membrane activity and omics.
- DmsE and secretion mutants retain growth. The DmsB tag partially rescues growth;
  direct DmsA or intact-complex localization and secretion-mutant localization are
  not established.
- Physiological partner-to-partner electron transfer, complete reductase architecture,
  direct DMS/ATP balances and proton stoichiometry remain unresolved.
- Moorella dmsAB expression and proteomic associations do not establish the necessary
  catalytic system. Numerical percentage, annotation and method-wording inconsistencies
  are retained rather than silently corrected.
- Native MR-1 reference CDS/protein sequence equality and study-primer matches do
  not certify experimental stocks or full constructs. UniProt evidence levels remain
  PE3/PE4, and the selected paper is not indexed among those native citations.
- Five Gralnick and seven Rosenbaum main figures were viewed; six Gralnick supplement
  links returned rejected interstitials. Rosenbaum supplements, raw data, full bibliographies
  and image-integrity analysis remain unassessed.
- Shared-library receipt states are exact last-attempt states; durable local ingestion
  is not verified Drive publication. Failed acquisition bodies remain private and
  are excluded from selected evidence.
- Inherited definition, hierarchy, overview evidence and PROPOSED status remain outside
  comprehensive revalidation. Author self-review is not independent or human scientific
  approval.
tags:
- microbiology
- dmso
- respiration
- native-genetics
- membrane-activity
- primary-evidence
```
