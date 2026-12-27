# Does a partly closed feeding cup establish a bite from a living cell?

- Review: 20261227T194306Z-amoeba-bites-and-cup-closure
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T19:32:31Z
- Finished UTC: 2026-12-27T19:43:06Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The free-living amoeba reports distinguish taking pieces from movement of internal particles. The study of cups measures progress of engulfment. It leaves both the state of the donor at separation and the cause of detachment open.

## Scope And Provenance

Check for a cause of removal and uptake of a discrete portion during contact with a living cell in a free-living protist.

Selection: The previous review could not connect viability to fragment removal. A comparison with recent reviews of other modes of feeding addresses the timing of the event.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8779bffcd44482ff55b1ff26c430ddce50f1ea2a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000633 | data/traits/physiology/trogocytosis.yaml | maintained | trogocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000633 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000633 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000633 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000633 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000633 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000633 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000633 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000633 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000633 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000633 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000633 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000633 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000633 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000633 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000633 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000633 | The discussion of trogocytosis distinguishes a partly closed cup from a piece taken from another cell. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000633 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000633 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000633 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000633 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000633 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000633 | All 399 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000633 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000633 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000633 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000633 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000633 | The trial passed. The validator rejected a missing source reference and an invalid support value. |
| source check | passed | True | traitmech:000633 | The five excerpts match the cited texts. The supplement gives 50–80% engulfment. The two columns in the algal study were checked against the separate paragraphs in the XML. |
| rendered | passed | True | traitmech:000633 | The updated discussion and its supporting excerpts appear on the trait page. The example and the other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000633 | All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000633 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000633 | All 122 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000633 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000633 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows were identical. Trogocytosis still lacks a causal graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which cell takes the piece?

consistency: supported. Targets: traitmech:000633.

The review names the feeding organism and the prey. The species identified as prey is the feeding cell in the yeast comparison. Its own engulfment behavior cannot supply the missing event in D. caveatum.

### Was the other cell alive at separation?

evidence: concern. Targets: traitmech:000633.

The two abstracts establish different facts about different species. One describes the cup wall and the other describes feeding on pieces. They do not establish the timing of detachment relative to loss of viability in a single event.

### What does the percentage measure?

evidence: supported. Targets: traitmech:000633.

It measures progress of engulfment in the selected profiles. An intermediate cup and an assay of particle size can both be consistent with subsequent ingestion of a whole particle.

### Can the tail explain detachment?

evidence: concern. Targets: traitmech:000633.

The tail appeared after closure and accompanied movement of an internal phagosome. This timing does not support an earlier cause of fragment removal.

### Could selective retention or escape establish a bite?

consistency: supported. Targets: traitmech:000633.

One study distinguishes passage through a tube from escape after contact. Another describes disposal after whole-cell ingestion. The XML resolves the misleading phrase in the PDF text. Neither case establishes a bite from a living cell.

### Is a causal graph justified for a free-living example?

graph: unknown. Targets: traitmech:000633.

The available evidence does not connect removal of a discrete portion to its physical cause and uptake from the same living cell. The causal question remains open.

## Findings

### living-target: The available primary summaries leave target viability during fragment removal unresolved

major / open / confirmed; issue key: free-living-amoebae-uptake.

The partial feeding account concerns D. caveatum. The intermediate cup and movement after closure concern D. discoideum. Neither resolves how or when a piece separates from a living donor in a free-living amoeba.

## Recommended Actions And Acceptance Checks

### trace-event

Evaluate each species against the original feeding observations before adding a graph for a free-living amoeba.

- Link partial uptake to a living target during the same observed event. Distinguish historical interpretation from what the original images and text establish.
- Verify a cause of separation in that species independently of the appearance of a feeding cup. Check the identity and provenance of any proposed example.
- Verify the feeding and prey roles independently. Distinguish the material removed from the extent of cup closure, post-closure transport and sorting after ingestion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/trogocytosis.yaml; Definition and open discussion of the mechanism | supports | The trait requires direct removal and uptake of a discrete portion of a living cell. The discussion adds five passages on free-living amoebae. The original example and top-level evidence are unchanged. |
| pair | https://pmc-oa-opendata.s3.amazonaws.com/PMC8616307.1/PMC8616307.1.xml; Table 1 and text citing references 3–7 | supports | The review places D. caveatum in the feeding role and D. discoideum in the prey role. The authors describe earlier observations on two other amoebae as feeding on a living cell. |
| pieces | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=4029272&amp;retmode=xml; PMID:4029272, opening of the abstract | supports | Waddell and Vogel describe D. caveatum nibbling other amoebae at least as large as the feeding cell. The primary summary does not say when the other cell lost viability. |
| wall | https://api.crossref.org/works/10.1111/j.1550-7408.1983.tb01416.x; Jeon and Jeon, abstract in the Crossref record | supports | The authors describe the filaments and coat on the side of the cup facing prey in Amoeba proteus and Chaos carolinensis. They identify no force for separating a fragment in the abstract. |
| criterion | https://pmc-oa-opendata.s3.amazonaws.com/PMC10243128.1/pnas.2220825120.sapp.pdf; Körber et al., supplement page 6, actin profiles | supports | The investigators chose cups at 50–80% engulfment to measure actin along the contour. The criterion concerns how far a cup has closed around a yeast particle. |
| movement | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10243128/fullTextXML; Figure 5A caption and Results referring to Movie S5 | supports | The authors report the appearance of a tail after closure. The particle was already in a phagosome during the subsequent movement. |
| beads | https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.xml?md5=4976e7c9eed80c7a9f51928074421e07; Bloomfield et al., Figure 7A–C and discussion | supports | The comparison of particle sizes includes beads and yeast. The mention of trogocytosis in the discussion concerns vertebrate cells. |
| tube | https://pmc-oa-opendata.s3.amazonaws.com/PMC11603288.1/PMC11603288.1.xml; Cooney et al., description of Figure S6 and discussion of prey escape | supports | The authors report deformation of plastids during passage through the peduncle and also describe escapes after contact. The text does not link those observations to one encounter. |
| columns | https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.pdf; Kashiyama et al., PDF page 6, Figure 4 legend | supports | In a linear extraction the last word of a line from the right column precedes the start of the next line from the left column. This joins two separate statements about partial reduction and ingestion. |
| sorting | https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.xml; Kashiyama et al., XML captions for Figures 1 and 4 | supports | Figure 4a specifies when ingestion occurred. The change described as partial in Figure 4d concerns polysaccharide grains. Figure 1 shows intake of a whole cell before expulsion of material. |
| prior | reviews/structured/20261226T093155Z-amoeba-partial-feeding/review.yaml; Open finding on free-living amoebae | context_only | The earlier review distinguished historical interpretations from the primary abstracts on cup structure and feeding in pieces. |

## Limits And Additional Notes

- This review concerns free-living protists. The other systems in the record are outside its scope.
- The two historical primary reports were available as abstracts. The comparison relies on published accounts of microscopy and does not claim a new visual inspection of movies.
- The local text screen included ignored files and nested archives. Text in images, uncached objects, unsupported formats and large archive members remain limitations.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T194306Z-amoeba-bites-and-cup-closure
kind: record
repository: CultureBotAI/TraitMech
title: Does a partly closed feeding cup establish a bite from a living cell?
started_at: '2026-12-27T19:32:31Z'
finished_at: '2026-12-27T19:43:06Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the feeding roles, sample selection and
    timing of movement against the article text and compared two representations of
    the algal study.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The free-living amoeba reports distinguish taking pieces from movement of
  internal particles. The study of cups measures progress of engulfment. It leaves
  both the state of the donor at separation and the cause of detachment open.
scope:
  description: Check for a cause of removal and uptake of a discrete portion during
    contact with a living cell in a free-living protist.
  selection: The previous review could not connect viability to fragment removal.
    A comparison with recent reviews of other modes of feeding addresses the timing
    of the event.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000633
  exclusions:
  - target: Host interactions
    reason: The comparison is limited to feeding by free-living protists.
source:
  git_revision: 8779bffcd44482ff55b1ff26c430ddce50f1ea2a
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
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
  - path: README.md
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: cb09ad288cec8a552b860d3e6c42410b0b2593617adec3ac8dcb49c09d31e42a
    role: context
  - path: app/discussions/data.js
    sha256: 783cb3d5b983c46341ac3e9e89ff66a7dc10f8f1a7d63bf4812a2e8955605c06
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: dashboard/index.html
    sha256: 37f5111af5f19c9d1687ed6451ba73566b20828819a761064feb76a7865ae989
    role: context
  - path: data/traits/physiology/endocytosis.yaml
    sha256: 6a39b1a6b99cb73f43020ff7e56b287d4bd420da87dad57ddd956a46627346a0
    role: context
  - path: data/traits/physiology/macropinocytosis.yaml
    sha256: eb637867d659edc30da9253dbe2a43e62d1c0f90b3dc53931559306cce7c0616
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: d5801516e4b91ee269dc05307207dbdc136d76014ed0bdbdba460fe4a807392d
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: 930e7383840d17107e4da5aade25f77d0f331b122e5517c3e785aa6fc9ca85b1
    role: context
  - path: data/traits/physiology/trogocytosis.yaml
    sha256: 976a10f02a3c1d3b2bcd9870b3539466e370ae3350ad2f5e137c57d4fba3fa8c
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/trogocytosis/2026-10-06T031704Z-codex-65c8f7.yaml
    sha256: cbe4162a395af6c15c58065abc0eea5581fef3d962e187e311646a10f89f8559
    role: context
  - path: history/records/trogocytosis/2026-12-27T193702Z-codex-86392a.yaml
    sha256: a924250a02525648e5b396f90bdd1d9c24d2c33049c20703cef41d231e954a74
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 99ae4b70f14acf41e36849512ba474ae9f5d480e28a433110f92d35f630e7c89
    role: context
  - path: pages/category/ecology.html
    sha256: e6883b4a9476a8c5c77ffceb3290658af3abd8f03fc621f3957716b886ccf296
    role: context
  - path: pages/category/environment.html
    sha256: ec753d7d502b5d1cf72349f6a18474a6d2dc74bbd3b5f7966c34d2abebd410e1
    role: context
  - path: pages/category/genomics.html
    sha256: 8194492aac89d7b476ea92a7de81d13430deb65f1d5970be87cf4c6263a6de87
    role: context
  - path: pages/category/metabolism.html
    sha256: fea04f6eff814a9a717b22af8a0ffd94be661417a811863fab3a759c7bd518d9
    role: context
  - path: pages/category/morphology.html
    sha256: 6bd223c06dc6037d07061035202dff7e810229a739e77555c486a0586c7e8416
    role: context
  - path: pages/category/observation.html
    sha256: 6c0520a05a1c5c2d2ce52c8e9a09c395fb2267ce4e70e7fd70cef240960211ec
    role: context
  - path: pages/category/other.html
    sha256: d5ea1d8f7a42e19bfe1fe8272e2a3b8577238ca1b5fcc882c5f1f7a87afb8830
    role: context
  - path: pages/category/physiology.html
    sha256: 99dc18371ac5ec9ebfd50a18014ac078e57e6c84462e08867a1cd7685d05d1f9
    role: context
  - path: pages/category/quantitative_property.html
    sha256: de3e2685597b1c55cd2676e58dd743527b6dd254ae7959d6be4ff17f72ad2dd2
    role: context
  - path: pages/category/upper.html
    sha256: d426fcc06d97a26beae7fdf9dc1cbd95641ad74f69cc805c92ce02a9356a221b
    role: context
  - path: pages/data/traits.json
    sha256: 83db0b6c54df2e6a21b233c040e966384b8066821d125b434e0c3b0750f769ac
    role: context
  - path: pages/graph.html
    sha256: 284845c83983e6ed2b8b80f1fcd10f6e5266c0f78bf2bc1374675d8d3d29ea0e
    role: context
  - path: pages/index.html
    sha256: 537b16b725060427d1aa9417c940e73fd18b995d6183d26b777c7be8c8bd3935
    role: context
  - path: pages/map.html
    sha256: 755d09faf06dff13e035855d98622d51dc3491412c8fdc48c5986a6b9c2e9601
    role: context
  - path: pages/sequence-map.html
    sha256: 13ae35a951e98b889f30cb6419211585c28645c2a95e99561b81bdbaaf3fb2c6
    role: context
  - path: pages/traits/physiology/trogocytosis.html
    sha256: 07f5bf4a436a7e899c576f3069d42de370bc2cc4368cb8a7dc748f610b180690
    role: context
  - path: pages/umap.html
    sha256: 1c638e760bca915902827e3f5872aeab9ca685eab1380945f2daa6830d0b5071
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4f6366799c56b01a54f40a99a7d5b77511a5fcff321d2e7039273dd8538ae5de
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b716a55e57bc9cf5c4106b639be21bcd9f9bdcb6732c79bf1ee070a80ab2d88b
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/endocytosis-cups-research-2026-12-27.md
    sha256: 440a9ff6c8e235e174afb2a65206c3b43bf1b5b08ba0cdbd59436b8c3123f8fd
    role: context
  - path: research/endocytosis-cups-sources-2026-12-27.json
    sha256: 9232f7413f154979760dbe1b2ede997a668a82f9427cf74ef00db685fb751668
    role: context
  - path: research/kleptoplasty-inheritance-sources-2026-12-27.json
    sha256: b91fac5d79e493391e372127046503aa90a2ca8ea0ccb8bdfde4ededbb7f077d
    role: context
  - path: research/macropinocytosis-volume-research-2026-12-27.md
    sha256: 70951500710a00f817600fd1d41e02065b8fb721c7f180ce098be348360f3200
    role: context
  - path: research/macropinocytosis-volume-sources-2026-12-27.json
    sha256: 37017a58e4aabb1d5fe5423b858de74e8ee7500ec079886fb7497f2f3be3b5ca
    role: context
  - path: research/myzocytosis-conduit-research-2026-12-27.md
    sha256: 0c958e22ddad21ae5f6ed05d76bbecfaa3e123f2dcbc4ce53640427146e27fd5
    role: context
  - path: research/myzocytosis-conduit-sources-2026-12-27.json
    sha256: 4ee2c7913137ab06f05dd7d82091f269c89fbfaa45ebfca21a438116ef9d1bb9
    role: context
  - path: research/myzocytosis-geometry-research-2026-12-27.md
    sha256: 03174834bdace58368aefbac32c94efc441e2eb13da1473075e8c5cb59cb2e9d
    role: context
  - path: research/myzocytosis-geometry-sources-2026-12-27.json
    sha256: 89d45d48dd91fa5f245f203cd6596c7530d26581c11cfe5481efdad62040ae8d
    role: context
  - path: research/phagocytosis-formins-research-2026-12-27.md
    sha256: 161069c390ed432bf81aadeb948148e78c4b9f46503473eb97affa060ec0caa2
    role: context
  - path: research/phagocytosis-formins-sources-2026-12-27.json
    sha256: 2f882ae8b20e01181153aebab3e81b0fb61c1ad165bdfa96e6399d5eb11c102f
    role: context
  - path: research/trogocytosis-mechanism-assessment-2026-12-17.json
    sha256: 651f762b0e539dfb26272f45631138187686a913e8629f7f24f0d2259cf4e842
    role: context
  - path: research/trogocytosis-mechanism-assessment-2026-12-17.md
    sha256: 353050f42897d83e0d6387e7956c2173374e2b27c1607fb7b325170af8901507
    role: context
  - path: research/trogocytosis-partial-research-2026-12-27.md
    sha256: b3a14f1ca7f0418238b9a06f09ddff795aca01af2523cbe71d3b07b523a3c45d
    role: context
  - path: research/trogocytosis-partial-sources-2026-12-27.json
    sha256: a00dbfb70b0017dd95495cba8f40b86479be4d3ec4b0ceced5e16df821260791
    role: context
  - path: reviews/structured/20261226T093155Z-amoeba-partial-feeding/review.md
    sha256: 40771454f52ade33bdbe27edee67082d4512c6d731c1d575bf1a326dbc0b7b60
    role: context
  - path: reviews/structured/20261226T093155Z-amoeba-partial-feeding/review.yaml
    sha256: 7a0dc4a9058924d983db26a4b1e1cef92799d44b99bcf9592305c80d1062908d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_trogocytosis_trait.py
    sha256: 5d76b1809db8cb267befa0efe8ef6b7f5b8e8c22bb9074406faa3ec4a10a2888
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_trogocytosis_trait.py
    sha256: 7cbcf5f9ea3c192ff94f085addfc768cb764dd6808059e423c83381095b29ddc
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
    role: context
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  target_id: traitmech:000633
  path: data/traits/physiology/trogocytosis.yaml
  label: trogocytosis
  ownership_note: Check reports of freely feeding protists for physical separation
    and uptake of parts of another living cell. Compare the free-living amoeba cup,
    fluid and ciliate feeding studies. Exclude infection and host-cell mechanisms.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000633
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion of trogocytosis distinguishes a partly closed cup from a
    piece taken from another cell. All 1,075 other discussions are unchanged.
  target_ids:
  - traitmech:000633
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000633
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000633
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000633
  command: just validate data/traits/physiology/trogocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000633
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 399 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000633
  command: uv run --offline pytest -q --tb=short tests/test_add_trogocytosis_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000633
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000633
  command: just validate-strict data/traits/physiology/trogocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000633
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000633
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference and
    an invalid support value.
  target_ids:
  - traitmech:000633
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The five excerpts match the cited texts. The supplement gives 50–80% engulfment.
    The two columns in the algal study were checked against the separate paragraphs
    in the XML.
  target_ids:
  - traitmech:000633
  command: Compare the feeding roles, microscopy criteria and timing of uptake with
    the archived passages
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The updated discussion and its supporting excerpts appear on the trait
    page. The example and the other 1,129 records are unchanged.
  target_ids:
  - traitmech:000633
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 979 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000633
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000633
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 122 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000633
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000633
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority rows were identical. Trogocytosis still lacks a causal graph. The
    two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000633
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/trogocytosis.yaml
  locator: Definition and open discussion of the mechanism
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: The trait requires direct removal and uptake of a discrete portion of a
    living cell. The discussion adds five passages on free-living amoebae. The original
    example and top-level evidence are unchanged.
  snapshot_sha256: 976a10f02a3c1d3b2bcd9870b3539466e370ae3350ad2f5e137c57d4fba3fa8c
- evidence_id: pair
  kind: authority
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC8616307.1/PMC8616307.1.xml
  locator: Table 1 and text citing references 3–7
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: The review places D. caveatum in the feeding role and D. discoideum in
    the prey role. The authors describe earlier observations on two other amoebae
    as feeding on a living cell.
  snapshot_sha256: 34d56943119688d49bf514fc512c4ba5d8b2d085036baf1316cd5025cad8352a
- evidence_id: pieces
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=4029272&retmode=xml
  locator: PMID:4029272, opening of the abstract
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: Waddell and Vogel describe D. caveatum nibbling other amoebae at least
    as large as the feeding cell. The primary summary does not say when the other
    cell lost viability.
  snapshot_sha256: 7c4813a13dd54f81b2f9973cf2017b284c35547423d311a39161d1e75fec644b
- evidence_id: wall
  kind: primary_source
  reference: https://api.crossref.org/works/10.1111/j.1550-7408.1983.tb01416.x
  locator: Jeon and Jeon, abstract in the Crossref record
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: The authors describe the filaments and coat on the side of the cup facing
    prey in Amoeba proteus and Chaos carolinensis. They identify no force for separating
    a fragment in the abstract.
  snapshot_sha256: 0d175e749f7e52f9d42a4c4b0cb070d6a9879a106e4369320608ef17f6d14155
- evidence_id: criterion
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC10243128.1/pnas.2220825120.sapp.pdf
  locator: Körber et al., supplement page 6, actin profiles
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: The investigators chose cups at 50–80% engulfment to measure actin along
    the contour. The criterion concerns how far a cup has closed around a yeast particle.
  snapshot_sha256: 5270e749647194feb0dc1237bf6ccd4d4779e1a788d6cb698390fa285efb22b2
- evidence_id: movement
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10243128/fullTextXML
  locator: Figure 5A caption and Results referring to Movie S5
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: The authors report the appearance of a tail after closure. The particle
    was already in a phagosome during the subsequent movement.
  snapshot_sha256: 976f4088485ee490e615cb5bdc54e382338b9a7b2da39e7c0253bc4bd303d8ed
- evidence_id: beads
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.xml?md5=4976e7c9eed80c7a9f51928074421e07
  locator: Bloomfield et al., Figure 7A–C and discussion
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: The comparison of particle sizes includes beads and yeast. The mention
    of trogocytosis in the discussion concerns vertebrate cells.
  snapshot_sha256: 1ebe81dcc6cf61cf1020e779e8193f5fb9fc08d638026fac6506627c2068041c
- evidence_id: tube
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11603288.1/PMC11603288.1.xml
  locator: Cooney et al., description of Figure S6 and discussion of prey escape
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: The authors report deformation of plastids during passage through the peduncle
    and also describe escapes after contact. The text does not link those observations
    to one encounter.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: columns
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.pdf
  locator: Kashiyama et al., PDF page 6, Figure 4 legend
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: In a linear extraction the last word of a line from the right column precedes
    the start of the next line from the left column. This joins two separate statements
    about partial reduction and ingestion.
  snapshot_sha256: e5043ab468ab2cd16b9087f2a644ab0da607eb059c8f4213161aad82d84f7890
- evidence_id: sorting
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.xml
  locator: Kashiyama et al., XML captions for Figures 1 and 4
  accessed_at: '2026-12-27T19:43:06Z'
  support: supports
  summary: Figure 4a specifies when ingestion occurred. The change described as partial
    in Figure 4d concerns polysaccharide grains. Figure 1 shows intake of a whole
    cell before expulsion of material.
  snapshot_sha256: ece666c98c86cea748e06897982bbb943b2b464077dcbd7b0557735574b894fd
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T093155Z-amoeba-partial-feeding/review.yaml
  locator: Open finding on free-living amoebae
  accessed_at: '2026-12-27T19:43:06Z'
  support: context_only
  summary: The earlier review distinguished historical interpretations from the primary
    abstracts on cup structure and feeding in pieces.
  snapshot_sha256: 7a0dc4a9058924d983db26a4b1e1cef92799d44b99bcf9592305c80d1062908d
assessments:
- assessment_id: roles
  area: consistency
  topic: Which cell takes the piece?
  outcome: supported
  summary: The review names the feeding organism and the prey. The species identified
    as prey is the feeding cell in the yeast comparison. Its own engulfment behavior
    cannot supply the missing event in D. caveatum.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - pair
  - pieces
  - criterion
  - movement
- assessment_id: donor
  area: evidence
  topic: Was the other cell alive at separation?
  outcome: concern
  summary: The two abstracts establish different facts about different species. One
    describes the cup wall and the other describes feeding on pieces. They do not
    establish the timing of detachment relative to loss of viability in a single event.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - wall
  - pieces
  - pair
  - prior
- assessment_id: geometry
  area: evidence
  topic: What does the percentage measure?
  outcome: supported
  summary: It measures progress of engulfment in the selected profiles. An intermediate
    cup and an assay of particle size can both be consistent with subsequent ingestion
    of a whole particle.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - criterion
  - beads
- assessment_id: sequence
  area: evidence
  topic: Can the tail explain detachment?
  outcome: concern
  summary: The tail appeared after closure and accompanied movement of an internal
    phagosome. This timing does not support an earlier cause of fragment removal.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - criterion
  - movement
- assessment_id: alternatives
  area: consistency
  topic: Could selective retention or escape establish a bite?
  outcome: supported
  summary: One study distinguishes passage through a tube from escape after contact.
    Another describes disposal after whole-cell ingestion. The XML resolves the misleading
    phrase in the PDF text. Neither case establishes a bite from a living cell.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - tube
  - columns
  - sorting
- assessment_id: cause
  area: graph
  topic: Is a causal graph justified for a free-living example?
  outcome: unknown
  summary: The available evidence does not connect removal of a discrete portion to
    its physical cause and uptake from the same living cell. The causal question remains
    open.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - record
  - prior
  - wall
  - pieces
  - movement
findings:
- finding_id: living-target
  issue_key: free-living-amoebae-uptake
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The available primary summaries leave target viability during fragment removal
    unresolved
  description: The partial feeding account concerns D. caveatum. The intermediate
    cup and movement after closure concern D. discoideum. Neither resolves how or
    when a piece separates from a living donor in a free-living amoeba.
  target_ids:
  - traitmech:000633
  field_paths:
  - causal_graphs
  - discussions#trogocytosis-native-mechanism
  evidence_ids:
  - pair
  - pieces
  - wall
  - criterion
  - movement
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/trogocytosis.yaml
    role: authoritative trait record
actions:
- action_id: trace-event
  description: Evaluate each species against the original feeding observations before
    adding a graph for a free-living amoeba.
  finding_ids:
  - living-target
  target_ids:
  - traitmech:000633
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/trogocytosis.yaml
    role: authoritative trait record
  acceptance_checks:
  - Link partial uptake to a living target during the same observed event. Distinguish
    historical interpretation from what the original images and text establish.
  - Verify a cause of separation in that species independently of the appearance of
    a feeding cup. Check the identity and provenance of any proposed example.
  - Verify the feeding and prey roles independently. Distinguish the material removed
    from the extent of cup closure, post-closure transport and sorting after ingestion.
links:
- research/trogocytosis-partial-sources-2026-12-27.json
- research/trogocytosis-partial-research-2026-12-27.md
- history/records/trogocytosis/2026-12-27T193702Z-codex-86392a.yaml
- research/trogocytosis-mechanism-assessment-2026-12-17.json
- research/trogocytosis-mechanism-assessment-2026-12-17.md
- research/phagocytosis-formins-sources-2026-12-27.json
- research/macropinocytosis-volume-sources-2026-12-27.json
- research/myzocytosis-geometry-sources-2026-12-27.json
- research/kleptoplasty-inheritance-sources-2026-12-27.json
- data/traits/upper/phenotype.yaml
- reviews/structured/20261226T093155Z-amoeba-partial-feeding/review.yaml
limitations:
- This review concerns free-living protists. The other systems in the record are outside
  its scope.
- The two historical primary reports were available as abstracts. The comparison relies
  on published accounts of microscopy and does not claim a new visual inspection of
  movies.
- The local text screen included ignored files and nested archives. Text in images,
  uncached objects, unsupported formats and large archive members remain limitations.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- protists
- feeding
```
