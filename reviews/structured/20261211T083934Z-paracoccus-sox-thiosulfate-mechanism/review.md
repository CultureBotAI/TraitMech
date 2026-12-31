# Paracoccus Sox thiosulfate-dependent electron transfer

- Review: 20261211T083934Z-paracoccus-sox-thiosulfate-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T08:14:36Z
- Finished UTC: 2026-12-11T08:39:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Native Sox component reconstitution supports thiosulfate-dependent reduction of an artificial cytochrome c acceptor. Separate GB17 growth and multi-gene complementation support a bounded contribution to chemolithotrophic sulfur oxidation. Residual activity, sequence and kinetic caveats are explicit. Product balance, carrier chemistry, native energy coupling and other pathways remain OPEN.

## Scope And Provenance

Every new node/edge, protein and canonical example, grounding decision and changed discussion. Inherited record-level claims and the neighboring parent graph are outside comprehensive revalidation.

Selection: One graphless microbiology metabolism record with exact target/context/source inspection before guarded mutation and committed-input verification after QC.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e6ae3ede414059f9c0f8a12d7219231ab5c7e261.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000132 | data/traits/metabolism/dark_oxidation_of_sulfur_compounds.yaml | maintained | dark oxidation of sulfur compounds |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-graphs | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-graph-protein-taxa | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-predicate-domains | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-snippets | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-uniprot | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| ground-nodes | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| ground-predicates | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-proposals | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| check-biolink-coverage | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-pages | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-priority-dashboard | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-discussions-data | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| validate-history | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| validate-products | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-writers | passed | True | traitmech:000132 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| qc | passed | True | traitmech:000132 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000132 | Public hashes match committed blobs; private source hashes and inspected scope are retained in the manifest. |
| source-canary | passed | True | traitmech:000132 | Schema, graph, predicate, identity, protein and snippet checks passed. Ten short excerpts match retained source text. |
| derived-products | passed | True | traitmech:000132 | Search entry equals the curated record and rendered graph scientific fields match; unrelated changed pages contain corpus timestamps only. |
| Original publisher PDFs | unavailable | False | traitmech:000132 | Observed PMC PDF routes returned HTML and the legal ladder failed. Complete retained main text and twelve unchanged native figures were inspected instead. Tables lack separate native visual certification; no original PDF review is claimed. |

## Scientific And Domain Assessments

### Sox components, assembly membership and edges0–4

graph: supported. Targets: traitmech:000132.

Friedrich purification, gels and peptide assignments identify SoxA within SoxXA. Omission of SoxYZ or SoxB removes measured thiosulfate activity under tested conditions, while SoxXA omission leaves low residual activity. SoxB was not absolutely pure. Rother electron-yield assays distinguish approximately eight equivalents with SoxCD from two without it. These results support contributions to the combined assay, not autonomous sufficiency, universal necessity or a stable four-component supercomplex.

### Coupled function, chemical identities and edges5–7

graph: supported. Targets: traitmech:000132.

Sodium thiosulfate supplies the electron donor, and reduction of horse-heart cytochrome c is measured at550nm. This is an artificial acceptor assay rather than identification of a native respiratory partner. The standard thiosulfate dianion and whole oxidized/reduced cytochrome states are distinct from free iron ions. Neither direct sulfate mass balance nor ATP yield is established. The reported Michaelis constant from protein-component titration is not thiosulfate substrate affinity.

### Trait contribution edge8 and canonical GB17 example

graph: supported. Targets: traitmech:000132.

GB17 aerobic growth in thiosulfate mineral medium and multi-gene complementation in TP19 support the organismal contribution. Whole-cell oxygen-electrode assays are distinct from purified cytochrome c reduction. Mixotrophic inocula are identified. Assignment to chemical-energy-supported dark sulfur oxidation is an interpretation of chemolithotrophy, not a measured illumination contrast. The source does not establish universal SoxF dispensability or single-component growth sufficiency.

### SoxA O33434 and native strain/sequence constraints

grounding: supported. Targets: traitmech:000132.

Native reviewed O33434 has entry100/sequence2, length290, taxon82367, and a primary reference naming GB17/LMD82.5 and other aliases. Three reported peptide fragments match. Table2 F42 differs by P/F, whereas the native sequence figure agrees with the reference F. This discrepancy and the absence of a proteome cross-reference are retained; no whole-stock certificate is implied. Unreviewed SoxB/SoxX candidates with a different database taxon were not silently relabelled.

### Grounded family/input and explicit label-only decisions

grounding: supported. Targets: traitmech:000132.

IPR025710 is a whole SoxA family and CHEBI16094 is O3S2 charge-2. CHEBI33542 is a different protonation state; CHEBI30087 is guanidinium. GO0070069 and GO0016669 are broader component/function concepts. CHEBI29033/29034 are free iron ions, not entire redox-state cytochromes. The retained labels express experimentally bounded identities without claiming exhaustive ontology absence.

### Selected source assets, excerpt checks and guarded history

provenance: supported. Targets: traitmech:000132.

Thirteen selected sources have verified staged/library object hashes and native record/receipt hashes; pending receipts establish local durability only. Complete retained main text, all main tables and twelve native figures were inspected with stated visual limits. Ten brief excerpts match retained text. Failed original-PDF and image-registration attempts remain private provenance. Guarded writing, both history layers and maintained regeneration preserve change provenance.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:pmc:PMC95344-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–3 and five unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises thiosulfate electron yield from about two to eight, while sulfide/sulfur product balances remain unresolved. No direct sulfate mass balance, native electron-acceptor identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion is not proof of total protein absence, and a later SoxF phenotype study was discovered but not assessed. The legal ladder returned403; original PDF delivery was HTML, not a selected PDF. Text tables lack separate native visual certification. |
| source-2 | doi:10.1128/jb.183.15.4499-4508.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–3 and five unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises thiosulfate electron yield from about two to eight, while sulfide/sulfur product balances remain unresolved. No direct sulfate mass balance, native electron-acceptor identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion is not proof of total protein absence, and a later SoxF phenotype study was discovered but not assessed. The legal ladder returned403; original PDF delivery was HTML, not a selected PDF. Text tables lack separate native visual certification. |
| source-3 | doi:10.1128/jb.182.17.4677-4687.2000; https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–4 and seven unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart cytochrome c reduction. Residual activity without SoxCD and low residual activity without SoxXA prevent universal absolute-necessity claims. SoxB preparation was about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine functions were not established in this paper. Sequence figure2 was visually inspected but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient inconsistencies are not propagated. Original PDF delivery was HTML, not a selected PDF; text tables lack separate native visual certification. |
| source-4 | source:uniprot:dark-sulfur-sox-broad-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A82367+AND+%28protein_name%3ASox+OR+gene%3Asox%2A%29&amp;format=json&amp;size=500 | context_only | Reviewed SoxA O33434, entry100/sequence2, tax82367, protein-level existence and primary-reference strain aliases ATCC35512/DSM2944/LMD82.5/GB17 checked against Friedrich2000. Native sequence length/MD5 and partial peptide assignments verified; not certification of every experimental stock residue. No proteome cross-reference is provided. Detailed carrier chemistry and zinc/kinetic annotations depend partly on unassessed later work and are not graph evidence. In particular the UniProt thiosulfate Km annotation is not supported by the selected paper, which titrates SoxXA concentration. |
| source-5 | source:ols:GO0070069-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0070069 | context_only | Active cellular component cytochrome complex is broader than the specific SoxXA assembly. It is candidate context, not an exact grounding. |
| source-6 | source:ols:GO0016669-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016669 | context_only | Active molecular function covers sulfur-donor/cytochrome-acceptor oxidoreductase activity. It is broader than the combined Sox thiosulfate-dependent reaction and not a protein identity. |
| source-7 | source:ols:CHEBI33542-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33542 | context_only | Active HO3S2 monoanion is a protonated thiosulfate form, not the intended thiosulfate dianion. Retained as rejected protonation candidate. |
| source-8 | source:ols:CHEBI30087-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30087 | context_only | Active guanidinium, CH6N3 charge+1. It is not thiosulfate; the existing sulfur_oxidation parent graph has an erroneous grounding requiring separate guarded follow-up. |
| source-9 | source:ols:CHEBI29033-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29033 | context_only | Active free iron(2+) ion, Fe charge+2, not the full ferrocytochrome c protein state. Retained as rejected whole-protein identity candidate. |
| source-10 | source:ols:CHEBI29034-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29034 | context_only | Active free iron(3+) ion, Fe charge+3, not the full ferricytochrome c protein state. Retained as rejected whole-protein identity candidate. |
| source-11 | source:ols:CHEBI16094-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094 | context_only | Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-]. Appropriate standard input identity; no exact experimental protonation measurement is implied. |
| source-12 | source:interpro:IPR025710-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR025710/ | context_only | Native SoxA whole-protein family fits the taxon-agnostic subunit node. Description and linked later literature are ontology context rather than independent primary evidence for carrier chemistry. |
| source-13 | source:pmc:PMC111341-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–4 and seven unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart cytochrome c reduction. Residual activity without SoxCD and low residual activity without SoxXA prevent universal absolute-necessity claims. SoxB preparation was about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine functions were not established in this paper. Sequence figure2 was visually inspected but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient inconsistencies are not propagated. Original PDF delivery was HTML, not a selected PDF; text tables lack separate native visual certification. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off; PROPOSED status preserved.
- Sulfur-carrier intermediates, direct sulfate mass balance, native electron acceptors, membrane coupling, ATP yield, other sulfur pathways and phototroph dark respiration remain OPEN.
- The four assay components are not asserted to form one stable supercomplex. Omission assays establish component contributions under tested conditions, not isolated sufficiency or universal necessity.
- Horse-heart cytochrome c is an artificial assay acceptor. Whole-cell oxygen uptake and multi-gene complementation are distinct physiological evidence. A controlled light-versus-dark comparison was not reported.
- SoxCD omission retains about two electron equivalents per thiosulfate; SoxXA omission retains low activity. Sulfide/sulfur electron balances were unresolved and are not encoded as complete sulfate formation.
- The reported component-concentration Michaelis constant is not a thiosulfate substrate affinity. Numeric mass/cofactor inconsistencies and an unsupported universal SoxF-dispensability interpretation are not propagated.
- Reviewed SoxA O33434 is a qualified reference with native strain aliases and three matching peptide fragments; one Table2 peptide discrepancy remains. Exact stock sequences and unassessed later UniProt annotations are not certified.
- Both retained complete main texts and all twelve native main figures were inspected. Text tables lack separate native visual certification; sequence maps were not certified nucleotide by nucleotide. Bibliographies were used for selected leads only.
- Original PDF deliveries were HTML and the legal ladder failed. Image ZIPs are task-created packages of unchanged native files, not publisher archives. Failed image registrations and the corrected summary are retained as private provenance.
- Library pending receipts establish local durability without verified Drive publication. Source originals remain outside Git.
- The parent sulfur_oxidation record has independently identified chemical-grounding problems requiring separate guarded curation. The present change does not certify that parent or the inherited record-level overview evidence.
- This assessment certifies the bounded new branch, not every dark sulfur-oxidation route or inherited claim.
- Passing corpus checks do not certify pre-existing scientific or snippet baselines.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T083934Z-paracoccus-sox-thiosulfate-mechanism
kind: record
repository: culturebotai/TraitMech
title: Paracoccus Sox thiosulfate-dependent electron transfer
started_at: '2026-12-11T08:14:36Z'
finished_at: '2026-12-11T08:39:34Z'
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
summary: Native Sox component reconstitution supports thiosulfate-dependent reduction
  of an artificial cytochrome c acceptor. Separate GB17 growth and multi-gene complementation
  support a bounded contribution to chemolithotrophic sulfur oxidation. Residual activity,
  sequence and kinetic caveats are explicit. Product balance, carrier chemistry, native
  energy coupling and other pathways remain OPEN.
source:
  git_revision: e6ae3ede414059f9c0f8a12d7219231ab5c7e261
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 5560d489ba5092a48e24e6ee9776b4e36b3630cdb3fa49172a10204dc3ed79ba
    role: context
  - path: app/dashboard/priority.json
    sha256: 24d1beaec1ff8055347abbdbe8043947484af6b1d41bcbe0c7126e064b342fe3
    role: context
  - path: app/discussions/data.js
    sha256: 7074dd07a5f49b88f023a44646b1af1877159dac3b3a2031fbc56671479c3ba9
    role: context
  - path: data/traits/metabolism/dark_oxidation_of_sulfur_compounds.yaml
    sha256: 638f33b4fdc5faf3c79505c8fa27894258e538c96e811011a8c230a35047ae39
    role: target
  - path: data/traits/metabolism/sulfur_oxidation.yaml
    sha256: 4bd043c65854175efc0502841771dab197ce40def43adb283666c4ffabf2267c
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
  - path: history/records/dark_oxidation_of_sulfur_compounds/2026-12-11T081455Z-codex-5c8684.yaml
    sha256: b52c6a058b598d20e0556fd41d9bb50cdee86dd235ed17fcd632b206e71bd569
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 4bd7b66a0ed2866550ce789c7d6da6d5b81cd8101aca821be291f9c13ae2e184
    role: context
  - path: pages/traits/metabolism/dark_oxidation_of_sulfur_compounds.html
    sha256: 4da50aae018422de982ed552ee63448ea73d03b9d32c00e2e040413e50e42da0
    role: context
  - path: proposals/metpo_traitmech_v69/proposal.md
    sha256: ed5de7ed2ccd79e08aa36658617d5585a1137afee5cb286b55befdef8dfce4b4
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0f2508067fe7f1364b4bd6721da49b7ed482b08f15ca7651f52bdcd919c6542a
    role: context
  - path: research/dark-sulfur-causal-research-2026-12-11.md
    sha256: 7dbcae891bcbad6f8ab628a1d804140d7aa565d255bece6eacbe94053fe81293
    role: context
  - path: research/dark-sulfur-causal-sources-2026-12-11.json
    sha256: 1496b3a683150b04dc2356adb9fcdb8caf18636c0dfce5d801087a6cf3b59b1f
    role: context
  - path: research/traits/metabolism/sulfur_oxidation-deep-research-falcon.md
    sha256: 7137eedd3be3f83a0d47cf3f271e962531a02622897a2658a0cc8594292d82fa
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000132
  path: data/traits/metabolism/dark_oxidation_of_sulfur_compounds.yaml
  label: dark oxidation of sulfur compounds
  kind: maintained
  ownership_note: Hand-curated TraitRecord; guarded writer and both histories required.
scope:
  description: Every new node/edge, protein and canonical example, grounding decision
    and changed discussion. Inherited record-level claims and the neighboring parent
    graph are outside comprehensive revalidation.
  selection: One graphless microbiology metabolism record with exact target/context/source
    inspection before guarded mutation and committed-input verification after QC.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000132
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Carrier intermediates, sulfate mass balance, native acceptors and ATP
      coupling, other pathways and direct illumination controls
    reason: Outside this source-bounded branch; OPEN follow-up retained.
  - target: Exact stock sequences and unassessed later UniProt annotations
    reason: The example identifies a qualified native reference, not a full experimental
      sequence certificate.
  - target: Unacquired original PDFs and uninspected supplementary/raw data
    reason: No dependent claim is certified.
  - target: Inherited definition/evidence and parent sulfur_oxidation graph
    reason: Outside comprehensive revalidation of this new-graph assessment; parent
      grounding defects require separate guarded work.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just audit-uniprot --merge-existing --accession O33434
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000132
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000132
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public hashes match committed blobs; private source hashes and inspected
    scope are retained in the manifest.
  target_ids:
  - traitmech:000132
  command: uv run python .temp/causal-20261210/inspect_dark_sulfur_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Schema, graph, predicate, identity, protein and snippet checks passed.
    Ten short excerpts match retained source text.
  target_ids:
  - traitmech:000132
  command: uv run python .temp/causal-20261210/check_dark_sulfur_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the curated record and rendered graph scientific fields
    match; unrelated changed pages contain corpus timestamps only.
  target_ids:
  - traitmech:000132
  command: uv run python .temp/causal-20261210/verify_dark_sulfur_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: original-pdfs
  name: Original publisher PDFs
  status: unavailable
  required: false
  target_ids:
  - traitmech:000132
  summary: Observed PMC PDF routes returned HTML and the legal ladder failed. Complete
    retained main text and twelve unchanged native figures were inspected instead.
    Tables lack separate native visual certification; no original PDF review is claimed.
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:pmc:PMC95344-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/
  accessed_at: '2026-12-11T07:47:05.636071Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–3 and five unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation
    are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises
    thiosulfate electron yield from about two to eight, while sulfide/sulfur product
    balances remain unresolved. No direct sulfate mass balance, native electron-acceptor
    identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion
    is not proof of total protein absence, and a later SoxF phenotype study was discovered
    but not assessed. The legal ladder returned403; original PDF delivery was HTML,
    not a selected PDF. Text tables lack separate native visual certification.
  snapshot_sha256: c7f50fb6db3c1ce1d6c08b4483da3d729d03e0bbcdb4dce1a53162e8d3708cd2
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.183.15.4499-4508.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/
  accessed_at: '2026-12-11T07:43:03.525174Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–3 and five unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation
    are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises
    thiosulfate electron yield from about two to eight, while sulfide/sulfur product
    balances remain unresolved. No direct sulfate mass balance, native electron-acceptor
    identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion
    is not proof of total protein absence, and a later SoxF phenotype study was discovered
    but not assessed. The legal ladder returned403; original PDF delivery was HTML,
    not a selected PDF. Text tables lack separate native visual certification.
  snapshot_sha256: 685d8772949d9496477c342644907ce59a96d63febc50f1521448f5159abe54f
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/jb.182.17.4677-4687.2000
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/
  accessed_at: '2026-12-11T07:47:00.445857Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–4 and seven unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission
    assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart
    cytochrome c reduction. Residual activity without SoxCD and low residual activity
    without SoxXA prevent universal absolute-necessity claims. SoxB preparation was
    about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine
    functions were not established in this paper. Sequence figure2 was visually inspected
    but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient
    inconsistencies are not propagated. Original PDF delivery was HTML, not a selected
    PDF; text tables lack separate native visual certification.
  snapshot_sha256: 108bf4e50d889490346787705b293d74c161880d632350747e5b4ef9f26f0e73
- evidence_id: source-4
  kind: database
  reference: source:uniprot:dark-sulfur-sox-broad-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A82367+AND+%28protein_name%3ASox+OR+gene%3Asox%2A%29&format=json&size=500
  accessed_at: '2026-12-11T07:50:41.591054Z'
  support: context_only
  summary: Reviewed SoxA O33434, entry100/sequence2, tax82367, protein-level existence
    and primary-reference strain aliases ATCC35512/DSM2944/LMD82.5/GB17 checked against
    Friedrich2000. Native sequence length/MD5 and partial peptide assignments verified;
    not certification of every experimental stock residue. No proteome cross-reference
    is provided. Detailed carrier chemistry and zinc/kinetic annotations depend partly
    on unassessed later work and are not graph evidence. In particular the UniProt
    thiosulfate Km annotation is not supported by the selected paper, which titrates
    SoxXA concentration.
  snapshot_sha256: 5e9bbc43b73c05f72f8ce4a68c426669fa996134a16e91247c08deebdc5969e3
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0070069-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0070069
  accessed_at: '2026-12-11T07:54:15.436103Z'
  support: context_only
  summary: Active cellular component cytochrome complex is broader than the specific
    SoxXA assembly. It is candidate context, not an exact grounding.
  snapshot_sha256: 9a4d7e33a33c2a4b60e5b5969e8823ee8e2a7ce9de679d5588f846535637cadc
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0016669-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016669
  accessed_at: '2026-12-11T07:54:16.135135Z'
  support: context_only
  summary: Active molecular function covers sulfur-donor/cytochrome-acceptor oxidoreductase
    activity. It is broader than the combined Sox thiosulfate-dependent reaction and
    not a protein identity.
  snapshot_sha256: b0e7abb85ec7a10945b1b542ca96f195a4a99ce266c372712fe8a79011f0810b
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI33542-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33542
  accessed_at: '2026-12-11T07:54:16.843573Z'
  support: context_only
  summary: Active HO3S2 monoanion is a protonated thiosulfate form, not the intended
    thiosulfate dianion. Retained as rejected protonation candidate.
  snapshot_sha256: 701a35f4c54565acf6b4e5c00b6c043a131018c3ffec60eb0d4976eae9db233f
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI30087-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30087
  accessed_at: '2026-12-11T07:54:17.548714Z'
  support: context_only
  summary: Active guanidinium, CH6N3 charge+1. It is not thiosulfate; the existing
    sulfur_oxidation parent graph has an erroneous grounding requiring separate guarded
    follow-up.
  snapshot_sha256: b30e6d80a7c1f98184e8ec90911fb72343ef91beb6b10b01d5f0ee4b0f4db09a
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI29033-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29033
  accessed_at: '2026-12-11T07:55:41.601607Z'
  support: context_only
  summary: Active free iron(2+) ion, Fe charge+2, not the full ferrocytochrome c protein
    state. Retained as rejected whole-protein identity candidate.
  snapshot_sha256: c5c1c5b3076e0dcb8e40aaaf4c88ee49ed5c25487a72b8b15e697356d32da1ea
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI29034-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29034
  accessed_at: '2026-12-11T07:55:42.357635Z'
  support: context_only
  summary: Active free iron(3+) ion, Fe charge+3, not the full ferricytochrome c protein
    state. Retained as rejected whole-protein identity candidate.
  snapshot_sha256: 5205de4f7ee5b2d8fc5e5d2b20dcdb74d0e9361e177e02da26de2b071b1a30d4
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI16094-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094
  accessed_at: '2026-12-11T07:56:36.585438Z'
  support: context_only
  summary: Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-].
    Appropriate standard input identity; no exact experimental protonation measurement
    is implied.
  snapshot_sha256: 583321c58bdb6c4664de3739874cb2af94c5421cdba122eaa23ef0415c7f0502
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR025710-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR025710/
  accessed_at: '2026-12-11T07:55:43.136258Z'
  support: context_only
  summary: Native SoxA whole-protein family fits the taxon-agnostic subunit node.
    Description and linked later literature are ontology context rather than independent
    primary evidence for carrier chemistry.
  snapshot_sha256: 42028c455767edfb9a7603c735089beadc1b9cdf440acd6c9e3930adf16425fc
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC111341-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/
  accessed_at: '2026-12-11T07:49:22.985821Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–4 and seven unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission
    assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart
    cytochrome c reduction. Residual activity without SoxCD and low residual activity
    without SoxXA prevent universal absolute-necessity claims. SoxB preparation was
    about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine
    functions were not established in this paper. Sequence figure2 was visually inspected
    but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient
    inconsistencies are not propagated. Original PDF delivery was HTML, not a selected
    PDF; text tables lack separate native visual certification.
  snapshot_sha256: 1db441c5f2a221f6496983cce8decae319d4a10cca8bdc5033212492e6806363
assessments:
- assessment_id: component-roles
  area: graph
  topic: Sox components, assembly membership and edges0–4
  outcome: supported
  summary: Friedrich purification, gels and peptide assignments identify SoxA within
    SoxXA. Omission of SoxYZ or SoxB removes measured thiosulfate activity under tested
    conditions, while SoxXA omission leaves low residual activity. SoxB was not absolutely
    pure. Rother electron-yield assays distinguish approximately eight equivalents
    with SoxCD from two without it. These results support contributions to the combined
    assay, not autonomous sufficiency, universal necessity or a stable four-component
    supercomplex.
  target_ids:
  - traitmech:000132
  evidence_ids:
  - source-3
  - source-2
- assessment_id: reaction-readout
  area: graph
  topic: Coupled function, chemical identities and edges5–7
  outcome: supported
  summary: Sodium thiosulfate supplies the electron donor, and reduction of horse-heart
    cytochrome c is measured at550nm. This is an artificial acceptor assay rather
    than identification of a native respiratory partner. The standard thiosulfate
    dianion and whole oxidized/reduced cytochrome states are distinct from free iron
    ions. Neither direct sulfate mass balance nor ATP yield is established. The reported
    Michaelis constant from protein-component titration is not thiosulfate substrate
    affinity.
  target_ids:
  - traitmech:000132
  evidence_ids:
  - source-3
  - source-2
- assessment_id: physiological-contribution
  area: graph
  topic: Trait contribution edge8 and canonical GB17 example
  outcome: supported
  summary: GB17 aerobic growth in thiosulfate mineral medium and multi-gene complementation
    in TP19 support the organismal contribution. Whole-cell oxygen-electrode assays
    are distinct from purified cytochrome c reduction. Mixotrophic inocula are identified.
    Assignment to chemical-energy-supported dark sulfur oxidation is an interpretation
    of chemolithotrophy, not a measured illumination contrast. The source does not
    establish universal SoxF dispensability or single-component growth sufficiency.
  target_ids:
  - traitmech:000132
  evidence_ids:
  - source-2
- assessment_id: protein-identity
  area: grounding
  topic: SoxA O33434 and native strain/sequence constraints
  outcome: supported
  summary: Native reviewed O33434 has entry100/sequence2, length290, taxon82367, and
    a primary reference naming GB17/LMD82.5 and other aliases. Three reported peptide
    fragments match. Table2 F42 differs by P/F, whereas the native sequence figure
    agrees with the reference F. This discrepancy and the absence of a proteome cross-reference
    are retained; no whole-stock certificate is implied. Unreviewed SoxB/SoxX candidates
    with a different database taxon were not silently relabelled.
  target_ids:
  - traitmech:000132
  evidence_ids:
  - source-3
  - source-4
- assessment_id: ontology-scope
  area: grounding
  topic: Grounded family/input and explicit label-only decisions
  outcome: supported
  summary: IPR025710 is a whole SoxA family and CHEBI16094 is O3S2 charge-2. CHEBI33542
    is a different protonation state; CHEBI30087 is guanidinium. GO0070069 and GO0016669
    are broader component/function concepts. CHEBI29033/29034 are free iron ions,
    not entire redox-state cytochromes. The retained labels express experimentally
    bounded identities without claiming exhaustive ontology absence.
  target_ids:
  - traitmech:000132
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
- assessment_id: provenance
  area: provenance
  topic: Selected source assets, excerpt checks and guarded history
  outcome: supported
  summary: Thirteen selected sources have verified staged/library object hashes and
    native record/receipt hashes; pending receipts establish local durability only.
    Complete retained main text, all main tables and twelve native figures were inspected
    with stated visual limits. Ten brief excerpts match retained text. Failed original-PDF
    and image-registration attempts remain private provenance. Guarded writing, both
    history layers and maintained regeneration preserve change provenance.
  target_ids:
  - traitmech:000132
  evidence_ids:
  - source-3
  - source-2
findings: []
actions: []
links:
- research/dark-sulfur-causal-research-2026-12-11.md
- research/dark-sulfur-causal-sources-2026-12-11.json
- history/records/dark_oxidation_of_sulfur_compounds/2026-12-11T081455Z-codex-5c8684.yaml
limitations:
- Author self-review without independent or human scientific sign-off; PROPOSED status
  preserved.
- Sulfur-carrier intermediates, direct sulfate mass balance, native electron acceptors,
  membrane coupling, ATP yield, other sulfur pathways and phototroph dark respiration
  remain OPEN.
- The four assay components are not asserted to form one stable supercomplex. Omission
  assays establish component contributions under tested conditions, not isolated sufficiency
  or universal necessity.
- Horse-heart cytochrome c is an artificial assay acceptor. Whole-cell oxygen uptake
  and multi-gene complementation are distinct physiological evidence. A controlled
  light-versus-dark comparison was not reported.
- SoxCD omission retains about two electron equivalents per thiosulfate; SoxXA omission
  retains low activity. Sulfide/sulfur electron balances were unresolved and are not
  encoded as complete sulfate formation.
- The reported component-concentration Michaelis constant is not a thiosulfate substrate
  affinity. Numeric mass/cofactor inconsistencies and an unsupported universal SoxF-dispensability
  interpretation are not propagated.
- Reviewed SoxA O33434 is a qualified reference with native strain aliases and three
  matching peptide fragments; one Table2 peptide discrepancy remains. Exact stock
  sequences and unassessed later UniProt annotations are not certified.
- Both retained complete main texts and all twelve native main figures were inspected.
  Text tables lack separate native visual certification; sequence maps were not certified
  nucleotide by nucleotide. Bibliographies were used for selected leads only.
- Original PDF deliveries were HTML and the legal ladder failed. Image ZIPs are task-created
  packages of unchanged native files, not publisher archives. Failed image registrations
  and the corrected summary are retained as private provenance.
- Library pending receipts establish local durability without verified Drive publication.
  Source originals remain outside Git.
- The parent sulfur_oxidation record has independently identified chemical-grounding
  problems requiring separate guarded curation. The present change does not certify
  that parent or the inherited record-level overview evidence.
- This assessment certifies the bounded new branch, not every dark sulfur-oxidation
  route or inherited claim.
- Passing corpus checks do not certify pre-existing scientific or snippet baselines.
tags:
- microbiology
- sulfur-oxidation
- thiosulfate
- sox
- causal-graphs
- primary-evidence
```
