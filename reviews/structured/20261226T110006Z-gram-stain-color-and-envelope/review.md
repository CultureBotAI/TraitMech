# What can Gram stain color establish about the cell envelope?

- Review: 20261226T110006Z-gram-stain-color-and-envelope
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T10:51:23Z
- Finished UTC: 2026-12-26T11:00:06Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The revised graph distinguishes dye retention from envelope anatomy and the platinum marker from the conventional precipitate. Both example species come from the same microscopy study. The counterexample in Arthrobacter limits the anatomy that can be inferred from color. The three reaction classes point to their common parent.

## Scope And Provenance

Review the parent record, all 17 links, the sources of the visible colors and the two examples. Check the ontology placement and the distinction between marker localization and dye localization.

Selection: The earlier graph attributed a causal or regulatory role to envelope structures for the entire classification. The local sources include a direct comparison of the two species and an exception to the proposed structural inference.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d4f04aecfb8050c380ed72c1d585627e8f8bdef7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000697 | data/traits/morphology/gram_stain.yaml | maintained | gram stain |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000697 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000697 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000697 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000697 | The maintained command completed successfully. |
| ground nodes | passed | True | METPO:1000697 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000697 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000697 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1000697 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000697 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1000697 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | METPO:1000697 | All 276 focused tests passed, including the archived migration, protection against overwriting the current review, outcome classes, marker comparisons and connectivity. |
| history recheck | passed | True | METPO:1000697 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000697 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1000697 | The structural canonical example audit passed with ontology lookups disabled. The candidate check independently compared both species labels to the corresponding archived NCBI Taxonomy entries. |
| candidate | passed | True | METPO:1000697 | All 22 excerpts match the local articles or definitions. The candidate passed strict round trip, predicate, graph, snippet, taxon and discussion checks. Every node leads to the parent class. The standard connectivity report skips classification graphs. |
| product comparison | passed | True | METPO:1000697 | Only Gram stain changed in the record and priority indexes. The rendered graph shows all 15 nodes and 17 edges with their evidence. The changes in the two grounding reports agree with the node and predicate counts. |
| test lint | passed | True | METPO:1000697 | The modified test module passed lint. |
| test format | passed | True | METPO:1000697 | The modified test module passed the format check. |
| qc | passed | True | METPO:1000697 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1000697 | The 105 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does this record classify?

identity: supported. Targets: METPO:1000697.

The parent groups organisms by retention of the primary dye. A positive or negative observation concerns the visible reaction of a cell. A variable reaction compares cells within one culture. The inherited METPO term and the three direct child relationships agree with the local hierarchy.

### Are the conventional precipitate and the microscopy marker interchangeable?

evidence: supported. Targets: METPO:1000697.

Davies and colleagues identify an insoluble precipitate in both reaction types. The platinum compound gives a related deposit visible by electron microscopy. The revision keeps the dye cation in both complexes and names each complex separately. Initial precipitation does not distinguish the outcomes.

### Did the studies show that free crystal violet entered the cytoplasm?

scope: supported. Targets: METPO:1000697.

Beveridge and Davies distinguish an internal deposit from a surface deposit. Their microscopy follows the platinum complex. Wilhelm and colleagues directly tracked crystal violet by optical methods and report no passage across the cytoplasmic membrane in the interval studied. These observations do not establish the location of free dye from the marker signal.

### Which observations support the two examples?

evidence: supported. Targets: METPO:1000697.

Bacillus subtilis lost the marker at the surface while retaining another deposit. Escherichia coli lost both in the same comparison. The direct comparison now supports both species examples. The archived NCBI records confirm their names and species identifiers. The claims do not extend to every strain.

### Does a negative reaction establish an outer membrane?

graph: supported. Targets: METPO:1000697.

The previous edge described the outer membrane as a regulator of the parent class. In Escherichia coli detachment coincided with loss of marker. Ward and Claus report a Gram-positive type of wall in negatively staining Arthrobacter globiformis rods. The revised edge records an association limited to the comparison. A wall can contribute to retention without determining the classification on its own.

### Where do the visible colors come from?

graph: supported. Targets: METPO:1000697.

The full-text passage describes retained primary color in the positive reaction and a second dye supplying the pink or red color in the negative reaction. The two color edges end at visible qualities. Only the subclass relationships end at the parent. Both routes and the mixed response reach it.

### Is the negative fraction a classification threshold?

scope: supported. Targets: METPO:1000697.

The reported fraction pertains to a subset of cultures at a particular stage. A mixture of reactions in the same culture defines the class. No percentage threshold is inferred.

### What was grounded to a vocabulary?

grounding: supported. Targets: METPO:1000697.

The ontology snapshots identify four trait classes, the dye cation, two anatomical terms and three qualities. The two specific complexes, retention, loss and the counterstain role have explicit reasons for descriptive labels. A salt identifier would misidentify the cation or either complex.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| retention | doi:10.3109/10520299609117151; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8724440&amp;retmode=xml — Popescu and Doyle (1996), PubMed abstract, PMID 8724440. | supports | This review relates the positive reaction to the cell wall retaining the primary dye complex and considers the role of wall thickness. |
| dyecomplex | doi:10.1128/jb.156.2.837-845.1983; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=6195147&amp;retmode=xml — Davies et al. (1983), PubMed abstract, PMID 6195147. | supports | The exchange of anions yields an insoluble dye precipitate in both reaction types. A platinum anion produces an analogous marker. |
| cellcontrast | doi:10.1128/jb.156.2.846-858.1983; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=6195148&amp;retmode=xml — Beveridge and Davies (1983), PubMed abstract, PMID 6195148. | supports | In Bacillus subtilis the labeled surface material disappeared and an internal marker remained. Escherichia coli lost both deposits and shed its outer membrane. The authors used the platinum analogue. |
| dyeposition | doi:10.1021/acschembio.5b00042; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=25879387&amp;retmode=xml — Wilhelm et al. (2015), PubMed abstract, PMID 25879387. | supports | Optical measurements placed crystal violet in the peptidoglycan mesh over the interval studied. The investigators observed no passage of the dye through the cytoplasmic membrane. |
| rodcontrast | doi:10.1128/jb.114.1.378-389.1973; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=4121451&amp;retmode=xml — Ward and Claus (1973), PubMed abstract, PMID 4121451. | supports | The authors describe a Gram-positive type of wall in negatively staining Arthrobacter globiformis rods. Their different observations on transitional cells concern a second species. |
| colourarticle | doi:10.1128/microbiolspec.gpp3-0044-2018; https://pmc.ncbi.nlm.nih.gov/articles/PMC11086966/ — The Gram-Positive Bacterial Cell Wall, PMID 31124431, full text in PMC, paragraph on the colors of the Gram reaction. | supports | Retained primary stain gives a purple appearance. Where little dye remains, the counterstain gives the visible pink or red color. |
| variation | doi:10.1128/jb.172.3.1609-1620.1990; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=1689718&amp;retmode=xml — Beveridge (1990), PubMed abstract, PMID 1689718. | supports | Mixed reactions occurred within cultures. The reported negative subset of 10 to 30 percent belongs to one group at a particular growth stage. |
| gramtaxa | source:ncbi:taxonomy-gram-reactions-four-species-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1665,37928,1423,562&amp;retmode=xml — NCBI Taxonomy XML, species entries 562, 1423, 1665 and 37928. | supports | The first two identifiers match Escherichia coli and Bacillus subtilis. The rod comparison names Arthrobacter globiformis, species 1665. These are species-level descriptions. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000697, 1000698, 1000699, 1000700 | supports | The three reactions are direct subclasses of Gram stain. The parent definition concerns retention. Some child definitions also describe wall anatomy. |
| chebi | CHEBI 254; Pinned CHEBI terms 41688, 77181 | supports | The chloride salt and the dye cation are distinct. Neither identifies either of the two precipitates. |
| go | GO releases/2026-07-26; Pinned GO terms 0009274, 0019867 | supports | The graph uses the peptidoglycan-based cell wall and outer membrane as anatomical locations. |
| pato | PATO releases/2025-05-14/pato.obo; Pinned PATO terms 0000014, 0000951, 0001303 | supports | The graph distinguishes color, purple and variability. The observation of either pink or red uses the general color term. |

## Limits And Additional Notes

- Six scientific abstracts and the full-text passage on color were checked. No new examination of micrographs or raw measurements was made.
- The platinum complex and the dye were tracked in separate studies. The evidence does not identify the compartment of every retained compound.
- The contrasting species are examples. A negative reaction cannot by itself establish the presence of an outer membrane or measure wall thickness.
- The graph represents a classification. The visible outcomes do not imply a shared molecular mechanism.
- One archived registration receipt reports pending publication. Registration remains unverified for the other seven objects. The local catalog returned no matching entries. No external checks were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T110006Z-gram-stain-color-and-envelope
kind: record
repository: CultureBotAI/TraitMech
title: What can Gram stain color establish about the cell envelope?
started_at: '2026-12-26T10:51:23Z'
finished_at: '2026-12-26T11:00:06Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the revised edges with the original abstracts,
    the passage on counterstain color, the taxonomy entries, the ontology snapshots
    and all three child records.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The revised graph distinguishes dye retention from envelope anatomy and the
  platinum marker from the conventional precipitate. Both example species come from
  the same microscopy study. The counterexample in Arthrobacter limits the anatomy
  that can be inferred from color. The three reaction classes point to their common
  parent.
scope:
  description: Review the parent record, all 17 links, the sources of the visible
    colors and the two examples. Check the ontology placement and the distinction
    between marker localization and dye localization.
  selection: The earlier graph attributed a causal or regulatory role to envelope
    structures for the entire classification. The local sources include a direct comparison
    of the two species and an exception to the proposed structural inference.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000697
  exclusions:
  - target: Original micrographs and optical traces
    reason: The local sources used for these claims supply scientific abstracts. The
      review is limited to the reported observations.
  - target: Independent recuration of the three child records
    reason: Their definitions, graph links and source inventories were checked for
      consistency. Only the parent record changed.
source:
  git_revision: d4f04aecfb8050c380ed72c1d585627e8f8bdef7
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
  - path: app/dashboard/priority.html
    sha256: f55dcfc203186d3c4ee193aec942a60e3f66c2337e609edbf599b9ce7c9d4cc7
    role: context
  - path: app/dashboard/priority.json
    sha256: ab8857f313b7d7dfdfd26a86c5f792d9f9a32f395c49d8e7be1da6a182f7212a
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
    sha256: f50c52cb7d75971f00f9070772dd3b0070d03296df3315be83a3b8e444af4f89
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/gram_negative.yaml
    sha256: c21ee6c12ae06a9baf002bbb3b0ab80c3210113bbbf30c688a62c44654234793
    role: context
  - path: data/traits/morphology/gram_positive.yaml
    sha256: 8f566864d7f522273d2fb37ab98c96d210d998f8c06a155e1adc0cea2742b325
    role: context
  - path: data/traits/morphology/gram_stain.yaml
    sha256: 53af1fcf3e57f611b67f6ad91b8b1825cf83420c6000a5212bcd9a30a062df77
    role: target
  - path: data/traits/morphology/gram_variable.yaml
    sha256: 619e3c2c7cb6bda49b0598e41c96eaf94467d2501224e18abc45a8e4417708fa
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
  - path: history/records/gram_stain/2026-09-04T060000Z-codex-928ff5.yaml
    sha256: 23d5d0a40fbb9ad917bc0d335c89465a1b6ef41b54977469016b9ee8069299bb
    role: context
  - path: history/records/gram_stain/2026-12-26T105357Z-codex-157d11.yaml
    sha256: 36728dfaf923b8a6aa16ef58dbe9863d493cd6835d66191613e86e64282dbe43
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
    sha256: 0f95fb39f43f25ddaea6c8cdd896322b39da81c8ad2342da7f7a7ca7e1e5bba7
    role: context
  - path: pages/category/ecology.html
    sha256: 737f4342935ac88117566c80ef03f3971b9731f4e5366e3c57a019e6eee0ff6e
    role: context
  - path: pages/category/environment.html
    sha256: a580d35820535d0799490dce9a6f8803b8b58d3297aad7f1139d8ebc2a2d78c7
    role: context
  - path: pages/category/genomics.html
    sha256: 986d8f5cba8b3503467ecdff5a561cfb0a8de57f4eaac9124afea5872c2ffce3
    role: context
  - path: pages/category/metabolism.html
    sha256: e486ff2daeebd4b859d52f9d71f7f0a7950434772d6fc3a0f1ef7aeee1657441
    role: context
  - path: pages/category/morphology.html
    sha256: 9efd66e9adc4411b314522e4029b94733387e59e6934056af0e0d1f1ca0266d2
    role: context
  - path: pages/category/observation.html
    sha256: 2dc862dd8ff18753baa2ad0972d787b09bbc20d2c035fbe47bdbfa31ad1cb432
    role: context
  - path: pages/category/other.html
    sha256: 47e346e61a0664520b2cbff0fdfb54e0278f0af2725e43b45ed48c06d6d7ea59
    role: context
  - path: pages/category/physiology.html
    sha256: 0daa32abfe48fd7f615fcb81eed43bbba7dfa981e52e4bd957c5668694caa7ae
    role: context
  - path: pages/category/quantitative_property.html
    sha256: bc934383367c8d29741bebb8764224c5018e3c58d26a5abaf088a87b6c0792dd
    role: context
  - path: pages/category/upper.html
    sha256: 93e39a22c720d7b69a0cf595137b0c0af902af1a10f9a16a7af8c47727a89185
    role: context
  - path: pages/data/traits.json
    sha256: 9d094fb6ae509c10757382aa172eeef5407899a1771d5a7abad1f59847cdaee0
    role: context
  - path: pages/graph.html
    sha256: a4af33441eccc22c48cf88b639aca4c2e6b6b9d836e4c7a336beeee0e35d8d2f
    role: context
  - path: pages/index.html
    sha256: fa0736864483ed6f729a44d8857b47c7b0a5634c6c2e18393f8717df6e15dc58
    role: context
  - path: pages/map.html
    sha256: 1b3026bc1bc8777742ea951449f7de0400c7cead798c6ac06409662e015d0c71
    role: context
  - path: pages/sequence-map.html
    sha256: 2e8b5ff2fdbe6aaa431ea3297ad422a42c2ff925c3f8f0125c8a4a122eac25c3
    role: context
  - path: pages/traits/morphology/gram_stain.html
    sha256: 2a38089db7b61c2237f9937d10e64195a7076b335660668ca133d67c068db9f2
    role: context
  - path: pages/umap.html
    sha256: b7b23f273a167a9a3bd10eb73ee1c85857d5e30562e2acc7773b752c140010cc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ea04c57626cd92f49276ddfa412e482695bc5452c7f2d4ed1c016d0b992e363
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: af2f780dc0e317754845801d55f55fdd99ad87587585724804d39cfa9e454637
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 96e55d8bbfb9041a9349e164d12437c4c92ff63c84ae72def473e6aa938cd5e4
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f5b05f5d7b3d674a3deecd834931ad91908909f1ee8fb654ce933ffa833a2e13
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7d1bd809142687eb6711074a167b0d036fb5362393e92c8ca6b412edddce91fb
    role: context
  - path: research/gram_negative-causal-research-2026-12-19.md
    sha256: a8c2bad377383fc3435fbc3cb57bd7216354d11dadf826a7e115a5945a424e17
    role: context
  - path: research/gram_negative-causal-sources-2026-12-19.json
    sha256: 71c1d6cdd0e767cd45b38f74ac32a93ede3ffa7630a29f9c60b25dfabf43c9c2
    role: context
  - path: research/gram_positive-causal-research-2026-12-19.md
    sha256: 93a98ab2a0343a2a830668fa8e5f02cea42116c9b06026a7342cffc550f42657
    role: context
  - path: research/gram_positive-causal-sources-2026-12-19.json
    sha256: add409348fc16e14f23c743249b03afd465c2e89e58d2799cdf5f019b07d29e4
    role: context
  - path: research/gram_stain-causal-research-2026-12-26.md
    sha256: ec171c594a1e0e09e7e968dd991fac1df597af3f1816ee63d121988afa8d24f3
    role: context
  - path: research/gram_stain-causal-sources-2026-12-26.json
    sha256: d00e5fd94bcc3076f3f7aab27603c9235e9375b07df1f33525ac02bffee29532
    role: context
  - path: research/gram_variable-causal-research-2026-12-19.md
    sha256: ca1877ec7ee49095fb115504b9937834ddd0b321ab37daf79a04abddc476cbee
    role: context
  - path: research/gram_variable-causal-sources-2026-12-19.json
    sha256: 0cf1efce5e5912b3ff2381789985ef1a38fa21961f70617323786289a594e492
    role: context
  - path: reviews/structured/20261219T140120Z-retention-of-primary-stain-in-bacillus-subtilis/review.md
    sha256: dfcb0555bd226e69ff42fed2621281022fe4627f54b6d4235be3c9919aef379e
    role: context
  - path: reviews/structured/20261219T140120Z-retention-of-primary-stain-in-bacillus-subtilis/review.yaml
    sha256: f21645e581ac11db14e23b96bb59a343a0c864357b7fe6aa7c058d9bafd5762f
    role: context
  - path: reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.md
    sha256: 02183c769dc4acb24d1ae327d549fbf1024a1518f088358a5adfd796245585c8
    role: context
  - path: reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.yaml
    sha256: 54e67f4ec5b785f69b1b52b36e36c4a404470c408f7f01dd3ee018f5fdff57f2
    role: context
  - path: reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.md
    sha256: 31ac2fbd8c35838a40d60acb3d03a0d3d9ac99a5e47358f626041a4eb2f25d0d
    role: context
  - path: reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.yaml
    sha256: d3002108c111b7087653baf7d3b20842688987ec986f12521c89bca4470ae533
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/review_gram_stain_graph_183.py
    sha256: 5f6acdfc3a89a282795942234413193ed94b15bf5bb4a72e77c1fb027aeb6c00
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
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
  - path: tests/fixtures/gram_stain_before_183.yaml
    sha256: 050e9bbbcff933d758b0e7195626d3041027e7ba73988a2c828005c02822020d
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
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
  - path: tests/test_review_gram_stain_graph_183.py
    sha256: d4ebf50bd39db0e0ec808a5472cc52825cca21bccc6fde11a8369e69093ddbca
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/gram_stain.yaml
  target_id: METPO:1000697
  label: gram stain
  ownership_note: Check whether each graph relation describes an observed staining
    outcome, a structural comparison or an inference. Verify the two species examples
    against direct observations and distinguish retention of the stain from the anatomy
    of the cell envelope.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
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
  - METPO:1000697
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
  - METPO:1000697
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
  - METPO:1000697
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 276 focused tests passed, including the archived migration, protection
    against overwriting the current review, outcome classes, marker comparisons and
    connectivity.
  target_ids:
  - METPO:1000697
  command: uv run --offline pytest -q --tb=short tests/test_review_gram_stain_graph_183.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1000697
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1000697
  command: just validate-strict data/traits/morphology/gram_stain.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The candidate check independently compared both species labels to the corresponding
    archived NCBI Taxonomy entries.
  target_ids:
  - METPO:1000697
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All 22 excerpts match the local articles or definitions. The candidate
    passed strict round trip, predicate, graph, snippet, taxon and discussion checks.
    Every node leads to the parent class. The standard connectivity report skips classification
    graphs.
  target_ids:
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-contrast-m5-v1659/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Only Gram stain changed in the record and priority indexes. The rendered
    graph shows all 15 nodes and 17 edges with their evidence. The changes in the
    two grounding reports agree with the node and predicate counts.
  target_ids:
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-contrast-m5-v1659/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: test-lint
  name: test lint
  status: passed
  required: true
  summary: The modified test module passed lint.
  target_ids:
  - METPO:1000697
  command: .venv/bin/ruff check tests/test_review_gram_stain_graph_183.py
  exit_code: 0
  expected_exit_code: 0
- check_id: test-format
  name: test format
  status: passed
  required: true
  summary: The modified test module passed the format check.
  target_ids:
  - METPO:1000697
  command: .venv/bin/ruff format --check tests/test_review_gram_stain_graph_183.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - METPO:1000697
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 105 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-contrast-m5-v1659/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: retention
  kind: authority
  reference: doi:10.3109/10520299609117151
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8724440&retmode=xml
    — Popescu and Doyle (1996), PubMed abstract, PMID 8724440.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: This review relates the positive reaction to the cell wall retaining the
    primary dye complex and considers the role of wall thickness.
  snapshot_sha256: 194ce7d9f4a2d594485ebd9dc709842b4990dc1b7e32a0a72d3c99f31cc43091
- evidence_id: dyecomplex
  kind: primary_source
  reference: doi:10.1128/jb.156.2.837-845.1983
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6195147&retmode=xml
    — Davies et al. (1983), PubMed abstract, PMID 6195147.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: The exchange of anions yields an insoluble dye precipitate in both reaction
    types. A platinum anion produces an analogous marker.
  snapshot_sha256: 62d7b320bdd7c6d66963d86b6ba4ca9f4a92716e2b305b293305ad696875a9e2
- evidence_id: cellcontrast
  kind: primary_source
  reference: doi:10.1128/jb.156.2.846-858.1983
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6195148&retmode=xml
    — Beveridge and Davies (1983), PubMed abstract, PMID 6195148.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: In Bacillus subtilis the labeled surface material disappeared and an internal
    marker remained. Escherichia coli lost both deposits and shed its outer membrane.
    The authors used the platinum analogue.
  snapshot_sha256: c961939597bb47a29ee587441788f9e2bbdc541feff3a38dff29cc505be83574
- evidence_id: dyeposition
  kind: primary_source
  reference: doi:10.1021/acschembio.5b00042
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25879387&retmode=xml
    — Wilhelm et al. (2015), PubMed abstract, PMID 25879387.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: Optical measurements placed crystal violet in the peptidoglycan mesh over
    the interval studied. The investigators observed no passage of the dye through
    the cytoplasmic membrane.
  snapshot_sha256: 8b3887792ec9b0d653adb05e42be344e600464289a2c191320d340000325336a
- evidence_id: rodcontrast
  kind: primary_source
  reference: doi:10.1128/jb.114.1.378-389.1973
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=4121451&retmode=xml
    — Ward and Claus (1973), PubMed abstract, PMID 4121451.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: The authors describe a Gram-positive type of wall in negatively staining
    Arthrobacter globiformis rods. Their different observations on transitional cells
    concern a second species.
  snapshot_sha256: 4a74a6eaebdd9b681a217c37bbf000825ca165b6eba4f1377c7fd1512e26867b
- evidence_id: colourarticle
  kind: authority
  reference: doi:10.1128/microbiolspec.gpp3-0044-2018
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11086966/ — The Gram-Positive
    Bacterial Cell Wall, PMID 31124431, full text in PMC, paragraph on the colors
    of the Gram reaction.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: Retained primary stain gives a purple appearance. Where little dye remains,
    the counterstain gives the visible pink or red color.
  snapshot_sha256: 6166e38d4099310d4c459965c0f80accd055aba837667117ce6c98f0f8da7b98
- evidence_id: variation
  kind: primary_source
  reference: doi:10.1128/jb.172.3.1609-1620.1990
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1689718&retmode=xml
    — Beveridge (1990), PubMed abstract, PMID 1689718.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: Mixed reactions occurred within cultures. The reported negative subset
    of 10 to 30 percent belongs to one group at a particular growth stage.
  snapshot_sha256: fd45f5d46c4ec180dcee695899e0992a599772899e8b748ddc27599cd019ff15
- evidence_id: gramtaxa
  kind: database
  reference: source:ncbi:taxonomy-gram-reactions-four-species-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1665,37928,1423,562&retmode=xml
    — NCBI Taxonomy XML, species entries 562, 1423, 1665 and 37928.
  accessed_at: '2026-12-26T10:55:05Z'
  support: supports
  summary: The first two identifiers match Escherichia coli and Bacillus subtilis.
    The rod comparison names Arthrobacter globiformis, species 1665. These are species-level
    descriptions.
  snapshot_sha256: fc6c3d0760c8f69e361bc2d5a27c251a2fa76a9b9330c28d258475622267d07d
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000697, 1000698, 1000699, 1000700
  accessed_at: '2026-12-26T10:51:23Z'
  support: supports
  summary: The three reactions are direct subclasses of Gram stain. The parent definition
    concerns retention. Some child definitions also describe wall anatomy.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 41688, 77181
  accessed_at: '2026-12-26T10:51:23Z'
  support: supports
  summary: The chloride salt and the dye cation are distinct. Neither identifies either
    of the two precipitates.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0009274, 0019867
  accessed_at: '2026-12-26T10:51:23Z'
  support: supports
  summary: The graph uses the peptidoglycan-based cell wall and outer membrane as
    anatomical locations.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: Pinned PATO terms 0000014, 0000951, 0001303
  accessed_at: '2026-12-26T10:51:23Z'
  support: supports
  summary: The graph distinguishes color, purple and variability. The observation
    of either pink or red uses the general color term.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
assessments:
- assessment_id: axis
  area: identity
  topic: What does this record classify?
  outcome: supported
  summary: The parent groups organisms by retention of the primary dye. A positive
    or negative observation concerns the visible reaction of a cell. A variable reaction
    compares cells within one culture. The inherited METPO term and the three direct
    child relationships agree with the local hierarchy.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - metpo
  - retention
  - colourarticle
  - variation
- assessment_id: chemistry
  area: evidence
  topic: Are the conventional precipitate and the microscopy marker interchangeable?
  outcome: supported
  summary: Davies and colleagues identify an insoluble precipitate in both reaction
    types. The platinum compound gives a related deposit visible by electron microscopy.
    The revision keeps the dye cation in both complexes and names each complex separately.
    Initial precipitation does not distinguish the outcomes.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - dyecomplex
  - cellcontrast
  - chebi
- assessment_id: site
  area: scope
  topic: Did the studies show that free crystal violet entered the cytoplasm?
  outcome: supported
  summary: Beveridge and Davies distinguish an internal deposit from a surface deposit.
    Their microscopy follows the platinum complex. Wilhelm and colleagues directly
    tracked crystal violet by optical methods and report no passage across the cytoplasmic
    membrane in the interval studied. These observations do not establish the location
    of free dye from the marker signal.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - cellcontrast
  - dyeposition
  - go
- assessment_id: examples
  area: evidence
  topic: Which observations support the two examples?
  outcome: supported
  summary: Bacillus subtilis lost the marker at the surface while retaining another
    deposit. Escherichia coli lost both in the same comparison. The direct comparison
    now supports both species examples. The archived NCBI records confirm their names
    and species identifiers. The claims do not extend to every strain.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - cellcontrast
  - gramtaxa
- assessment_id: anatomy
  area: graph
  topic: Does a negative reaction establish an outer membrane?
  outcome: supported
  summary: The previous edge described the outer membrane as a regulator of the parent
    class. In Escherichia coli detachment coincided with loss of marker. Ward and
    Claus report a Gram-positive type of wall in negatively staining Arthrobacter
    globiformis rods. The revised edge records an association limited to the comparison.
    A wall can contribute to retention without determining the classification on its
    own.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - cellcontrast
  - rodcontrast
  - retention
  - go
- assessment_id: color
  area: graph
  topic: Where do the visible colors come from?
  outcome: supported
  summary: The full-text passage describes retained primary color in the positive
    reaction and a second dye supplying the pink or red color in the negative reaction.
    The two color edges end at visible qualities. Only the subclass relationships
    end at the parent. Both routes and the mixed response reach it.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - colourarticle
  - retention
  - pato
  - metpo
- assessment_id: variable
  area: scope
  topic: Is the negative fraction a classification threshold?
  outcome: supported
  summary: The reported fraction pertains to a subset of cultures at a particular
    stage. A mixture of reactions in the same culture defines the class. No percentage
    threshold is inferred.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - variation
  - metpo
- assessment_id: terms
  area: grounding
  topic: What was grounded to a vocabulary?
  outcome: supported
  summary: The ontology snapshots identify four trait classes, the dye cation, two
    anatomical terms and three qualities. The two specific complexes, retention, loss
    and the counterstain role have explicit reasons for descriptive labels. A salt
    identifier would misidentify the cation or either complex.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - chebi
  - go
  - pato
  - metpo
findings: []
actions: []
links:
- research/gram_stain-causal-sources-2026-12-26.json
- research/gram_stain-causal-research-2026-12-26.md
- history/records/gram_stain/2026-12-26T105357Z-codex-157d11.yaml
- research/gram_negative-causal-sources-2026-12-19.json
- research/gram_positive-causal-sources-2026-12-19.json
- research/gram_variable-causal-sources-2026-12-19.json
- reviews/structured/20261219T140120Z-retention-of-primary-stain-in-bacillus-subtilis/review.yaml
- reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.yaml
- reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.yaml
limitations:
- Six scientific abstracts and the full-text passage on color were checked. No new
  examination of micrographs or raw measurements was made.
- The platinum complex and the dye were tracked in separate studies. The evidence
  does not identify the compartment of every retained compound.
- The contrasting species are examples. A negative reaction cannot by itself establish
  the presence of an outer membrane or measure wall thickness.
- The graph represents a classification. The visible outcomes do not imply a shared
  molecular mechanism.
- One archived registration receipt reports pending publication. Registration remains
  unverified for the other seven objects. The local catalog returned no matching entries.
  No external checks were made.
tags:
- microbiology
- morphology
- gram-stain
```
