# Do changes in the position or number of kinetocysts show discharge?

- Review: 20261227T212812Z-kinetocyst-localization
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T21:20:07Z
- Finished UTC: 2026-12-27T21:28:12Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Arrowheads in one image identify kinetocysts and in another mark regions of weak tubulin staining. The two features occupy different sites. Neither the staining nor the decline in visible organelle number establishes how the contents leave the cell.

## Scope And Provenance

Review evidence for a physical or molecular link from organelle movement, attachment or ring expansion to kinetocyst discharge.

Selection: The record separates contraction from ejection. Its proposed mechanism needs evidence that the observed changes mark the release of material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f8ab472d2765d2e9fea439e42eebedc674be846d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000687 | data/traits/physiology/kinetocyst_discharge.yaml | maintained | kinetocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000687 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000687 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000687 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000687 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000687 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000687 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000687 | The discussion distinguishes organelle position and retraction from ejection. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000687 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000687 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000687 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000687 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000687 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000687 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000687 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000687 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000687 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000687 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000687 | The validator accepted the discussion and rejected a missing reference and invalid values for support, status and kind. |
| source check | passed | True | traitmech:000687 | All five passages match the archived texts. A second text extraction required joining a word split over two lines on printed page 44. Nine readings of the published figures agreed with the visual count of marks. |
| rendered | passed | True | traitmech:000687 | The page includes the five new passages and the earlier two are unchanged. The only change to the full export is the kinetocyst record. |
| taxonomy | passed | True | traitmech:000687 | The local database has the recorded file identity and ontology version. All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000687 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000687 | All 133 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000687 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000687 | All priority rows are identical. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### Which event counts as discharge?

identity: supported. Targets: traitmech:000687.

Material must pass from the kinetocyst to the cell exterior. A shorter projection or a granule that moves along it is insufficient to identify that event.

### Do the labels follow the same objects after retraction?

evidence: supported. Targets: traitmech:000687.

The eight arrowheads in Figure 1A identify kinetocysts. The single arrow in B shows apparent widening. The difference between these counts cannot be read as seven lost organelles.

### Can weak staining mark a site of discharge?

evidence: supported. Targets: traitmech:000687.

The 27 arrowheads and 10 arrows in Figure 6 point to two kinds of feature. The caption explicitly distinguishes their positions. The suggested role for severing concerns contraction. The stack is a spatial view with no time ordering.

### Can a lower count show release?

evidence: supported. Targets: traitmech:000687.

There is less visible axopodium when the projection shortens. No observation ties an individual disappearing granule to extracellular material. The industrial discharge mentioned in the introduction is unrelated.

### Can a physical trigger in a related graph explain discharge?

graph: supported. Targets: traitmech:000687.

Two graph edges cite the same paper for a response to fluid movement. Each concerns withdrawal of axopodia. Their six citation entries come from one study of retraction. The figures do not identify a corresponding release event.

### Does attachment explain the trigger?

graph: unknown. Targets: traitmech:000687.

The ordered membrane domain is observed. The abstract proposes a role in preventing premature fusion. It leaves open whether and how this restraint changes when the organelle empties.

### Does the ring or its cargo account for ejection?

graph: unknown. Targets: traitmech:000687.

The 96 units describe the structure in isolated material. The observation during feeding leaves the order of expansion and release unresolved. Labelling the filaments leaves their role in ejection and the link to a specific sequence open.

## Findings

### release: The observation of ejection still lacks a demonstrated cause

major / open / confirmed; issue key: kinetocyst-discharge-ejection-driver.

Sites of weak tubulin staining differ from kinetocyst locations. The effect of membrane attachment on fusion and the direction of force between the expanding ring and the filaments are unresolved. The protein signal cannot establish which sequence drives release.

## Recommended Actions And Acceptance Checks

### trace-release

Look for direct evidence of a physical or molecular cause of release in the observed organism.

- Verify that the proposed cause precedes and accounts for outward movement of the contents. Distinguish recognition and intact organelle transport from ejection.
- For a protein claim, verify the link to a specific sequence and a functional role in release. Restrict any strain claim to a documented stock.
- Check the key for each figure. Require evidence that material crossed the cell surface before treating a change in organelle count or position as discharge.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/kinetocyst_discharge.yaml; Definition, organism example and open discussion | supports | The phenotype concerns release of kinetocyst contents to the exterior of the cell. The canonical example identifies the heliozoan as the predator. |
| before | https://doi.org/10.4467/16890027ap.20.001.12157; Ikeda et al. (2020), Results on page 3 and Figure 1A–B on page 4 | supports | Arrowheads label organelles on the extended projection. The arrow after retraction indicates apparent widening. The figure does not track the contents of any one organelle. |
| positions | https://doi.org/10.4467/16890027ap.20.001.12157; Ikeda et al., Figure 6 on page 8 | supports | Arrowheads in the projection of 161 optical sections indicate areas of weak tubulin staining. The caption reports that these differ in position from the kinetocysts identified by arrows in the light micrograph. |
| breaks | https://doi.org/10.4467/16890027ap.20.001.12157; Ikeda et al., Discussion on page 11 | supports | The authors speculate that microtubules might be severed in areas of weak staining. The paper concerns contraction and the distribution of tubulin. |
| movement | https://protistology.jp/journal/jjp38/007-108.pdf; Khan, Arikawa and Suzaki (2005), printed pages 44–45, PDF pages 38–39 | supports | The authors describe fewer kinetocysts and slower organelle movement as axopodia shorten. The report gives no count per unit length or observation of individual release events. |
| membrane | https://doi.org/10.1515/znc-1976-3-418; Bardele (1976), indexed abstract, PMID 134561 | supports | The microscopy identifies ordered membrane domains to which organelles attach. The author interprets attachment as a possible restraint on fusion. |
| ring | https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf; Wan and Suzaki (2020), abstract O-BPA06, pages 11–12 | supports | Isolated kinetocysts have a ring with 96 repeating units. During feeding the ring expands and the contents spread. The relative timing is unresolved. |
| filaments | https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf; Wan and Suzaki, last lines of O-BPA06 | supports | MVP was detected on filaments. The authors propose that they recognize prey. The antibody observation does not identify a cause of ejection. |
| symbols | research/kinetocyst_discharge-localization-sources-2026-12-27.json; Figure comparison and nine checks of the printed annotations | supports | The four counts were stable across three rendering resolutions and three thresholds. The counts describe printed symbols and carry no inference about abundance. |
| prior | reviews/structured/20261226T203426Z-kinetocyst-filaments/review.yaml; Earlier review of the labelled filaments | context_only | The previous assessment records the absence of a demonstrated link between the labelled protein and the strain-specific entry. This question remains open. |
| projection | data/traits/physiology/rapid_axopodial_contraction.yaml; rapid_axopodial_contraction_fluid_stimulus | context_only | This graph uses the paper for the link from fluid movement to coordinated withdrawal of cell projections. The cited endpoint is a change in length. |
| cellular | data/traits/physiology/cellular_contraction.yaml; cellcon_heliozoan_projection_withdrawal | context_only | This graph uses the paper for the link from fluid movement to coordinated withdrawal of cell projections. The cited endpoint is a change in length. |

## Limits And Additional Notes

- The two illustrated panels were available for the tubulin study. The counted symbols do not estimate cell-level abundance. The nine digital checks use the same published images.
- The attachment study was checked at abstract level. The two proceedings contributions are short accounts. This review did not resolve the stock or sequence in the feeding study.
- The local catalog lookup by object digest returned no match for the four sources. This review used the archived files linked to the previous source inventory.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T212812Z-kinetocyst-localization
kind: record
repository: CultureBotAI/TraitMech
title: Do changes in the position or number of kinetocysts show discharge?
started_at: '2026-12-27T21:20:07Z'
finished_at: '2026-12-27T21:28:12Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original figures and caption keys,
    checked the printed marks across rendering settings and compared each added passage
    with the archived source.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Arrowheads in one image identify kinetocysts and in another mark regions
  of weak tubulin staining. The two features occupy different sites. Neither the staining
  nor the decline in visible organelle number establishes how the contents leave the
  cell.
scope:
  description: Review evidence for a physical or molecular link from organelle movement,
    attachment or ring expansion to kinetocyst discharge.
  selection: The record separates contraction from ejection. Its proposed mechanism
    needs evidence that the observed changes mark the release of material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000687
  exclusions:
  - target: Stock identity and sequence validation
    reason: These images do not establish a link to a particular protein entry.
source:
  git_revision: f8ab472d2765d2e9fea439e42eebedc674be846d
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
    sha256: 4e6bd652192e9723b228d78dfddc5b47a1d5b6d6f2db56e06fdd1e7c51268083
    role: context
  - path: app/dashboard/priority.json
    sha256: 3f632e77c702fa713e5ff7ae7c30f7aeb42d0cd3f1c79d75411b7a3cb3ad02e7
    role: context
  - path: app/discussions/data.js
    sha256: 1236c0f3514904716f4b0fd6793cafb41bc5005913b123601e1e165b89488644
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
    sha256: 3d7aa6913c912e1d289315652dbc2d97b834b62e242fc086ffa08d885a46d427
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 7f63aefce5c5392c4282ad06e76a395084a3423dbf1581c7d110d110c1306ef8
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: e0c6d858b8676566655b64c2a8b1ebcfdf69d8c7051c1ce46ab0a7550ef9a9d7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 383b287210445fa7e77db4d9d02770800b2d6b8dd8d08289663c362a0eb49597
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: cb19d6a13271472dd007a36e1389b16665377317a59fc8cf2165ae5007c1b631
    role: target
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 7dfaf1a798036eb1e2c08972b9447937768fd57f4064e76d18f6a95873ce7140
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 09ded6349c9a26a9cbbc4916cb5c9878f7035c5295b083c6afc5b080e12b7aad
    role: context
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/kinetocyst_discharge/2026-10-10T040828Z-codex-84fa36.yaml
    sha256: 4fddebe2ab6f3f557f954d11c4a83ad3f4c715e6523585ad660fb2804477992c
    role: context
  - path: history/records/kinetocyst_discharge/2026-12-26T091606Z-codex-c3e3d8.yaml
    sha256: 8e0a812092766a64ebad8ff48fa0d5b96b9ec19f2bc24aa191b7ec8993b2b226
    role: context
  - path: history/records/kinetocyst_discharge/2026-12-26T202906Z-codex-e70229.yaml
    sha256: 3a90a50b85e7a93977ff31a00e4f4b0dd99b4e56daa523e28f4400f5c2b508fe
    role: context
  - path: history/records/kinetocyst_discharge/2026-12-27T212202Z-codex-cc9ba6.yaml
    sha256: 557a28fe3ad89d7be4301d41f8441724a189a544e81d298ed8cc2b43d12e5a45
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
    sha256: 608eb31b822f996d41f4d1521967a4d907b6e560c54151820ce8f8e71fb97a00
    role: context
  - path: pages/category/ecology.html
    sha256: 6fb787da212e1a35b6bbaa3078d234f3731e6768cc3ff9757535cb0a44f4840b
    role: context
  - path: pages/category/environment.html
    sha256: a330f18b4d531f2e778ea6805d5df9909d7fd9427375af2022cba60328ee62da
    role: context
  - path: pages/category/genomics.html
    sha256: 967897a08f457149d69e849c70a8ea1b540426d73c1f2b167dfbdf4f36d0a1f8
    role: context
  - path: pages/category/metabolism.html
    sha256: 3fd300e521c003e535849ef04bd5b1d3ee4c1dc963d20bd64a2ff919da2c3ad2
    role: context
  - path: pages/category/morphology.html
    sha256: 5365ee634223d7f2616685e78e716a08640f9c7562dbbdc8fb11e6fa68ad7555
    role: context
  - path: pages/category/observation.html
    sha256: 78f5bd4cd527b56ed495a0ed4d209fcf02a0f1099a8e2d5ae2ae2e861ab290d0
    role: context
  - path: pages/category/other.html
    sha256: 260878af9a936629112f6f1d0d7aec9cab221688e200b3662097d76396372e2c
    role: context
  - path: pages/category/physiology.html
    sha256: e357a7675275a2caed66839b2cbe44e410a47ac2852f6d4fee0086008a02e7dc
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 240a074fe1e9eee3e545544f897478c76ea1e1e1de9dd66cc860b169ecc0d6b5
    role: context
  - path: pages/category/upper.html
    sha256: fbd6f20a5d9dd562f2f6863bd91a57bceee48acd945ade31a44b8b1c820c3a42
    role: context
  - path: pages/data/traits.json
    sha256: fa138ef0f2bc78e9b07f2dcd39b3ca35ab471771e3c7d297bd62d0296bc40332
    role: context
  - path: pages/graph.html
    sha256: 862410da2f3eea44854557ba04ff24ccc8331dd24595783f748b9ada2018c6cd
    role: context
  - path: pages/index.html
    sha256: 7ef1ab27e50156f1bb439b6aeb0809a215da87b52bb9d16f051f31b15f35cdc6
    role: context
  - path: pages/map.html
    sha256: 652ba82099ab411e161129b635e12cfb5d4a1ac2cb4b740d70c55034bfab2600
    role: context
  - path: pages/sequence-map.html
    sha256: 26e0c0eccc746f8f57e8afbc6beb2fb3a31a3a11e371c870f5dcb57471100c53
    role: context
  - path: pages/traits/physiology/kinetocyst_discharge.html
    sha256: be1de9b123abcc721b29636ee0a4f0c54ee28bf441dc15263c69c7ea5c1e57a7
    role: context
  - path: pages/umap.html
    sha256: 24dae381b9f42f0932b7c3b1ee333b60502b4c3d2cc58333e4e01ffce250bce8
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ff6830849e93fccd213907a8f1cfa9e6b52d7ff05aba99514d8cfcb621458b7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 79eff9b23f1602853bcf3fb7b340143075f8093b4dda360d8a391fd34c345fc5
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
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/kinetocyst_discharge-cargo-research-2026-12-26.md
    sha256: a62aeb095410b9f1bf2b95acc1b4545ccc819a280471070645328e61f974365c
    role: context
  - path: research/kinetocyst_discharge-cargo-sources-2026-12-26.json
    sha256: 919d7fca9bcb7aa66ca60afc0b5b2d66e9f329ad30a148004c58eca2c0158e06
    role: context
  - path: research/kinetocyst_discharge-evidence-research-2026-12-26.md
    sha256: cfa972c3fa1dc72ca8e30012e435d140a98c016457e367cd90d8514f2696c72f
    role: context
  - path: research/kinetocyst_discharge-evidence-sources-2026-12-26.json
    sha256: 30cb6ffe6a55f34064207221ad411f8d9adace8a78ec24a7cc40654690d91ebf
    role: context
  - path: research/kinetocyst_discharge-localization-research-2026-12-27.md
    sha256: 54b83fb67a8503707c957163467d52364a1b5ac9029e729fd30260a1a151157a
    role: context
  - path: research/kinetocyst_discharge-localization-sources-2026-12-27.json
    sha256: f6b325da226c2ea398b09397a5cdc790dd2b959be58f379dc7dc66a79486f32d
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 2ba685dc6a90fe7ed89899d9ee1ca27667262d884c4ca05483103ee7f46ee827
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.md
    sha256: 82b1fba905833838d8208b5165dc04e405fb0b05f159a49c3f097da8c20dc23b
    role: context
  - path: research/rapid_axopodial_contraction-example-research-2026-12-26.md
    sha256: 8711b96b184f1788154ead406f31ec3b12bc6c69cfdff3642e4f1b00ba270165
    role: context
  - path: research/rapid_axopodial_contraction-example-sources-2026-12-26.json
    sha256: 40ad4f51f32d8a445bc1019d23ed349df2c419623bd62cb54da45f690b0c60a3
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
    sha256: 1492eba197d53f7b857ff473e9a4cfdcab596c9d11aced9cd7d901a0daafcc78
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7b81947e1f2be2ea20d31021b18407d961b986fd75a07c2438f0a5cc412e0992
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.json
    sha256: fdce1a41b7f437ade1aa42a3bd1a08d5199ad6da02196ea0859d359e8e1afc9e
    role: context
  - path: reviews/structured/20261010T042421Z-kinetocyst-discharge/review.md
    sha256: c6722b4a3103c925862c51a6b2127ba2b1402b156e423d5afe22d9bcbf87885f
    role: context
  - path: reviews/structured/20261010T042421Z-kinetocyst-discharge/review.yaml
    sha256: 760f28b25e7cf8c149e20cc93235767832b0a04b9007c1d9bccec7f90da594da
    role: context
  - path: reviews/structured/20261226T092127Z-kinetocyst-ring-expansion/review.md
    sha256: 2a53e31edbd13f85a2ef6e6210cf33e78c6fc28407fb982b263a7b2ccef63d46
    role: context
  - path: reviews/structured/20261226T092127Z-kinetocyst-ring-expansion/review.yaml
    sha256: 8878111f8b0665593b2c6cccd1c7641552d5a6049017d94403eeda95b4606de6
    role: context
  - path: reviews/structured/20261226T203426Z-kinetocyst-filaments/review.md
    sha256: b88d3a530a82b83e8ac73ce9558d8e48b40e315c497f6b6dac6b0a15a71022e5
    role: context
  - path: reviews/structured/20261226T203426Z-kinetocyst-filaments/review.yaml
    sha256: 679084b788d58af655931547b7cca00c639e39f2dd4ab7a42486764efb39d480
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_kinetocyst_discharge_trait.py
    sha256: 6c152f7da5117d5ee7c5e82b49c72e1a85a36dd8d93553b7be86d4998a11fcf6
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_kinetocyst_discharge_trait.py
    sha256: 5989ec0e9d6eaf7dcbbaa5dee2d4dadb327e44ceac6d8a8adcbba699e6a5a0d6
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
  target_id: traitmech:000687
  path: data/traits/physiology/kinetocyst_discharge.yaml
  label: kinetocyst discharge
  ownership_note: Check how the microscopy distinguishes the position and movement
    of kinetocysts, axopodial retraction, and release of contents into the exterior.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000687
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion distinguishes organelle position and retraction from ejection.
    All 1,075 other discussions are unchanged.
  target_ids:
  - traitmech:000687
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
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
  - traitmech:000687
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
  - traitmech:000687
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000687
  command: just validate data/traits/physiology/kinetocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000687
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
  - traitmech:000687
  command: uv run --offline pytest -q --tb=short tests/test_add_kinetocyst_discharge_trait.py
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
  - traitmech:000687
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000687
  command: just validate-strict data/traits/physiology/kinetocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000687
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000687
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator accepted the discussion and rejected a missing reference
    and invalid values for support, status and kind.
  target_ids:
  - traitmech:000687
  command: Validate the proposed discussion and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All five passages match the archived texts. A second text extraction required
    joining a word split over two lines on printed page 44. Nine readings of the published
    figures agreed with the visual count of marks.
  target_ids:
  - traitmech:000687
  command: Read the captions, identify the printed symbols and recheck five passages
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page includes the five new passages and the earlier two are unchanged.
    The only change to the full export is the kinetocyst record.
  target_ids:
  - traitmech:000687
  command: Compare the discussion and export with the saved record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 979 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000687
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000687
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 133 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000687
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
  - traitmech:000687
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: All priority rows are identical. The same two assertions failed on the
    preceding revision, which also recommended combining 20 pH and salinity records.
  target_ids:
  - traitmech:000687
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/kinetocyst_discharge.yaml
  locator: Definition, organism example and open discussion
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: The phenotype concerns release of kinetocyst contents to the exterior of
    the cell. The canonical example identifies the heliozoan as the predator.
  snapshot_sha256: cb19d6a13271472dd007a36e1389b16665377317a59fc8cf2165ae5007c1b631
- evidence_id: before
  kind: primary_source
  reference: https://doi.org/10.4467/16890027ap.20.001.12157
  locator: Ikeda et al. (2020), Results on page 3 and Figure 1A–B on page 4
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: Arrowheads label organelles on the extended projection. The arrow after
    retraction indicates apparent widening. The figure does not track the contents
    of any one organelle.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: positions
  kind: primary_source
  reference: https://doi.org/10.4467/16890027ap.20.001.12157
  locator: Ikeda et al., Figure 6 on page 8
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: Arrowheads in the projection of 161 optical sections indicate areas of
    weak tubulin staining. The caption reports that these differ in position from
    the kinetocysts identified by arrows in the light micrograph.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: breaks
  kind: primary_source
  reference: https://doi.org/10.4467/16890027ap.20.001.12157
  locator: Ikeda et al., Discussion on page 11
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: The authors speculate that microtubules might be severed in areas of weak
    staining. The paper concerns contraction and the distribution of tubulin.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: movement
  kind: primary_source
  reference: https://protistology.jp/journal/jjp38/007-108.pdf
  locator: Khan, Arikawa and Suzaki (2005), printed pages 44–45, PDF pages 38–39
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: The authors describe fewer kinetocysts and slower organelle movement as
    axopodia shorten. The report gives no count per unit length or observation of
    individual release events.
  snapshot_sha256: 651f205e67fd21a9bec36223e4bc2df6ed0961f1a38087536c8aefa8237812ac
- evidence_id: membrane
  kind: primary_source
  reference: https://doi.org/10.1515/znc-1976-3-418
  locator: Bardele (1976), indexed abstract, PMID 134561
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: The microscopy identifies ordered membrane domains to which organelles
    attach. The author interprets attachment as a possible restraint on fusion.
  snapshot_sha256: 82c380a9063e936e0814a3b3f828959f1816eadf88f44cc08133231dd98f57e5
- evidence_id: ring
  kind: primary_source
  reference: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
  locator: Wan and Suzaki (2020), abstract O-BPA06, pages 11–12
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: Isolated kinetocysts have a ring with 96 repeating units. During feeding
    the ring expands and the contents spread. The relative timing is unresolved.
  snapshot_sha256: e839a6d6159d92fcf2fff46eaa3dff72546e9ba18d41960f93d1181eadb3e5b8
- evidence_id: filaments
  kind: primary_source
  reference: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
  locator: Wan and Suzaki, last lines of O-BPA06
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: MVP was detected on filaments. The authors propose that they recognize
    prey. The antibody observation does not identify a cause of ejection.
  snapshot_sha256: e839a6d6159d92fcf2fff46eaa3dff72546e9ba18d41960f93d1181eadb3e5b8
- evidence_id: symbols
  kind: record_content
  reference: research/kinetocyst_discharge-localization-sources-2026-12-27.json
  locator: Figure comparison and nine checks of the printed annotations
  accessed_at: '2026-12-27T21:28:12Z'
  support: supports
  summary: The four counts were stable across three rendering resolutions and three
    thresholds. The counts describe printed symbols and carry no inference about abundance.
  snapshot_sha256: f6b325da226c2ea398b09397a5cdc790dd2b959be58f379dc7dc66a79486f32d
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T203426Z-kinetocyst-filaments/review.yaml
  locator: Earlier review of the labelled filaments
  accessed_at: '2026-12-27T21:28:12Z'
  support: context_only
  summary: The previous assessment records the absence of a demonstrated link between
    the labelled protein and the strain-specific entry. This question remains open.
  snapshot_sha256: 679084b788d58af655931547b7cca00c639e39f2dd4ab7a42486764efb39d480
- evidence_id: projection
  kind: record_content
  reference: data/traits/physiology/rapid_axopodial_contraction.yaml
  locator: rapid_axopodial_contraction_fluid_stimulus
  accessed_at: '2026-12-27T21:28:12Z'
  support: context_only
  summary: This graph uses the paper for the link from fluid movement to coordinated
    withdrawal of cell projections. The cited endpoint is a change in length.
  snapshot_sha256: 09ded6349c9a26a9cbbc4916cb5c9878f7035c5295b083c6afc5b080e12b7aad
- evidence_id: cellular
  kind: record_content
  reference: data/traits/physiology/cellular_contraction.yaml
  locator: cellcon_heliozoan_projection_withdrawal
  accessed_at: '2026-12-27T21:28:12Z'
  support: context_only
  summary: This graph uses the paper for the link from fluid movement to coordinated
    withdrawal of cell projections. The cited endpoint is a change in length.
  snapshot_sha256: 7f63aefce5c5392c4282ad06e76a395084a3423dbf1581c7d110d110c1306ef8
assessments:
- assessment_id: endpoint
  area: identity
  topic: Which event counts as discharge?
  outcome: supported
  summary: Material must pass from the kinetocyst to the cell exterior. A shorter
    projection or a granule that moves along it is insufficient to identify that event.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - record
  - movement
  - ring
- assessment_id: shapes
  area: evidence
  topic: Do the labels follow the same objects after retraction?
  outcome: supported
  summary: The eight arrowheads in Figure 1A identify kinetocysts. The single arrow
    in B shows apparent widening. The difference between these counts cannot be read
    as seven lost organelles.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - before
  - symbols
- assessment_id: site
  area: evidence
  topic: Can weak staining mark a site of discharge?
  outcome: supported
  summary: The 27 arrowheads and 10 arrows in Figure 6 point to two kinds of feature.
    The caption explicitly distinguishes their positions. The suggested role for severing
    concerns contraction. The stack is a spatial view with no time ordering.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - positions
  - breaks
  - symbols
- assessment_id: loss
  area: evidence
  topic: Can a lower count show release?
  outcome: supported
  summary: There is less visible axopodium when the projection shortens. No observation
    ties an individual disappearing granule to extracellular material. The industrial
    discharge mentioned in the introduction is unrelated.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - movement
  - before
  - record
- assessment_id: shared
  area: graph
  topic: Can a physical trigger in a related graph explain discharge?
  outcome: supported
  summary: Two graph edges cite the same paper for a response to fluid movement. Each
    concerns withdrawal of axopodia. Their six citation entries come from one study
    of retraction. The figures do not identify a corresponding release event.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - projection
  - cellular
  - before
  - positions
- assessment_id: restraint
  area: graph
  topic: Does attachment explain the trigger?
  outcome: unknown
  summary: The ordered membrane domain is observed. The abstract proposes a role in
    preventing premature fusion. It leaves open whether and how this restraint changes
    when the organelle empties.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - membrane
  - record
- assessment_id: driver
  area: graph
  topic: Does the ring or its cargo account for ejection?
  outcome: unknown
  summary: The 96 units describe the structure in isolated material. The observation
    during feeding leaves the order of expansion and release unresolved. Labelling
    the filaments leaves their role in ejection and the link to a specific sequence
    open.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - ring
  - filaments
  - prior
  - positions
findings:
- finding_id: release
  issue_key: kinetocyst-discharge-ejection-driver
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The observation of ejection still lacks a demonstrated cause
  description: Sites of weak tubulin staining differ from kinetocyst locations. The
    effect of membrane attachment on fusion and the direction of force between the
    expanding ring and the filaments are unresolved. The protein signal cannot establish
    which sequence drives release.
  target_ids:
  - traitmech:000687
  field_paths:
  - causal_graphs
  - discussions#kinetocyst-discharge-exemplars-and-mechanism
  evidence_ids:
  - record
  - positions
  - movement
  - membrane
  - ring
  - filaments
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/kinetocyst_discharge.yaml
    role: authoritative trait record
actions:
- action_id: trace-release
  description: Look for direct evidence of a physical or molecular cause of release
    in the observed organism.
  finding_ids:
  - release
  target_ids:
  - traitmech:000687
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/kinetocyst_discharge.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify that the proposed cause precedes and accounts for outward movement of the
    contents. Distinguish recognition and intact organelle transport from ejection.
  - For a protein claim, verify the link to a specific sequence and a functional role
    in release. Restrict any strain claim to a documented stock.
  - Check the key for each figure. Require evidence that material crossed the cell
    surface before treating a change in organelle count or position as discharge.
links:
- research/kinetocyst_discharge-localization-sources-2026-12-27.json
- research/kinetocyst_discharge-localization-research-2026-12-27.md
- history/records/kinetocyst_discharge/2026-12-27T212202Z-codex-cc9ba6.yaml
- research/kinetocyst_discharge-cargo-sources-2026-12-26.json
- research/kinetocyst_discharge-evidence-sources-2026-12-26.json
- data/traits/physiology/rapid_axopodial_contraction.yaml
- data/traits/physiology/exocytosis.yaml
- data/traits/physiology/mucocyst_discharge.yaml
- data/traits/physiology/cellular_contraction.yaml
- reviews/structured/20261226T203426Z-kinetocyst-filaments/review.yaml
limitations:
- The two illustrated panels were available for the tubulin study. The counted symbols
  do not estimate cell-level abundance. The nine digital checks use the same published
  images.
- The attachment study was checked at abstract level. The two proceedings contributions
  are short accounts. This review did not resolve the stock or sequence in the feeding
  study.
- The local catalog lookup by object digest returned no match for the four sources.
  This review used the archived files linked to the previous source inventory.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- heliozoa
- kinetocyst
```
