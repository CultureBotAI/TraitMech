# Growth toward and away from light in Phycomyces

- Review: 20261220T023259Z-phototropism-growth-away-from-light
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-20T01:22:34Z
- Finished UTC: 2026-12-20T02:32:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The shared Mad contributions extend to the reported growth away from far-ultraviolet light. Wavelength alone cannot predict the direction of growth. The identity of the sensor for this response and the A865 allele remain open.

## Scope And Provenance

Review the two directions of fungal phototropism, all seventeen relationships and the five retained protein examples.

Selection: The earlier mechanism described growth toward light. A strain comparison and a separate study of response direction support a second branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6daaba6e49b8e7f0a3be9501f695ffaa86262779.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000598 | data/traits/physiology/phototropism.yaml | maintained | phototropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000598 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000598 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000598 | All 30 excerpts matched their cited locations in archived PDF text, indexed abstracts or a preserved web extraction. The five printed pages of the 1994 article were compared with extracted text. |
| candidate | passed | True | traitmech:000598 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000598 | All 13 nodes and 17 relationships match the rendered graph. The five added predicate uses account for the exactness changes. The protein reports are unchanged. |
| committed-inputs | passed | True | traitmech:000598 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000598 | Seventeen excerpts matched Europe PMC abstracts. Each of the other thirteen was located in the preserved article text. |
| Live UniProt comparison | passed | True | traitmech:000598 | The five entries matched the expected taxa, entry versions and sequence versions. |

## Scientific And Domain Assessments

### Directional growth

identity: supported. Targets: traitmech:000598.

The sporangiophore curves toward or away from a source. Both outcomes meet the existing definition. The canonical example remains the natural reference strain.

### When does the negative response apply?

graph: supported. Targets: traitmech:000598.

The two reference angles have opposite signs by their column headings. Weak light can elicit the opposite curvature. The new light edge applies only where growth was directed away.

### Which proteins contribute to bending?

graph: supported. Targets: traitmech:000598.

The original angle and comparison data support contributions of MadA, MadB and MadC. The earlier graph retains the associations, complementation and transcript results in their original contexts. The sensory step remains open.

### Do the strain designations agree?

evidence: supported. Targets: traitmech:000598.

The first table gives the parents and derivatives for madA. Both madC studies identify A905. A865 has two different allele numbers on the printed pages. Only its gene designation is carried forward.

### Do the five examples retain their scope?

grounding: supported. Targets: traitmech:000598.

The same five entries represent the reference strain. Deposition and protein matches do not resolve the A865 inconsistency or establish the native role of a Ras protein in this response.

### Do the new labels have exact ontology terms?

grounding: supported. Targets: traitmech:000598.

The search returned broader radiation and tropism classes and a distinct locomotion term. Neither new node has a verified exact match.

### What was inspected?

provenance: supported. Targets: traitmech:000598.

The 1994 abstract and publisher PDF describe one article. The 1989, 1996 and 1998 comparisons rely on indexed abstracts. The preserved web extraction concerns the strain history.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| polaino2017pdf | doi:10.1038/srep44790; https://www.nature.com/articles/srep44790.pdf — Figure 1 legend and page 3, mapping. Figures 2 and 3, heterologous assays | supports | The study identifies madC in strain A905. It distinguishes protein associations and heterologous complementation from the native phenotype. |
| proteinsearch | source:uniprot:phycomyces-phototropism-protein-search; https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Phycomyces+blakesleeanus%22%29+AND+%28madA+OR+madB+OR+madC+OR+%22white+collar%22+OR+%22GTPase+activating%22%29&amp;format=json&amp;size=100 — Reference strain and prior Mad protein comparisons | supports | The earlier registry check distinguishes reference entries from the L51 background. The current comparison covers entries, versions and taxon identity. |
| sanz2009pdf | doi:10.1073/pnas.0900879106; https://idus.us.es/server/api/core/bitstreams/c3ed1c65-c326-46e0-9ba7-6463b2f4e6a6/content — Results and figures for madB and the light response | supports | Genetic evidence supports a role in bending. Association and transcript observations have distinct assay contexts. |
| idnurm2006pdf | doi:10.1073/pnas.0600633103; https://idus.us.es/bitstreams/ac948719-e5ab-4177-9146-e04c0ad98201/download — Abstract, Figure 1 and page 3 | supports | The white-light comparison supports positive phototropism. Two of the parental madA strains from the 1994 study are explicitly identified. |
| polaino2017si | source:supplement:srep44790-MOESM58; https://static-content.springer.com/esm/art%3A10.1038%2Fsrep44790/MediaObjects/41598_2017_BFsrep44790_MOESM58_ESM.pdf — Page 5, Table S1 | supports | The strain table gives A905 the historical madC406 designation. Figure 1 groups strains by sequence. |
| rasloci | source:uniprot:phycomyces-madc-ras-loci-search; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A763407%29+AND+%28gene%3APHYBLDRAFT_200804+OR+gene%3APHYBLDRAFT_188551+OR+gene%3APHYBLDRAFT_177348%29&amp;format=json&amp;size=100 — NRRL 1555 loci for RasA and RasB | supports | The reference sequences identify the two partners in the association assays. Their presence alone leaves their role in directional growth open. |
| shakya2014web | source:web:ptrop-shakya2014-publisher-pdf-extraction; https://journals.asm.org/doi/pdf/10.1128/ec.00203-13 — Preserved publisher text, Materials and Methods, Strains and growth conditions | supports | The text supports NRRL 1555 as a natural isolate. The original file was unavailable for that reading. |
| madadepositions | source:insdc:phycomyces2006depositions; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=DQ229145%2CDQ229146&amp;rettype=gb&amp;retmode=text — DQ229145 and DQ229146 records | supports | The earlier comparison places MadA in DQ229146, resolving the reversed publication footnote. |
| madbmadcdepositions | source:insdc:phycomyces-madb-madc-depositions; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=FM178799%2CKY522796&amp;rettype=gb&amp;retmode=text — Deposited MadB and MadC translations | supports | The prior review found sequence agreement with the selected reference proteins. That comparison cannot establish the identity of every experimental stock. |
| uvpub | doi:10.1007/bf00326304; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7954896&amp;retmode=xml — PMID 7954896, abstract | supports | The abstract assigns A896 through A898 to madA and A905 to madC. The primary PDF provides the table values. |
| turnpub | doi:10.1007/s004250050321; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=11536872&amp;retmode=xml — PMID 11536872, abstract | supports | Sporangiophores curve in opposite directions under the reported far-ultraviolet and blue stimuli. Combined signals can change the response. |
| spectrum | doi:10.1111/j.1751-1097.1996.tb05674.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8628761&amp;retmode=xml — PMID 8628761, abstract | supports | The madB comparison belongs to the same response class as madA and madC. The abstract reports spectral sensitivity at the class level. |
| uvpdf | doi:10.1007/bf00326304; https://link.springer.com/content/pdf/10.1007/BF00326304.pdf — Pages 49–53. Tables 1–3 and Figure 1 | supports | The signs of the two phototropic angles are in the column headings. Strains with madA, madB and madC defects bend less than NRRL 1555 in the negative-response comparison. The two printed A865 allele numbers disagree. |
| balpub | doi:10.1104/pp.91.4.1586; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16667221&amp;retmode=xml — PMID 16667221, abstract | supports | Positive responses and compensation show why the spectral region alone cannot determine the sign of curvature. |
| earlier | reviews/structured/20261212T223527Z-phototropism-fungal-mad-proteins/review.yaml; Prior full record review | supports | The earlier review separates the native positive response, heterologous observations and protein mapping evidence. |
| go | Gene Ontology; Active labels, synonyms and ancestry of GO:0009638 | supports | The term covers either direction and has a blue-light parent. The phototaxis term covers locomotion. |
| envo | Environment Ontology; Active ultraviolet radiation labels and synonyms | supports | The radiation term lacks the direction and specific spectral scope of this comparison. |

## Limits And Additional Notes

- The direction depends on intensity, spectrum and competing light cues. The 1994 source reports a near-ultraviolet component.
- A865 is consistently assigned to madB. Tables 1 and 2 give different allele numbers. The graph leaves the allele open.
- Three abstract-only comparisons inform scope and direction. The group comparison cannot authenticate an individual strain or identify the far-ultraviolet sensor.
- The protein references represent the wild-type background. The older evidence leaves some historical stocks, the Sanz supplement and selected raw datasets unverified.
- Yeast association and complementation, recombinant copurification and mycelial transcription leave a native route to asymmetric growth unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T023259Z-phototropism-growth-away-from-light
kind: record
repository: culturebotai/TraitMech
title: Growth toward and away from light in Phycomyces
started_at: '2026-12-20T01:22:34Z'
finished_at: '2026-12-20T02:32:59Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the primary tables and the earlier protein
    evidence in this self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The shared Mad contributions extend to the reported growth away from far-ultraviolet
  light. Wavelength alone cannot predict the direction of growth. The identity of
  the sensor for this response and the A865 allele remain open.
source:
  git_revision: 6daaba6e49b8e7f0a3be9501f695ffaa86262779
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
    sha256: cb1824db696e02f9973d50efc8d0a3ff05778b6a38d8362811d35db084742ddc
    role: context
  - path: app/dashboard/priority.json
    sha256: 461346d2b95caaaf567980040f67fef6adb7f7e0fc001aa10b3dd5d8e8547743
    role: context
  - path: app/discussions/data.js
    sha256: 0963eada296a8fcccfebe918989399b1dfdfab71af18f4cb7ce3b960a7333137
    role: context
  - path: data/traits/physiology/phototropism.yaml
    sha256: 86c5566fee2e948a98d66d206252efd8d2c154cc6e8808adca68837ae06fcc20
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
  - path: history/records/phototropism/2026-10-04T144142Z-codex-dc2bbc.yaml
    sha256: 3a2e5dbe5222ac7156377284f6b38ca489170e24f2247adae4b3938a4de4a560
    role: context
  - path: history/records/phototropism/2026-12-12T221331Z-codex-7c68cc.yaml
    sha256: dce9c56c0ad7c18aae5793dbf4e3a1606600ada2682aa7ec9efd2f11d151c3e1
    role: context
  - path: history/records/phototropism/2026-12-20T012434Z-codex-40e32d.yaml
    sha256: 40ef9f29b3a174649d6458392293aa61ccf136a88e54f454a0742082a3d1f700
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 69f58a0d8a4fc9b76800824713a25437c255175929432dc4cd97e24d3bcd432a
    role: context
  - path: pages/category/physiology.html
    sha256: 324ce35bea5b6c4a36b6b109b684fbec3fb690b8f7688071c89e50adea02eb99
    role: context
  - path: pages/data/traits.json
    sha256: 6e1786cd37499fdf0512357e9cd953daa6097e85cb8902fba5e95031b66e34a4
    role: context
  - path: pages/traits/physiology/phototropism.html
    sha256: 71a34ba9a5ce6e3065341044382123c065f686f79076ba097b2d1f9dfe43eb9a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 77d5813fb2edf42bfc041f063a07768a4e776930e34bba689907ad6077e48c0c
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 70ede9c46cca66e5b60b7062218e0944647d24aa6c8722bf4b0536026bdbe857
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 328613f6f9dd3924f266c18ec777498283361df0a1969156b1197a161e72c887
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 80731d458906b3ba7eb72ec1007129f00480da7701282a0cb4b33a3dcefab8b9
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 965600af776dfa50efd660507215f14f19d4e8104e8a178b7ca82d75c3c768a3
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fed17dd2d9a70ec39dc2cb008fb8994bfc4b90b09995c9f3393034436f29777f
    role: context
  - path: research/phototropism-causal-research-2026-12-12.md
    sha256: 677d5a8acf9bb367cd74326b59232d818eb3063ca6ff4fd207e38aa7a794c746
    role: context
  - path: research/phototropism-causal-research-2026-12-20.md
    sha256: dc088c4b6657d843c69519ef2b89c014eeefdc55dd0490d9ab422c47fbcffb35
    role: context
  - path: research/phototropism-causal-sources-2026-12-12.json
    sha256: 3b4284e86b96ed30737f7a249336b4097af2283309e615da106ba6ed0c0c770a
    role: context
  - path: research/phototropism-causal-sources-2026-12-20.json
    sha256: 76860ab0e3f8e2dd9310189dda1c0730d0e3791ad57d403631ceaa49cfc76f93
    role: context
  - path: reviews/structured/20261212T223527Z-phototropism-fungal-mad-proteins/review.yaml
    sha256: 0b05b71877148ac7c468c08707cffbf9adf200a6d085e77e54ff681d4ed11282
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
  path: data/traits/physiology/phototropism.yaml
  target_id: traitmech:000598
  label: phototropism
  ownership_note: Distinguish fungal growth away from light from the positive response
    and general elongation. Verify individual strain designations and locus assignments.
scope:
  description: Review the two directions of fungal phototropism, all seventeen relationships
    and the five retained protein examples.
  selection: The earlier mechanism described growth toward light. A strain comparison
    and a separate study of response direction support a second branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000598
  exclusions:
  - target: Identity of a far-ultraviolet receptor and inference of a native path
      to asymmetric growth
    reason: Curvature and complementation data establish genetic contributions without
      resolving those molecular steps.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000598
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All 30 excerpts matched their cited locations in archived PDF text, indexed
    abstracts or a preserved web extraction. The five printed pages of the 1994 article
    were compared with extracted text.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/verify_madresponse_sources_v248.py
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
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/check_lightturn_candidates_v257.py
    lightturn check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: All 13 nodes and 17 relationships match the rendered graph. The five added
    predicate uses account for the exactness changes. The protein reports are unchanged.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/verify_lightturn_products_v257.py
    lightturn v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/inspect_lightturn_final_v1.py
    lightturn v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Seventeen excerpts matched Europe PMC abstracts. Each of the other thirteen
    was located in the preserved article text.
  target_ids:
  - traitmech:000598
  command: just verify-snippets --record .temp/causal-20261210/madresponse-record-draft.yaml
    --out .temp/causal-20261210/madresponse-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: The five entries matched the expected taxa, entry versions and sequence
    versions.
  target_ids:
  - traitmech:000598
  command: just audit-uniprot --traits-dir .temp/causal-20261210/lightturn-joint-pilot248-candidates
    --out .temp/causal-20261210/madresponse-canary-uniprot.tsv --accession A0A167JAR0,A0A167PTN4,A0A167JXY3,A0A162WM86,A0A163E1H2
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: polaino2017pdf
  kind: primary_source
  reference: doi:10.1038/srep44790
  locator: https://www.nature.com/articles/srep44790.pdf — Figure 1 legend and page
    3, mapping. Figures 2 and 3, heterologous assays
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The study identifies madC in strain A905. It distinguishes protein associations
    and heterologous complementation from the native phenotype.
  snapshot_sha256: 8d32e083abd0060fb002a7b0f38330510775afaeb008a5fed646c4741af15c90
- evidence_id: proteinsearch
  kind: database
  reference: source:uniprot:phycomyces-phototropism-protein-search
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Phycomyces+blakesleeanus%22%29+AND+%28madA+OR+madB+OR+madC+OR+%22white+collar%22+OR+%22GTPase+activating%22%29&format=json&size=100
    — Reference strain and prior Mad protein comparisons
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The earlier registry check distinguishes reference entries from the L51
    background. The current comparison covers entries, versions and taxon identity.
  snapshot_sha256: edb4419e384886cf3f6f8c9d04f8c164346b8d3c47ac38c3afa3c3b3b706c0b8
- evidence_id: sanz2009pdf
  kind: primary_source
  reference: doi:10.1073/pnas.0900879106
  locator: https://idus.us.es/server/api/core/bitstreams/c3ed1c65-c326-46e0-9ba7-6463b2f4e6a6/content
    — Results and figures for madB and the light response
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: Genetic evidence supports a role in bending. Association and transcript
    observations have distinct assay contexts.
  snapshot_sha256: 06705fa1e700cedb6a4b61e9a0c7f16d420bb51a4fd1d30f5476e4a21d5d796a
- evidence_id: idnurm2006pdf
  kind: primary_source
  reference: doi:10.1073/pnas.0600633103
  locator: https://idus.us.es/bitstreams/ac948719-e5ab-4177-9146-e04c0ad98201/download
    — Abstract, Figure 1 and page 3
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The white-light comparison supports positive phototropism. Two of the parental
    madA strains from the 1994 study are explicitly identified.
  snapshot_sha256: 403a13f3ed6cdec8a42865dbfa3b7b68ac9f0dab73a61352885a9cbb406f3e0b
- evidence_id: polaino2017si
  kind: primary_source
  reference: source:supplement:srep44790-MOESM58
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fsrep44790/MediaObjects/41598_2017_BFsrep44790_MOESM58_ESM.pdf
    — Page 5, Table S1
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The strain table gives A905 the historical madC406 designation. Figure
    1 groups strains by sequence.
  snapshot_sha256: 6e0779f488201cbd1ac6b3c0b1638d57ac02e70b682589d350a30916719d5182
- evidence_id: rasloci
  kind: database
  reference: source:uniprot:phycomyces-madc-ras-loci-search
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A763407%29+AND+%28gene%3APHYBLDRAFT_200804+OR+gene%3APHYBLDRAFT_188551+OR+gene%3APHYBLDRAFT_177348%29&format=json&size=100
    — NRRL 1555 loci for RasA and RasB
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The reference sequences identify the two partners in the association assays.
    Their presence alone leaves their role in directional growth open.
  snapshot_sha256: 6a15915d063d6a229a0d00bd47ee19c4f77ece4c9899bf2f269137e2425154c1
- evidence_id: shakya2014web
  kind: primary_source
  reference: source:web:ptrop-shakya2014-publisher-pdf-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/ec.00203-13 — Preserved publisher
    text, Materials and Methods, Strains and growth conditions
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The text supports NRRL 1555 as a natural isolate. The original file was
    unavailable for that reading.
  snapshot_sha256: 9ad4550bbd89c08605f0833088ed29c4e168244489538f146f7b7443e97fbeb7
- evidence_id: madadepositions
  kind: database
  reference: source:insdc:phycomyces2006depositions
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=DQ229145%2CDQ229146&rettype=gb&retmode=text
    — DQ229145 and DQ229146 records
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The earlier comparison places MadA in DQ229146, resolving the reversed
    publication footnote.
  snapshot_sha256: 15a9f225cbe3d23497ed38bf68348592b1df271bb7e00bb940be56975913ec44
- evidence_id: madbmadcdepositions
  kind: database
  reference: source:insdc:phycomyces-madb-madc-depositions
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=FM178799%2CKY522796&rettype=gb&retmode=text
    — Deposited MadB and MadC translations
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The prior review found sequence agreement with the selected reference proteins.
    That comparison cannot establish the identity of every experimental stock.
  snapshot_sha256: 1d380466ee6da38aa958143b72b870c54a01740b37fd64860f353dee38909561
- evidence_id: uvpub
  kind: primary_source
  reference: doi:10.1007/bf00326304
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7954896&retmode=xml
    — PMID 7954896, abstract
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The abstract assigns A896 through A898 to madA and A905 to madC. The primary
    PDF provides the table values.
  snapshot_sha256: 46eaf76cd561b1e03dc94e8b26fa52b116ffae3fe761d9ed14ffbe6cf1f11ce9
- evidence_id: turnpub
  kind: primary_source
  reference: doi:10.1007/s004250050321
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11536872&retmode=xml
    — PMID 11536872, abstract
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: Sporangiophores curve in opposite directions under the reported far-ultraviolet
    and blue stimuli. Combined signals can change the response.
  snapshot_sha256: 964b1acacb0b5fd2b737118803edb052175274b6bc3761aa3dcee4f514f5f6be
- evidence_id: spectrum
  kind: primary_source
  reference: doi:10.1111/j.1751-1097.1996.tb05674.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8628761&retmode=xml
    — PMID 8628761, abstract
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The madB comparison belongs to the same response class as madA and madC.
    The abstract reports spectral sensitivity at the class level.
  snapshot_sha256: 36df94c9f36967c061c6499f6b1c54d7727b4118e85a0bc4d914838d87d2b3bd
- evidence_id: uvpdf
  kind: primary_source
  reference: doi:10.1007/bf00326304
  locator: https://link.springer.com/content/pdf/10.1007/BF00326304.pdf — Pages 49–53.
    Tables 1–3 and Figure 1
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The signs of the two phototropic angles are in the column headings. Strains
    with madA, madB and madC defects bend less than NRRL 1555 in the negative-response
    comparison. The two printed A865 allele numbers disagree.
  snapshot_sha256: 0b471735a3383e2fc202cb668292318ca0cfb9a09f8e05c5b71350f50180c087
- evidence_id: balpub
  kind: primary_source
  reference: doi:10.1104/pp.91.4.1586
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16667221&retmode=xml
    — PMID 16667221, abstract
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: Positive responses and compensation show why the spectral region alone
    cannot determine the sign of curvature.
  snapshot_sha256: e425469f0b2222b4b3d46eec845283471f14b24066326da9f6523d657ad50fe3
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261212T223527Z-phototropism-fungal-mad-proteins/review.yaml
  locator: Prior full record review
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The earlier review separates the native positive response, heterologous
    observations and protein mapping evidence.
  snapshot_sha256: 0b05b71877148ac7c468c08707cffbf9adf200a6d085e77e54ff681d4ed11282
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: Active labels, synonyms and ancestry of GO:0009638
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The term covers either direction and has a blue-light parent. The phototaxis
    term covers locomotion.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: envo
  kind: authority
  reference: Environment Ontology
  locator: Active ultraviolet radiation labels and synonyms
  accessed_at: '2026-12-20T01:22:34Z'
  support: supports
  summary: The radiation term lacks the direction and specific spectral scope of this
    comparison.
  snapshot_sha256: 7f5a6580d1b59166da07a54f9aa907a76f86079b7082e089192f04df91fd7d5b
assessments:
- assessment_id: identity
  area: identity
  topic: Directional growth
  outcome: supported
  summary: The sporangiophore curves toward or away from a source. Both outcomes meet
    the existing definition. The canonical example remains the natural reference strain.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - turnpub
  - uvpdf
  - shakya2014web
- assessment_id: direction
  area: graph
  topic: When does the negative response apply?
  outcome: supported
  summary: The two reference angles have opposite signs by their column headings.
    Weak light can elicit the opposite curvature. The new light edge applies only
    where growth was directed away.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - uvpdf
  - turnpub
  - balpub
- assessment_id: proteins
  area: graph
  topic: Which proteins contribute to bending?
  outcome: supported
  summary: The original angle and comparison data support contributions of MadA, MadB
    and MadC. The earlier graph retains the associations, complementation and transcript
    results in their original contexts. The sensory step remains open.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - uvpdf
  - uvpub
  - spectrum
  - idnurm2006pdf
  - sanz2009pdf
  - polaino2017pdf
  - earlier
- assessment_id: strains
  area: evidence
  topic: Do the strain designations agree?
  outcome: supported
  summary: The first table gives the parents and derivatives for madA. Both madC studies
    identify A905. A865 has two different allele numbers on the printed pages. Only
    its gene designation is carried forward.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - uvpdf
  - uvpub
  - polaino2017si
  - idnurm2006pdf
  - polaino2017pdf
- assessment_id: references
  area: grounding
  topic: Do the five examples retain their scope?
  outcome: supported
  summary: The same five entries represent the reference strain. Deposition and protein
    matches do not resolve the A865 inconsistency or establish the native role of
    a Ras protein in this response.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - proteinsearch
  - rasloci
  - madadepositions
  - madbmadcdepositions
  - earlier
- assessment_id: labels
  area: grounding
  topic: Do the new labels have exact ontology terms?
  outcome: supported
  summary: The search returned broader radiation and tropism classes and a distinct
    locomotion term. Neither new node has a verified exact match.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - go
  - envo
- assessment_id: sources
  area: provenance
  topic: What was inspected?
  outcome: supported
  summary: The 1994 abstract and publisher PDF describe one article. The 1989, 1996
    and 1998 comparisons rely on indexed abstracts. The preserved web extraction concerns
    the strain history.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - uvpdf
  - uvpub
  - spectrum
  - balpub
  - turnpub
  - shakya2014web
findings: []
actions: []
links:
- research/phototropism-causal-sources-2026-12-20.json
- research/phototropism-causal-research-2026-12-20.md
- history/records/phototropism/2026-12-20T012434Z-codex-40e32d.yaml
- research/phototropism-causal-sources-2026-12-12.json
- reviews/structured/20261212T223527Z-phototropism-fungal-mad-proteins/review.yaml
limitations:
- The direction depends on intensity, spectrum and competing light cues. The 1994
  source reports a near-ultraviolet component.
- A865 is consistently assigned to madB. Tables 1 and 2 give different allele numbers.
  The graph leaves the allele open.
- Three abstract-only comparisons inform scope and direction. The group comparison
  cannot authenticate an individual strain or identify the far-ultraviolet sensor.
- The protein references represent the wild-type background. The older evidence leaves
  some historical stocks, the Sanz supplement and selected raw datasets unverified.
- Yeast association and complementation, recombinant copurification and mycelial transcription
  leave a native route to asymmetric growth unresolved.
tags:
- microbiology
- fungi
- phototropism
```
