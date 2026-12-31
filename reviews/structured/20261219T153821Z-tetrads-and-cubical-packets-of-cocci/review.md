# How a tetrad can be part of a cubical packet

- Review: 20261219T153821Z-tetrads-and-cubical-packets-of-cocci
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T05:53:24Z
- Finished UTC: 2026-12-19T15:38:21Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

This review covers the shape of a group of cocci and evidence that division can continue before the cells separate.

## Scope And Provenance

The spatial pattern of cocci, microscopy observations, division geometry, taxon example, evidence, history and rendered pages.

Selection: This review covers the definition and each edge of the current graph for this cell arrangement.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5e40b734b15f61a387e89e05b1c497aa7e85ff93.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000120 | data/traits/morphology/sarcina_arrangement.yaml | maintained | sarcina arrangement |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000120 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000120 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000120 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000120 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000120 | The source check verified the ontology, 7 retained files and 11 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000120 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | traitmech:000120 | 5 absent from abstracts, 6 verified in abstracts. Six passages matched indexed abstracts. Five further passages matched the archived articles on Kytococcus and Kocuria, including the descriptions of tetrads and cubical packets. |

## Scientific And Domain Assessments

### Distinguish the shape of a group from that of one cell

identity: supported. Targets: traitmech:000120.

The single cell can be rounded while the packet is cubical. The local arrangement identifier remains appropriate. The replacement for the obsolete METPO arrangement labels concerns flagella.

### Check how tetrads and packets are related

graph: supported. Targets: traitmech:000120.

In S. ureae a group of four appears during division. The Kytococcus description shows that tetrads can also be parts of larger cubical packets. One tetrad alone cannot establish a count of eight.

### Check the count in the canonical example

grounding: supported. Targets: traitmech:000120.

The older abstract describes S. ventriculi as having tetrads and a cuboid appearance. The microscopy report on S. ureae explicitly counts eight cells and describes their separation. Both species names were checked against NCBI Taxonomy.

### Assess the connection between division and separation

graph: supported. Targets: traitmech:000120.

When separation was incomplete, the next divisions could leave eight cells together. The shape review concerns individual cells. A separate study of another organism cannot explain the timing of separation in S. ureae.

### Source coverage and record history

provenance: supported. Targets: traitmech:000120.

The 11 passages used in this assessment matched the original sources. The manifest covers the pinned ontology and 7 external files. External file counts are 7 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1139/m80-036; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7407705&amp;retmode=xml — Abstract, division geometry, secondary septa and time of separation | supports | Thin sections and freeze-etching revealed division in two or three perpendicular planes. The authors distinguished the four-cell stage from the later packet of eight. The cells often remained together through the eight-cell stage. |
| source-2 | doi:10.7759/cureus.731; https://pmc-oa-opendata.s3.amazonaws.com/PMC5017880.1/PMC5017880.1.xml — Body paragraph 1, indexed from zero, first sentence and Body paragraphs 4 and 5, including Figure 2 caption | supports | The Kocuria review distinguishes pairs, short chains, tetrads, cubical packets of eight and irregular clusters. The authors distinguish irregular groups from tetrads when describing the appearance of these cocci. |
| source-3 | doi:10.4056/sigs.761; https://pmc-oa-opendata.s3.amazonaws.com/PMC3035214.1/PMC3035214.1.xml — Body paragraph 3, indexed from zero, first sentence and reference to Figure 2 | supports | The type strain account describes rounded cells in tetrads. It also recognizes that the tetrads can form part of a cubical packet. |
| source-4 | doi:10.5858/arpa.2016-0028-rs; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=27922772&amp;retmode=xml — Abstract, listed microscopy features | supports | The review describes S. ventriculi in terms of a cuboid appearance, a tetrad arrangement and the appearance of packets under the microscope. |
| source-5 | source:ncbi:taxonomy-cocci-packets-clusters-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1571,1267,1280&amp;retmode=xml — Taxon 1267, 1571, ScientificName and Rank | context_only | NCBI Taxonomy places Sarcina ventriculi (1267) and Sporosarcina ureae (1571, canonical example) at species rank. |
| source-6 | doi:10.1111/j.1574-6976.2007.00098.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18266741&amp;retmode=xml — Abstract, contrast between round and ovoid cells | context_only | This review distinguishes round individual cells from ovoid cells within the organisms called cocci. |
| source-7 | doi:10.1038/ncomms4842; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24804636&amp;retmode=xml — Abstract, opening two sentences | context_only | The authors address daughter-cell separation in another species. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000668 | supports | METPO:1000668 describes the shape of one cell. The local record describes the three-dimensional packet formed by several cocci. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0001667, PATO:0001872, PATO:0002434 | supports | The terms distinguish perpendicular planes, attachment between cells and the cuboid form of a packet. They describe different features of the group. |
| release-go | GO releases/2026-07-26; go.obo — GO:0000935, GO:0051301, GO:0098609 | supports | The release separates cell division from a division site or a septum. The cited observations establish what happens to the cells in a group. |

## Limits And Additional Notes

- A view of four cells cannot distinguish a tetrad alone from part of a larger packet.
- The S. ureae observations do not imply that separation always waits for the eight-cell stage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T153821Z-tetrads-and-cubical-packets-of-cocci
kind: record
repository: culturebotai/TraitMech
title: How a tetrad can be part of a cubical packet
started_at: '2026-12-18T05:53:24Z'
finished_at: '2026-12-19T15:38:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: This review covers the shape of a group of cocci and evidence that division
  can continue before the cells separate.
source:
  git_revision: 5e40b734b15f61a387e89e05b1c497aa7e85ff93
  state: git_commit
  inputs:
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: 3094afe2ca9a60116a4ed59e06b2652ede876f817318fc19eb6bf46282e21101
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/sarcina_arrangement.yaml
    sha256: 2a095982cd3009413c6b8e614e292ab52b989df616777a4c86d3169718fe7bbe
    role: target
  - path: data/traits/morphology/staphylococcus_arrangement.yaml
    sha256: ec0cf89baa1b59fccca5d0999756e959a6c9f8ea56c8c13e16f62f470d0be812
    role: context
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
  - path: history/records/sarcina_arrangement/2026-12-19T141242Z-codex-630063.yaml
    sha256: c627617e4220911741f930f889b669f1539b148b3b24fd9eb585b797408c6419
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: c69bead4133547fe4d359e8d98cdb8de980038f727c29eef512639a1ebf11988
    role: context
  - path: pages/category/physiology.html
    sha256: 9153cffab04ef4a26b43304264cfeee927f112b3d5fb714cbda9008abe82ea30
    role: context
  - path: pages/data/traits.json
    sha256: 0e86f6d21980152d784c22cb6e8b1222d99778a14f27ed022f83a42c129640ee
    role: context
  - path: pages/traits/morphology/sarcina_arrangement.html
    sha256: 0f7ca48e55319c6c4955a97c45771eda0e9fdf755cc7b0433120f709db8da152
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5731b0ccf0069378aa67c2d87107d32d4b3c2f640658b7f062ffb1ac667c1fdc
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be2dffd4421fb2702338733aea2fe3f862d0f3dc55ea1fa6da056f08a8702e6f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 70fdbf24072fe0a118c027295e10512252655bbdaf212520525543166e26cc7e
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/sarcina_arrangement-causal-research-2026-12-19.md
    sha256: 896f19bca5ef220ce6b23dcd326429c4a89a92867e6f9cbb6a4b4edb6ab42875
    role: context
  - path: research/sarcina_arrangement-causal-sources-2026-12-19.json
    sha256: 1d9789c05859b6246f0cf402750c23c13300fa5968ded5522a1d466e96b9f907
    role: context
  - path: research/sulfur-parent-causal-sources-2026-12-11.json
    sha256: a7c72c686b24d4032b0fe54381762264f3a8fb3039ed2056eb97e3a883de67d9
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/diplococcus_shaped-deep-research-falcon.md
    sha256: 3a779e39e0c81d6b7ff9c4dfcdfbc28efa829aa0e955450ed3e2db99a3eae8f0
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/ring_shaped-deep-research-falcon.md
    sha256: d6992ba0cb7c6f64b00590861f14e80e64871d09f99b8e868041f47744589055
    role: context
  - path: research/traits/morphology/sarcina_arrangement-deep-research-falcon.md
    sha256: 256871716702086ff57deeb8bd891de0190dc30e1a096e8136a9522fe925b7dd
    role: context
  - path: research/traits/morphology/staphylococcus_arrangement-deep-research-falcon.md
    sha256: 83d2d64b73f406681ef309cc7f24f0c5e8de474d000eb598efd77df90c4e3731
    role: context
  - path: research/traits/morphology/streptococcus_arrangement-deep-research-falcon.md
    sha256: 0be8f40f51ee6c200b28c5998634afd46b4d0003826aba9982f621ea2edea5c2
    role: context
  - path: research/traits/morphology/tetrad_arrangement-deep-research-falcon.md
    sha256: d323c5c3b809407b58058e887119a8a47f4231f3ad0a7899effbab8032810004
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_rosette_cell_arrangement_trait.py
    sha256: a673c90b5f150afa1a0cbcd63a0b3a408a2863f2e8f57e8923d314736d777abf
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
- kind: maintained
  path: data/traits/morphology/sarcina_arrangement.yaml
  target_id: traitmech:000120
  label: sarcina arrangement
  ownership_note: Separate the geometry of a cubical packet from the number of cells
    visible in one view. Check division planes and incomplete separation against microscopy
    of Sporosarcina ureae.
scope:
  description: The spatial pattern of cocci, microscopy observations, division geometry,
    taxon example, evidence, history and rendered pages.
  selection: This review covers the definition and each edge of the current graph
    for this cell arrangement.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000120
  exclusions:
  - target: Division planes inferred solely from one image
    reason: Only the observed sequence in S. ureae is assessed. Appearance alone does
      not establish how other species form similar groups.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000120
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000120
  command: uv run --offline python .temp/causal-20261210/inspect_cocgeometry_final_v1.py
    cocgeometry v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000120
  command: uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify cocgeometry v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 7 retained files and 11 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000120
  command: uv run --offline python .temp/causal-20261210/verify_cocgeometry_morphology_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000120
  command: uv run --offline python .temp/causal-20261210/check_cocgeometry_candidates_v1.py
    cocgeometry check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 5 absent from abstracts, 6 verified in abstracts. Six passages matched
    indexed abstracts. Five further passages matched the archived articles on Kytococcus
    and Kocuria, including the descriptions of tetrads and cubical packets.
  target_ids:
  - traitmech:000120
  command: just verify-snippets --record .temp/causal-20261210/cocpack-record-draft.yaml
    --out .temp/causal-20261210/cocpack-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1139/m80-036
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7407705&retmode=xml
    — Abstract, division geometry, secondary septa and time of separation
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: supports
  summary: Thin sections and freeze-etching revealed division in two or three perpendicular
    planes. The authors distinguished the four-cell stage from the later packet of
    eight. The cells often remained together through the eight-cell stage.
  snapshot_sha256: 78e25762e8f0583788d849f0f9234a7e68dfa94c8363ecac808c4154bdf4dedf
- evidence_id: source-2
  kind: authority
  reference: doi:10.7759/cureus.731
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5017880.1/PMC5017880.1.xml
    — Body paragraph 1, indexed from zero, first sentence and Body paragraphs 4 and
    5, including Figure 2 caption
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: supports
  summary: The Kocuria review distinguishes pairs, short chains, tetrads, cubical
    packets of eight and irregular clusters. The authors distinguish irregular groups
    from tetrads when describing the appearance of these cocci.
  snapshot_sha256: 9586043fe6151eb600aa1b3b4a1ae9d485ef25b18c49ed99168bbb43ea2da75b
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.4056/sigs.761
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3035214.1/PMC3035214.1.xml
    — Body paragraph 3, indexed from zero, first sentence and reference to Figure
    2
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: supports
  summary: The type strain account describes rounded cells in tetrads. It also recognizes
    that the tetrads can form part of a cubical packet.
  snapshot_sha256: d0ecd57115afccf04efacb60f379e64297d8a3b877fc97ca0bd0e553e6018076
- evidence_id: source-4
  kind: authority
  reference: doi:10.5858/arpa.2016-0028-rs
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=27922772&retmode=xml
    — Abstract, listed microscopy features
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: supports
  summary: The review describes S. ventriculi in terms of a cuboid appearance, a tetrad
    arrangement and the appearance of packets under the microscope.
  snapshot_sha256: 87375aac6ce1dcdc74465db13c1c4bc33412092f5920a35459c312bd6731cbbb
- evidence_id: source-5
  kind: database
  reference: source:ncbi:taxonomy-cocci-packets-clusters-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1571,1267,1280&retmode=xml
    — Taxon 1267, 1571, ScientificName and Rank
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: context_only
  summary: NCBI Taxonomy places Sarcina ventriculi (1267) and Sporosarcina ureae (1571,
    canonical example) at species rank.
  snapshot_sha256: e0ec338ea7a686b0aa5604e0a946f584318d2a56d9f6a33b4a8ac09c1133e21d
- evidence_id: source-6
  kind: authority
  reference: doi:10.1111/j.1574-6976.2007.00098.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18266741&retmode=xml
    — Abstract, contrast between round and ovoid cells
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: context_only
  summary: This review distinguishes round individual cells from ovoid cells within
    the organisms called cocci.
  snapshot_sha256: 54075945a5fba77a6c0a4d90f2c8c1d373d89273ec4905e711b2b0a1ecc18251
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1038/ncomms4842
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24804636&retmode=xml
    — Abstract, opening two sentences
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: context_only
  summary: The authors address daughter-cell separation in another species.
  snapshot_sha256: 9cb98fc75d4bf6da88b4808ffcf5251a1ce55fb3dbff50f398ffe6836de1e9c3
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000668
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: supports
  summary: METPO:1000668 describes the shape of one cell. The local record describes
    the three-dimensional packet formed by several cocci.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0001667, PATO:0001872, PATO:0002434
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: supports
  summary: The terms distinguish perpendicular planes, attachment between cells and
    the cuboid form of a packet. They describe different features of the group.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0000935, GO:0051301, GO:0098609
  accessed_at: '2026-12-19T14:11:24.014064Z'
  support: supports
  summary: The release separates cell division from a division site or a septum. The
    cited observations establish what happens to the cells in a group.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: packet
  area: identity
  topic: Distinguish the shape of a group from that of one cell
  outcome: supported
  summary: The single cell can be rounded while the packet is cubical. The local arrangement
    identifier remains appropriate. The replacement for the obsolete METPO arrangement
    labels concerns flagella.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - release-metpo
  - release-pato
  - source-2
  - source-3
- assessment_id: four
  area: graph
  topic: Check how tetrads and packets are related
  outcome: supported
  summary: In S. ureae a group of four appears during division. The Kytococcus description
    shows that tetrads can also be parts of larger cubical packets. One tetrad alone
    cannot establish a count of eight.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - source-1
  - source-3
  - release-metpo
- assessment_id: eight
  area: grounding
  topic: Check the count in the canonical example
  outcome: supported
  summary: The older abstract describes S. ventriculi as having tetrads and a cuboid
    appearance. The microscopy report on S. ureae explicitly counts eight cells and
    describes their separation. Both species names were checked against NCBI Taxonomy.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - source-4
  - source-1
  - source-5
  - release-metpo
- assessment_id: separation
  area: graph
  topic: Assess the connection between division and separation
  outcome: supported
  summary: When separation was incomplete, the next divisions could leave eight cells
    together. The shape review concerns individual cells. A separate study of another
    organism cannot explain the timing of separation in S. ureae.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - source-1
  - release-go
  - source-6
  - source-7
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: The 11 passages used in this assessment matched the original sources. The
    manifest covers the pinned ontology and 7 external files. External file counts
    are 7 awaiting receipt verification. Each record has its own event history and
    a linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - release-metpo
  - release-pato
  - release-go
findings: []
actions: []
links:
- research/sarcina_arrangement-causal-sources-2026-12-19.json
- research/sarcina_arrangement-causal-research-2026-12-19.md
- history/records/sarcina_arrangement/2026-12-19T141242Z-codex-630063.yaml
limitations:
- A view of four cells cannot distinguish a tetrad alone from part of a larger packet.
- The S. ureae observations do not imply that separation always waits for the eight-cell
  stage.
tags:
- microbiology
- microbial-morphology
- sarcina_arrangement
- primary-evidence
```
