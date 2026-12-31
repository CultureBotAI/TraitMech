# What do rhizomorph sections show about development?

- Review: 20261227T112445Z-rhizomorph-sections-and-field-form
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T11:14:26Z
- Finished UTC: 2026-12-27T11:24:45Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A photograph supports the field example of Meruliporia incrassata. Sections of Armillaria gallica show a cavity and collapsed vessels. The images leave the origin of the cavity and the initial assembly of a common tip open.

## Scope And Provenance

Review the field attribution and test how far observations of mature tissues can explain development.

Selection: The previous record described air pores and attachment to a surface. The archived publications also contain views of sections, the field collection and a comparison with the fruiting stalk.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ee1cfadcc43331abeff934843b576b488e713e43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000662 | data/traits/morphology/fungal_rhizomorph_formation.yaml | maintained | fungal rhizomorph formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000662 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000662 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000662 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000662 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000662 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000662 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000662 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000662 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000662 | The UniProt audit reported no findings for 630 uses. |
| ground nodes | passed | True | traitmech:000662 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000662 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000662 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000662 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000662 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000662 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000662 | The discussion index includes the question about the central cavity and the evidence about the internal tissue of smooth segments. |
| validate history | passed | True | traitmech:000662 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000662 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000662 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000662 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000662 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000662 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000662 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000662 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000662 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000662 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000662 | The candidate passed structural validation, canonical name checks and graph, predicate, discussion and excerpt audits. The record still has no causal graph. |
| source check | passed | True | traitmech:000662 | All four new evidence excerpts and three contextual passages matched the archived text. The PDF identifies Figure 4 as reproduced from an earlier article. The field example in Figure 6 is a different organism. |
| rendered | passed | True | traitmech:000662 | The five examples and three discussions match the record. The citation report adds one DOI. Only this record changed in the priority table and trait export. |
| taxonomy | passed | True | traitmech:000662 | All 970 examples resolved. The field name matches NCBITaxon:179093. The same 89 unrelated label differences occur before and after the edit. |
| qc | passed | True | traitmech:000662 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000662 | All 143 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000662 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000662 | Both versions give the same 20 recommendations for pH and salinity traits. Only the example count in the rhizomorph row changed. The recommendation to build its first graph remains in place. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What is the relevant stage of development?

identity: supported. Targets: traitmech:000662.

A rhizomorph has a common growing tip. Formation behind the margin of a diffuse mycelium describes a different arrangement. The record keeps this distinction explicit.

### Which organism is shown in the field photograph?

grounding: supported. Targets: traitmech:000662.

Figure 6 identifies the field material as Meruliporia incrassata. The species name matches the taxonomy. The caption does not identify a strain, so the example stops at the species.

### Which observation concerns a mature structure?

evidence: supported. Targets: traitmech:000662.

The fractured sections distinguish a cavity and the hyphae bordering it in Armillaria gallica. The branching material in the field photograph belongs to another species.

### Do the measurements of the fruiting stalk describe the strand directly?

scope: supported. Targets: traitmech:000662.

The authors compare the tissue of smooth segments with the stalk but report the hyphal dimensions in the description of the stalk. The projections on other segments have an uncertain origin.

### Does collapse of the vessels make the central space?

evidence: unknown. Targets: traitmech:000662.

The published interpretation is consistent with the images. Establishing that sequence requires evidence of the relative timing of the two changes. No such sequence is visible in the sections.

### How do separate hyphae form a common growing tip?

evidence: unknown. Targets: traitmech:000662.

The reviewed material describes architecture in established strands. It leaves the interaction at the emerging tip unresolved.

## Findings

### apex: The origin of a shared growing tip is unresolved

major / open / confirmed; issue key: fungal-rhizomorph-formation-and-function.

The field photograph and tissue sections show structures that already exist. They cannot identify what first holds separate hyphae together at the growing tip.

## Recommended Actions And Acceptance Checks

### check-apex

Check primary observations of the earliest association of hyphae in an identified rhizomorph.

- Confirm that the observed structures are hyphae at the forming tip.
- Verify a causal connection to their coordinated growth in that organism. Distinguish the origin of the bundle from later changes in its interior.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_rhizomorph_formation.yaml; Field examples, tissue descriptions and two open developmental questions | supports | The record distinguishes the assembly of a common apex from the origin of a cavity in an established rhizomorph. The species examples preserve the source of each observation. |
| prior | reviews/structured/20261227T012318Z-rhizomorph-contact-surfaces/review.yaml; Earlier evaluation of aerial networks and the surfaces in contact | context_only | The earlier review separated contact with a substrate from an interaction between individual hyphae. It left the emergence of a shared tip open. |
| field | DOI:10.5943/mycosphere/9/5/3; Yafetto (2018), p. 991, Figure 6 and caption | supports | The review contains a photograph credited to the author. The caption specifies field material from California and assigns it to Meruliporia incrassata. The photograph shows the external shape. It does not establish the internal anatomy or independently verify the name. |
| section | DOI:10.5943/mycosphere/9/5/3; Yafetto (2018), p. 989, Figures 4A and 4B reproduced from Yafetto et al. (2009) | supports | A central space in Armillaria gallica has wide vessel openings around it. The caption distinguishes the vessels from the narrow openings in nearby tightly packed tissue. The two publications share this observation. |
| vessels | DOI:10.5943/mycosphere/9/5/3; Yafetto (2018), p. 989, Figure 5A–C and interpretation on p. 988 | supports | Some vessel walls appear wrinkled and others collapsed. The panels do not follow a vessel over time. The article presents loss of vessel hyphae as a possible origin of the cavity. |
| aerial | DOI:10.3114/fuse.2024.14.03; Oliveira et al. (2024), species description of Pusillomyces cuieirasensis and captions of Figures 7 and 8 | supports | The authors compare the smooth parts of a rhizomorph with stipe tissue. They describe the hair-bearing portions separately and interpret the projections as structures from another organism. The description gives the hyphal diameters for the stipe. |
| cord | DOI:10.1007/s10267-008-0450-4; Boddy et al. (2009), p. 10, location of development | context_only | The review distinguishes extension of a rhizomorph at its tip from the formation of a cord behind the spreading margin. The distinction concerns the position of growth in a network. |
| taxonomy | NCBITaxon:179093; Species name, parent genus and related names in the July 2026 release | supports | Meruliporia incrassata is the species name. Merulius incrassatus and Poria incrassata refer to the same taxon. Name resolution cannot confirm a specimen identification. |
| inventory | research/fungal_rhizomorph_formation-tissues-sources-2026-12-27.json; Accessions, archived editions, passages and limitations | supports | The inventory records the field photograph, the reproduced sections, the other micrographs and the comparison with the stipe. It distinguishes direct excerpts from contextual passages. |

## Limits And Additional Notes

- Figure 6 provides a published field identification. The caption gives no voucher number, and the photograph alone cannot establish the species or internal anatomy.
- The Figure 4 panels are reproductions. Neither those sections nor the exposed vessel ends in Figure 5 follow the same structure over time. There is no direct test of a cause of tip assembly or cavity formation here.
- The Pusillomyces comparison used the article text and captions. The original panel images, supplements and physical specimens were outside this review.
- Two optional priority assertions fail on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T112445Z-rhizomorph-sections-and-field-form
kind: record
repository: CultureBotAI/TraitMech
title: What do rhizomorph sections show about development?
started_at: '2026-12-27T11:14:26Z'
finished_at: '2026-12-27T11:24:45Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the published panels, names, tissue descriptions
    and rendered record against the cited copies.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A photograph supports the field example of Meruliporia incrassata. Sections
  of Armillaria gallica show a cavity and collapsed vessels. The images leave the
  origin of the cavity and the initial assembly of a common tip open.
scope:
  description: Review the field attribution and test how far observations of mature
    tissues can explain development.
  selection: The previous record described air pores and attachment to a surface.
    The archived publications also contain views of sections, the field collection
    and a comparison with the fruiting stalk.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000662
  exclusions:
  - target: Direct observation of early tip development
    reason: The photographs and sections reviewed here depict established structures.
source:
  git_revision: ee1cfadcc43331abeff934843b576b488e713e43
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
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
    sha256: 0a5e5e19653df3b6371640151706062de27aae7956219ba3de4d444cd6a3711e
    role: context
  - path: app/dashboard/priority.json
    sha256: f2054df42cbe7df0297350dfd49331525d17cb1079aa6800c362cef0f572b736
    role: context
  - path: app/discussions/data.js
    sha256: c446df544af97f6249c966cc16a919891dced9aa9240fe0d041fb452107d568c
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/coverage.png
    sha256: 3f819cc121965c575dc51c1769ef8f18018db421a1eab77cd171cf19baa90cd7
    role: context
  - path: dashboard/index.html
    sha256: cccd3e5d6fcb7e9fbd1299f0dba3b6058d3abf85f278aa88166a7d789ad09f53
    role: context
  - path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    sha256: 94d30fffb3362d466632537457fe09fb2296df9ee075a54bbcf38bf80a66a0d8
    role: context
  - path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    sha256: 0779de2bf6ffeb09153597426c7f1c9d5e8cbbe7405db113c79f2432fa5697f9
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
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/fungal_rhizomorph_formation/2026-10-07T100223Z-codex-52ca02.yaml
    sha256: c1cf661a9177d1372c2c217677b2ecf89498c5b338a59ec205d76787db7b180c
    role: context
  - path: history/records/fungal_rhizomorph_formation/2026-10-07T221820Z-codex-e2b723.yaml
    sha256: a8b6942d657c8754f1ced7175b4c6beca800365c314917c4cb4ccafe70a42d6d
    role: context
  - path: history/records/fungal_rhizomorph_formation/2026-12-26T151006Z-codex-19806f.yaml
    sha256: 5f1b44b7fedb780aaa3c51ba7685afc458de4ec35d3b69cac7377537b8edeeaa
    role: context
  - path: history/records/fungal_rhizomorph_formation/2026-12-27T011626Z-codex-f77afd.yaml
    sha256: 44caa19543160dea275513b50c3d8868351fe6efc104ff65454d95870de1ddbd
    role: context
  - path: history/records/fungal_rhizomorph_formation/2026-12-27T111827Z-codex-b45fd0.yaml
    sha256: 19ff85481647db4caa895eb6755d350d63a59e967d7e8aeae7e34c32fd8046b5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f6473059c5adc8d9b71cffb5d5266d0a8b828239a8cf5454879a2e4d0cd31fc7
    role: context
  - path: pages/category/ecology.html
    sha256: d0a269827ddff951934e9e312fe74dd9196cacac4da1cbb68feab29afe1a09e5
    role: context
  - path: pages/category/environment.html
    sha256: a1416ccc6960dbebda68e58e8fbe196301bccce4cc6162baf52385c68543ca51
    role: context
  - path: pages/category/genomics.html
    sha256: 512d80ded9eef5c59cade13f4fc3fb6a8584a08d9b8d443f36e6cd296e640bd6
    role: context
  - path: pages/category/metabolism.html
    sha256: 49f8fdd6e72a45e65179effc7ff9dec98bc5ebc1296249b0869132b8e5a82d8a
    role: context
  - path: pages/category/morphology.html
    sha256: 7ae1924a26abb371123180e98a990e28599bf03ca3c2caea1d4a99c1f033e625
    role: context
  - path: pages/category/observation.html
    sha256: f5aa193dee48d0e77ff701a70d25233f53e6d22508803a751727c18c49e4953f
    role: context
  - path: pages/category/other.html
    sha256: 54e9ebe5e9feb0f73c569b9401ea7497041626fbdb4b5ce660a6b2e23dfe53d3
    role: context
  - path: pages/category/physiology.html
    sha256: 0a394a5a0a2a085146e1b19beaa6ccbb801a51e5c9a3bdf568676e1eddb0ae35
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f1890a404cf1b62fcd394ae241dac25a9361d11ba25a7b2265e7ba9c3bec6ed2
    role: context
  - path: pages/category/upper.html
    sha256: 575f6ebb75834b53b8e748e5ffb85cdb92cd90c66929e01ba9300754e7721c05
    role: context
  - path: pages/data/traits.json
    sha256: 3fa0a445d4c6a34a5ff985de40d2a1592bcb762a772186a64278d38c10673806
    role: context
  - path: pages/graph.html
    sha256: ec3e34ebce90de2c2e7a8b8d62d27c430e566047909666b64d5ffdd4bcc6af1f
    role: context
  - path: pages/index.html
    sha256: 4d3fb65e4dc47b49f54a87003731faa41af49ca5266284ab1b1c03c91cc67dd9
    role: context
  - path: pages/map.html
    sha256: 3fb6844aaa99d9691a4a12859a6279e59f8d2e6ef76ab05db2065e1bcdd77385
    role: context
  - path: pages/sequence-map.html
    sha256: 15cf30be0a75c1e167a5941e19d99cc25e426cdb35224d5d0b0b299a3b60dc2d
    role: context
  - path: pages/traits/morphology/fungal_rhizomorph_formation.html
    sha256: e4bd674a52284dc4898a5e49025276b13e62723e11abce19c29fc09ddf930fd1
    role: context
  - path: pages/umap.html
    sha256: 9bae61e56174074c07d971cd11d8e528e1e73c695129ad6c45864262f01c07de
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 63c14ea1c5be945bd753a34701ae44f64736517e20c644770a2da9233ddb6420
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 06fbe8788a0c98f2ac8432de8bc5137863872ec3e0fdaea8555f3e5cdedb9a2c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 06216eb1c1301e8c40ea0b2fc27c2a27820c0b62749745b7d6f689d2187efda3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4a4d457137ea160fb979ded2cd1ec6580a4278136c8b2b734286b0e5a6cdfc48
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 989b974f20bfc8c1c77aa593393029fc8f245cb64162958d332b82ca15589ba6
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 6ad5d41b9f5da81926c30e2a0fced7a3347126f4df921417e1079dd8dbef1651
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_rhizomorph_formation-attachment-research-2026-12-27.md
    sha256: d04f882de666092bafc7cf2dd5e828614ddb46f6c8c8e5f7ae9dd6a2c6246de0
    role: context
  - path: research/fungal_rhizomorph_formation-attachment-sources-2026-12-27.json
    sha256: 1f892a8dde4e577bd0c131ae561ca69e9dab1a5166e3b51f8685ebbca75ee82c
    role: context
  - path: research/fungal_rhizomorph_formation-field-research-2026-12-26.md
    sha256: fe4fc5267de3f615349773f890c9cd6ec2f7658a3b8598eb043cab3acc2be698
    role: context
  - path: research/fungal_rhizomorph_formation-field-sources-2026-12-26.json
    sha256: 3cee69952cb883431519d8a1c4324dc33f70d9bdc7eb69b01eff677224e341a1
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: research/fungal_rhizomorph_formation-tissues-research-2026-12-27.md
    sha256: 7675129d84fe30935c37ea42f2f8f63664f7e6d3bee0fdda2ef545aea9e462b8
    role: context
  - path: research/fungal_rhizomorph_formation-tissues-sources-2026-12-27.json
    sha256: 629fe3ccb4db43e6a88c1f0b55e935117805bff1ba1f75cb30da9ebf4acb7d5a
    role: context
  - path: reviews/structured/20261227T012318Z-rhizomorph-contact-surfaces/review.md
    sha256: 16c8a2a8e6b112d9c8dc3aba7bb6bf725ae080ced865f8054c278bca1aaf5691
    role: context
  - path: reviews/structured/20261227T012318Z-rhizomorph-contact-surfaces/review.yaml
    sha256: 6589357cb7591c6b5b472e851c9b5a9cbc0400e68c7eb927b779217cde0022ea
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_adhesive_column_trait.py
    sha256: c80ea2ef0d9c43c6e6d8c0466cd874c20f9beb2d4afa235fd69b4f6e1e547729
    role: context
  - path: scripts/add_adhesive_knob_trait.py
    sha256: c3db7e4c15b388943ee52ba5e532551a163013165a1e8c1b7cdf095cd8edc859
    role: context
  - path: scripts/add_adhesive_net_trait.py
    sha256: ad6bd9ab13449fb7adb74db66650278bbaf74c1110d69e6c066a2c88e279c63d
    role: context
  - path: scripts/add_coenobium_formation_trait.py
    sha256: f5a158fcc7be20ee0dca037427c5f34562715d789cbaaa9f3c276b95c2659f38
    role: context
  - path: scripts/add_false_branching_trait.py
    sha256: 12dd727917e410e92e21006506926a6b51560e9ef0711623e905626ac851b3e5
    role: context
  - path: scripts/add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: 886d85e096bd9a24a3ac145a27c87c30f6c964691b8a42eb4096f8ebf77c59cd
    role: context
  - path: scripts/add_fungal_conidiation_trait.py
    sha256: ff77e2db95478e2119db2b5f2602e981ed72d5fc7d5f6753102be0c2c34fc972
    role: context
  - path: scripts/add_fungal_hartig_net_formation_trait.py
    sha256: 836d708804e9bf18f8e91d6aede36c5b1f4d9b673b0f3e00092ca688e49214a9
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
    role: context
  - path: scripts/add_fungal_nematode_trap_formation_trait.py
    sha256: df8b984d5368094578dade6774595a8cf7c62583b2820dc9054fd91b5b4e0892
    role: context
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
    role: context
  - path: scripts/add_fungal_rhizomorph_formation_trait.py
    sha256: c3cb9a12507133e3cc2c43eec9bc3830f6ce6964a9a0dbf48b2f579522e969b9
    role: context
  - path: scripts/add_fungal_sclerotium_formation_trait.py
    sha256: 26d84dbf01ff3ea10c835aa6831441a6742097a1c8ea877d6e49b7e0dbeac7a9
    role: context
  - path: scripts/add_holdfast_trait.py
    sha256: 662a17a23260c18f77649d09a45582a433fb357795b906ca1ae205f9ac551de6
    role: context
  - path: scripts/add_hormogonium_formation_trait.py
    sha256: eb4081d388127fe1e048b60742f73b7d5ef495d335c849356d80af8e4c063956
    role: context
  - path: scripts/add_multiseriate_growth_trait.py
    sha256: 8a6eeb8718034328fb5ee2b6a7fca9029de783038e3974edd28ba69d4cc4d606
    role: context
  - path: scripts/add_nonconstricting_ring_trait.py
    sha256: 9f454df79778bbbcdcb75355a9e324d6ebb8b55b2eeb3e8163596a137e367dc3
    role: context
  - path: scripts/add_palmelloid_formation_trait.py
    sha256: 451f36e0648aa1f7d0a82010cba249b17479c370ad51d0f64f3da8d60b54b6bf
    role: context
  - path: scripts/add_pseudohyphal_growth_trait.py
    sha256: 17bc335a28e9a47687b096d29443b1d272717b0c3a9a51a5a641dee6934df26e
    role: context
  - path: scripts/add_rosette_cell_arrangement_trait.py
    sha256: a673c90b5f150afa1a0cbcd63a0b3a408a2863f2e8f57e8923d314736d777abf
    role: context
  - path: scripts/add_sos_response_trait.py
    sha256: 75b01e4ad8065f723c9210652d85755145e45cb05f6f62bea449b5ecc0f5bbe2
    role: context
  - path: scripts/add_synnema_formation_trait.py
    sha256: b5dedf14bb98bdada69570de4608c5fe68729bfff4c2fef39469aeac7b03bad5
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/migrate_uniprot_instance_groundings.py
    sha256: 07d2a5405cff5857239757e0a3791f411b1d25709a5760c1e49553eed066993d
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_ring_shaped_graph_183.py
    sha256: b2bc333efa2af3d0292f6a13bbe69980f9b1990e43fcb32a3d52ff8708008da2
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: ea54832420148f6a6d7eea903e6149676dde30f99991138841b6568adf42d25d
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
  target_id: traitmech:000662
  path: data/traits/morphology/fungal_rhizomorph_formation.yaml
  label: fungal rhizomorph formation
  ownership_note: Check how the authors distinguish a bundle of hyphae from a fruiting
    stalk and surface colonists. Look for direct evidence of coordinated tip development
    in the sources cited for aerial rhizomorphs.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 630 uses.
  target_ids:
  - traitmech:000662
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index includes the question about the central cavity and
    the evidence about the internal tissue of smooth segments.
  target_ids:
  - traitmech:000662
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000662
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
  - traitmech:000662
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
  - traitmech:000662
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000662
  command: just validate data/traits/morphology/fungal_rhizomorph_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000662
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000662
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000662
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000662
  command: just validate-strict data/traits/morphology/fungal_rhizomorph_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000662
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
  - traitmech:000662
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed structural validation, canonical name checks and graph,
    predicate, discussion and excerpt audits. The record still has no causal graph.
  target_ids:
  - traitmech:000662
  command: Guarded candidate write and focused record audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All four new evidence excerpts and three contextual passages matched the
    archived text. The PDF identifies Figure 4 as reproduced from an earlier article.
    The field example in Figure 6 is a different organism.
  target_ids:
  - traitmech:000662
  command: Check the archived article text, the two reviews and Figures 4 to 6 in
    Yafetto
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The five examples and three discussions match the record. The citation
    report adds one DOI. Only this record changed in the priority table and trait
    export.
  target_ids:
  - traitmech:000662
  command: Compare the page, discussion index, priority table, citation report and
    trait export against the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolved. The field name matches NCBITaxon:179093. The
    same 89 unrelated label differences occur before and after the edit.
  target_ids:
  - traitmech:000662
  command: Compare canonical examples with the local July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000662
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 143 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000662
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
  - traitmech:000662
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the example count in the rhizomorph row changed. The recommendation to build
    its first graph remains in place. The two assertions failed on the same lines
    for both revisions.
  target_ids:
  - traitmech:000662
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_rhizomorph_formation.yaml
  locator: Field examples, tissue descriptions and two open developmental questions
  accessed_at: '2026-12-27T11:24:45Z'
  support: supports
  summary: The record distinguishes the assembly of a common apex from the origin
    of a cavity in an established rhizomorph. The species examples preserve the source
    of each observation.
  snapshot_sha256: 0779de2bf6ffeb09153597426c7f1c9d5e8cbbe7405db113c79f2432fa5697f9
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T012318Z-rhizomorph-contact-surfaces/review.yaml
  locator: Earlier evaluation of aerial networks and the surfaces in contact
  accessed_at: '2026-12-27T11:24:45Z'
  support: context_only
  summary: The earlier review separated contact with a substrate from an interaction
    between individual hyphae. It left the emergence of a shared tip open.
  snapshot_sha256: 6589357cb7591c6b5b472e851c9b5a9cbc0400e68c7eb927b779217cde0022ea
- evidence_id: field
  kind: primary_source
  reference: DOI:10.5943/mycosphere/9/5/3
  locator: Yafetto (2018), p. 991, Figure 6 and caption
  accessed_at: '2026-12-27T11:24:45Z'
  support: supports
  summary: The review contains a photograph credited to the author. The caption specifies
    field material from California and assigns it to Meruliporia incrassata. The photograph
    shows the external shape. It does not establish the internal anatomy or independently
    verify the name.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: section
  kind: primary_source
  reference: DOI:10.5943/mycosphere/9/5/3
  locator: Yafetto (2018), p. 989, Figures 4A and 4B reproduced from Yafetto et al.
    (2009)
  accessed_at: '2026-12-27T11:24:45Z'
  support: supports
  summary: A central space in Armillaria gallica has wide vessel openings around it.
    The caption distinguishes the vessels from the narrow openings in nearby tightly
    packed tissue. The two publications share this observation.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: vessels
  kind: primary_source
  reference: DOI:10.5943/mycosphere/9/5/3
  locator: Yafetto (2018), p. 989, Figure 5A–C and interpretation on p. 988
  accessed_at: '2026-12-27T11:24:45Z'
  support: supports
  summary: Some vessel walls appear wrinkled and others collapsed. The panels do not
    follow a vessel over time. The article presents loss of vessel hyphae as a possible
    origin of the cavity.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: aerial
  kind: primary_source
  reference: DOI:10.3114/fuse.2024.14.03
  locator: Oliveira et al. (2024), species description of Pusillomyces cuieirasensis
    and captions of Figures 7 and 8
  accessed_at: '2026-12-27T11:24:45Z'
  support: supports
  summary: The authors compare the smooth parts of a rhizomorph with stipe tissue.
    They describe the hair-bearing portions separately and interpret the projections
    as structures from another organism. The description gives the hyphal diameters
    for the stipe.
  snapshot_sha256: 8e3b1d63f89b6dc7354d2f879a7b8a2d45563f454ddd976977de6955fcda57cf
- evidence_id: cord
  kind: authority
  reference: DOI:10.1007/s10267-008-0450-4
  locator: Boddy et al. (2009), p. 10, location of development
  accessed_at: '2026-12-27T11:24:45Z'
  support: context_only
  summary: The review distinguishes extension of a rhizomorph at its tip from the
    formation of a cord behind the spreading margin. The distinction concerns the
    position of growth in a network.
  snapshot_sha256: 38067e2170556657078bf49236186d73a0507b8e90220f9ee438aa394880b8e7
- evidence_id: taxonomy
  kind: authority
  reference: NCBITaxon:179093
  locator: Species name, parent genus and related names in the July 2026 release
  accessed_at: '2026-12-27T11:24:45Z'
  support: supports
  summary: Meruliporia incrassata is the species name. Merulius incrassatus and Poria
    incrassata refer to the same taxon. Name resolution cannot confirm a specimen
    identification.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: record_content
  reference: research/fungal_rhizomorph_formation-tissues-sources-2026-12-27.json
  locator: Accessions, archived editions, passages and limitations
  accessed_at: '2026-12-27T11:24:45Z'
  support: supports
  summary: The inventory records the field photograph, the reproduced sections, the
    other micrographs and the comparison with the stipe. It distinguishes direct excerpts
    from contextual passages.
  snapshot_sha256: 629fe3ccb4db43e6a88c1f0b55e935117805bff1ba1f75cb30da9ebf4acb7d5a
assessments:
- assessment_id: identity
  area: identity
  topic: What is the relevant stage of development?
  outcome: supported
  summary: A rhizomorph has a common growing tip. Formation behind the margin of a
    diffuse mycelium describes a different arrangement. The record keeps this distinction
    explicit.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - record
  - cord
- assessment_id: species
  area: grounding
  topic: Which organism is shown in the field photograph?
  outcome: supported
  summary: Figure 6 identifies the field material as Meruliporia incrassata. The species
    name matches the taxonomy. The caption does not identify a strain, so the example
    stops at the species.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - field
  - taxonomy
- assessment_id: anatomy
  area: evidence
  topic: Which observation concerns a mature structure?
  outcome: supported
  summary: The fractured sections distinguish a cavity and the hyphae bordering it
    in Armillaria gallica. The branching material in the field photograph belongs
    to another species.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - section
  - vessels
  - field
- assessment_id: surface
  area: scope
  topic: Do the measurements of the fruiting stalk describe the strand directly?
  outcome: supported
  summary: The authors compare the tissue of smooth segments with the stalk but report
    the hyphal dimensions in the description of the stalk. The projections on other
    segments have an uncertain origin.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - aerial
  - record
- assessment_id: cavity
  area: evidence
  topic: Does collapse of the vessels make the central space?
  outcome: unknown
  summary: The published interpretation is consistent with the images. Establishing
    that sequence requires evidence of the relative timing of the two changes. No
    such sequence is visible in the sections.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - section
  - vessels
- assessment_id: assembly
  area: evidence
  topic: How do separate hyphae form a common growing tip?
  outcome: unknown
  summary: The reviewed material describes architecture in established strands. It
    leaves the interaction at the emerging tip unresolved.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - section
  - aerial
  - cord
  - prior
findings:
- finding_id: apex
  issue_key: fungal-rhizomorph-formation-and-function
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The origin of a shared growing tip is unresolved
  description: The field photograph and tissue sections show structures that already
    exist. They cannot identify what first holds separate hyphae together at the growing
    tip.
  target_ids:
  - traitmech:000662
  field_paths:
  - causal_graphs
  - discussions#fungal-rhizomorph-formation-and-function
  evidence_ids:
  - record
  - prior
  - section
  - aerial
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    role: authoritative trait record
actions:
- action_id: check-apex
  description: Check primary observations of the earliest association of hyphae in
    an identified rhizomorph.
  finding_ids:
  - apex
  target_ids:
  - traitmech:000662
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Confirm that the observed structures are hyphae at the forming tip.
  - Verify a causal connection to their coordinated growth in that organism. Distinguish
    the origin of the bundle from later changes in its interior.
links:
- research/fungal_rhizomorph_formation-tissues-sources-2026-12-27.json
- research/fungal_rhizomorph_formation-tissues-research-2026-12-27.md
- history/records/fungal_rhizomorph_formation/2026-12-27T111827Z-codex-b45fd0.yaml
- reviews/structured/20261227T012318Z-rhizomorph-contact-surfaces/review.yaml
- research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
- research/fungal_rhizomorph_formation-attachment-sources-2026-12-27.json
- research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
limitations:
- Figure 6 provides a published field identification. The caption gives no voucher
  number, and the photograph alone cannot establish the species or internal anatomy.
- The Figure 4 panels are reproductions. Neither those sections nor the exposed vessel
  ends in Figure 5 follow the same structure over time. There is no direct test of
  a cause of tip assembly or cavity formation here.
- The Pusillomyces comparison used the article text and captions. The original panel
  images, supplements and physical specimens were outside this review.
- Two optional priority assertions fail on both revisions.
tags:
- microbiology
- morphology
- taxonomy
```
