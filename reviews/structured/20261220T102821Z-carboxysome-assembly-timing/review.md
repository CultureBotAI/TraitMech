# When the carboxysome shell becomes visible in Synechococcus elongatus

- Review: 20261220T102821Z-carboxysome-assembly-timing
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-20T09:31:53Z
- Finished UTC: 2026-12-20T10:28:21Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A visible RuBisCO focus precedes a detectable CcmK4 signal at the same site in the imaged cells. The two measurements support a sequence of events during organelle formation. They leave the start of shell recruitment and the time of closure unresolved.

## Scope And Provenance

Review organelle identity, the two taxonomic examples, the assembly and function graph, and the source of each timing and protein claim.

Selection: The existing graph linked cargo to the shell. The earlier review left the order of assembly open.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 256ed1e7b550456ad22e84ad5512959b9d43b4ce.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000072 | data/traits/morphology/carboxysome.yaml | maintained | carboxysome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000072 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000072 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000072 | All 25 excerpts matched the archived publications or UniProt entries. The timing comparison was checked against the PDF and article XML. |
| candidate | passed | True | traitmech:000072 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000072 | The rendered graph and three protein examples agree with the record. The two new part-of assertions account for the change to the exactness report. |
| committed-inputs | passed | True | traitmech:000072 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000072 | Nine of 22 publication excerpts matched indexed abstracts. Thirteen required the original article text. The three protein names were checked separately. |
| Live UniProt comparison | passed | True | traitmech:000072 | All three retained entries matched their accessions, taxa, sequence versions and entry versions. |

## Scientific And Domain Assessments

### What identifies a carboxysome?

identity: supported. Targets: traitmech:000072.

The shell and enzyme cargo distinguish a carboxysome within the broader class of bacterial microcompartments. The earlier definition is retained. The detailed observations concern beta-carboxysomes in Synechococcus elongatus PCC 7942.

### What appears first at a new focus?

graph: supported. Targets: traitmech:000072.

The RuBisCO signal grows at a site where a shell marker subsequently becomes visible. The two new edges identify parts of biogenesis. They leave open whether the cargo initiates shell recruitment.

### What interval does the paper report?

quantity: supported. Targets: traitmech:000072.

The authors give 4.7 hours as the mean delay for 54 observations and eight hours for the illustrated example. A rise in a single shell trace cannot supply the distribution of delays. Neither interval establishes when enclosure is complete.

### Which features are robust to the tag discrepancy?

evidence: supported. Targets: traitmech:000072.

The paired panels, caption and Results support detection of cargo followed by CcmK4. The inconsistent RbcL tag names preclude attributing the comparison to a single specified cargo fluorophore with confidence.

### Which proteins are represented?

grounding: supported. Targets: traitmech:000072.

The three accession records agree with the PCC 7942 example. CcmM, CcmN and CcmK2 retain their reported roles. The later CcmK4 signal is a measurement of shell recruitment. It supplies no new role or measurement for the CcmK2 accession.

### What does the existing functional branch support?

graph: supported. Targets: traitmech:000072.

The earlier work links cargo association, shell function and carbon assimilation. The evidence leaves the contribution of transport relative to structural changes unresolved. Separate shell measurements and simulations cannot establish universal permeability or a native internal concentration.

### Where does the assembly interpretation stop?

scope: supported. Targets: traitmech:000072.

The two stages describe the order in which signals become detectable in the observed cells. The other shell components could arrive at different times. The graph leaves alpha-carboxysome assembly and the cause of complete closure open.

### How were the earlier observations retained?

provenance: supported. Targets: traitmech:000072.

The earlier manifest and review document the previous figure readings. I checked the 19 archived objects and verified the text of the retained excerpts. Five additional files represent four publications. Only the new Figure 3 reading supplies a visual check of timing in this review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| faulkner | DOI:10.1038/s41598-020-74536-5; https://pmc.ncbi.nlm.nih.gov/articles/PMC7562746/ — Results and Discussion on shell function | supports | The observations connect shell integrity to carbon fixation and growth. Several functions can vary together, so this evidence cannot isolate a rate of transport through the native shell. |
| huang | DOI:10.1021/acs.biomac.2c00781; https://pmc.ncbi.nlm.nih.gov/articles/PMC9554877/ — Archived article, shell context and pH observations | supports | The measurements concern a separate shell system. They do not establish native internal concentrations in the imaged beta-carboxysomes. |
| sarkar | DOI:10.1073/pnas.2402277121; https://pmc.ncbi.nlm.nih.gov/articles/PMC11551347/ — Archived article, modeling assumptions and gas exchange | supports | Simulations concern movement through a model shell. They cannot determine how long a shell takes to close in a living cell. |
| kinney | DOI:10.1074/jbc.m112.355305; https://pmc.ncbi.nlm.nih.gov/articles/PMC3366800/ — Results on assembly and cargo association, earlier figures assessed in the linked review | supports | The retained observations link CcmN to the cargo and shell. They concern CcmK2. They cannot place CcmK2 at a particular time in the CcmK4 series. |
| ccmk | source:uniprot:Q03511-json; https://rest.uniprot.org/uniprotkb/Q03511.json — UniProtKB Q03511, entry and sequence versions, taxon and name | supports | The earlier example identifies CcmK2. Assigning the CcmK4 timing observation to this accession would conflate two shell proteins. |
| ccmn | source:uniprot:P46204-json; https://rest.uniprot.org/uniprotkb/P46204.json — UniProtKB P46204, entry and sequence versions, taxon and name | supports | This protein reference identifies the PCC 7942 CcmN example used in the assembly branch. |
| ccmm | source:uniprot:Q03513-json; https://rest.uniprot.org/uniprotkb/Q03513.json — UniProtKB Q03513, entry and sequence versions, taxon and name | supports | This reference identifies the CcmM protein associated with the cargo side of the earlier comparison. |
| chenxml | DOI:10.1371/journal.pone.0076127; https://pmc-oa-opendata.s3.amazonaws.com/PMC3762834.1/PMC3762834.1.xml — Abstract, Results on shell recruitment and Figure 3 caption | supports | A growing RuBisCO signal precedes the detectable CcmK4 signal at that site. The reported delay varies between observations. The text uses inconsistent labels for the RuBisCO tag. |
| kerfeldpub | DOI:10.1038/nrmicro.2018.10; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29503457&amp;retmode=xml — PubMed abstract, PMID 29503457 | supports | The indexed review describes a metabolically active core enclosed by a protein shell. The earlier definition excerpt matches this abstract. |
| yeatespub | DOI:10.1038/nrmicro1913; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18679172&amp;retmode=xml — PubMed abstract, PMID 18679172 | supports | The review identifies the carboxysome as a bacterial microcompartment and names its two enzyme cargoes. This classification was missing an excerpt in the earlier record. |
| cameronpub | DOI:10.1016/j.cell.2013.10.044; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24267892&amp;retmode=xml — PubMed abstract, PMID 24267892 | supports | A separate study places the interior compartment before shell enclosure. Its abstract supplies the order of events without validating the delay reported by Chen and colleagues. |
| chenpdf | DOI:10.1371/journal.pone.0076127; https://pmc-oa-opendata.s3.amazonaws.com/PMC3762834.1/PMC3762834.1.pdf — Page 5, Figure 3A and D–L | supports | The paired tracks in J and K show the marked cargo onset above the shell onset. Panel L shows one signal rising. This PDF and the XML describe the same experiment. |
| earlier | reviews/structured/20261210T154316Z-carboxysome-causal-graph/review.yaml; PCC 7942 assembly and shell-function evidence | supports | The earlier assessment records which of the original figures were inspected and distinguishes native from model systems. |

## Limits And Additional Notes

- The two-color comparison contains conflicting names for the RbcL tag. The caption and article use the name CcmK4 for the shell marker.
- The delay between fluorescence signals does not establish the absence of an earlier undetectable population or the moment at which the organelle closes.
- The figure reading covers Figure 3. Raw trajectories and supplemental media were not independently scored.
- Cameron, Kerfeld and Yeates were read as indexed abstracts only. The carboxysome observations cannot establish the same timing for every other microcompartment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T102821Z-carboxysome-assembly-timing
kind: record
repository: culturebotai/TraitMech
title: When the carboxysome shell becomes visible in Synechococcus elongatus
started_at: '2026-12-20T09:31:53Z'
finished_at: '2026-12-20T10:28:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reviewed the figure and the indexed abstracts, rechecked
    the earlier excerpts and compared all three protein references with UniProt.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A visible RuBisCO focus precedes a detectable CcmK4 signal at the same site
  in the imaged cells. The two measurements support a sequence of events during organelle
  formation. They leave the start of shell recruitment and the time of closure unresolved.
source:
  git_revision: 256ed1e7b550456ad22e84ad5512959b9d43b4ce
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
    sha256: 2c105be2ddb04b8f19997399b307f5138c0a96d7d72e778a63f73b1330965b47
    role: context
  - path: app/discussions/data.js
    sha256: b150ab9a2c8fc9c4d26be217dd45b00634c804d1f765b282142515eb29d9639a
    role: context
  - path: data/traits/morphology/carboxysome.yaml
    sha256: 37fdb42b4a1a9a38d4be124cad945196d962d0823af93ea739390376cf697ea6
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
  - path: history/records/carboxysome/2026-12-20T093243Z-codex-0060b4.yaml
    sha256: dc880aebb902be1ae24833340b0062e309fde44a6d4a4cff15671174c60e14c4
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 0d7cc06a4ca1868913334baab35409ac6d80819145f68f3a48de477a653904b5
    role: context
  - path: pages/category/morphology.html
    sha256: e64b0175873b42859c5f748137b93d874915ff7532b0f0c8a975743b29f89549
    role: context
  - path: pages/data/traits.json
    sha256: df1ac350e6cbc6845d028eeaad35f2069b0db5373fd3c09167f3b7cab1b09b3b
    role: context
  - path: pages/traits/morphology/carboxysome.html
    sha256: eeb641bd426dc9ceb22907ec58e954377c020583a9b0706f7a197e796dea119d
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 346082b5d8c5e51b72075fe76fe06ce8bc00ee524e7a330fa446382ee45c46e0
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 52ef5a5337f83106b6542bf99b9ce23de228357648054a551fc268f3d921a98c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 482eb94c49ef16a1914a797807b10fc0f6b34016440ff7d738612ee2607d1d5b
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3315043ec170b20a4267bd846c39e2e1d4888eabfa0b323623229a7663697a00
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
    sha256: 9ceec23665b37a729188c6390b64e1946b501154136f42f336942b622a8be3d6
    role: context
  - path: research/carboxysome-causal-curation-2026-12-10.md
    sha256: 3212e5548f96eb1e424deee761ed42ab4484028ca8438f4be0c5691dea25788a
    role: context
  - path: research/carboxysome-causal-research-2026-12-20.md
    sha256: 51d8beac433232cc651ec1eaa37761650b430d02226bb1547350cc9f68a633bc
    role: context
  - path: research/carboxysome-causal-sources-2026-12-10.json
    sha256: 3ca2507acde5fde66253b9b4f0764695f1ade74ad9e1617ce6bb287678da1fe2
    role: context
  - path: research/carboxysome-causal-sources-2026-12-20.json
    sha256: 9ac3ab143d8080eee18e649adb38f6c5b3701e0dc6b9b5b87eb0e9494b3ccfc4
    role: context
  - path: reviews/structured/20261210T154316Z-carboxysome-causal-graph/review.yaml
    sha256: cf3cf5be0a80a8827b7bddd48373e2bfd27bfaacbe345d8e6ec095e194f3ccfe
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
  path: data/traits/morphology/carboxysome.yaml
  target_id: traitmech:000072
  label: carboxysome
  ownership_note: Compare the early RuBisCO signal and later CcmK4 signal in the original
    study. Check how the evidence for the shell differs from evidence for the order
    of appearance.
scope:
  description: Review organelle identity, the two taxonomic examples, the assembly
    and function graph, and the source of each timing and protein claim.
  selection: The existing graph linked cargo to the shell. The earlier review left
    the order of assembly open.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000072
  exclusions:
  - target: The molecular event that initiates shell closure
    reason: The two-color time series measures detection of a single shell marker.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000072
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000072
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All 25 excerpts matched the archived publications or UniProt entries. The
    timing comparison was checked against the PDF and article XML.
  target_ids:
  - traitmech:000072
  command: uv run --offline python .temp/causal-20261210/write_shelltime_provenance_v257.py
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
  - traitmech:000072
  command: uv run --offline python .temp/causal-20261210/check_shelltiming_candidates_v257.py
    shelltiming check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered graph and three protein examples agree with the record. The
    two new part-of assertions account for the change to the exactness report.
  target_ids:
  - traitmech:000072
  command: uv run --offline python .temp/causal-20261210/verify_shelltiming_products_v257.py
    shelltiming v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000072
  command: uv run --offline python .temp/causal-20261210/inspect_shelltiming_final_v1.py
    shelltiming v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Nine of 22 publication excerpts matched indexed abstracts. Thirteen required
    the original article text. The three protein names were checked separately.
  target_ids:
  - traitmech:000072
  command: just verify-snippets --record .temp/causal-20261210/shelltime-record-draft.yaml
    --out .temp/causal-20261210/shelltime-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: All three retained entries matched their accessions, taxa, sequence versions
    and entry versions.
  target_ids:
  - traitmech:000072
  command: just audit-uniprot --traits-dir .temp/causal-20261210/shelltiming-joint-pilot254-candidates
    --out .temp/causal-20261210/shelltime-canary-uniprot.tsv --accession P46204,Q03513,Q03511
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: faulkner
  kind: primary_source
  reference: DOI:10.1038/s41598-020-74536-5
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7562746/ — Results and Discussion
    on shell function
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The observations connect shell integrity to carbon fixation and growth.
    Several functions can vary together, so this evidence cannot isolate a rate of
    transport through the native shell.
  snapshot_sha256: 61ac996bd3a676461d69530ada913144018b49c8fdb174b7661fc2072f23c261
- evidence_id: huang
  kind: primary_source
  reference: DOI:10.1021/acs.biomac.2c00781
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9554877/ — Archived article, shell
    context and pH observations
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The measurements concern a separate shell system. They do not establish
    native internal concentrations in the imaged beta-carboxysomes.
  snapshot_sha256: 7ad9fecce58fa0c7de0f1a27795a02d8e1bb263b58ddc29b6cdba6c7a6aeb5ec
- evidence_id: sarkar
  kind: primary_source
  reference: DOI:10.1073/pnas.2402277121
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11551347/ — Archived article,
    modeling assumptions and gas exchange
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: Simulations concern movement through a model shell. They cannot determine
    how long a shell takes to close in a living cell.
  snapshot_sha256: 75cd6649ed55e76e47938140cb644d22e33784eac00ebbf16585e73b191d442f
- evidence_id: kinney
  kind: primary_source
  reference: DOI:10.1074/jbc.m112.355305
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3366800/ — Results on assembly
    and cargo association, earlier figures assessed in the linked review
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The retained observations link CcmN to the cargo and shell. They concern
    CcmK2. They cannot place CcmK2 at a particular time in the CcmK4 series.
  snapshot_sha256: a57e21052454c0d429e9ce2f1774eb0f2cea952d284587f40483e00e4df3b0b6
- evidence_id: ccmk
  kind: database
  reference: source:uniprot:Q03511-json
  locator: https://rest.uniprot.org/uniprotkb/Q03511.json — UniProtKB Q03511, entry
    and sequence versions, taxon and name
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The earlier example identifies CcmK2. Assigning the CcmK4 timing observation
    to this accession would conflate two shell proteins.
  snapshot_sha256: 0bddde618a13cbd6b97efa6804d81c6a984aa616eaaeb2f9b2332a6476b5adea
- evidence_id: ccmn
  kind: database
  reference: source:uniprot:P46204-json
  locator: https://rest.uniprot.org/uniprotkb/P46204.json — UniProtKB P46204, entry
    and sequence versions, taxon and name
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: This protein reference identifies the PCC 7942 CcmN example used in the
    assembly branch.
  snapshot_sha256: d394cf59494a44497eca01276dad5c9a557e938fffbbf7e64f5aa034187d919c
- evidence_id: ccmm
  kind: database
  reference: source:uniprot:Q03513-json
  locator: https://rest.uniprot.org/uniprotkb/Q03513.json — UniProtKB Q03513, entry
    and sequence versions, taxon and name
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: This reference identifies the CcmM protein associated with the cargo side
    of the earlier comparison.
  snapshot_sha256: b31d96bf1710a006fad2a56138062da65e40bd05fa6858638445f0c67c7170a8
- evidence_id: chenxml
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0076127
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3762834.1/PMC3762834.1.xml
    — Abstract, Results on shell recruitment and Figure 3 caption
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: A growing RuBisCO signal precedes the detectable CcmK4 signal at that site.
    The reported delay varies between observations. The text uses inconsistent labels
    for the RuBisCO tag.
  snapshot_sha256: 379509238a12c787f27f908c89fc925977dc2585bd48ac3c9eaca688d82f34b0
- evidence_id: kerfeldpub
  kind: database
  reference: DOI:10.1038/nrmicro.2018.10
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29503457&retmode=xml
    — PubMed abstract, PMID 29503457
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The indexed review describes a metabolically active core enclosed by a
    protein shell. The earlier definition excerpt matches this abstract.
  snapshot_sha256: 81841f4944658b60678847770d3f2b2c0d9d9cb915e349e55c3f9f3b6f2dd173
- evidence_id: yeatespub
  kind: database
  reference: DOI:10.1038/nrmicro1913
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18679172&retmode=xml
    — PubMed abstract, PMID 18679172
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The review identifies the carboxysome as a bacterial microcompartment and
    names its two enzyme cargoes. This classification was missing an excerpt in the
    earlier record.
  snapshot_sha256: 61924f6ad0ca3c293ba2fd55755a3783f9230da8fe3abac137d6fd0e96832550
- evidence_id: cameronpub
  kind: primary_source
  reference: DOI:10.1016/j.cell.2013.10.044
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24267892&retmode=xml
    — PubMed abstract, PMID 24267892
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: A separate study places the interior compartment before shell enclosure.
    Its abstract supplies the order of events without validating the delay reported
    by Chen and colleagues.
  snapshot_sha256: 0c4f46198fc5d7dbc0d34c7148c5222cbbf3ba6ec9a1d1a5dd9a8d1ce69b0470
- evidence_id: chenpdf
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0076127
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3762834.1/PMC3762834.1.pdf
    — Page 5, Figure 3A and D–L
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The paired tracks in J and K show the marked cargo onset above the shell
    onset. Panel L shows one signal rising. This PDF and the XML describe the same
    experiment.
  snapshot_sha256: 881fd1cf6bc4e90df7162460997c6b49e0351b2af3d2d23611c41c4add62b744
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261210T154316Z-carboxysome-causal-graph/review.yaml
  locator: PCC 7942 assembly and shell-function evidence
  accessed_at: '2026-12-20T09:31:53Z'
  support: supports
  summary: The earlier assessment records which of the original figures were inspected
    and distinguishes native from model systems.
  snapshot_sha256: cf3cf5be0a80a8827b7bddd48373e2bfd27bfaacbe345d8e6ec095e194f3ccfe
assessments:
- assessment_id: identity
  area: identity
  topic: What identifies a carboxysome?
  outcome: supported
  summary: The shell and enzyme cargo distinguish a carboxysome within the broader
    class of bacterial microcompartments. The earlier definition is retained. The
    detailed observations concern beta-carboxysomes in Synechococcus elongatus PCC
    7942.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - kerfeldpub
  - yeatespub
  - kinney
- assessment_id: onset
  area: graph
  topic: What appears first at a new focus?
  outcome: supported
  summary: The RuBisCO signal grows at a site where a shell marker subsequently becomes
    visible. The two new edges identify parts of biogenesis. They leave open whether
    the cargo initiates shell recruitment.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - chenxml
  - chenpdf
  - cameronpub
- assessment_id: timing
  area: quantity
  topic: What interval does the paper report?
  outcome: supported
  summary: The authors give 4.7 hours as the mean delay for 54 observations and eight
    hours for the illustrated example. A rise in a single shell trace cannot supply
    the distribution of delays. Neither interval establishes when enclosure is complete.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - chenxml
  - chenpdf
- assessment_id: marker
  area: evidence
  topic: Which features are robust to the tag discrepancy?
  outcome: supported
  summary: The paired panels, caption and Results support detection of cargo followed
    by CcmK4. The inconsistent RbcL tag names preclude attributing the comparison
    to a single specified cargo fluorophore with confidence.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - chenpdf
  - chenxml
- assessment_id: examples
  area: grounding
  topic: Which proteins are represented?
  outcome: supported
  summary: The three accession records agree with the PCC 7942 example. CcmM, CcmN
    and CcmK2 retain their reported roles. The later CcmK4 signal is a measurement
    of shell recruitment. It supplies no new role or measurement for the CcmK2 accession.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - ccmn
  - ccmm
  - ccmk
  - kinney
  - chenxml
- assessment_id: earlierbranch
  area: graph
  topic: What does the existing functional branch support?
  outcome: supported
  summary: The earlier work links cargo association, shell function and carbon assimilation.
    The evidence leaves the contribution of transport relative to structural changes
    unresolved. Separate shell measurements and simulations cannot establish universal
    permeability or a native internal concentration.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - kinney
  - faulkner
  - huang
  - sarkar
  - earlier
- assessment_id: limits
  area: scope
  topic: Where does the assembly interpretation stop?
  outcome: supported
  summary: The two stages describe the order in which signals become detectable in
    the observed cells. The other shell components could arrive at different times.
    The graph leaves alpha-carboxysome assembly and the cause of complete closure
    open.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - chenxml
  - cameronpub
  - earlier
- assessment_id: materials
  area: provenance
  topic: How were the earlier observations retained?
  outcome: supported
  summary: The earlier manifest and review document the previous figure readings.
    I checked the 19 archived objects and verified the text of the retained excerpts.
    Five additional files represent four publications. Only the new Figure 3 reading
    supplies a visual check of timing in this review.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - earlier
  - chenpdf
  - chenxml
  - cameronpub
  - kerfeldpub
  - yeatespub
findings: []
actions: []
links:
- research/carboxysome-causal-sources-2026-12-20.json
- research/carboxysome-causal-research-2026-12-20.md
- history/records/carboxysome/2026-12-20T093243Z-codex-0060b4.yaml
- research/carboxysome-causal-sources-2026-12-10.json
- reviews/structured/20261210T154316Z-carboxysome-causal-graph/review.yaml
limitations:
- The two-color comparison contains conflicting names for the RbcL tag. The caption
  and article use the name CcmK4 for the shell marker.
- The delay between fluorescence signals does not establish the absence of an earlier
  undetectable population or the moment at which the organelle closes.
- The figure reading covers Figure 3. Raw trajectories and supplemental media were
  not independently scored.
- Cameron, Kerfeld and Yeates were read as indexed abstracts only. The carboxysome
  observations cannot establish the same timing for every other microcompartment.
tags:
- microbiology
- cyanobacteria
- carboxysome
```
