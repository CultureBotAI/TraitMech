# Butyrate fermentation: terminal CoA transfer and culture evidence

- Review: 20261212T012311Z-butyric-reaction-and-culture-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T22:59:39Z
- Finished UTC: 2026-12-12T01:23:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate the Roseburia terminal CoA-transfer reaction from culture butyrate measurements, preserving strain, assay, reference-sequence and energy limits.

## Scope And Provenance

One graph with 9 nodes and 10 edges, one checked protein example, qualified primary evidence and canonical note, an OPEN discussion, both histories and affected products.

Selection: Existing microbial fermentation record with 10 verified originals, including checked same-session chemical reuse. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d375d46f380081122f9285c1f619fabcd3afad36.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000179 | data/traits/metabolism/butyric_acid_fermentation.yaml | maintained | butyric acid fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000179 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000179 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000179 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | traitmech:000179 | Rendered scientific fields and the search entry equal the record; other page changes are corpus timestamps only. |
| source-canary | passed | True | traitmech:000179 | 13 selected excerpt occurrences match original primary text after Unicode/whitespace normalization, within25 quoted words per paper. The private graph, predicate, snippet and protein-coverage checks pass. |
| native-identities | passed | True | traitmech:000179 | Selected family, activity, complex where applicable, chemical and current reference identities were checked independently of primary experimental interpretation. |
| focused-uniprot | passed | True | traitmech:000179 | The current reference-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### Butyryl-CoA/acetate transfer

graph: supported. Targets: traitmech:000179.

Partially purified endogenous and tagged recombinant Roseburia A2-183 preparations support CoA transfer to acetate. The coupled assay directly follows acetyl-CoA; butyrate is assigned from reaction chemistry and separately measured cultures. The balanced reaction releases no free CoA and directly synthesizes no ATP.

### Separate glucose-fed, acetate-consuming cultures

graph: supported. Targets: traitmech:000179.

Duncan2002 measures net acetate consumption and butyrate accumulation in A2-183 cultures. Media, collection times and replicate definitions differ from the enzyme assays. Theoretical CO2 enters a reported carbon-recovery calculation; no complete measured carbon or ATP balance is claimed.

### Current A2-183 reference and historical preparations

graph: supported. Targets: traitmech:000179.

G2SYC0 matches A2-183/NCIMB14029 and the AY796317 locus. Partial native peptide coverage and the tagged recombinant preparation do not establish complete historical construct equality. The reference is distinct from the taxon-agnostic family.

### Family, broad activity and selected chemical reaction

grounding: supported. Targets: traitmech:000179.

IPR023990 also includes proteins associated with butyrate oxidation, while GO0008775 accepts broad acyl donors. Primary assays establish the selected butyryl-CoA/acetate branch; family membership alone does not prove fermentative physiology or exclusive specificity.

### No exclusive route or inferred genetic absence

graph: supported. Targets: traitmech:000179.

Undetectable butyrate-kinase activity and negative degenerate PCR are bounded observations, not universal absence or exclusive-flux evidence. Upstream synthesis, alternative terminal routes and direct energy coupling remain OPEN.

### Representative mechanism and remaining scope

graph: supported. Targets: traitmech:000179.

The graph provides a supported representative reaction and separate culture context while preserving explicit unresolved upstream, downstream, energetic and sequence boundaries. Prior resolved discussions and older organism context are not newly validated complete pathways.

### Source integrity and exact-source validation

provenance: supported. Targets: traitmech:000179.

All 10 originals, immutable library metadata and pending publication receipts were verified. Earlier source reading and selected excerpt checks remain distinct. Both histories, maintained regeneration, focused accession checks and exact-source QC cover the change. Drive sharing and independent scientific sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/mic.0.28412-0; https://aura.abdn.ac.uk/bitstreams/0687aa2e-d39e-4341-8ed3-f2bbf219003b/download | supports | All seven PDF pages were extracted and visually inspected, including Methods, Results, Discussion, the complete printed sequence figure, kinetics and competition Figures1-4. Raw spectra, original sequence files and cited older experiments remain unassessed. Copyright is asserted without a checked open license; the source remains private. |
| source-2 | doi:10.1128/AEM.68.10.5186-5190.2002; https://pmc.ncbi.nlm.nih.gov/articles/PMC126392/ | supports | All 48 native main-body blocks were read, including experimental media, product analysis, all four tables with footnotes and Figure1 caption. Figure pixels, raw chromatograms, cited methods and older studies remain unassessed. Host health benefits, community dominance and cross-feeding predictions are outside the selected microbial mechanism. |
| source-3 | source:uniprot:G2SYC0-json; https://rest.uniprot.org/uniprotkb/G2SYC0.json | context_only | Current reviewed G2SYC0 entry62/sequence1 is a 446-residue RHOM_13820 reference from Roseburia hominis A2-183/NCIMB14029, taxon585394 and UP000008178. It links the Charrier2006 primary study and its AY796317/AAX19660.1 sequence. This supports the historical strain/gene reference mapping; the partially purified native preparation and C-terminal His-tagged cell-free recombinant construct remain distinct, and no independent full sequence alignment is claimed. The primary coupled acetyl-CoA assay supplies activity evidence. HAMAP-propagated catalytic features, automated GO assignments, broad exclusivity and host-health annotations are not treated as new experimental observations. UniProt referencePositions contains a reversed 47-45 interval; this malformed metadata is not used for peptide mapping. |
| source-4 | source:ols:GO0008775-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008775 | context_only | Active acetate CoA-transferase molecular function with general acyl-CoA donor scope. It is not a protein identity or uniquely butyryl-CoA-specific activity. Primary Roseburia substrate assays narrow the selected donor and direction; transfer yields acetyl-CoA and the donor carboxylate, without free CoA release or direct ATP synthesis. |
| source-5 | source:ols:CHEBI57371-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57371 | context_only | Active butyryl-CoA(4-) chemical reference, C25H38N7O17P3S and charge-4. It supplies the CoA moiety in the selected terminal transfer reaction; identity does not quantify the intracellular substrate pool or assign every upstream synthesis step. |
| source-6 | source:ols:CHEBI17968-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17968 | context_only | Active butyrate anion reference, C4H7O2 and charge-1. This is the assigned terminal reaction product and independently measured culture product. Its label does not imply that the Charrier enzyme assay directly quantified butyrate or measured host effects. |
| source-7 | source:interpro:IPR023990-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023990/ | context_only | Native IPR023990 is a butyryl-CoA:acetate CoA-transferase family, within the broader acetyl-CoA hydrolase/transferase hierarchy. It also includes enzymes associated with syntrophic butyrate oxidation. Family membership alone therefore establishes neither forward fermentation nor exclusive substrate specificity; Charrier2006 assays and separately measured Roseburia cultures define the selected branch. It is distinct from generic GO0008775 activity and from the alternative phosphate/kinase route. |
| source-8 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active native acetate identity and reference charge/formula rechecked for the butyric reaction or supplied culture substrate. Formal chemical identity does not measure intracellular speciation, transport or complete cellular flux. |
| source-9 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288 | context_only | Active native acetyl-CoA(4-) identity and reference charge/formula rechecked for the butyric reaction or supplied culture substrate. Formal chemical identity does not measure intracellular speciation, transport or complete cellular flux. |
| source-10 | source:ols:CHEBI17234-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17234 | context_only | Active native glucose identity and reference charge/formula rechecked for the butyric reaction or supplied culture substrate. Formal chemical identity does not measure intracellular speciation, transport or complete cellular flux. |

## Limits And Additional Notes

- Charrier2006 partially purified native enzyme, a C-terminal His-tagged cell-free recombinant preparation and current G2SYC0 reference are distinct objects. Partial peptide coverage and gene mapping do not prove complete historical construct equality.
- The enzyme assay follows coupled acetyl-CoA detection, not direct butyrate or ATP quantification. Formal balanced CoA transfer does not release free CoA or directly synthesize ATP.
- IPR023990 also includes proteins associated with butyrate oxidation, and GO0008775 has broad acyl-donor scope. Primary assays establish the selected forward Roseburia reaction; family identity alone does not prove fermentative physiology.
- Duncan2002 culture products and extract activities use distinct media, growth phases and replicate definitions. Theoretical CO2 contributes to carbon-recovery calculations; these are not complete measured carbon or energy balances.
- Undetectable butyrate kinase activity and negative degenerate PCR are not universal genetic absence or exclusive-flux evidence. Upstream butyryl-CoA synthesis, additional taxa and direct energy coupling remain OPEN.
- Definition, hierarchy, PROPOSED mapping status, graph ID, older overview/Clostridium context and historical resolved discussions are preserved. The Roseburia canonical note is qualified; a C. tyrobutyricum mechanism is not newly validated.
- All ten selected sources have verified local objects, metadata and pending publication receipts. No successful Drive sharing is claimed.
- Thirteen selected excerpt occurrences match native primary text, within25 quoted words per paper. Private graph, predicate, snippet and protein-coverage checks have no findings.
- Author self-review is not independent scientific sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T012311Z-butyric-reaction-and-culture-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Butyrate fermentation: terminal CoA transfer and culture evidence'
started_at: '2026-12-11T22:59:39Z'
finished_at: '2026-12-12T01:23:11Z'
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
summary: Separate the Roseburia terminal CoA-transfer reaction from culture butyrate
  measurements, preserving strain, assay, reference-sequence and energy limits.
source:
  git_revision: d375d46f380081122f9285c1f619fabcd3afad36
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
    sha256: b2722778b835d99cba1ba8d3d66bda8bf554402ba9c457521b5b3caec2ee451b
    role: context
  - path: app/dashboard/priority.json
    sha256: 147a5a960d474cc45cd3e0601ed960095741e316721556e43a8ddee16ad18da6
    role: context
  - path: app/discussions/data.js
    sha256: 4b3bb8cd33e95dd93579781013ec7c087cb80de3b81869a80247f4b36a171d8f
    role: context
  - path: data/traits/metabolism/butyric_acid_fermentation.yaml
    sha256: cc8868baa94ec0f45ddbf1028ddbc9e1525177f783d4b8b43ba9f47e0adbb1e2
    role: target
  - path: data/traits/metabolism/ethanol_fermentation.yaml
    sha256: b89f3b7c191ebd2cd31a1304c332ce391659096e6a302b2c589c44f02889e04f
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 5ae59f70f8f7a71806db0bac3a07c9773cef674b2677a1736545ee5321b91e0c
    role: context
  - path: data/traits/metabolism/lactic_acid_fermentation.yaml
    sha256: 6e521c9ca0cb321bce1961b14e00b3858648828d9c7fa57287a6a3ecc875fcee
    role: context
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
  - path: history/records/butyric_acid_fermentation/2026-12-12T010423Z-codex-97cd9f.yaml
    sha256: d6d1077258d5a36ee8c90b6a4c86c9254dcbf98cdfcfb8eb05bccc929d2d23d0
    role: context
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: dcbc1224bde3c419ea2000a20e14688f1ad05995a5aeedeadad89e386b23908d
    role: context
  - path: pages/traits/metabolism/butyric_acid_fermentation.html
    sha256: b59ef1acb81fdde96615eb5d33cd7df0e84e415f4953d89e1a114ec6df5316cd
    role: context
  - path: pages/traits/metabolism/ethanol_fermentation.html
    sha256: aed5de4eae695ac44835befdbee6ea584c0cc1ce973f3a3729752cdfd9d995ae
    role: context
  - path: pages/traits/metabolism/lactic_acid_fermentation.html
    sha256: b05a949406e2dc3a194e6c06406d2987b3abe7b294522dc2990fc63868d73d97
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3a6404e37689c2e7d73ede954cc1001f3ac80d594f4f21b2645ac589e47b30a8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1c46543e62a01df590077ade1aa30cd1a8303fe85e48f4f32dcfb8752625221d
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d030662108c653f7c73ce27e45a78cc95133c426bda0ff27af7456fe3b5bfbb0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6470aafca072c1668d2115c8b9ae9f5f83d7cb3e89876f7e03578a5494fd249f
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f1214c22ee768c58cb4823325fda0d014a22eca53fa92da9329db0f90aaa737e
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 4e8e28913ba5bd879574997b2727a9d984b606dad55d00de4f37c8d20592d116
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cbda1feb10c6999a1934bc3b7223a8e890cccbdbc1f97d0e591a3b442d563731
    role: context
  - path: research/butyric-causal-research-2026-12-11.md
    sha256: 5dfb2c8ab0d53af4ed23d113de83dc336444b8b1471c25cfc9be6a5eb65a022e
    role: context
  - path: research/butyric-causal-sources-2026-12-11.json
    sha256: 33e948fbd9a451ce60f636fda3ef0e0b08f5dafe5d0cd53090e878d1896c8b3e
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
- target_id: traitmech:000179
  path: data/traits/metabolism/butyric_acid_fermentation.yaml
  label: butyric acid fermentation
  kind: maintained
  ownership_note: Scoped maintained trait change through the guarded writer, both
    history layers and generated products; no schema or ontology ownership is asserted.
scope:
  description: One graph with 9 nodes and 10 edges, one checked protein example, qualified
    primary evidence and canonical note, an OPEN discussion, both histories and affected
    products.
  selection: Existing microbial fermentation record with 10 verified originals, including
    checked same-session chemical reuse. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000179
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, mapping status, older evidence, historical resolved
      discussions and earlier history
    reason: Preserved context rather than newly authenticated complete mechanisms.
  - target: Complete cellular energy balance, pathway exclusivity, additional taxa
      and unassessed raw/supplementary evidence
    reason: Source-specific limits and OPEN discussions remain explicit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just audit-uniprot --merge-existing --accession G2SYC0
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000179
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000179
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - traitmech:000179
  command: uv run --offline python .temp/causal-20261210/inspect_butyric_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the record; other
    page changes are corpus timestamps only.
  target_ids:
  - traitmech:000179
  command: uv run --offline python .temp/causal-20261210/verify_butyric_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: 13 selected excerpt occurrences match original primary text after Unicode/whitespace
    normalization, within25 quoted words per paper. The private graph, predicate,
    snippet and protein-coverage checks pass.
  target_ids:
  - traitmech:000179
  command: uv run --offline python .temp/causal-20261210/check_butyric_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Selected family, activity, complex where applicable, chemical and current
    reference identities were checked independently of primary experimental interpretation.
  target_ids:
  - traitmech:000179
  command: uv run --offline python .temp/causal-20261210/check_butyric_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current reference-accession audit passed with zero findings.
  target_ids:
  - traitmech:000179
  command: uv run --offline python .temp/causal-20261210/run_butyric_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/mic.0.28412-0
  locator: https://aura.abdn.ac.uk/bitstreams/0687aa2e-d39e-4341-8ed3-f2bbf219003b/download
  accessed_at: '2026-12-11T23:01:38.384100Z'
  support: supports
  summary: All seven PDF pages were extracted and visually inspected, including Methods,
    Results, Discussion, the complete printed sequence figure, kinetics and competition
    Figures1-4. Raw spectra, original sequence files and cited older experiments remain
    unassessed. Copyright is asserted without a checked open license; the source remains
    private.
  snapshot_sha256: bc4d790164908f3f85feb71673ebc0e501fab4601ab96c0d05398b25b83596f6
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/AEM.68.10.5186-5190.2002
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC126392/
  accessed_at: '2026-12-11T23:17:41.826758Z'
  support: supports
  summary: All 48 native main-body blocks were read, including experimental media,
    product analysis, all four tables with footnotes and Figure1 caption. Figure pixels,
    raw chromatograms, cited methods and older studies remain unassessed. Host health
    benefits, community dominance and cross-feeding predictions are outside the selected
    microbial mechanism.
  snapshot_sha256: ee9afa43960b71e75cb2accbe7b06dff4245399a09fe0fe8b5a870857bc358a8
- evidence_id: source-3
  kind: database
  reference: source:uniprot:G2SYC0-json
  locator: https://rest.uniprot.org/uniprotkb/G2SYC0.json
  accessed_at: '2026-12-11T23:28:06.350591Z'
  support: context_only
  summary: Current reviewed G2SYC0 entry62/sequence1 is a 446-residue RHOM_13820 reference
    from Roseburia hominis A2-183/NCIMB14029, taxon585394 and UP000008178. It links
    the Charrier2006 primary study and its AY796317/AAX19660.1 sequence. This supports
    the historical strain/gene reference mapping; the partially purified native preparation
    and C-terminal His-tagged cell-free recombinant construct remain distinct, and
    no independent full sequence alignment is claimed. The primary coupled acetyl-CoA
    assay supplies activity evidence. HAMAP-propagated catalytic features, automated
    GO assignments, broad exclusivity and host-health annotations are not treated
    as new experimental observations. UniProt referencePositions contains a reversed
    47-45 interval; this malformed metadata is not used for peptide mapping.
  snapshot_sha256: 825ac34573bdd6411ee0838496612e31554ca37e0503608017147bcb25836bb4
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0008775-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008775
  accessed_at: '2026-12-11T23:59:27.230028Z'
  support: context_only
  summary: Active acetate CoA-transferase molecular function with general acyl-CoA
    donor scope. It is not a protein identity or uniquely butyryl-CoA-specific activity.
    Primary Roseburia substrate assays narrow the selected donor and direction; transfer
    yields acetyl-CoA and the donor carboxylate, without free CoA release or direct
    ATP synthesis.
  snapshot_sha256: 3a4b6b9c6a697590c5e937799d73b7ae2b1d64de7bef87348143a7f0d4484510
- evidence_id: source-5
  kind: database
  reference: source:ols:CHEBI57371-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57371
  accessed_at: '2026-12-11T23:59:27.231110Z'
  support: context_only
  summary: Active butyryl-CoA(4-) chemical reference, C25H38N7O17P3S and charge-4.
    It supplies the CoA moiety in the selected terminal transfer reaction; identity
    does not quantify the intracellular substrate pool or assign every upstream synthesis
    step.
  snapshot_sha256: dad5f2663d7b9ad0f2082068983fdb57907a8bb9265833dc95ea8da664a0abb9
- evidence_id: source-6
  kind: database
  reference: source:ols:CHEBI17968-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17968
  accessed_at: '2026-12-11T23:59:27.231706Z'
  support: context_only
  summary: Active butyrate anion reference, C4H7O2 and charge-1. This is the assigned
    terminal reaction product and independently measured culture product. Its label
    does not imply that the Charrier enzyme assay directly quantified butyrate or
    measured host effects.
  snapshot_sha256: a5a65566eb0188885db18e07c0b82c2ffaf9a39fa9dc2a043a460e8d82ab1ed0
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR023990-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023990/
  accessed_at: '2026-12-11T23:59:27.232267Z'
  support: context_only
  summary: Native IPR023990 is a butyryl-CoA:acetate CoA-transferase family, within
    the broader acetyl-CoA hydrolase/transferase hierarchy. It also includes enzymes
    associated with syntrophic butyrate oxidation. Family membership alone therefore
    establishes neither forward fermentation nor exclusive substrate specificity;
    Charrier2006 assays and separately measured Roseburia cultures define the selected
    branch. It is distinct from generic GO0008775 activity and from the alternative
    phosphate/kinase route.
  snapshot_sha256: faac89dc5956b613b737283dde10f3e52166d380f0fbf8e285bcd6dd72a7127f
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T23:19:56.856948Z'
  support: context_only
  summary: Active native acetate identity and reference charge/formula rechecked for
    the butyric reaction or supplied culture substrate. Formal chemical identity does
    not measure intracellular speciation, transport or complete cellular flux.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288
  accessed_at: '2026-12-11T23:19:56.856948Z'
  support: context_only
  summary: Active native acetyl-CoA(4-) identity and reference charge/formula rechecked
    for the butyric reaction or supplied culture substrate. Formal chemical identity
    does not measure intracellular speciation, transport or complete cellular flux.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI17234-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17234
  accessed_at: '2026-12-11T23:19:56.856948Z'
  support: context_only
  summary: Active native glucose identity and reference charge/formula rechecked for
    the butyric reaction or supplied culture substrate. Formal chemical identity does
    not measure intracellular speciation, transport or complete cellular flux.
  snapshot_sha256: 6c9b90fa57e962ef6c9c0bbaf6b4550d25ab2c6926477bd66652537dfe9b0ac1
assessments:
- assessment_id: terminal-reaction
  area: graph
  topic: Butyryl-CoA/acetate transfer
  outcome: supported
  summary: Partially purified endogenous and tagged recombinant Roseburia A2-183 preparations
    support CoA transfer to acetate. The coupled assay directly follows acetyl-CoA;
    butyrate is assigned from reaction chemistry and separately measured cultures.
    The balanced reaction releases no free CoA and directly synthesizes no ATP.
  target_ids:
  - traitmech:000179
  evidence_ids:
  - source-1
  - source-4
- assessment_id: culture-evidence
  area: graph
  topic: Separate glucose-fed, acetate-consuming cultures
  outcome: supported
  summary: Duncan2002 measures net acetate consumption and butyrate accumulation in
    A2-183 cultures. Media, collection times and replicate definitions differ from
    the enzyme assays. Theoretical CO2 enters a reported carbon-recovery calculation;
    no complete measured carbon or ATP balance is claimed.
  target_ids:
  - traitmech:000179
  evidence_ids:
  - source-2
- assessment_id: protein-reference
  area: graph
  topic: Current A2-183 reference and historical preparations
  outcome: supported
  summary: G2SYC0 matches A2-183/NCIMB14029 and the AY796317 locus. Partial native
    peptide coverage and the tagged recombinant preparation do not establish complete
    historical construct equality. The reference is distinct from the taxon-agnostic
    family.
  target_ids:
  - traitmech:000179
  evidence_ids:
  - source-1
  - source-3
- assessment_id: grounding
  area: grounding
  topic: Family, broad activity and selected chemical reaction
  outcome: supported
  summary: IPR023990 also includes proteins associated with butyrate oxidation, while
    GO0008775 accepts broad acyl donors. Primary assays establish the selected butyryl-CoA/acetate
    branch; family membership alone does not prove fermentative physiology or exclusive
    specificity.
  target_ids:
  - traitmech:000179
  evidence_ids:
  - source-1
  - source-7
  - source-4
- assessment_id: causal-limits
  area: graph
  topic: No exclusive route or inferred genetic absence
  outcome: supported
  summary: Undetectable butyrate-kinase activity and negative degenerate PCR are bounded
    observations, not universal absence or exclusive-flux evidence. Upstream synthesis,
    alternative terminal routes and direct energy coupling remain OPEN.
  target_ids:
  - traitmech:000179
  evidence_ids:
  - source-1
  - source-2
- assessment_id: bounded-completeness
  area: graph
  topic: Representative mechanism and remaining scope
  outcome: supported
  summary: The graph provides a supported representative reaction and separate culture
    context while preserving explicit unresolved upstream, downstream, energetic and
    sequence boundaries. Prior resolved discussions and older organism context are
    not newly validated complete pathways.
  target_ids:
  - traitmech:000179
  evidence_ids:
  - source-1
  - source-2
- assessment_id: provenance-products
  area: provenance
  topic: Source integrity and exact-source validation
  outcome: supported
  summary: All 10 originals, immutable library metadata and pending publication receipts
    were verified. Earlier source reading and selected excerpt checks remain distinct.
    Both histories, maintained regeneration, focused accession checks and exact-source
    QC cover the change. Drive sharing and independent scientific sign-off are not
    claimed.
  target_ids:
  - traitmech:000179
  evidence_ids:
  - source-1
  - source-2
findings: []
actions: []
links:
- research/butyric-causal-research-2026-12-11.md
- research/butyric-causal-sources-2026-12-11.json
- history/records/butyric_acid_fermentation/2026-12-12T010423Z-codex-97cd9f.yaml
limitations:
- Charrier2006 partially purified native enzyme, a C-terminal His-tagged cell-free
  recombinant preparation and current G2SYC0 reference are distinct objects. Partial
  peptide coverage and gene mapping do not prove complete historical construct equality.
- The enzyme assay follows coupled acetyl-CoA detection, not direct butyrate or ATP
  quantification. Formal balanced CoA transfer does not release free CoA or directly
  synthesize ATP.
- IPR023990 also includes proteins associated with butyrate oxidation, and GO0008775
  has broad acyl-donor scope. Primary assays establish the selected forward Roseburia
  reaction; family identity alone does not prove fermentative physiology.
- Duncan2002 culture products and extract activities use distinct media, growth phases
  and replicate definitions. Theoretical CO2 contributes to carbon-recovery calculations;
  these are not complete measured carbon or energy balances.
- Undetectable butyrate kinase activity and negative degenerate PCR are not universal
  genetic absence or exclusive-flux evidence. Upstream butyryl-CoA synthesis, additional
  taxa and direct energy coupling remain OPEN.
- Definition, hierarchy, PROPOSED mapping status, graph ID, older overview/Clostridium
  context and historical resolved discussions are preserved. The Roseburia canonical
  note is qualified; a C. tyrobutyricum mechanism is not newly validated.
- All ten selected sources have verified local objects, metadata and pending publication
  receipts. No successful Drive sharing is claimed.
- Thirteen selected excerpt occurrences match native primary text, within25 quoted
  words per paper. Private graph, predicate, snippet and protein-coverage checks have
  no findings.
- Author self-review is not independent scientific sign-off.
tags:
- microbiology
- fermentation
- butyric
- primary-evidence
```
