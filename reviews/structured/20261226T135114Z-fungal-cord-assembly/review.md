# Where does a fungal cord first come together?

- Review: 20261226T135114Z-fungal-cord-assembly
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T13:44:20Z
- Finished UTC: 2026-12-26T13:51:14Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The record now distinguishes a proposed sequence of hyphal adhesion, matrix cohesion in young cords and widening of existing cords. The evidence leaves the site of initial adhesion unresolved in the mushroom study.

## Scope And Provenance

Check whether adhesion or matrix production explains how a cord forms behind an extending margin.

Selection: A previous review identified the missing location. The review by Yafetto gives a specific sequence to compare with the primary account.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e6204a7d54d9445936667cfd1971feb6ba14c904.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000669 | data/traits/morphology/fungal_mycelial_cord_formation.yaml | maintained | fungal mycelial cord formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000669 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000669 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000669 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000669 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000669 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000669 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000669 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000669 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000669 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000669 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000669 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000669 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000669 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000669 | The structural canonical example audit passed with live resolution disabled. The record retains its existing Phanerochaete velutina example. |
| discussion and provenance tests | passed | True | traitmech:000669 | All 80 additional tests passed for discussion anchors and data, curation events, the original cord writer and offline snippet verification. |
| candidate | passed | True | traitmech:000669 | The nine excerpts matched the archived sources. Five PDF pages were also inspected visually. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000669 | Checked seven archived objects. Compared the colony images, the two reviews and the abstracts on matrix cohesion, the extent of the network and aerial emergence. |
| product comparison | passed | True | traitmech:000669 | Checked the existing example, the excerpts, the matrix and width evidence and the discussion entries in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000669 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000669 | The 101 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Where does a cord start?

identity: supported. Targets: traitmech:000669.

Both reviews describe a bundle forming behind a diffuse growth front. The younger branches in the account by Yafetto grow along an older hypha. Its description distinguishes initial adhesion from fusion during aggregation.

### What counts as a new cord?

evidence: supported. Targets: traitmech:000669.

The Phanerochaete controls show radially extending networks. Thin cords can regress. In Agaricus, existing cords can widen as the mushrooms expand. Neither a late image nor the area occupied by cords tells how many bundles formed.

### Can the matrix explain the first contacts?

graph: concern. Targets: traitmech:000669.

The Agaricus abstract links the matrix to cohesion in minute cords. It does not place that event behind a growth front. The general model of young branches adhering to an older hypha cannot supply the missing location in this experiment.

### Does the hydrophobin explain adhesion?

graph: concern. Targets: traitmech:000669.

The presence of ABH3 in a strand fraction of Agaricus and its effect on aerial emergence in Schizophyllum leave the proposed role in aggregation unresolved.

## Findings

### cord-initiation: The site of matrix action during initial bundling remains unresolved

major / open / confirmed; issue key: fungal-mycelial-cord-formation-matrix-at-growing-margin.

Yafetto describes a candidate sequence in which branches adhere to a leading hypha. The primary observations in Agaricus link matrix to cohesion and distinguish widening from formation. They do not locate the initial contacts relative to the diffuse front. The Phanerochaete images show the network at a larger scale.

## Recommended Actions And Acceptance Checks

### check-location-and-stage

Check a primary account of the first lateral contacts behind the growing front. Track the organism and developmental stage throughout the comparison.

- Verify which hyphae touch and where the diffuse front lies when a new bundle forms. Distinguish this observation from widening or fusion in a pre-existing cord.
- For a physical graph, establish the role of the matrix or another observed physical interaction at that step and cite the same primary study for the first edge and its canonical example.
- For a molecular graph, verify a protein with a demonstrated role in this contact. An effect on aerial emergence alone cannot establish that function.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| margin | doi:10.1007/s10267-008-0450-4; https://markfricker.org/wp-content/uploads/2015/12/boddy_et_al-2009-mycoscience-50-9.pdf — Printed pp. 10–11, Figures 1 and 2 and adjacent text. | supports | The review distinguishes the diffuse front from thin cords behind it. The images depict colonies and the course of a network. |
| dowson | doi:10.1099/00221287-132-1-203; https://www.davidmoore.org.uk/21st_century_guidebook_to_fungi_platinum/REPRINT_collection/Dowson_etal_mycelia_cord-forming_basidiomycetes.pdf — Printed pp. 203 and 205, abstract and Figure 1d–f. | supports | The panels show the Phanerochaete velutina control at 8, 12 and 44 days. The caption gives a 4 cm scale bar. They do not resolve individual hyphal contacts. |
| woodmed | doi:10.1016/j.mycres.2006.05.013; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16891104%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Indexed abstract, second sentence. | supports | Thinner cords and much of the diffuse mycelium had regressed by day 99. A late image can miss early cords. |
| organreview | doi:10.5943/mycosphere/9/5/3; https://www.mycosphere.org/pdf/MYCOSPHERE_9_5_3.pdf — Printed p. 986, paragraph on the origin of cords. Page 987 and the cited literature were checked in the PDF text layer. | supports | Yafetto attributes the branch adhesion model to Moore and Watkinson et al. The following page describes tendril hyphae in Serpula. The review does not demonstrate the adhesive action of a particular matrix in these hyphae. |
| cordmatrix | doi:10.1017/s0953756297005893; https://www.cambridge.org/core/journals/mycological-research/article/abs/role-of-morphogenetic-cell-death-in-the-histogenesis-of-the-mycelial-cord-of-agaricus-bisporus-and-in-the-development-of-macrofungi/702CD74306ED7489E594B1BE964B9E88 — Publisher abstract, transition from vegetative hyphae to minute cord tissue. | supports | Umar and van Griensven attribute cohesion to a semi-fluid matrix. The abstract leaves the position of the initial contacts relative to the growth front unresolved. |
| cordarea | doi:10.1016/j.funbio.2026.101799; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=42481120&amp;retmode=xml — Indexed abstract, imaging measures and expansion of the mushrooms. | supports | Van Iersel et al. report formation of cords in two regions and widening of existing cords in the casing layer. Surface area alone cannot count new bundles. |
| cordabh | doi:10.1099/00221287-144-8-2345; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=9720057&amp;retmode=xml — Indexed abstract, first and last sentences and the strand fraction. | supports | The strand preparation came from Agaricus bisporus. The substitution test concerns aerial emergence in Schizophyllum commune. |

## Limits And Additional Notes

- The two reviews supply developmental terminology and an account of branch adhesion. The earlier studies cited for that account were not independently verified.
- Page image checks covered Boddy pp. 10–11, Dowson pp. 203 and 205 and Yafetto p. 986. Four other articles were assessed from abstracts. No claim about the contents of unexamined figures follows.
- The natural Phanerochaete example is unchanged. The Agaricus evidence does not locate initial matrix binding at the margin. No protein role, force measurement or new causal graph is inferred.
- The seven local catalog queries returned no matching entries. Four earlier registration receipts were pending. Three objects had retrieval lookup records only. This is a local observation and makes no claim about remote holdings.
- A local text search included 526 files in the PDF inventory and 4,377 other archived files, including hidden and ignored paths. Of the first group, 73 failed conversion and lacked a PDF header, and 29 yielded little text. The search could miss images and unexamined formats.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T135114Z-fungal-cord-assembly
kind: record
repository: CultureBotAI/TraitMech
title: Where does a fungal cord first come together?
started_at: '2026-12-26T13:44:20Z'
finished_at: '2026-12-26T13:51:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original page images and archived abstracts
    against the maintained excerpts and compared the two accounts of growth at the
    margin.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The record now distinguishes a proposed sequence of hyphal adhesion, matrix
  cohesion in young cords and widening of existing cords. The evidence leaves the
  site of initial adhesion unresolved in the mushroom study.
scope:
  description: Check whether adhesion or matrix production explains how a cord forms
    behind an extending margin.
  selection: A previous review identified the missing location. The review by Yafetto
    gives a specific sequence to compare with the primary account.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000669
  exclusions:
  - target: Protein identity and activity beyond the ABH3 study
    reason: The indexed abstract tests aerial emergence in another fungus.
  - target: A new canonical example for Agaricus
    reason: The cited abstracts do not locate the first attachment relative to an
      advancing margin.
source:
  git_revision: e6204a7d54d9445936667cfd1971feb6ba14c904
  state: git_commit
  inputs:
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
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/discussions/data.js
    sha256: ae54bf7e022010765932de9e47c751067b8a0c97a5bee597989d886cc0a2b77e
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
    sha256: 62cf1a5e304c9ef440344242b382205e26a4dcef0fda99a48d51e4343de77a89
    role: context
  - path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    sha256: 25cdda9179efbc3ec068b6f5a6b901b5fbc6a60d3adb3cae206f7fa94675ce31
    role: target
  - path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    sha256: 9da4bef863c1ceee825a7f39ebc0195d90c981ed20f0a2d253d139dc7f156ad8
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
  - path: history/records/fungal_mycelial_cord_formation/2026-10-07T221818Z-codex-4b64b2.yaml
    sha256: 56751d53427972c1ce01b00956e4c072aad716bb70c4a2609b2496133ff6d3ba
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-12-26T134536Z-codex-e7752a.yaml
    sha256: 8400006b930ddae1944877bb7da11b10b215211b45a211900f7f38d4013db64a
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
    sha256: 782bd45e7404c3c7e7dec2879b318c3e83db4e17ee3fbf9525f740a29dd523af
    role: context
  - path: pages/category/ecology.html
    sha256: fba4d467499f68511e0a13f8a4a26084f575de14df9db328b630a2fa2aa4c677
    role: context
  - path: pages/category/environment.html
    sha256: b55cc19f379e925c711d1146a210d50b7b8f82250145a216e67067ac6f7fab79
    role: context
  - path: pages/category/genomics.html
    sha256: b2b450212595d382643d03cbed744e65300fb11fd360fa8881bb531abda90546
    role: context
  - path: pages/category/metabolism.html
    sha256: a1090e0444f5b308456f027ebb297ad5b5b75abe7b8e47052f35b933a9c854cc
    role: context
  - path: pages/category/morphology.html
    sha256: 53db6988e47617b90cdad97a923faccb60c87faa7567e6aadb4986b106103448
    role: context
  - path: pages/category/observation.html
    sha256: 7c58d75de97c6fa843444fac8002970638f4355f170b5757606f3856c04f4aa3
    role: context
  - path: pages/category/other.html
    sha256: f80c328a2f621bab8c8ad859d3d0b2377d2b65e4db7a3868654ba911bdb4f2eb
    role: context
  - path: pages/category/physiology.html
    sha256: 4f249ea40c9c9dba8452f022bac5cfb81910bebc7cc1934347c22b6b405c3636
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a14d5c74bc090aa86aa568fbceb9e83f3c5781cb81f27e022f443cb80439cc24
    role: context
  - path: pages/category/upper.html
    sha256: f7a587156f0373ed0c96c5f069b7250641d0ba0cd5f5bb69aab6467093016679
    role: context
  - path: pages/data/traits.json
    sha256: d114c9702eab5784bbec4ec14689d8f191027944270803a4a96c241cc53db936
    role: context
  - path: pages/graph.html
    sha256: 1961790e99986e3033715c0c6305ec27ed09fb99e5d9a967b42fca849d82e422
    role: context
  - path: pages/index.html
    sha256: ec080abfe8111479d32a06d38ec1cfe93a4cae5a40896fc25ca00522f6cbffc5
    role: context
  - path: pages/map.html
    sha256: 0a0d1dbc1de9a4f2508a45a495301024093cd8e0104b6d4bb03d0fe6de67e959
    role: context
  - path: pages/sequence-map.html
    sha256: 184443524dc02826c5b00461a1ede908bd801c98c973656b0e606c14eabcc34b
    role: context
  - path: pages/traits/morphology/fungal_mycelial_cord_formation.html
    sha256: 503d57894a5513fb49c349f2f72e171423872943992345c7e9814d8cfc877d87
    role: context
  - path: pages/umap.html
    sha256: 388a7dd96d500ebc4460f913a94b154134a69c7f0a15c16eed2b8a5e630ac0cf
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 766ab0337f29a43ef5a9d4a43b9d7d56e4b267eef071848fea280ceff2f8d217
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 136a18b791dfc0317c6dca056fa991f49fb053a61e892d49f11ec1492de2806b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/fungal_mycelial_cord_formation-assembly-research-2026-12-26.md
    sha256: b5b741161291746e1ceaccc6aebdce5a503ba12010d9989dec29e943d4e6706c
    role: context
  - path: research/fungal_mycelial_cord_formation-assembly-sources-2026-12-26.json
    sha256: 4d9d85764264fb772ba202c50c69a207d4552301c5219c378a5165aacb78bea7
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
    sha256: c1919bdc99c87c8d5a4a5bfa2a5270cc328568164a4fba543157d4a377716dc5
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.json
    sha256: fa276b9d697d4332d6c9c0c3868cb6221ffe1072456dcfa897886c321f8ceff2
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.md
    sha256: 4cf981ef0f4560093b39a4b2a112703a525bc26686bd135f09714cfd3e04724e
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.md
    sha256: d6dc5c312a32e6bb07e77cbcad5c1a7d439cfc853362a7ed5d8f34a88d35517f
    role: context
  - path: reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.yaml
    sha256: 84ef679b27ec5fca6dc82955f650fb0034eb8ce7cc8e40bafddf0ec7f9839ab5
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: tests/test_add_fungal_mycelial_cord_formation_trait.py
    sha256: 0f12ec4102ea0eb95f320140f15cc97f5f954ba42238b605a8548786b44cf338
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
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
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
  path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
  target_id: traitmech:000669
  label: fungal mycelial cord formation
  ownership_note: Distinguish fungal cord formation behind a diffuse margin from apical
    growth and subsequent transport.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000669
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000669
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000669
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000669
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000669
  command: just validate-strict data/traits/morphology/fungal_mycelial_cord_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The record retains its existing Phanerochaete velutina example.
  target_ids:
  - traitmech:000669
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 80 additional tests passed for discussion anchors and data, curation
    events, the original cord writer and offline snippet verification.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
    tests/test_add_fungal_mycelial_cord_formation_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The nine excerpts matched the archived sources. Five PDF pages were also
    inspected visually. The guarded round trip, graph, predicate, example, snippet
    and discussion checks passed.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-assembly-m5-v1675/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked seven archived objects. Compared the colony images, the two reviews
    and the abstracts on matrix cohesion, the extent of the network and aerial emergence.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-assembly-m5-v1675/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the existing example, the excerpts, the matrix and width evidence
    and the discussion entries in the rendered page, the unchanged graph coverage,
    and the retained priority to build the missing graph.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-assembly-m5-v1675/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000669
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 101 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-assembly-m5-v1675/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: margin
  kind: prior_review
  reference: doi:10.1007/s10267-008-0450-4
  locator: https://markfricker.org/wp-content/uploads/2015/12/boddy_et_al-2009-mycoscience-50-9.pdf
    — Printed pp. 10–11, Figures 1 and 2 and adjacent text.
  accessed_at: '2026-12-26T13:44:20Z'
  support: supports
  summary: The review distinguishes the diffuse front from thin cords behind it. The
    images depict colonies and the course of a network.
  snapshot_sha256: 38067e2170556657078bf49236186d73a0507b8e90220f9ee438aa394880b8e7
- evidence_id: dowson
  kind: primary_source
  reference: doi:10.1099/00221287-132-1-203
  locator: https://www.davidmoore.org.uk/21st_century_guidebook_to_fungi_platinum/REPRINT_collection/Dowson_etal_mycelia_cord-forming_basidiomycetes.pdf
    — Printed pp. 203 and 205, abstract and Figure 1d–f.
  accessed_at: '2026-12-26T13:44:20Z'
  support: supports
  summary: The panels show the Phanerochaete velutina control at 8, 12 and 44 days.
    The caption gives a 4 cm scale bar. They do not resolve individual hyphal contacts.
  snapshot_sha256: 3b3fb0b1368d4422c2c02e36bc6ce730b9f1d1cbad6920161ee61c6e50b928b7
- evidence_id: woodmed
  kind: primary_source
  reference: doi:10.1016/j.mycres.2006.05.013
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16891104%20AND%20SRC%3AMED&resultType=core&format=json
    — Indexed abstract, second sentence.
  accessed_at: '2026-12-26T13:44:20Z'
  support: supports
  summary: Thinner cords and much of the diffuse mycelium had regressed by day 99.
    A late image can miss early cords.
  snapshot_sha256: e96becb287503c334e8c237f4df3290f5d43edb49d745072ea7af398bb890acc
- evidence_id: organreview
  kind: prior_review
  reference: doi:10.5943/mycosphere/9/5/3
  locator: https://www.mycosphere.org/pdf/MYCOSPHERE_9_5_3.pdf — Printed p. 986, paragraph
    on the origin of cords. Page 987 and the cited literature were checked in the
    PDF text layer.
  accessed_at: '2026-12-26T13:44:20Z'
  support: supports
  summary: Yafetto attributes the branch adhesion model to Moore and Watkinson et
    al. The following page describes tendril hyphae in Serpula. The review does not
    demonstrate the adhesive action of a particular matrix in these hyphae.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: cordmatrix
  kind: primary_source
  reference: doi:10.1017/s0953756297005893
  locator: https://www.cambridge.org/core/journals/mycological-research/article/abs/role-of-morphogenetic-cell-death-in-the-histogenesis-of-the-mycelial-cord-of-agaricus-bisporus-and-in-the-development-of-macrofungi/702CD74306ED7489E594B1BE964B9E88
    — Publisher abstract, transition from vegetative hyphae to minute cord tissue.
  accessed_at: '2026-12-26T13:44:20Z'
  support: supports
  summary: Umar and van Griensven attribute cohesion to a semi-fluid matrix. The abstract
    leaves the position of the initial contacts relative to the growth front unresolved.
  snapshot_sha256: 15123c9cab393eae3223f77a18ccea919d7e26e70f823985f48f9fac437c1f6f
- evidence_id: cordarea
  kind: primary_source
  reference: doi:10.1016/j.funbio.2026.101799
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42481120&retmode=xml
    — Indexed abstract, imaging measures and expansion of the mushrooms.
  accessed_at: '2026-12-26T13:44:20Z'
  support: supports
  summary: Van Iersel et al. report formation of cords in two regions and widening
    of existing cords in the casing layer. Surface area alone cannot count new bundles.
  snapshot_sha256: 742a59f1f5c60ff9eb96a8260b4550672b21b395f4b858af2399ca9104bacdba
- evidence_id: cordabh
  kind: primary_source
  reference: doi:10.1099/00221287-144-8-2345
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9720057&retmode=xml
    — Indexed abstract, first and last sentences and the strand fraction.
  accessed_at: '2026-12-26T13:44:20Z'
  support: supports
  summary: The strand preparation came from Agaricus bisporus. The substitution test
    concerns aerial emergence in Schizophyllum commune.
  snapshot_sha256: 7075cba94e89d784d17b528e766be3e7028d20873449acc96a57a9546729e18f
assessments:
- assessment_id: position
  area: identity
  topic: Where does a cord start?
  outcome: supported
  summary: Both reviews describe a bundle forming behind a diffuse growth front. The
    younger branches in the account by Yafetto grow along an older hypha. Its description
    distinguishes initial adhesion from fusion during aggregation.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - margin
  - organreview
- assessment_id: reading
  area: evidence
  topic: What counts as a new cord?
  outcome: supported
  summary: The Phanerochaete controls show radially extending networks. Thin cords
    can regress. In Agaricus, existing cords can widen as the mushrooms expand. Neither
    a late image nor the area occupied by cords tells how many bundles formed.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - dowson
  - woodmed
  - cordarea
- assessment_id: matrix
  area: graph
  topic: Can the matrix explain the first contacts?
  outcome: concern
  summary: The Agaricus abstract links the matrix to cohesion in minute cords. It
    does not place that event behind a growth front. The general model of young branches
    adhering to an older hypha cannot supply the missing location in this experiment.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - organreview
  - cordmatrix
  - cordarea
- assessment_id: molecule
  area: graph
  topic: Does the hydrophobin explain adhesion?
  outcome: concern
  summary: The presence of ABH3 in a strand fraction of Agaricus and its effect on
    aerial emergence in Schizophyllum leave the proposed role in aggregation unresolved.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - cordabh
  - cordmatrix
findings:
- finding_id: cord-initiation
  issue_key: fungal-mycelial-cord-formation-matrix-at-growing-margin
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The site of matrix action during initial bundling remains unresolved
  description: Yafetto describes a candidate sequence in which branches adhere to
    a leading hypha. The primary observations in Agaricus link matrix to cohesion
    and distinguish widening from formation. They do not locate the initial contacts
    relative to the diffuse front. The Phanerochaete images show the network at a
    larger scale.
  target_ids:
  - traitmech:000669
  field_paths:
  - definition
  - canonical_examples[0]
  - causal_graphs
  - discussions#fungal-mycelial-cord-mechanism-and-readout
  evidence_ids:
  - margin
  - organreview
  - dowson
  - cordmatrix
  - cordarea
  - cordabh
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    role: authoritative trait record
actions:
- action_id: check-location-and-stage
  description: Check a primary account of the first lateral contacts behind the growing
    front. Track the organism and developmental stage throughout the comparison.
  finding_ids:
  - cord-initiation
  target_ids:
  - traitmech:000669
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify which hyphae touch and where the diffuse front lies when a new bundle forms.
    Distinguish this observation from widening or fusion in a pre-existing cord.
  - For a physical graph, establish the role of the matrix or another observed physical
    interaction at that step and cite the same primary study for the first edge and
    its canonical example.
  - For a molecular graph, verify a protein with a demonstrated role in this contact.
    An effect on aerial emergence alone cannot establish that function.
links:
- research/fungal_mycelial_cord_formation-assembly-sources-2026-12-26.json
- research/fungal_mycelial_cord_formation-assembly-research-2026-12-26.md
- history/records/fungal_mycelial_cord_formation/2026-12-26T134536Z-codex-e7752a.yaml
- reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.yaml
- research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
- research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.json
- research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
limitations:
- The two reviews supply developmental terminology and an account of branch adhesion.
  The earlier studies cited for that account were not independently verified.
- Page image checks covered Boddy pp. 10–11, Dowson pp. 203 and 205 and Yafetto p.
  986. Four other articles were assessed from abstracts. No claim about the contents
  of unexamined figures follows.
- The natural Phanerochaete example is unchanged. The Agaricus evidence does not locate
  initial matrix binding at the margin. No protein role, force measurement or new
  causal graph is inferred.
- The seven local catalog queries returned no matching entries. Four earlier registration
  receipts were pending. Three objects had retrieval lookup records only. This is
  a local observation and makes no claim about remote holdings.
- A local text search included 526 files in the PDF inventory and 4,377 other archived
  files, including hidden and ignored paths. Of the first group, 73 failed conversion
  and lacked a PDF header, and 29 yielded little text. The search could miss images
  and unexamined formats.
tags:
- microbiology
- fungi
- morphology
```
