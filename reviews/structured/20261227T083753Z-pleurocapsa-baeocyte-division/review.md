# Why are the daughters of CALU 1126 small?

- Review: 20261227T083753Z-pleurocapsa-baeocyte-division
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T08:27:00Z
- Finished UTC: 2026-12-27T08:37:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In Pleurocapsa sp. CALU 1126, successive divisions without intervening growth distribute the available material among more compartments. This explains the small size of the resulting baeocytes. The reports leave the trigger and the division machinery open.

## Scope And Provenance

Assess the new CALU 1126 example and the two physical edges and verify that the KI4 interpretation remains separate.

Selection: The existing graph explained enclosure in KI4. The two studies of CALU 1126 address a distinct question about growth between divisions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1d782973bc8330ddd5a5ed3e54b0b5ada37a00a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000672 | data/traits/morphology/baeocyte_formation.yaml | maintained | baeocyte formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000672 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000672 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000672 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000672 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000672 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000672 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000672 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000672 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000672 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000672 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000672 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000672 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000672 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000672 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000672 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000672 | The index updated the discussion of division timing in each culture. |
| validate history | passed | True | traitmech:000672 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000672 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000672 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000672 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000672 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000672 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000672 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000672 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000672 | All 968 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000672 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000672 | The three new nodes form a connected path. The physical mechanism audit rejected six negative controls. The original Waterburya graph remained intact. |
| source check | passed | True | traitmech:000672 | All four passages match the archived sources. Two microscopy abstracts support the division sequence. The collection reference links the CALU designation to the St. Petersburg collection. |
| rendered | passed | True | traitmech:000672 | One record, one discussion and one priority row changed. The page preserves the original graph and renders the CALU 1126 graph with two directed edges, the physical driver and all four excerpts. |
| taxonomy | passed | True | traitmech:000672 | All 968 examples resolve. The 91 label warnings on other records are identical to those before the change. The full culture label matches the species-rank entry for CALU 1126. |
| qc | passed | True | traitmech:000672 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000672 | All 114 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000672 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000672 | Both versions give the same 20 recommendations for pH and salinity traits. Only the baeocyte row changed. Its score rose from 15 to 18 because the queue counts the two separate graphs as components. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What distinguishes the products of multiple fission?

identity: supported. Targets: traitmech:000672.

The 2008 account contrasts baeocytes with macrocytes produced in ordinary binary fission. A two-way split can be one step in the longer sequence. One such split does not by itself identify a baeocyte.

### Which culture do the two reports describe?

grounding: supported. Targets: traitmech:000672.

Both abstracts identify Pleurocapsa sp. CALU 1126. Skopina et al. identify the collection on page 69 and give its name in reference 25 on page 76. The taxon label matches the culture designation. The collection evidence is separate from the microscopy.

### What makes the average share of cell material decrease?

graph: supported. Targets: traitmech:000672.

The first edge starts from repeated binary divisions. The cytokinesis report adds the crucial observation that intermediate cells do not grow. The average amount of cell material per compartment falls as the number of compartments rises. This inference requires no assumption about symmetry.

### How do the small compartments relate to the reproductive phenotype?

graph: supported. Targets: traitmech:000672.

The second edge connects progressive subdivision to the formation of small reproductive cells. Both abstracts name the products of multiple fission. The observed comparison of cell counts sets no universal ratio.

### Does the CALU 1126 sequence also explain the KI4 images?

scope: supported. Targets: traitmech:000672.

The graph for KI4 remains unchanged. Its images support division inside the maternal wall before release. They do not demonstrate the order or growth intervals reported for CALU 1126.

### Which claims about initiation and molecular control remain open?

evidence: unknown. Targets: traitmech:000672.

The microscopy reports share authors. Neither abstract identifies a molecular trigger. The sequence analysis establishes neither the function of a particular protein in this event nor the timing of individual divisions.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/baeocyte_formation.yaml; Definition, two examples and the two physical mechanisms | supports | The definition requires small daughter cells inside one mother cell. The Waterburya graph concerns enclosure before release. The Pleurocapsa graph concerns repeated subdivision before growth resumes. |
| prior | reviews/structured/20261226T074311Z-waterburya-baeocyte-formation/review.yaml; Original assessment of KI4 microscopy and its limits | context_only | The published KI4 images show daughters sharing a maternal outline. The previous review correctly left the sequence of individual divisions in KI4 open. |
| cytokin | PMID:18217367; Pinevich et al. (2007), PMID:18217367, English abstract, opening and final sentences | supports | Differential interference contrast and fluorescence microscopy establish the reported division sequence and the absence of growth between divisions. |
| calubirth | PMID:18365724; Pinevich et al. (2008), PMID:18365724, English abstract, first two sentences | supports | Electron microscopy identifies serial binary fissions. The comparison distinguishes baeocytes from ordinary binary-fission products. |
| calupdf | DOI:10.17816/ecogen11169-76; Skopina et al. (2013), DOI:10.17816/ecogen11169-76, printed pp. 69 and 76, first Materials and Methods paragraph, reference 25 and English summary | partial | The authors identify the source collection for CALU 1126. Their sequence comparison does not test the action of a specific protein during baeocyte formation. |
| calugenes | DOI:10.17816/ecogen11169-76; Crossref article metadata, DOI and page range | context_only | The DOI and printed pages identify the 2013 paper. Its English summary gives the culture name. |
| taxonomy | NCBITaxon:360080; obo:ncbitaxon/2026-07-12/ncbitaxon.owl, taxon label and parent | supports | The complete label identifies the culture at species rank under unclassified Pleurocapsa. The name retains the isolate designation. |
| local | Local publication catalog and retained source files; Pleurocapsa, CALU 1126, multiple fission and baeocytes | context_only | The screen returned 25 text matches. Two scientific abstracts, a study that names the collection and its bibliographic record support this focused review. |

## Limits And Additional Notes

- Only the indexed English abstracts of the microscopy studies were inspected. The original figures and individual cell measurements were outside this review.
- The overlapping author groups report on the same culture designation. Independent replication, the isolation site and stock continuity remain unverified.
- The geometric explanation does not identify a molecular trigger or specify the division sequence in Waterburya.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T083753Z-pleurocapsa-baeocyte-division
kind: record
repository: CultureBotAI/TraitMech
title: Why are the daughters of CALU 1126 small?
started_at: '2026-12-27T08:27:00Z'
finished_at: '2026-12-27T08:37:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The agent that edited the graph checked its excerpts, the taxon
    label, the collection reference and the rendered page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In Pleurocapsa sp. CALU 1126, successive divisions without intervening growth
  distribute the available material among more compartments. This explains the small
  size of the resulting baeocytes. The reports leave the trigger and the division
  machinery open.
scope:
  description: Assess the new CALU 1126 example and the two physical edges and verify
    that the KI4 interpretation remains separate.
  selection: The existing graph explained enclosure in KI4. The two studies of CALU
    1126 address a distinct question about growth between divisions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000672
  exclusions:
  - target: Reassessment of KI4 micrographs, taxonomic revision and hierarchy
    reason: The existing KI4 graph was checked for preservation. The new inference
      is restricted to the named Pleurocapsa culture.
source:
  git_revision: 1d782973bc8330ddd5a5ed3e54b0b5ada37a00a6
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: d8398491a249241b5938bf205edb01cb609f57e30af77a6d881b17b86b646b96
    role: context
  - path: app/dashboard/priority.json
    sha256: 54148c928ab10fc320cafdb2d562fdf7251b2fea122dfcd5118a377b21cab28a
    role: context
  - path: app/discussions/data.js
    sha256: 5ecc912a599dfc4a8a5457c35250ae7b923f1ec702387a140cb3843d0627720a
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
    sha256: e4a73af0f8382301706adbecac749b8e5b5ea7abb2b69a4af45eb51322f6c7bb
    role: context
  - path: data/traits/morphology/akinete.yaml
    sha256: 0c07548572094fc2da65ac9edbe7995347d498b582cf2711e6d6a312d4b540f5
    role: context
  - path: data/traits/morphology/baeocyte_formation.yaml
    sha256: f59024d1cfedeb02477c81d8c3bb408ffcc297e9f4d62e70718f68dfd9ab6cb0
    role: target
  - path: data/traits/morphology/heterocyst.yaml
    sha256: 092ac691dc8345755f1055dcbc3258c7307f62c6d90868b393119dd362955933
    role: context
  - path: data/traits/morphology/spore_forming.yaml
    sha256: c6c8dfaa9d07d22f429dba4bcd9ff931d3cc536584459e07f8da19ab8e55d93e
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/baeocyte_formation/2026-10-08T032322Z-codex-2a271c.yaml
    sha256: 460caf15440985db948f8b1c2e96e75b9575da5f855c9cb9e8821a3b85ddb02b
    role: context
  - path: history/records/baeocyte_formation/2026-12-26T073756Z-codex-476a12.yaml
    sha256: bed4188da3929771a2794bb2d507d8ac6cfdd347c771d37d7553a9e7725c480d
    role: context
  - path: history/records/baeocyte_formation/2026-12-27T083027Z-codex-2b1de9.yaml
    sha256: 0e421c22e95a4e5ed3015b03e5c9109f78b2435bf8c962a1dfbaeecc037a3dc1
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
    sha256: ef5e4e6102a076beef8c10ba717c5ba3a7290da4b2f473502ee8f8baba0091d6
    role: context
  - path: pages/category/ecology.html
    sha256: c7afe1687784c53842232df65ad5124ef8910006a72eb8fb2538c73e61cf284d
    role: context
  - path: pages/category/environment.html
    sha256: eec54cd2b554fcdd193e91e1ad5067a1d43814a074a5defc45f678277ffbd683
    role: context
  - path: pages/category/genomics.html
    sha256: 212ae874a9e17c14761cc6b4f50cb6bf6dbb020e4d6c297faff3189e62ea41fe
    role: context
  - path: pages/category/metabolism.html
    sha256: 8edf0fca898d9ecbd448277e1f418060d7f0dfd39226fa8b3cc4ddd1164f9fae
    role: context
  - path: pages/category/morphology.html
    sha256: 5b1d17c8d1678bc9efe3a1a3c083addfb089dccdd88c3cd8e5863529ade44abd
    role: context
  - path: pages/category/observation.html
    sha256: cdb9449d0ca72c0bc8ef9cab298d6aea08f77874a8de2af459bb3933ed560816
    role: context
  - path: pages/category/other.html
    sha256: d5806056c1ec8b3bc2c68cebb89c5c0213daf3b667b0e4873680f04d65b61759
    role: context
  - path: pages/category/physiology.html
    sha256: c1821b848a57a76a324b21cd2127a9e567d704e0e3104f494841341196c07167
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 086e5d25f9ac7774f08e4bef5ca979fefe136f7bc30236d92561d8b4e6c94249
    role: context
  - path: pages/category/upper.html
    sha256: a2bb4d23d7a8fad2aefcb120d72a0d8888771585ccdf210c73b8f9037bff285a
    role: context
  - path: pages/data/traits.json
    sha256: 725fca9a153319ae8e1ff55a99d561c2f53c063f8fefa95b2169d60598c517a3
    role: context
  - path: pages/graph.html
    sha256: 4e25923adcbe306350480105814dc22a970fa2b8af0907dc0aa04522996abfdf
    role: context
  - path: pages/index.html
    sha256: 66ab793bb363c31595718652cfbe3a868be283591df64165a136bb329450765e
    role: context
  - path: pages/map.html
    sha256: 858ba8c63b2d9b178ffa358c96e86eb1544cb05d3e87ff41963a0339b4df4d8d
    role: context
  - path: pages/sequence-map.html
    sha256: 3bce4b51d3ac8a1036a1da53111e6a91550c7c618009056e35c3bc44f881a733
    role: context
  - path: pages/traits/morphology/baeocyte_formation.html
    sha256: 2d234ef7a3cf407bdf6fe47f87dc38e79ef54e7f7d9a509dad48be9ed5c7e4e7
    role: context
  - path: pages/umap.html
    sha256: cf4315a48a4380259ee7512b1005364a0b5ee24ed428c703948754225cd3d6d2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3f5dbc3348f63bce657b39dce09185d9669930b73c3315fe6c60578be9f7f38f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e076e336b13f868814e28451a11cfb70e9eba864e9b8dfca0d80cbbc8b0e031c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a50b8fc45a9f6c6902cdf4fefd5277c44e688f53fcb69f1712e52572cdbba4ac
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c09e256b19908ad98e8a9ac45092fd824ff6112c8e5fa2f66bd646becea69c8b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/baeocyte_formation-causal-research-2026-12-26.md
    sha256: 2f7f2f04e031c80f4b331fe59bcaedd7ba08931e3563cda96627c07cf2828484
    role: context
  - path: research/baeocyte_formation-causal-sources-2026-12-26.json
    sha256: d9f4dc7bd1d2c86313247e514965002c61d8cf83a2f1f0d6d146224c24889256
    role: context
  - path: research/baeocyte_formation-division-research-2026-12-27.md
    sha256: 1d6fb4cf8ca0d844b4a3c4ae66a6e3a1e5f0820228678fcf0d238e867f932359
    role: context
  - path: research/baeocyte_formation-division-sources-2026-12-27.json
    sha256: 8b430dc5ccf76ffd2b1c471cfb24a7cb00270b3890a40e6170358621524f644d
    role: context
  - path: research/baeocyte_formation-mechanism-assessment-2026-12-17.json
    sha256: a7630259513c47fe6e3278ad56a1d2e0a5847ca4150657eb77d27517b00fa6d5
    role: context
  - path: research/baeocyte_formation-mechanism-assessment-2026-12-17.md
    sha256: 1dff5ce21b7be0c9da7cdbb3d79107f53fc8ad53d29b30816370878816048deb
    role: context
  - path: research/baeocyte_formation-mechanism-followup-2026-12-18.json
    sha256: d105e7787dd692314baac87bd279cc84cdc0b937b213e4770a43aec4f2eb8f19
    role: context
  - path: research/baeocyte_formation-mechanism-followup-2026-12-18.md
    sha256: 733ec7fa8376f89d54c4a676e624ba1d4b3433ba58642424ab020b655887a400
    role: context
  - path: reviews/structured/20261226T074311Z-waterburya-baeocyte-formation/review.md
    sha256: 0f539b520d8e3a19f2edb59f345af0701bfe9bfc4155b372b08ad4b245c5f587
    role: context
  - path: reviews/structured/20261226T074311Z-waterburya-baeocyte-formation/review.yaml
    sha256: 2d84eea97cb808eedd05670442af3e4f716a1211f9a4fa363fadff5a907ac636
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_baeocyte_formation_trait.py
    sha256: 242238fb1096c8bfeeaf4ce59d053cbcc423684c2e6385e9000f95200df26867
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
  - path: tests/test_add_baeocyte_formation_trait.py
    sha256: d94db955dfd16c125cef4b59a0dfa602797a6fd27b8fa299867d813fd38419e0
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
  target_id: traitmech:000672
  path: data/traits/morphology/baeocyte_formation.yaml
  label: baeocyte formation
  ownership_note: Compare the physical partitioning of the mother cell and the timing
    of release in the three named cultures. Keep each mechanism attached to its original
    microscopy and verified taxon.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - traitmech:000672
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index updated the discussion of division timing in each culture.
  target_ids:
  - traitmech:000672
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000672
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
  - traitmech:000672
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
  - traitmech:000672
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000672
  command: just validate data/traits/morphology/baeocyte_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000672
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 407 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000672
  command: uv run --offline pytest -q --tb=short tests/test_add_baeocyte_formation_trait.py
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
  - traitmech:000672
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000672
  command: just validate-strict data/traits/morphology/baeocyte_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 968 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000672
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
  - traitmech:000672
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The three new nodes form a connected path. The physical mechanism audit
    rejected six negative controls. The original Waterburya graph remained intact.
  target_ids:
  - traitmech:000672
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All four passages match the archived sources. Two microscopy abstracts
    support the division sequence. The collection reference links the CALU designation
    to the St. Petersburg collection.
  target_ids:
  - traitmech:000672
  command: Check both microscopy abstracts and the original pages naming the culture
    collection
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: One record, one discussion and one priority row changed. The page preserves
    the original graph and renders the CALU 1126 graph with two directed edges, the
    physical driver and all four excerpts.
  target_ids:
  - traitmech:000672
  command: Compare the page, discussion index, priority table and exported traits
    to the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 968 examples resolve. The 91 label warnings on other records are identical
    to those before the change. The full culture label matches the species-rank entry
    for CALU 1126.
  target_ids:
  - traitmech:000672
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000672
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 114 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000672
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
  - traitmech:000672
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the baeocyte row changed. Its score rose from 15 to 18 because the queue
    counts the two separate graphs as components. The two assertions failed on the
    same lines for both revisions.
  target_ids:
  - traitmech:000672
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/baeocyte_formation.yaml
  locator: Definition, two examples and the two physical mechanisms
  accessed_at: '2026-12-27T08:37:53Z'
  support: supports
  summary: The definition requires small daughter cells inside one mother cell. The
    Waterburya graph concerns enclosure before release. The Pleurocapsa graph concerns
    repeated subdivision before growth resumes.
  snapshot_sha256: f59024d1cfedeb02477c81d8c3bb408ffcc297e9f4d62e70718f68dfd9ab6cb0
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T074311Z-waterburya-baeocyte-formation/review.yaml
  locator: Original assessment of KI4 microscopy and its limits
  accessed_at: '2026-12-27T08:37:53Z'
  support: context_only
  summary: The published KI4 images show daughters sharing a maternal outline. The
    previous review correctly left the sequence of individual divisions in KI4 open.
  snapshot_sha256: 2d84eea97cb808eedd05670442af3e4f716a1211f9a4fa363fadff5a907ac636
- evidence_id: cytokin
  kind: primary_source
  reference: PMID:18217367
  locator: Pinevich et al. (2007), PMID:18217367, English abstract, opening and final
    sentences
  accessed_at: '2026-12-27T08:37:53Z'
  support: supports
  summary: Differential interference contrast and fluorescence microscopy establish
    the reported division sequence and the absence of growth between divisions.
  snapshot_sha256: b538e46526638278ea7605a4f11df3ee8caba7f041c4bb309d51b9b6cc976943
- evidence_id: calubirth
  kind: primary_source
  reference: PMID:18365724
  locator: Pinevich et al. (2008), PMID:18365724, English abstract, first two sentences
  accessed_at: '2026-12-27T08:37:53Z'
  support: supports
  summary: Electron microscopy identifies serial binary fissions. The comparison distinguishes
    baeocytes from ordinary binary-fission products.
  snapshot_sha256: ad6488ba4b9a47873fd1a3b84fd812564e6f40767cf1b1fd6d437e2be458d6c0
- evidence_id: calupdf
  kind: primary_source
  reference: DOI:10.17816/ecogen11169-76
  locator: Skopina et al. (2013), DOI:10.17816/ecogen11169-76, printed pp. 69 and
    76, first Materials and Methods paragraph, reference 25 and English summary
  accessed_at: '2026-12-27T08:37:53Z'
  support: partial
  summary: The authors identify the source collection for CALU 1126. Their sequence
    comparison does not test the action of a specific protein during baeocyte formation.
  snapshot_sha256: 0fd6bc13587a4c0f709060988e019116870d6987af28a3337189553661cfede9
- evidence_id: calugenes
  kind: database
  reference: DOI:10.17816/ecogen11169-76
  locator: Crossref article metadata, DOI and page range
  accessed_at: '2026-12-27T08:37:53Z'
  support: context_only
  summary: The DOI and printed pages identify the 2013 paper. Its English summary
    gives the culture name.
  snapshot_sha256: df5746e1f4585b13cf747aeb75cf228c7bf4625f46a4d025112d06b086ba5a04
- evidence_id: taxonomy
  kind: authority
  reference: NCBITaxon:360080
  locator: obo:ncbitaxon/2026-07-12/ncbitaxon.owl, taxon label and parent
  accessed_at: '2026-12-27T08:37:53Z'
  support: supports
  summary: The complete label identifies the culture at species rank under unclassified
    Pleurocapsa. The name retains the isolate designation.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: local
  kind: search
  reference: Local publication catalog and retained source files
  locator: Pleurocapsa, CALU 1126, multiple fission and baeocytes
  accessed_at: '2026-12-27T08:37:53Z'
  support: context_only
  summary: The screen returned 25 text matches. Two scientific abstracts, a study
    that names the collection and its bibliographic record support this focused review.
  snapshot_sha256: 1d60da13685d4fffb5aa342bc5271940f82b79689ac7c2356ae63b83d15be64c
  search_scope: Screened 2,094 catalog rows and 8,856 text units in 6,269 objects.
    The search could not read 249 objects and skipped 13 oversized files and five
    oversized members. Text layers only. Included hidden and ignored paths under sources
    and cached catalog objects by digest. Skipped acquisition metadata files, symlinks
    in the source archive, files above 48 MiB and members above 16 MiB. Selected ZIP
    text members only. No OCR, nested archives, raw sequence analysis or retrieval.
assessments:
- assessment_id: trait
  area: identity
  topic: What distinguishes the products of multiple fission?
  outcome: supported
  summary: The 2008 account contrasts baeocytes with macrocytes produced in ordinary
    binary fission. A two-way split can be one step in the longer sequence. One such
    split does not by itself identify a baeocyte.
  target_ids:
  - traitmech:000672
  evidence_ids:
  - record
  - calubirth
  - cytokin
- assessment_id: example
  area: grounding
  topic: Which culture do the two reports describe?
  outcome: supported
  summary: Both abstracts identify Pleurocapsa sp. CALU 1126. Skopina et al. identify
    the collection on page 69 and give its name in reference 25 on page 76. The taxon
    label matches the culture designation. The collection evidence is separate from
    the microscopy.
  target_ids:
  - traitmech:000672
  evidence_ids:
  - cytokin
  - calubirth
  - calupdf
  - calugenes
  - taxonomy
- assessment_id: driver
  area: graph
  topic: What makes the average share of cell material decrease?
  outcome: supported
  summary: The first edge starts from repeated binary divisions. The cytokinesis report
    adds the crucial observation that intermediate cells do not grow. The average
    amount of cell material per compartment falls as the number of compartments rises.
    This inference requires no assumption about symmetry.
  target_ids:
  - traitmech:000672
  evidence_ids:
  - record
  - cytokin
  - calubirth
- assessment_id: product
  area: graph
  topic: How do the small compartments relate to the reproductive phenotype?
  outcome: supported
  summary: The second edge connects progressive subdivision to the formation of small
    reproductive cells. Both abstracts name the products of multiple fission. The
    observed comparison of cell counts sets no universal ratio.
  target_ids:
  - traitmech:000672
  evidence_ids:
  - record
  - cytokin
  - calubirth
- assessment_id: transfer
  area: scope
  topic: Does the CALU 1126 sequence also explain the KI4 images?
  outcome: supported
  summary: The graph for KI4 remains unchanged. Its images support division inside
    the maternal wall before release. They do not demonstrate the order or growth
    intervals reported for CALU 1126.
  target_ids:
  - traitmech:000672
  evidence_ids:
  - record
  - prior
  - cytokin
- assessment_id: limits
  area: evidence
  topic: Which claims about initiation and molecular control remain open?
  outcome: unknown
  summary: The microscopy reports share authors. Neither abstract identifies a molecular
    trigger. The sequence analysis establishes neither the function of a particular
    protein in this event nor the timing of individual divisions.
  target_ids:
  - traitmech:000672
  evidence_ids:
  - cytokin
  - calubirth
  - calupdf
  - local
findings: []
actions: []
links:
- research/baeocyte_formation-division-sources-2026-12-27.json
- research/baeocyte_formation-division-research-2026-12-27.md
- history/records/baeocyte_formation/2026-12-27T083027Z-codex-2b1de9.yaml
- research/baeocyte_formation-causal-sources-2026-12-26.json
- research/baeocyte_formation-mechanism-assessment-2026-12-17.json
- research/baeocyte_formation-mechanism-followup-2026-12-18.json
- reviews/structured/20261226T074311Z-waterburya-baeocyte-formation/review.yaml
limitations:
- Only the indexed English abstracts of the microscopy studies were inspected. The
  original figures and individual cell measurements were outside this review.
- The overlapping author groups report on the same culture designation. Independent
  replication, the isolation site and stock continuity remain unverified.
- The geometric explanation does not identify a molecular trigger or specify the division
  sequence in Waterburya.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- morphology
- physical-mechanism
```
