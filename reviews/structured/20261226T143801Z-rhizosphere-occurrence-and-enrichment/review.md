# Does frequent detection establish enrichment around roots?

- Review: 20261226T143801Z-rhizosphere-occurrence-and-enrichment
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T14:31:18Z
- Finished UTC: 2026-12-26T14:38:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The chickpea report supports occurrence in the rhizosphere. The wheat study gives separate evidence for frequency and enrichment. The Arabidopsis study distinguishes three compartments and the effects of soil type. These observations support the revised habitat classification.

## Scope And Provenance

Check the sampling locations, the species example and the support for each association in the revised graph.

Selection: The two components of the earlier graph included several claims about a common mechanism. Each edge lacked a source excerpt. The original example referred to a genus review.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8e5f9efd84054f53562639291cacde9f648a6f45.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000051 | data/traits/ecology/rhizosphere_association.yaml | maintained | rhizosphere association |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000051 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000051 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000051 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000051 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000051 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000051 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000051 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000051 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000051 | The incremental audit reused the verified inventory. The superseded contextual protein node had no accession or protein example. The set of protein accessions did not change. |
| ground nodes | passed | True | traitmech:000051 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000051 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000051 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000051 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000051 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000051 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000051 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000051 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000051 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000051 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000051 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000051 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000051 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000051 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000051 | The structural canonical example audit passed with live resolution disabled. The species identifier, scientific name and rank were checked against a local NCBI response. |
| discussion and provenance tests | passed | True | traitmech:000051 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000051 | All 17 evidence occurrences matched text in archived abstracts. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000051 | Verified the six article identifiers against PubMed records, checked the cited text and confirmed the species entry. The isolate report and the community studies address different questions. |
| product comparison | passed | True | traitmech:000051 | Checked the rendered graph, examples and evidence, graph coverage, changes in grounding counts and the priority change for this record. The revised graph is connected and retains its identifier. |
| qc | passed | True | traitmech:000051 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000051 | The 95 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which region does the class denote?

identity: supported. Targets: traitmech:000051.

The rhizosphere is the soil immediately influenced by the root. The Arabidopsis study distinguishes this region from bulk soil and the interior of the root.

### Does the compartment alone explain differences in community composition?

scope: supported. Targets: traitmech:000051.

The Arabidopsis communities also differed by the source soil in each compartment. The wheat authors identified location and land use history as important factors.

### Does the frequency threshold establish enrichment near roots?

evidence: supported. Targets: traitmech:000051.

A taxon detected frequently in bulk soil could meet the frequency criterion. Enrichment around roots was reported separately for groups of bacteria and fungi. A third observation concerned abundant bacteria on wheat roots across soil histories.

### What supports the species example?

nomenclature: supported. Targets: traitmech:000051.

The earlier review concerns the genus. The chickpea abstract names NBRI2650 and its habitat. The archived taxonomy entry confirms the species label and rank. It does not provide an independent identification of the isolate.

### Which relationships can the occurrence data support?

graph: supported. Targets: traitmech:000051.

The graph links observations of the isolate and the surveyed communities to the habitat. None of these observations establishes a universal mechanism for reaching it. The source inventory records the three unverified citations separately.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| roots | doi:10.1038/nrmicro3109; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24056930&amp;retmode=xml — Indexed review abstract, opening sentence. | supports | The review places the rhizosphere at the interface between plant roots and soil. |
| soilreview | doi:10.1038/nrmicro.2017.87; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=28824177&amp;retmode=xml — Indexed review abstract, variation among samples. | supports | The authors describe changes in soil community composition across sites and over time. |
| arab | doi:10.1038/nature11237; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22859206&amp;retmode=xml — Indexed study abstract, compartment definitions and community comparisons. | supports | The study distinguishes the zone surrounding a root from its interior. Communities also differed by soil type in each compartment. |
| wheat | doi:10.1128/AEM.02135-19; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=31862727&amp;retmode=xml — Indexed study abstract, enrichment, core membership and abundance. | supports | The authors compare enrichment among bacterial and fungal groups. The frequency criterion allows detections in rhizosphere or bulk soil samples. A separate result describes abundant root-associated bacteria across soil backgrounds. |
| rootreview | doi:10.1146/annurev.phyto.39.1.461; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=11701873&amp;retmode=xml — Indexed review abstract for PMID 11701873, description of a model genus. | supports | The original citation discusses Pseudomonas as a model for root colonization. It does not identify the chickpea isolate in the abstract. |
| chickpea | doi:10.1139/w02-054; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=12224558&amp;retmode=xml — Indexed study abstract, first sentence. | supports | The authors identify Pseudomonas fluorescens NBRI2650 as an isolate from the chickpea rhizosphere. The observation is specific to the material they studied. |
| econames | source:ncbi:taxonomy-microbial-habitat-examples-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=335992,294,562,818&amp;retmode=xml — Archived NCBI Taxonomy entry 294, scientific name and rank. | supports | The species entry agrees with the name Pseudomonas fluorescens used by the study. The entry alone cannot establish the current identity of a particular isolate. |
| oldclaims | Earlier references for molecular claims in the rhizosphere graph; DOI 10.3389/fpls.2024.1491495, DOI 10.3390/biology13020095 and DOI 10.1093/femsre/fuad066 | unknown | This check did not verify the cited articles. Their identifiers remain in the inventory of earlier edges. |

## Limits And Additional Notes

- This review used six archived abstracts and one taxonomic response. It covers the reported observations and their interpretation. It does not independently assess the full study methods or data.
- The species name follows the original report. The archived entry verifies the species label and rank only. It supplies no evidence for reclassifying NBRI2650.
- The three earlier citations concerning mechanisms were not independently verified. The source inventory retains their identifiers. The classification does not require every organism in this habitat to use the same process.
- Local catalog lookups returned no matches for the seven archived identifiers. Earlier registration receipts were pending. No acquisition or registration was attempted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T143801Z-rhizosphere-occurrence-and-enrichment
kind: record
repository: CultureBotAI/TraitMech
title: Does frequent detection establish enrichment around roots?
started_at: '2026-12-26T14:31:18Z'
finished_at: '2026-12-26T14:38:01Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the sampling compartments, the wording
    of the wheat frequency criterion and the attribution of the chickpea isolate.
    The earlier edges were reviewed individually.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The chickpea report supports occurrence in the rhizosphere. The wheat study
  gives separate evidence for frequency and enrichment. The Arabidopsis study distinguishes
  three compartments and the effects of soil type. These observations support the
  revised habitat classification.
scope:
  description: Check the sampling locations, the species example and the support for
    each association in the revised graph.
  selection: The two components of the earlier graph included several claims about
    a common mechanism. Each edge lacked a source excerpt. The original example referred
    to a genus review.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000051
  exclusions:
  - target: Mechanisms of root colonization
    reason: The reported distributions cannot establish a common route to this habitat.
      Three citations for the earlier molecular claims remain unverified.
  - target: Reclassification of a historical isolate
    reason: The archived taxonomy entry confirms the species label. The strain designation
      comes from the study.
source:
  git_revision: 8e5f9efd84054f53562639291cacde9f648a6f45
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
    sha256: fe213c1bef9c156d561c92ac24c2a7255e4e342308a2bbe9fff168cffbcb42ab
    role: context
  - path: app/dashboard/priority.json
    sha256: 46de0eda4cc32dfe7b567431060ab16d2d4cd7f48171d6eb563fe41a7f1e3222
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
    sha256: bc5b1385976ead705df75ca7c276257b44446f37903b5e719c2263da5e9a6c74
    role: context
  - path: data/traits/ecology/free_living.yaml
    sha256: c6898cc285b9e3c241f100d6c1aa1cbd6f5bb3edcb65a571c6dfb5359ff068fc
    role: context
  - path: data/traits/ecology/habitat_association.yaml
    sha256: 2934857c4f4b9880ccb44ef4d47c0af86c6a2fe663ac8cc63a53f4c769758b07
    role: context
  - path: data/traits/ecology/rhizosphere_association.yaml
    sha256: 2cc5bd87a9d08fe42334c5a343bffc9ecde22a1ba167123672e7bf44d8251e44
    role: target
  - path: data/traits/ecology/soil_dwelling.yaml
    sha256: 9560bc7f560f9f97dab1ffe2cb930feda57eac65ed732215425b1c1f0d434515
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
  - path: history/records/rhizosphere_association/2026-12-26T143232Z-codex-09bebe.yaml
    sha256: a1382fc354688017e1d092947510dab33715d8d160039e87f3b87ffe467ddf3e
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
    sha256: 764f3f9bcde3ff238cd258d8a0e3eb818966f83c1f2b7e9220852811e345976c
    role: context
  - path: pages/category/ecology.html
    sha256: 4e9ca668509b8509d2302d02fd03bc4439bb1d559310deb10b44054251503176
    role: context
  - path: pages/category/environment.html
    sha256: 8f438be4c5d47538d51b4ac26a701e4ceaeba45c38d5e0cd7259f5f27bf3c01c
    role: context
  - path: pages/category/genomics.html
    sha256: 20d191548611bfa8e4fac8f12bda445789aa60ce792b2ad65cefbc2818a1cc64
    role: context
  - path: pages/category/metabolism.html
    sha256: 4221012c57501ebff813bfe4b990362f1bbf5675d60b7effcd0ffa99ba2d29da
    role: context
  - path: pages/category/morphology.html
    sha256: a43bfbc74beebc3734147be3e8e3e99e0f7c4aff35cb86210fe00f4a16dd6f19
    role: context
  - path: pages/category/observation.html
    sha256: 21bf1de302a6e2b6c2536bdbcd1fc12c43878cb6769dfdb23631ebde3efcf19b
    role: context
  - path: pages/category/other.html
    sha256: 831bf4eb3a08eb3c081d9c2c418802008859c6d65c1894c97dbd099a206aab55
    role: context
  - path: pages/category/physiology.html
    sha256: 507cdfc3f3ae549a9812129712bedfc6fd9a4fe3d90dbf0e087491e96c6a8aa5
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 0b2532fb5ac0175364414b2b56896dfc1d25b31a8d72f2fb4fe7fa103bebdae1
    role: context
  - path: pages/category/upper.html
    sha256: bf77da32861302c4a5576505f3df0b080bbad6f69f3488e291a5d09c6bbcc535
    role: context
  - path: pages/data/traits.json
    sha256: 4f6c6fbefe47e6499808138c6a1f0413fd42270fd9528b2b111ef43e6102e40b
    role: context
  - path: pages/graph.html
    sha256: e44b04558eca1aae3930a6e531e37bf6ebdb254acceca5fc1c979053896ebf41
    role: context
  - path: pages/index.html
    sha256: eba7e74635e86f49ebc49fb8468237e290be733033c0b1ea6fa51e6ecdce2326
    role: context
  - path: pages/map.html
    sha256: 0727d5c522505a4a33e8d7cd00aa05541b00fe1294d33cf871a3c922f1ff3e75
    role: context
  - path: pages/sequence-map.html
    sha256: 00454816bdc84c85eb839e238fbdf469b851fe9bfc79b3b206ec7d30f864ec4c
    role: context
  - path: pages/traits/ecology/rhizosphere_association.html
    sha256: a6066fab9a5a7329eafb8318bc2703d029306953465ca8f39eb7ad5a777be89f
    role: context
  - path: pages/umap.html
    sha256: 892ee2f84a38004647536a4ff958e16da4ae2ca6870fcce329fe6d75c0b7d825
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 75a411ce9df2836e76c711e536c0e2f374ad28e147ae067b4864aca67920fab0
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 70d730a52d9fed5f8209094e87901d40a10865ef2df03ce2b119802511c2dd74
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 435e2bf85e20e2b7aa0cfd2616088942c97bc924ca6a0244d5550a6c2abd17ec
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/rhizosphere_association-compartment-research-2026-12-26.md
    sha256: 01d2df1fb491b7bf7b016cb86cfded828c134258e45919495b7ee3d685f28589
    role: context
  - path: research/rhizosphere_association-compartment-sources-2026-12-26.json
    sha256: e84b2547ecf93abff3efe898e28316a05e5861ec69502d6e8e908580ece15839
    role: context
  - path: research/traits/ecology/rhizosphere_association-deep-research-falcon.md
    sha256: 76d9de13495dc5d24c4c508c220d1f141e95042ffa9495ae532f53ab93e1edbc
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diatom_perizonium_production_trait.py
    sha256: 1b4cc6636b2db9f1d8be823c359765eb23b378c3e2277d9a05a6afd106204cfd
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
  path: data/traits/ecology/rhizosphere_association.yaml
  target_id: traitmech:000051
  label: rhizosphere association
  ownership_note: Check that the evidence locates microbes in soil influenced by roots
    and separates this habitat from bulk soil, the root surface and the root interior.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. The superseded contextual
    protein node had no accession or protein example. The set of protein accessions
    did not change.
  target_ids:
  - traitmech:000051
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000051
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
  - traitmech:000051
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
  - traitmech:000051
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
  - traitmech:000051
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
  - traitmech:000051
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
  - traitmech:000051
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000051
  command: just validate-strict data/traits/ecology/rhizosphere_association.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The species identifier, scientific name and rank were checked against a local
    NCBI response.
  target_ids:
  - traitmech:000051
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
  - traitmech:000051
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All 17 evidence occurrences matched text in archived abstracts. The guarded
    round trip, graph, predicate, example, snippet and discussion checks passed.
  target_ids:
  - traitmech:000051
  command: .venv/bin/python .temp/causal-20261210/rhizosphere-sampling-m5-v1680/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the six article identifiers against PubMed records, checked the
    cited text and confirmed the species entry. The isolate report and the community
    studies address different questions.
  target_ids:
  - traitmech:000051
  command: .venv/bin/python .temp/causal-20261210/rhizosphere-sampling-m5-v1680/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered graph, examples and evidence, graph coverage, changes
    in grounding counts and the priority change for this record. The revised graph
    is connected and retains its identifier.
  target_ids:
  - traitmech:000051
  command: .venv/bin/python .temp/causal-20261210/rhizosphere-sampling-m5-v1680/verify_products.py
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
  - traitmech:000051
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 95 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000051
  command: .venv/bin/python .temp/causal-20261210/rhizosphere-sampling-m5-v1680/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: roots
  kind: prior_review
  reference: doi:10.1038/nrmicro3109
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24056930&retmode=xml
    — Indexed review abstract, opening sentence.
  accessed_at: '2026-12-26T14:31:18Z'
  support: supports
  summary: The review places the rhizosphere at the interface between plant roots
    and soil.
  snapshot_sha256: 0e30a28160c5ac4b507f7a54cf599124c5829af3256fbb16a16df28936ccaa3c
- evidence_id: soilreview
  kind: prior_review
  reference: doi:10.1038/nrmicro.2017.87
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28824177&retmode=xml
    — Indexed review abstract, variation among samples.
  accessed_at: '2026-12-26T14:31:18Z'
  support: supports
  summary: The authors describe changes in soil community composition across sites
    and over time.
  snapshot_sha256: e8ae7e9a2ceef7f541ca20ab88d6fb84a854fdefbe57b7b7df7aea289bc755bd
- evidence_id: arab
  kind: primary_source
  reference: doi:10.1038/nature11237
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22859206&retmode=xml
    — Indexed study abstract, compartment definitions and community comparisons.
  accessed_at: '2026-12-26T14:31:18Z'
  support: supports
  summary: The study distinguishes the zone surrounding a root from its interior.
    Communities also differed by soil type in each compartment.
  snapshot_sha256: dfd298802876d1513979f588c0b9ef8e59188f9537d33448a59c94a50ef6945f
- evidence_id: wheat
  kind: primary_source
  reference: doi:10.1128/AEM.02135-19
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31862727&retmode=xml
    — Indexed study abstract, enrichment, core membership and abundance.
  accessed_at: '2026-12-26T14:31:18Z'
  support: supports
  summary: The authors compare enrichment among bacterial and fungal groups. The frequency
    criterion allows detections in rhizosphere or bulk soil samples. A separate result
    describes abundant root-associated bacteria across soil backgrounds.
  snapshot_sha256: cca4337459e7d5936fba1f55274a1a839f881a3d6216635840b54e7823c7ef72
- evidence_id: rootreview
  kind: prior_review
  reference: doi:10.1146/annurev.phyto.39.1.461
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11701873&retmode=xml
    — Indexed review abstract for PMID 11701873, description of a model genus.
  accessed_at: '2026-12-26T14:31:18Z'
  support: supports
  summary: The original citation discusses Pseudomonas as a model for root colonization.
    It does not identify the chickpea isolate in the abstract.
  snapshot_sha256: 0e5f953d2e330189749ad2099e7c13a893af17601d5ada2d13df5ae388a0e16e
- evidence_id: chickpea
  kind: primary_source
  reference: doi:10.1139/w02-054
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12224558&retmode=xml
    — Indexed study abstract, first sentence.
  accessed_at: '2026-12-26T14:31:18Z'
  support: supports
  summary: The authors identify Pseudomonas fluorescens NBRI2650 as an isolate from
    the chickpea rhizosphere. The observation is specific to the material they studied.
  snapshot_sha256: 71080fe1e9f1e152beefb2c581f2c076da7ee2279495cc94c4d5b00197b57357
- evidence_id: econames
  kind: database
  reference: source:ncbi:taxonomy-microbial-habitat-examples-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=335992,294,562,818&retmode=xml
    — Archived NCBI Taxonomy entry 294, scientific name and rank.
  accessed_at: '2026-12-26T14:31:18Z'
  support: supports
  summary: The species entry agrees with the name Pseudomonas fluorescens used by
    the study. The entry alone cannot establish the current identity of a particular
    isolate.
  snapshot_sha256: a53f92e89145a893f0db46f15241c5a977b9fe33d50ead120163d20b07928b1d
- evidence_id: oldclaims
  kind: search
  reference: Earlier references for molecular claims in the rhizosphere graph
  locator: DOI 10.3389/fpls.2024.1491495, DOI 10.3390/biology13020095 and DOI 10.1093/femsre/fuad066
  accessed_at: '2026-12-26T14:31:50Z'
  support: unknown
  summary: This check did not verify the cited articles. Their identifiers remain
    in the inventory of earlier edges.
  snapshot_sha256: 38fd6048f5a23c03ca4b6c611b20b763344488a833fcefc2ec15f2a1ce5a3ccf
  search_scope: Searched 1,983 local catalog entries and worktree text including hidden
    and ignored paths for the three DOI suffixes. The 159 file matches were records,
    reports, configuration, generated pages, research summaries or working copies
    and queues. No binary or alternate identifier search.
assessments:
- assessment_id: compartment
  area: identity
  topic: Which region does the class denote?
  outcome: supported
  summary: The rhizosphere is the soil immediately influenced by the root. The Arabidopsis
    study distinguishes this region from bulk soil and the interior of the root.
  target_ids:
  - traitmech:000051
  evidence_ids:
  - roots
  - arab
- assessment_id: background
  area: scope
  topic: Does the compartment alone explain differences in community composition?
  outcome: supported
  summary: The Arabidopsis communities also differed by the source soil in each compartment.
    The wheat authors identified location and land use history as important factors.
  target_ids:
  - traitmech:000051
  evidence_ids:
  - arab
  - wheat
  - soilreview
- assessment_id: frequency
  area: evidence
  topic: Does the frequency threshold establish enrichment near roots?
  outcome: supported
  summary: A taxon detected frequently in bulk soil could meet the frequency criterion.
    Enrichment around roots was reported separately for groups of bacteria and fungi.
    A third observation concerned abundant bacteria on wheat roots across soil histories.
  target_ids:
  - traitmech:000051
  evidence_ids:
  - wheat
- assessment_id: organism
  area: nomenclature
  topic: What supports the species example?
  outcome: supported
  summary: The earlier review concerns the genus. The chickpea abstract names NBRI2650
    and its habitat. The archived taxonomy entry confirms the species label and rank.
    It does not provide an independent identification of the isolate.
  target_ids:
  - traitmech:000051
  evidence_ids:
  - chickpea
  - rootreview
  - econames
- assessment_id: scope
  area: graph
  topic: Which relationships can the occurrence data support?
  outcome: supported
  summary: The graph links observations of the isolate and the surveyed communities
    to the habitat. None of these observations establishes a universal mechanism for
    reaching it. The source inventory records the three unverified citations separately.
  target_ids:
  - traitmech:000051
  evidence_ids:
  - roots
  - arab
  - wheat
  - chickpea
  - oldclaims
findings: []
actions: []
links:
- research/rhizosphere_association-compartment-sources-2026-12-26.json
- research/rhizosphere_association-compartment-research-2026-12-26.md
- history/records/rhizosphere_association/2026-12-26T143232Z-codex-09bebe.yaml
limitations:
- This review used six archived abstracts and one taxonomic response. It covers the
  reported observations and their interpretation. It does not independently assess
  the full study methods or data.
- The species name follows the original report. The archived entry verifies the species
  label and rank only. It supplies no evidence for reclassifying NBRI2650.
- The three earlier citations concerning mechanisms were not independently verified.
  The source inventory retains their identifiers. The classification does not require
  every organism in this habitat to use the same process.
- Local catalog lookups returned no matches for the seven archived identifiers. Earlier
  registration receipts were pending. No acquisition or registration was attempted.
tags:
- microbiology
- ecology
- rhizosphere
```
