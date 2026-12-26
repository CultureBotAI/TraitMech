# Which evidence connects PnbA from strain 168 to carboxylesterase activity?

- Review: 20261226T122759Z-pnba-hydrolysis
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T12:18:10Z
- Finished UTC: 2026-12-26T12:27:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The gene study establishes the reaction products and the later paper identifies the source of the strain 168 enzyme. The graph represents hydrolysis with a carboxylate and a balancing proton. The separate activity panel cannot establish protein identity.

## Scope And Provenance

Check seven edges, each chemical participant, the protein assignment and the scope of both examples.

Selection: The earlier graph used a domain for the enzyme and omitted water and both components of the acid product. The earlier citation for strain 168 did not establish that strain.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2ae258a45e9d203cc4ffaf413346cf6be8c5a601.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000156 | data/traits/physiology/carboxylesterase_activity.yaml | maintained | carboxylesterase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000156 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000156 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000156 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000156 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000156 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000156 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000156 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000156 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000156 | The amended protein use was checked against the P37967 archive. The incremental audit found zero findings in 612 uses. |
| ground nodes | passed | True | traitmech:000156 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000156 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000156 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000156 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000156 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000156 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000156 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000156 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000156 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000156 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000156 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000156 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000156 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000156 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000156 | The structural canonical example audit passed with ontology lookups disabled. Live NCBITaxon resolution was skipped. The archived P37967 protein supplies the strain 168 identifier. The other taxon retains its earlier identification. |
| candidate | passed | True | traitmech:000156 | The candidate passed the guarded write and round trip, graph, predicate, snippet and discussion checks. All 19 excerpts matched their archived sources. The single protein example matches the cited strain 168 taxon. |
| reaction balance | passed | True | traitmech:000156 | Five ChEBI formulas give a neutral sum on each side with both organic groups accounted for. A sixth term confirms that the free acid has the composition of the carboxylate plus the proton. The GO definition cites RHEA:21164. |
| protein snapshots | passed | True | traitmech:000156 | Only the PnbA use changed. The native UniProt resolver read the archived P37967 entry. The remaining inventory rows were unchanged. |
| product comparison | passed | True | traitmech:000156 | The rendered page reproduces all eight nodes and seven edges, the protein example and the scope. The record and priority indexes changed only for this trait. The protein coverage report remained unchanged. |
| qc | passed | True | traitmech:000156 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000156 | The 91 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the trait describe?

identity: supported. Targets: traitmech:000156.

The phenotype belongs to a cell producing an active enzyme. GO:0106435 describes the catalytic function. The physiological parent remains appropriate for the cellular phenotype.

### Which paper identifies strain 168?

grounding: supported. Targets: traitmech:000156.

The gene study identifies the species, gene and reaction products. The bibliography for P37967 associates that study with NRRL B8079. Qiao and colleagues identify strain 168 as the source of their parent enzyme. P37967 matches pnbA, taxon 224308 and proteome UP000001570.

### How specific is the family assignment?

grounding: supported. Targets: traitmech:000156.

IPR002018 describes a domain within P37967. IPR050309 identifies the type-B family. The gene study establishes specificity for the example. Other family members may have different substrates.

### Why use carboxylesterase activity?

graph: supported. Targets: traitmech:000156.

P37967 carries the partial classification 3.1.1.- and an electronic cholinesterase annotation. The latter concerns acylcholine. The two functions share a broader parent. Hydrolysis to the corresponding acid and para-nitrobenzyl alcohol supports the carboxylesterase reaction used here.

### How does the reported acid relate to the charged equation?

graph: supported. Targets: traitmech:000156.

The acyl group stays with the carboxylate and the other organic group appears in the alcohol. Including water as an input and a proton as an output balances atoms and charge. Zock and colleagues report the free acid without specifying its ionization. The equation implies no change in cellular pH.

### Which activity can be attributed to a specific protein?

scope: supported. Targets: traitmech:000156.

The later paper reports the purified parent separately. Its two reporter names preclude a confident assignment of the tabulated rate to either compound. The separate C4 and C8 tests in Corynebacterium resistens do not identify the proteins behind the positive reactions.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| pnbgene | doi:10.1016/0378-1119(94)90630-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7828905&amp;retmode=xml — Zock and colleagues, PMID 7828905, abstract. | supports | The authors link pnbA to a Bacillus subtilis carboxylesterase and identify a free acid and para-nitrobenzyl alcohol as products. The abstract does not specify strain 168. |
| menthyl | doi:10.1039/d3ra00490b; https://pmc-oa-opendata.s3.amazonaws.com/PMC10068921.1/PMC10068921.1.xml — Qiao and colleagues, PMC10068921, abstract, activity assay and Table 3. | supports | The abstract names B. subtilis 168 and the table reports activity of the purified parent enzyme in a separate column. The assay text names a para-nitrophenyl ester and the table footnote names a para-nitrobenzyl ester. These are different molecules. The graph assigns no rate to either compound. |
| carboxyec | source:iubmb:ec-3-1-1-1-html; https://iubmb.qmul.ac.uk/enzyme/EC3/1/1/1.html — NC-IUBMB EC 3.1.1.1, name and reaction. | supports | The reaction consumes an ester and water and produces an alcohol and a carboxylate. This display omits the proton shown by GO. |
| charged | source:quickgo:go-0106435-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0106435 — GO:0106435, definition and its source cross-reference. | supports | The GO equation includes a proton with the carboxylate and alcohol. The archived definition cites RHEA:21164. The corresponding local ontology term gives the same reaction. |
| pnbref | source:uniprot:p37967-json; https://rest.uniprot.org/uniprotkb/P37967.json — UniProtKB P37967, version 147. Gene, organism, function, bibliography and database matches. | supports | The reviewed protein belongs to strain 168, and the entry associates the Zock paper with NRRL B8079. The partial EC number 3.1.1.- and the electronic annotation for cholinesterase activity do not establish the measured reaction. |
| family | source:interpro:ipr050309-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050309/ — InterPro IPR050309, entry name and type. | supports | The type-B carboxylesterase/lipase family includes P37967. The specificity in this graph applies to PnbA. |
| typeb | source:interpro:ipr002018-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002018/ — InterPro IPR002018, entry name and type. | supports | The former grounding identifies a domain. P37967 has separate matches to the family and the domain. |
| panel | source:pmc:PMC1233995-derived-text; https://pmc.ncbi.nlm.nih.gov/articles/PMC1233995/ — Otsuka and colleagues, PMC1233995, archived text extraction, biochemical results at line 209. | supports | The C4 and C8 tests were positive in Corynebacterium resistens. That result does not identify a particular enzyme. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The physiological parent describes an organismal phenotype. An enzyme function alone does not establish an equivalent class. |
| chebi | CHEBI 254; Pinned CHEBI terms 33308, 15377, 30879, 29067, 15378, 33575 | supports | The ester and water have the same combined formula and net charge as the alcohol, carboxylate and hydron. The neutral carboxylic acid provides a separate check. |
| go | GO releases/2026-07-26; Pinned GO terms 0106435, 0052689, 0004104 | supports | Both carboxylesterase activity and cholinesterase activity are children of carboxylic ester hydrolase activity. The former matches the products reported for PnbA. |

## Limits And Additional Notes

- The gene study was available as an abstract. A database bibliography supplies its strain association. Only the later study explicitly attributes its parent enzyme to strain 168. Neither source establishes the native cellular rate or physiological substrate.
- The Rhea identifier comes from GO. The chemical checks use local ChEBI formulas and charges. The generic organic groups represent two distinct positions in the ester.
- The panel was checked against a derived text capture. The offline catalog matched its earlier shared record. The remaining seven objects had no local catalog matches by identifier. No external lookup or registration was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T122759Z-pnba-hydrolysis
kind: record
repository: CultureBotAI/TraitMech
title: Which evidence connects PnbA from strain 168 to carboxylesterase activity?
started_at: '2026-12-26T12:18:10Z'
finished_at: '2026-12-26T12:27:59Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the primary gene study abstract and the
    later article against the annotated strain, family, protein and reaction records,
    then recalculated chemical balance from ChEBI.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The gene study establishes the reaction products and the later paper identifies
  the source of the strain 168 enzyme. The graph represents hydrolysis with a carboxylate
  and a balancing proton. The separate activity panel cannot establish protein identity.
scope:
  description: Check seven edges, each chemical participant, the protein assignment
    and the scope of both examples.
  selection: The earlier graph used a domain for the enzyme and omitted water and
    both components of the acid product. The earlier citation for strain 168 did not
    establish that strain.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000156
  exclusions:
  - target: Substrate-specific kinetics
    reason: The methods and table specify different reporters.
  - target: Native cellular rate
    reason: The parent enzyme measurement concerns purified protein.
source:
  git_revision: 2ae258a45e9d203cc4ffaf413346cf6be8c5a601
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
    sha256: 612b6b672fdb901aa9e3b324b1736d2322ecfd1c411ff589ca4bb064f25afd15
    role: context
  - path: app/dashboard/priority.json
    sha256: b94d1dedfca56e0b8060f4fa89c9ca8873577018613bb8271a4c5d17a4971a16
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
    sha256: 5f6369c4bb4ca87f0a622ea92533ec45ae4e951cf98a5952f72c237f3ec30469
    role: context
  - path: data/traits/physiology/carboxylesterase_activity.yaml
    sha256: a2c02c138e9970a5ab4e4f1077f022ca47aa49867737f9c945e334ec43339942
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
  - path: history/records/carboxylesterase_activity/2026-09-12T034320Z-codex-18c9a6.yaml
    sha256: 6a01c4059f457a698f91a550a7bc842574a85fd35117c390e6dff83681833a35
    role: context
  - path: history/records/carboxylesterase_activity/2026-12-26T122137Z-codex-03f0f7.yaml
    sha256: a871524319ac12aa2c0f030fb4a5da0d255db30bd76f499b27fb9ec1e984ac3d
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
    sha256: 12a5f7c0fa5ae5b37d95d88bd73d8fddb0e2f5a692514ae30dc29052e287a08f
    role: context
  - path: pages/category/ecology.html
    sha256: ac196256cdccc13b74aa39497d2b1af4290d6db293df02d5dd2e38033108f24c
    role: context
  - path: pages/category/environment.html
    sha256: 202c3c5ba522efc9c3346375c45a4340cb604e22f2d157c313a268f73c1f073f
    role: context
  - path: pages/category/genomics.html
    sha256: a17a502eb8e2df1965c29a45fb9ba35f491973d945573f212eabf13085297e77
    role: context
  - path: pages/category/metabolism.html
    sha256: 03164a5fe46d8ab6df8c7f6b4578b8711e690661ae284d75dabf56ab095e152b
    role: context
  - path: pages/category/morphology.html
    sha256: 3a7e7e0393df8c8743cc94cf75ee40890a6ade18b6d284bffab647498205a6e1
    role: context
  - path: pages/category/observation.html
    sha256: 75410b0cf4ccc7d799d06ef38e4134976c1f76e6b73d5513bb229cc7fd6614ce
    role: context
  - path: pages/category/other.html
    sha256: d9e3b33e9dee3512570ea15e485835fcb9e08c35ca80f6dd982c09798c4d9979
    role: context
  - path: pages/category/physiology.html
    sha256: bcf5bd7fbe0203a6d70268afdb95dc8d4e3b3465671216a52fa6bd5c4b08c6ad
    role: context
  - path: pages/category/quantitative_property.html
    sha256: bb30cde391cec6b1f0fb1f570453bfeaae5008a9b0a1ecf11211eac8d1c10a6f
    role: context
  - path: pages/category/upper.html
    sha256: de4b899a9958018098748883501f9d3ac498cda18714ef76157f3aa646aac380
    role: context
  - path: pages/data/traits.json
    sha256: 36ce25731f5df62572aafeddc0ab4918d41457bcf9153cb73029faa5fda1d74b
    role: context
  - path: pages/graph.html
    sha256: 969d208127665f50c7d1ad424e4d67858ae8e5752660f840b27c6f5cf2a35482
    role: context
  - path: pages/index.html
    sha256: 06b91bab749bb680225af10b51369ee84c293f5ad1e0db0b13fdcc1ed724afa0
    role: context
  - path: pages/map.html
    sha256: 3576bfe15fddaf8e1383fc9c19078a3248504670c9f831863726ad81b59def17
    role: context
  - path: pages/sequence-map.html
    sha256: 804cddb4293503a8362d1e40d3a5a4a3827f68d3b34e45715cd5b8339f27d502
    role: context
  - path: pages/traits/physiology/carboxylesterase_activity.html
    sha256: 0cfd0bbe1dc41e381093f890eba7c14fd1dfe501f8330f3af05b1a1950f2948d
    role: context
  - path: pages/umap.html
    sha256: dd6c90ecc6f2123a8d048e5b0d9c5f4fb025554abea475f49b8ffcc2a746391a
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 84f2e68d324484bd979dbcb4e2688897d9ffc339c2a123506ea80e53d2860209
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c63cfbbaf5357d4341c13b63d4ccb179557e666c35c2c9c67a28761dd136ed50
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
    sha256: 4187cdf790656cc9ce28e35674c1e8c92f2473eb5748a13e7fb51faa739a6f1e
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c56a76fb7481a120b5c9fdf9b6cc717a28df39d27b473d9244da4aa41f91e5ca
    role: context
  - path: research/carboxylesterase_activity-causal-research-2026-12-26.md
    sha256: abfb3d34ac29a610e8d2530e6aebafddcab078fb4e7fb1475c21640eec4b56bd
    role: context
  - path: research/carboxylesterase_activity-causal-sources-2026-12-26.json
    sha256: e7cf9aba3624b2da7ac9f9026fb065392964cceb9a43595e803120a04e04d80a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_carboxylesterase_activity_trait.py
    sha256: 756cd90cde0bb1a4ad20fe42c2971b39a12e6e1de992c6914c3c75f2bb29939e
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/carboxylesterase_activity.yaml
  target_id: traitmech:000156
  label: carboxylesterase activity
  ownership_note: Trace ester hydrolysis to both products in Bacillus subtilis. Separate
    the catalytic protein from family assignments and organism-level esterase screens.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The amended protein use was checked against the P37967 archive. The incremental
    audit found zero findings in 612 uses.
  target_ids:
  - traitmech:000156
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000156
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
  - traitmech:000156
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
  - traitmech:000156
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
  - traitmech:000156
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
  - traitmech:000156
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
  - traitmech:000156
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000156
  command: just validate-strict data/traits/physiology/carboxylesterase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    Live NCBITaxon resolution was skipped. The archived P37967 protein supplies the
    strain 168 identifier. The other taxon retains its earlier identification.
  target_ids:
  - traitmech:000156
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the guarded write and round trip, graph, predicate,
    snippet and discussion checks. All 19 excerpts matched their archived sources.
    The single protein example matches the cited strain 168 taxon.
  target_ids:
  - traitmech:000156
  command: .venv/bin/python .temp/causal-20261210/ester-hydrolysis-m5-v1667/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-balance
  name: reaction balance
  status: passed
  required: true
  summary: Five ChEBI formulas give a neutral sum on each side with both organic groups
    accounted for. A sixth term confirms that the free acid has the composition of
    the carboxylate plus the proton. The GO definition cites RHEA:21164.
  target_ids:
  - traitmech:000156
  command: .venv/bin/python .temp/causal-20261210/ester-hydrolysis-m5-v1667/terms.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshots
  name: protein snapshots
  status: passed
  required: true
  summary: Only the PnbA use changed. The native UniProt resolver read the archived
    P37967 entry. The remaining inventory rows were unchanged.
  target_ids:
  - traitmech:000156
  command: .venv/bin/python .temp/causal-20261210/ester-hydrolysis-m5-v1667/local_protein.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page reproduces all eight nodes and seven edges, the protein
    example and the scope. The record and priority indexes changed only for this trait.
    The protein coverage report remained unchanged.
  target_ids:
  - traitmech:000156
  command: .venv/bin/python .temp/causal-20261210/ester-hydrolysis-m5-v1667/verify_products.py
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
  - traitmech:000156
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 91 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000156
  command: .venv/bin/python .temp/causal-20261210/ester-hydrolysis-m5-v1667/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: pnbgene
  kind: primary_source
  reference: doi:10.1016/0378-1119(94)90630-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7828905&retmode=xml
    — Zock and colleagues, PMID 7828905, abstract.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The authors link pnbA to a Bacillus subtilis carboxylesterase and identify
    a free acid and para-nitrobenzyl alcohol as products. The abstract does not specify
    strain 168.
  snapshot_sha256: fcd6b6ae50c8f5751e240c02f0f40b8a1fbf8217011bd2c7235a82d7a6330c61
- evidence_id: menthyl
  kind: primary_source
  reference: doi:10.1039/d3ra00490b
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10068921.1/PMC10068921.1.xml
    — Qiao and colleagues, PMC10068921, abstract, activity assay and Table 3.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The abstract names B. subtilis 168 and the table reports activity of the
    purified parent enzyme in a separate column. The assay text names a para-nitrophenyl
    ester and the table footnote names a para-nitrobenzyl ester. These are different
    molecules. The graph assigns no rate to either compound.
  snapshot_sha256: b64ced0745323da69603f95a16334d898e24fd3c0f08156252dd8ea025216b55
- evidence_id: carboxyec
  kind: authority
  reference: source:iubmb:ec-3-1-1-1-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/1/1/1.html — NC-IUBMB EC 3.1.1.1, name
    and reaction.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The reaction consumes an ester and water and produces an alcohol and a
    carboxylate. This display omits the proton shown by GO.
  snapshot_sha256: 872aedf105f0d8dbc51a361244bd37d0a9a6cbf2b8aa017728493ed1e45eef65
- evidence_id: charged
  kind: database
  reference: source:quickgo:go-0106435-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0106435 —
    GO:0106435, definition and its source cross-reference.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The GO equation includes a proton with the carboxylate and alcohol. The
    archived definition cites RHEA:21164. The corresponding local ontology term gives
    the same reaction.
  snapshot_sha256: da5d954bf68c0804ed5663a9ae547a72c5f17dcf091ae736b3c8a3e651ab3b40
- evidence_id: pnbref
  kind: database
  reference: source:uniprot:p37967-json
  locator: https://rest.uniprot.org/uniprotkb/P37967.json — UniProtKB P37967, version
    147. Gene, organism, function, bibliography and database matches.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The reviewed protein belongs to strain 168, and the entry associates the
    Zock paper with NRRL B8079. The partial EC number 3.1.1.- and the electronic annotation
    for cholinesterase activity do not establish the measured reaction.
  snapshot_sha256: fe7ccbfc338bd52cbfeaff7b5288b3c36e45a6dbca506d1b1742e1a6ceb61385
- evidence_id: family
  kind: database
  reference: source:interpro:ipr050309-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050309/ — InterPro
    IPR050309, entry name and type.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The type-B carboxylesterase/lipase family includes P37967. The specificity
    in this graph applies to PnbA.
  snapshot_sha256: 5b37f5a566f1f977c0e6957f47f1d2f5f6a7e79866e43c7924679a7dd8a1b1bc
- evidence_id: typeb
  kind: database
  reference: source:interpro:ipr002018-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002018/ — InterPro
    IPR002018, entry name and type.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The former grounding identifies a domain. P37967 has separate matches to
    the family and the domain.
  snapshot_sha256: d8512662d39e455d5609023f48b13da5bffab8ec11ad06c89e0b25614a43b55a
- evidence_id: panel
  kind: primary_source
  reference: source:pmc:PMC1233995-derived-text
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1233995/ — Otsuka and colleagues,
    PMC1233995, archived text extraction, biochemical results at line 209.
  accessed_at: '2026-12-26T12:22:11Z'
  support: supports
  summary: The C4 and C8 tests were positive in Corynebacterium resistens. That result
    does not identify a particular enzyme.
  snapshot_sha256: 3356550e9b21305f2a495640e8ae2a85cd382d5e24ab011c67a80164a8f6d0b9
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T12:18:10Z'
  support: supports
  summary: The physiological parent describes an organismal phenotype. An enzyme function
    alone does not establish an equivalent class.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 33308, 15377, 30879, 29067, 15378, 33575
  accessed_at: '2026-12-26T12:18:10Z'
  support: supports
  summary: The ester and water have the same combined formula and net charge as the
    alcohol, carboxylate and hydron. The neutral carboxylic acid provides a separate
    check.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0106435, 0052689, 0004104
  accessed_at: '2026-12-26T12:18:10Z'
  support: supports
  summary: Both carboxylesterase activity and cholinesterase activity are children
    of carboxylic ester hydrolase activity. The former matches the products reported
    for PnbA.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: record
  area: identity
  topic: What does the trait describe?
  outcome: supported
  summary: The phenotype belongs to a cell producing an active enzyme. GO:0106435
    describes the catalytic function. The physiological parent remains appropriate
    for the cellular phenotype.
  target_ids:
  - traitmech:000156
  evidence_ids:
  - metpo
  - carboxyec
  - go
- assessment_id: strain
  area: grounding
  topic: Which paper identifies strain 168?
  outcome: supported
  summary: The gene study identifies the species, gene and reaction products. The
    bibliography for P37967 associates that study with NRRL B8079. Qiao and colleagues
    identify strain 168 as the source of their parent enzyme. P37967 matches pnbA,
    taxon 224308 and proteome UP000001570.
  target_ids:
  - traitmech:000156
  evidence_ids:
  - pnbgene
  - menthyl
  - pnbref
- assessment_id: family
  area: grounding
  topic: How specific is the family assignment?
  outcome: supported
  summary: IPR002018 describes a domain within P37967. IPR050309 identifies the type-B
    family. The gene study establishes specificity for the example. Other family members
    may have different substrates.
  target_ids:
  - traitmech:000156
  evidence_ids:
  - family
  - typeb
  - pnbref
  - pnbgene
- assessment_id: function
  area: graph
  topic: Why use carboxylesterase activity?
  outcome: supported
  summary: P37967 carries the partial classification 3.1.1.- and an electronic cholinesterase
    annotation. The latter concerns acylcholine. The two functions share a broader
    parent. Hydrolysis to the corresponding acid and para-nitrobenzyl alcohol supports
    the carboxylesterase reaction used here.
  target_ids:
  - traitmech:000156
  evidence_ids:
  - pnbgene
  - pnbref
  - charged
  - go
  - carboxyec
- assessment_id: balance
  area: graph
  topic: How does the reported acid relate to the charged equation?
  outcome: supported
  summary: The acyl group stays with the carboxylate and the other organic group appears
    in the alcohol. Including water as an input and a proton as an output balances
    atoms and charge. Zock and colleagues report the free acid without specifying
    its ionization. The equation implies no change in cellular pH.
  target_ids:
  - traitmech:000156
  evidence_ids:
  - chebi
  - go
  - pnbgene
  - carboxyec
  - charged
- assessment_id: scope
  area: scope
  topic: Which activity can be attributed to a specific protein?
  outcome: supported
  summary: The later paper reports the purified parent separately. Its two reporter
    names preclude a confident assignment of the tabulated rate to either compound.
    The separate C4 and C8 tests in Corynebacterium resistens do not identify the
    proteins behind the positive reactions.
  target_ids:
  - traitmech:000156
  evidence_ids:
  - menthyl
  - panel
findings: []
actions: []
links:
- research/carboxylesterase_activity-causal-sources-2026-12-26.json
- research/carboxylesterase_activity-causal-research-2026-12-26.md
- history/records/carboxylesterase_activity/2026-12-26T122137Z-codex-03f0f7.yaml
limitations:
- The gene study was available as an abstract. A database bibliography supplies its
  strain association. Only the later study explicitly attributes its parent enzyme
  to strain 168. Neither source establishes the native cellular rate or physiological
  substrate.
- The Rhea identifier comes from GO. The chemical checks use local ChEBI formulas
  and charges. The generic organic groups represent two distinct positions in the
  ester.
- The panel was checked against a derived text capture. The offline catalog matched
  its earlier shared record. The remaining seven objects had no local catalog matches
  by identifier. No external lookup or registration was performed.
tags:
- microbiology
- physiology
- carboxylesterase
```
