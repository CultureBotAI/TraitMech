# Position and inheritance of PHB granules in H16

- Review: 20261220T122619Z-phb-granule-position-and-inheritance
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-20T11:39:09Z
- Finished UTC: 2026-12-20T12:26:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In H16, positioning in opposite halves of the cell helps distribute existing PHB granules between daughters. Later formation of a granule can obscure unequal inheritance. Separate PhaM and PhaC images constrain the timing and the conclusions that can be drawn from loss of fluorescence.

## Scope And Provenance

Review PHA inclusion identity, the two H16 examples, the PHB graph, the two protein assignments and the supporting evidence.

Selection: The earlier graph connected nucleoid attachment to distribution at division. The time series can distinguish a positional intermediate from new granule formation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d009c55c771ef906e4b992eca9fa13e38201f996.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000067 | data/traits/morphology/polyhydroxyalkanoate_granule.yaml | maintained | polyhydroxyalkanoate granule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000067 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000067 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000067 | All 22 excerpts matched the cited texts or the archived UniProt entries. Figures 6 to 8 were checked against the article. |
| candidate | passed | True | traitmech:000067 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000067 | The 13 nodes, 16 edges and two protein references matched the generated products. The cytoplasm and the four new edges explain five added occurrences across three rows. |
| committed-inputs | passed | True | traitmech:000067 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000067 | Eleven of 20 publication excerpts matched indexed abstracts. Nine were checked against article text. Two additional protein names matched the original registry entries. |
| Live UniProt comparison | passed | True | traitmech:000067 | Both entries matched their accessions, taxa, sequence versions and entry versions. |

## Scientific And Domain Assessments

### What does the trait describe?

identity: supported. Targets: traitmech:000067.

The physical inclusion contains polymer. PHB exemplifies one PHA, and neither the synthase alone nor the dissolved substrate establishes the morphology. The definition and broader parent remain unchanged.

### Where is the granule?

grounding: supported. Targets: traitmech:000067.

The imaging study places the granules in the cytoplasm. The organelle review describes different possible boundaries. Assigning a specific lipid coat from that comparison would exceed the evidence.

### What becomes visible first?

evidence: supported. Targets: traitmech:000067.

A fluorescent focus can precede a visible body. Separate series show PhaM and PhaC in different cells. The time resolution cannot establish the order of binding of the two proteins to the same granule.

### How does placement affect inheritance?

graph: supported. Targets: traitmech:000067.

Reference cells showed early granules in opposite halves. The comparisons with altered nucleoid attachment and clustering support a role in separation. Opposite positions favor inheritance by both daughters. Later formation of a new granule can obscure an unequal distribution.

### Which protein does Figure 8 track?

evidence: supported. Targets: traitmech:000067.

The authors label the signal as PhaC in a background lacking PhaM. The last reference to PhaM before the Conclusions cannot establish detachment in that comparison. Figure 6 supplies the direct observation of diminishing PhaM fluorescence.

### How are activity and protein identity separated?

grounding: supported. Targets: traitmech:000067.

The H16 references identify native proteins. The assays tested tagged proteins. The class I synthase family matches PhaC, while a domain of PhaM would cover only part of the protein.

### Do the two taxon rows give independent observations?

scope: supported. Targets: traitmech:000067.

The species row refers to the genome of H16 and the strain row describes the imaging study. Together they identify one H16 lineage. The physiological limits and surface composition in other lineages remain open.

### Which evidence was checked again?

provenance: supported. Targets: traitmech:000067.

The 16 earlier graph excerpts were checked against their archived sources before editing. The resulting record has 22 exact excerpt matches. The three figure files from one paper illustrate complementary comparisons. They count as one study.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| bresan17 | DOI:10.1128/AEM.00505-17; https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/ — Results and Discussion, Figures 2, 3, 6, 7 and 8 and Conclusions | supports | The study distinguishes attachment, the initial locations of granules and what happens at division. The final reference to PhaM in the comparison involving cells lacking PhaM conflicts with the legend. |
| pfeiffer | DOI:10.1128/AEM.02935-13; https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/ — Abstract, Results and Figures 1 and 4 | supports | The separate biochemical measurements support PhaC activity and the effect of PhaM on the lag before polymerization. |
| phac | source:uniprot:P23608-json; https://rest.uniprot.org/uniprotkb/P23608.json — UniProtKB P23608, organism and references | supports | The reviewed H16 entry identifies PhaC and links the genome publication. The entry describes the native protein. |
| bres8 | source:pmc:bresan2017-pha-figure8-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/27cb6234f6d5/zam9991178780008.jpg — Figure 8, 200 to 260 minute series | supports | Two bodies appear to one side of the developing constriction. A focus appears separately on the other side. This series follows PhaC in a background lacking PhaM. |
| pham | source:uniprot:Q0KFC8-json; https://rest.uniprot.org/uniprotkb/Q0KFC8.json — UniProtKB Q0KFC8, locus and proteome | supports | The H16 locus identifies the PhaM reference. Its automatic name does not establish where it localizes. |
| h16proteome | source:uniprot-proteomes:UP000008210-json; https://rest.uniprot.org/proteomes/UP000008210.json — H16 proteome, taxonomy and lineage | supports | The proteome links taxon 381666 to the species taxon 106590. The two example rows refer to a single lineage. |
| phaipr1 | source:interpro:IPR010963-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010963/ — IPR010963, protein family | supports | The entry identifies a class I synthase family. The specific H16 sequence remains an example. |
| phaipr2 | source:interpro:IPR050026-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050026/ — IPR050026, domain description | supports | This entry covers a part of PhaM. It cannot identify the complete protein. |
| phabody | source:quickgo:GO-0070088-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0070088 — GO:0070088, definition | supports | The term adds an assumption of a phospholipid monolayer. The legacy cross-reference remains separate from the graph node. |
| beebymed | DOI:10.1128/JB.06125-11; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22178974&amp;retmode=xml — Indexed abstract, electron cryotomography results | supports | The authors observed granules of different sizes toward the center of the cytoplasm. They describe fusion as a possible interpretation. |
| reservemed | DOI:10.1128/mr.54.4.450-472.1990; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=2087222&amp;retmode=xml — Opening sentences of the indexed abstract | supports | The review describes PHA granules in the cytoplasm and discusses the storage function of PHB. |
| phamsix | DOI:10.1128/AEM.00505-17; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/874fe9b3d302/zam9991178780006.jpg — Figure 6A and B | supports | The tagged PhaM signal appears before granules become visible at the same site. At 340 minutes an earlier focus has faded at a marked body. |
| phacseven | DOI:10.1128/AEM.00505-17; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/d277f6b8d84e/zam9991178780007.jpg — Figure 7A to C | supports | The PhaC series shows two separated granules. In a later comparison, only some granules have a matching fluorescent focus. |
| gocytoplasm | source:quickgo:GO-0005737-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005737 — Term identity, definition and status | supports | The active component term includes subcellular structures. It does not specify the attachment of a granule. |
| greenpub | DOI:10.1038/s41579-020-0413-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=32710089&amp;retmode=xml — Indexed abstract, comparison of boundaries | supports | The review distinguishes several types of organelle boundary. The passage supplies general context. |
| earlier | reviews/structured/20261210T171752Z-pha-granule-causal-graph/review.yaml; Earlier H16 assessment | supports | The earlier review checked polymerization and nucleoid attachment, with separate consideration of lipid detection and protein identity. |

## Limits And Additional Notes

- The PhaM and PhaC images show different series. They cannot establish the exact time of polymer initiation or what causes the signal at a granule to decline.
- Figure 8 follows the PhaC fusion in cells lacking PhaM. The final sentence before Conclusions mistakenly refers to PhaM when interpreting this comparison. The six-hour panel cannot independently establish detachment.
- The PubMed XML for Beeby et al. supports the location at species level. The web-indexed Figure 1 caption identifies H16. Requests for a native caption page and the full PMC article returned browser checks and were excluded. The original tomograms were not inspected.
- The two reviews were checked as indexed abstracts. The genome paper was not reread. Previously documented figure assessments retain their original scope except for the new visual comparison of Figures 6 to 8 of Bresan and Jendrossek.
- The frequency of granule fusion, surface composition, controls on growth and generality to other PHA lineages remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T122619Z-phb-granule-position-and-inheritance
kind: record
repository: culturebotai/TraitMech
title: Position and inheritance of PHB granules in H16
started_at: '2026-12-20T11:39:09Z'
finished_at: '2026-12-20T12:26:19Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the archived sources, compared the three
    time series and reviewed the native protein references.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In H16, positioning in opposite halves of the cell helps distribute existing
  PHB granules between daughters. Later formation of a granule can obscure unequal
  inheritance. Separate PhaM and PhaC images constrain the timing and the conclusions
  that can be drawn from loss of fluorescence.
source:
  git_revision: d009c55c771ef906e4b992eca9fa13e38201f996
  state: git_commit
  inputs:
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
    sha256: 1af2441e23e2a50a7c66a4ab0887b91fbd9129816c0b87c6c521f47070d66d7d
    role: context
  - path: app/dashboard/priority.json
    sha256: 41a5c7d2dd41369a22eebe091af709092a45a8602e037e1418b58918e1349727
    role: context
  - path: app/discussions/data.js
    sha256: 75efd8ad98bba31e801ae95a295c149a6ef40d08ec7b5d63ac7d1fe0af90c7d3
    role: context
  - path: data/traits/morphology/polyhydroxyalkanoate_granule.yaml
    sha256: e65cbf3e85c69349502b106e1d435a544a84c11359fbaabbeb969bfebc00b96c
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
  - path: history/records/polyhydroxyalkanoate_granule/2026-12-20T113938Z-codex-bff74a.yaml
    sha256: 317ae59023a50ff3b82c64cc378a9e20ba403fdd7ae02a4837366e2abaa0e7f5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 728e55c63303ce21a1c875887bac5fdbb9be6c2d0675032f1baec6a44dd38b60
    role: context
  - path: pages/category/morphology.html
    sha256: a370ee92050fdde18a7ab4b4c541705ad8483609015e05742a0c4b82fe51d907
    role: context
  - path: pages/data/traits.json
    sha256: bff11480fcc1e0c97a4ce7018961bd694eba87f49d135b26ca98eaf0e2ba7f7c
    role: context
  - path: pages/traits/morphology/polyhydroxyalkanoate_granule.html
    sha256: 8cdd5290673c1b81083595f9bd03e7279b2425a7c2c1f814ff7e5a35913c9040
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6dd0dca88ccefa39bfcb1d778f82544270c2bd019c6bf1db5f54d21b4c31ecfa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ce6f9ea2e726bde030d71d69f88a3adc78767132dd039706a087fe12abc4a96f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b9476ce8252e966820c5d48cc80d4d73a69a5cb1f13d6b071eb6941ba665fa99
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ba68e7241d0b04666e9229fcb5da8d02bda90796902728e769f52c72e1dc2595
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: d15ae8d007ac2b1d9bfcbc0314714ea58ad9bbe4f37cf12195a3a8d95061c856
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: de76f13d701048c8976de2f80f5e0b6902b4d2543929a89f2fd735f89eeefe52
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-curation-2026-12-10.md
    sha256: 88a58ce537a7c6243d3ef351e88e9b6de9df110da999a56c597119445555aea5
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-research-2026-12-20.md
    sha256: b78f762205fb5532041a4aded2688bc3a0f008ba7e20a1a7044effb34ee576be
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-sources-2026-12-10.json
    sha256: 3872e871c241cc506777b45a20eba0d3903bbeecc8b870955e4c6c5653d88abc
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-sources-2026-12-20.json
    sha256: 42beb6ed0d31e1a02a98af4afc61731cda988abd7cab7f46a93a63c728e8fa46
    role: context
  - path: reviews/structured/20261210T171752Z-pha-granule-causal-graph/review.yaml
    sha256: 6baf24359b83960c797e3558a50994a17a36b7ad4d37d0b5538fbcc4e908016a
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/polyhydroxyalkanoate_granule.yaml
  target_id: traitmech:000067
  label: polyhydroxyalkanoate granule
  ownership_note: Verify granule location and the timing of PhaM and synthase signals
    in H16, with separate evaluation of physical observations and models of granule
    growth.
scope:
  description: Review PHA inclusion identity, the two H16 examples, the PHB graph,
    the two protein assignments and the supporting evidence.
  selection: The earlier graph connected nucleoid attachment to distribution at division.
    The time series can distinguish a positional intermediate from new granule formation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000067
  exclusions:
  - target: A universal model of the granule surface and size limit
    reason: The imaging comparisons cannot identify the complete boundary chemistry
      or establish why growth of a specific granule stops.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000067
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000067
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All 22 excerpts matched the cited texts or the archived UniProt entries.
    Figures 6 to 8 were checked against the article.
  target_ids:
  - traitmech:000067
  command: uv run --offline python .temp/causal-20261210/write_phbposition_provenance_v261.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000067
  command: uv run --offline python .temp/causal-20261210/check_cellhalves_candidates_v261.py
    cellhalves check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The 13 nodes, 16 edges and two protein references matched the generated
    products. The cytoplasm and the four new edges explain five added occurrences
    across three rows.
  target_ids:
  - traitmech:000067
  command: uv run --offline python .temp/causal-20261210/verify_cellhalves_products_v1.py
    cellhalves v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000067
  command: uv run --offline python .temp/causal-20261210/inspect_cellhalves_final_v1.py
    cellhalves v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Eleven of 20 publication excerpts matched indexed abstracts. Nine were
    checked against article text. Two additional protein names matched the original
    registry entries.
  target_ids:
  - traitmech:000067
  command: just verify-snippets --record .temp/causal-20261210/phbposition-record-draft.yaml
    --out .temp/causal-20261210/phbposition-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: Both entries matched their accessions, taxa, sequence versions and entry
    versions.
  target_ids:
  - traitmech:000067
  command: just audit-uniprot --traits-dir .temp/causal-20261210/cellhalves-joint-pilot261-candidates
    --out .temp/causal-20261210/phbposition-canary-uniprot.tsv --accession P23608,Q0KFC8
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: bresan17
  kind: primary_source
  reference: DOI:10.1128/AEM.00505-17
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/ — Results and Discussion,
    Figures 2, 3, 6, 7 and 8 and Conclusions
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The study distinguishes attachment, the initial locations of granules and
    what happens at division. The final reference to PhaM in the comparison involving
    cells lacking PhaM conflicts with the legend.
  snapshot_sha256: b8e05998a23ee4ce85926f546d057df227fb151a91f4999b1dff99e54afe7394
- evidence_id: pfeiffer
  kind: primary_source
  reference: DOI:10.1128/AEM.02935-13
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/ — Abstract, Results and
    Figures 1 and 4
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The separate biochemical measurements support PhaC activity and the effect
    of PhaM on the lag before polymerization.
  snapshot_sha256: 5a1f91425a3fe805607d72cf5d5889fcf5cd0c087840b0b98b297575e70227c9
- evidence_id: phac
  kind: database
  reference: source:uniprot:P23608-json
  locator: https://rest.uniprot.org/uniprotkb/P23608.json — UniProtKB P23608, organism
    and references
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The reviewed H16 entry identifies PhaC and links the genome publication.
    The entry describes the native protein.
  snapshot_sha256: 024b29a6418e1241d83a17b44db1b3ffff5a14f40369dec613be29756190eaf5
- evidence_id: bres8
  kind: primary_source
  reference: source:pmc:bresan2017-pha-figure8-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/27cb6234f6d5/zam9991178780008.jpg
    — Figure 8, 200 to 260 minute series
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: Two bodies appear to one side of the developing constriction. A focus appears
    separately on the other side. This series follows PhaC in a background lacking
    PhaM.
  snapshot_sha256: 49f46a3a635255e543b611f617573a9bb5befae2b549517d737b788e4e8446e3
- evidence_id: pham
  kind: database
  reference: source:uniprot:Q0KFC8-json
  locator: https://rest.uniprot.org/uniprotkb/Q0KFC8.json — UniProtKB Q0KFC8, locus
    and proteome
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The H16 locus identifies the PhaM reference. Its automatic name does not
    establish where it localizes.
  snapshot_sha256: efac02dae0b089ab73daa1e0ea0595adb0ebce8c418fb716a12059610be57981
- evidence_id: h16proteome
  kind: database
  reference: source:uniprot-proteomes:UP000008210-json
  locator: https://rest.uniprot.org/proteomes/UP000008210.json — H16 proteome, taxonomy
    and lineage
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The proteome links taxon 381666 to the species taxon 106590. The two example
    rows refer to a single lineage.
  snapshot_sha256: 3c52e3697c5334e16d2aceeef737140e6851ef2a0882638acaea7b877328fb85
- evidence_id: phaipr1
  kind: database
  reference: source:interpro:IPR010963-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010963/ — IPR010963,
    protein family
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The entry identifies a class I synthase family. The specific H16 sequence
    remains an example.
  snapshot_sha256: b2e7d666a719f085a3b8765a199d47978bfde80db9ab5193a2bc7cf5287919f4
- evidence_id: phaipr2
  kind: database
  reference: source:interpro:IPR050026-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050026/ — IPR050026,
    domain description
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: This entry covers a part of PhaM. It cannot identify the complete protein.
  snapshot_sha256: 06e1472d61b02f60f62c08d839eb634e15839e9b52c481c4b0b6575a90b52634
- evidence_id: phabody
  kind: database
  reference: source:quickgo:GO-0070088-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0070088 —
    GO:0070088, definition
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The term adds an assumption of a phospholipid monolayer. The legacy cross-reference
    remains separate from the graph node.
  snapshot_sha256: d5266da53f61997d69abfbe6da0d058b55fb5360de3d3899d9e5fc92c6e91a3f
- evidence_id: beebymed
  kind: primary_source
  reference: DOI:10.1128/JB.06125-11
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22178974&retmode=xml
    — Indexed abstract, electron cryotomography results
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The authors observed granules of different sizes toward the center of the
    cytoplasm. They describe fusion as a possible interpretation.
  snapshot_sha256: 798b13c9b8e5b01a78ad7d3179e83b6462b887a7680d251dbd660b7e654b7569
- evidence_id: reservemed
  kind: authority
  reference: DOI:10.1128/mr.54.4.450-472.1990
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2087222&retmode=xml
    — Opening sentences of the indexed abstract
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The review describes PHA granules in the cytoplasm and discusses the storage
    function of PHB.
  snapshot_sha256: 5e5e5a3f6cd4c1b7381e095a60017a1270b4e1f4f262302fdf44ae0018aff99a
- evidence_id: phamsix
  kind: primary_source
  reference: DOI:10.1128/AEM.00505-17
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/874fe9b3d302/zam9991178780006.jpg
    — Figure 6A and B
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The tagged PhaM signal appears before granules become visible at the same
    site. At 340 minutes an earlier focus has faded at a marked body.
  snapshot_sha256: e6054e99f95fd4869103ac4bb2829b09e787c64ef22b71cab73f6e3fd982950b
- evidence_id: phacseven
  kind: primary_source
  reference: DOI:10.1128/AEM.00505-17
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/d277f6b8d84e/zam9991178780007.jpg
    — Figure 7A to C
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The PhaC series shows two separated granules. In a later comparison, only
    some granules have a matching fluorescent focus.
  snapshot_sha256: a6991f84b51d03ec22acc11e6b0991b26fc454eacee7caeb181723f70f2fa439
- evidence_id: gocytoplasm
  kind: database
  reference: source:quickgo:GO-0005737-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005737 —
    Term identity, definition and status
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The active component term includes subcellular structures. It does not
    specify the attachment of a granule.
  snapshot_sha256: e95f62c0037578d4f2671006b06c61ec2ec95d6573871cb3e8d9eb981012be82
- evidence_id: greenpub
  kind: authority
  reference: DOI:10.1038/s41579-020-0413-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32710089&retmode=xml
    — Indexed abstract, comparison of boundaries
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The review distinguishes several types of organelle boundary. The passage
    supplies general context.
  snapshot_sha256: 63911ae3c31a5acfc2fd657bc09b3736e4f1efa119ac820667fda1574c1af847
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261210T171752Z-pha-granule-causal-graph/review.yaml
  locator: Earlier H16 assessment
  accessed_at: '2026-12-20T11:39:09Z'
  support: supports
  summary: The earlier review checked polymerization and nucleoid attachment, with
    separate consideration of lipid detection and protein identity.
  snapshot_sha256: 6baf24359b83960c797e3558a50994a17a36b7ad4d37d0b5538fbcc4e908016a
assessments:
- assessment_id: identity
  area: identity
  topic: What does the trait describe?
  outcome: supported
  summary: The physical inclusion contains polymer. PHB exemplifies one PHA, and neither
    the synthase alone nor the dissolved substrate establishes the morphology. The
    definition and broader parent remain unchanged.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - reservemed
  - beebymed
  - earlier
- assessment_id: location
  area: grounding
  topic: Where is the granule?
  outcome: supported
  summary: The imaging study places the granules in the cytoplasm. The organelle review
    describes different possible boundaries. Assigning a specific lipid coat from
    that comparison would exceed the evidence.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - beebymed
  - greenpub
  - gocytoplasm
  - phabody
- assessment_id: timing
  area: evidence
  topic: What becomes visible first?
  outcome: supported
  summary: A fluorescent focus can precede a visible body. Separate series show PhaM
    and PhaC in different cells. The time resolution cannot establish the order of
    binding of the two proteins to the same granule.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - phamsix
  - phacseven
  - bresan17
- assessment_id: placing
  area: graph
  topic: How does placement affect inheritance?
  outcome: supported
  summary: Reference cells showed early granules in opposite halves. The comparisons
    with altered nucleoid attachment and clustering support a role in separation.
    Opposite positions favor inheritance by both daughters. Later formation of a new
    granule can obscure an unequal distribution.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - bresan17
  - phacseven
  - bres8
- assessment_id: figurelimit
  area: evidence
  topic: Which protein does Figure 8 track?
  outcome: supported
  summary: The authors label the signal as PhaC in a background lacking PhaM. The
    last reference to PhaM before the Conclusions cannot establish detachment in that
    comparison. Figure 6 supplies the direct observation of diminishing PhaM fluorescence.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - bresan17
  - bres8
  - phamsix
- assessment_id: proteins
  area: grounding
  topic: How are activity and protein identity separated?
  outcome: supported
  summary: The H16 references identify native proteins. The assays tested tagged proteins.
    The class I synthase family matches PhaC, while a domain of PhaM would cover only
    part of the protein.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - phac
  - pham
  - pfeiffer
  - phaipr1
  - phaipr2
- assessment_id: examples
  area: scope
  topic: Do the two taxon rows give independent observations?
  outcome: supported
  summary: The species row refers to the genome of H16 and the strain row describes
    the imaging study. Together they identify one H16 lineage. The physiological limits
    and surface composition in other lineages remain open.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - phac
  - h16proteome
  - bresan17
- assessment_id: provenance
  area: provenance
  topic: Which evidence was checked again?
  outcome: supported
  summary: The 16 earlier graph excerpts were checked against their archived sources
    before editing. The resulting record has 22 exact excerpt matches. The three figure
    files from one paper illustrate complementary comparisons. They count as one study.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - earlier
  - bresan17
  - phamsix
  - phacseven
  - bres8
findings: []
actions: []
links:
- research/polyhydroxyalkanoate_granule-causal-sources-2026-12-20.json
- research/polyhydroxyalkanoate_granule-causal-research-2026-12-20.md
- history/records/polyhydroxyalkanoate_granule/2026-12-20T113938Z-codex-bff74a.yaml
- research/polyhydroxyalkanoate_granule-causal-sources-2026-12-10.json
- reviews/structured/20261210T171752Z-pha-granule-causal-graph/review.yaml
limitations:
- The PhaM and PhaC images show different series. They cannot establish the exact
  time of polymer initiation or what causes the signal at a granule to decline.
- Figure 8 follows the PhaC fusion in cells lacking PhaM. The final sentence before
  Conclusions mistakenly refers to PhaM when interpreting this comparison. The six-hour
  panel cannot independently establish detachment.
- The PubMed XML for Beeby et al. supports the location at species level. The web-indexed
  Figure 1 caption identifies H16. Requests for a native caption page and the full
  PMC article returned browser checks and were excluded. The original tomograms were
  not inspected.
- The two reviews were checked as indexed abstracts. The genome paper was not reread.
  Previously documented figure assessments retain their original scope except for
  the new visual comparison of Figures 6 to 8 of Bresan and Jendrossek.
- The frequency of granule fusion, surface composition, controls on growth and generality
  to other PHA lineages remain open.
tags:
- microbiology
- inclusions
- phb
```
