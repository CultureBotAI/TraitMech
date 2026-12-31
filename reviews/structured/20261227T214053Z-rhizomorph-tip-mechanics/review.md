# What does a growing Armillaria tip reveal about adhesion?

- Review: 20261227T214053Z-rhizomorph-tip-mechanics
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T21:32:51Z
- Finished UTC: 2026-12-27T21:40:53Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Armillaria gallica supplies a verified example of a growing rhizomorph. The apical cup appears on an organized tip. The pressure measurements tell us how hard that tip pushes. What first holds the hyphae together remains open.

## Scope And Provenance

Assess whether the reported mechanics or mucilage at the growing tip explains coordinated rhizomorph formation.

Selection: This class lacks a graph. The primary mechanics study provides a potential species example and a test of the proposed physical explanation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b94f012b183f4c4d11a5769030cf878d3fb2d219.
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
| audit uniprot | passed | True | traitmech:000662 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000662 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000662 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000662 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000662 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000662 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000662 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000662 | The discussion distinguishes pressure at the tip from adhesion between hyphae. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000662 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000662 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000662 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000662 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000662 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000662 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000662 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000662 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000662 | All 980 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000662 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000662 | The validator accepted the discussion and rejected a missing reference and invalid values for support, status and kind. |
| source check | passed | True | traitmech:000662 | Both passages match the sources. An independent extraction of the Figure 3 caption preserves the wording. The abstract distinguishes the rates for unbundled hyphae and rhizomorphs from the response to gel strength. The two images attributed to the 2009 study supply no independent replication. |
| rendered | passed | True | traitmech:000662 | The page contains all six examples and the two added passages. Only the rhizomorph record changed in the full export. Its priority row now counts six examples. |
| taxonomy | passed | True | traitmech:000662 | The local database has the recorded file identity and ontology version. All 980 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000662 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000662 | All 153 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000662 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000662 | The example count changed in the rhizomorph row. All actions stayed the same. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### Which structures belong to this trait?

identity: supported. Targets: traitmech:000662.

An organized tip characterizes the coordinated growth considered here. Cord formation behind a diffuse margin and the formation of air pores are separate questions.

### Which material can be attributed to Armillaria gallica?

grounding: supported. Targets: traitmech:000662.

The abstract names the species, and the author identifies the tip in Figure 1B. Use the culture as a species example. Leave the strain and the identity of the culture in Figure 2 open.

### Does the comparison isolate the effect of bundling?

evidence: supported. Targets: traitmech:000662.

The faster extension of the strand and its response to gel strength are separate observations. Combining the largest rate with the single-hypha value would change both the specimen and its environment.

### Can the microscopy identify a binding material at the first contact?

evidence: supported. Targets: traitmech:000662.

The visible cup and sheath cover an existing tip. The image provides no direct test of protection or adhesion. A section across the strand also leaves the order of events unknown.

### Which force did the authors measure?

graph: supported. Targets: traitmech:000662.

The transducer registers the push by a growing tip. The pressure estimate concerns the sap. Neither measurement tests whether the hyphae resist separation from each other.

### Can the observation in the air pore supply the missing causal link?

graph: unknown. Targets: traitmech:000662.

Assigning the extracellular patches to a rhizomorph apex would change both species and structure. The role of mucilage in bringing the first hyphae together remains unresolved.

## Findings

### apex: The origin of a shared growing tip is unresolved

major / open / confirmed; issue key: fungal-rhizomorph-formation-and-function.

The surface micrograph identifies a cup and sheath on a formed tip. The pressure measurements concern its advance. Evidence of hyphae joined by extracellular material comes from an air pore of a different species. The cause of coordinated assembly remains open.

## Recommended Actions And Acceptance Checks

### check-apex

Check primary observations of the earliest association of hyphae in an identified rhizomorph.

- Confirm that the observed structures are hyphae at the forming tip.
- Verify a causal connection to their coordinated growth in that organism. Distinguish the origin of the bundle from later changes in its interior.
- Distinguish a material joining adjacent hyphae inside the developing apex from a surface covering or extracellular patches in an air pore. Check the species and developmental stage of each observation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_rhizomorph_formation.yaml; Definition, sixth canonical example and discussion of tip formation | supports | The phenotype involves coordinated hyphal growth. The new example identifies Armillaria gallica and retains the limits on isolate provenance. |
| prior | reviews/structured/20261227T112445Z-rhizomorph-sections-and-field-form/review.yaml; Finding on the origin of a shared growing tip | context_only | The earlier review distinguishes a section through an established strand from the first association of growing hyphae. |
| cord | data/traits/morphology/fungal_mycelial_cord_formation.yaml; Discussion of cord formation and the three edges of the Agaricus graph | context_only | Among the other 1,129 exported records, the five DOI identifiers and four linked PubMed identifiers match only the cord record in reference and definition source fields. Its discussion cites Yafetto on branches adhering to a leading hypha. All three graph edges cite a separate study of Agaricus. The example cannot establish what the surface covering does in Armillaria. |
| taxonomy | NCBITaxon:47427; Species name, rank and genus in the NCBI Taxonomy ontology dated 12 July 2026 | supports | Armillaria gallica has species rank under Armillaria. The name resolves at species level. That resolution cannot identify the experimental stock. |
| photo | https://doi.org/10.5943/mycosphere/9/5/3; Yafetto (2018), Figure 1B on p. 985 compared with Figure 1A and Figure 2 on p. 987 | supports | The author identifies the photographed tip as Armillaria gallica. The neighboring drawing depicts A. mellea. The whole plate in Figure 2 is identified to genus. |
| surface | https://doi.org/10.5943/mycosphere/9/5/3; Figure 3 on p. 987 and Figure 4 on p. 989, both credited to Yafetto et al. (2009) | supports | The arrow marks the apical cup. The letters mu identify the covering along the strand. The fractured cross-section shows the internal organization at one stage. Neither view follows separate hyphae into a shared tip. |
| growth | https://doi.org/10.1016/j.fgb.2009.04.005; Yafetto, Davis and Money (2009), PMID 19427390, abstract, growth comparisons | supports | Rhizomorphs and unbundled hyphae extended at 3.5 and 1.5 mm per day respectively. The rate of 7.4 mm per day refers to rhizomorphs under increased gel strength. The abstract gives no matching single-hypha value for that comparison. |
| pressure | https://doi.org/10.1016/j.fgb.2009.04.005; PMID 19427390, abstract, osmolality, transducer and pressure comparison | supports | The 760 kPa value estimates internal pressure from sap osmolality. The reported 40–300 kPa corresponds to the force exerted by growing tips and is comparable to the pressure exerted by individual hyphae. |
| pore | https://doi.org/10.1016/j.mycres.2005.09.006; Pareek et al. (2006), PMID 16376531, abstract, two parts of an air pore | supports | Patches of extracellular material connect parallel hyphae at the top of the air pore in A. luteobubalina. The authors describe the rhizomorph as originating from the pore. |
| inventory | research/fungal_rhizomorph_formation-apex-sources-2026-12-27.json; Three reused sources, image attributions and two evidence passages | supports | The review reproduces a micrograph from the mechanics paper. The second primary abstract concerns another species. |

## Limits And Additional Notes

- The primary papers were rechecked at abstract level. The illustrated review partly reproduces the 2009 paper. No newly inspected source identifies the strain used for the force measurement.
- The scope covers a single morphology class. It excludes the interpretation of infection, the origin of the central cavity and the broader nomenclature of fungal strands.
- The local catalog lookup returned no separate match by digest for these three objects. The archived copies match the earlier inventories.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T214053Z-rhizomorph-tip-mechanics
kind: record
repository: CultureBotAI/TraitMech
title: What does a growing Armillaria tip reveal about adhesion?
started_at: '2026-12-27T21:32:51Z'
finished_at: '2026-12-27T21:40:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the caption keys and species attribution
    against the images, verified the units in the primary abstract and compared both
    added passages with the source files.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Armillaria gallica supplies a verified example of a growing rhizomorph. The
  apical cup appears on an organized tip. The pressure measurements tell us how hard
  that tip pushes. What first holds the hyphae together remains open.
scope:
  description: Assess whether the reported mechanics or mucilage at the growing tip
    explains coordinated rhizomorph formation.
  selection: This class lacks a graph. The primary mechanics study provides a potential
    species example and a test of the proposed physical explanation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000662
  exclusions:
  - target: Central cavity and transport through the mature strand
    reason: These observations concern organization after the tip forms.
source:
  git_revision: b94f012b183f4c4d11a5769030cf878d3fb2d219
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
    sha256: 4e6bd652192e9723b228d78dfddc5b47a1d5b6d6f2db56e06fdd1e7c51268083
    role: context
  - path: app/dashboard/priority.json
    sha256: c8a523a55b5f2f349f560590c273e52f1420e1345c31232a7ed5cd5c61fa11fb
    role: context
  - path: app/discussions/data.js
    sha256: ba0d0334a7544ea28ed08428b023722821e7da98c51a85f694de1710ebaa41b7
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
    sha256: 90bfa64d44c646c90248c4132d6e49665777e743acd560de6c406bb229ca7025
    role: context
  - path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    sha256: d3076ff9c8e8a7048f66803aebb9e11a7ffa37197875f9480f8ccf106077b180
    role: context
  - path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    sha256: d75148bf71116024273a931e74bd145cd37472dbf136d3da0f2eb34cbfeac65d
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
  - path: history/records/fungal_rhizomorph_formation/2026-12-27T213431Z-codex-aa442b.yaml
    sha256: d08cfe702d861690e504a11f42fcd50b667feeaaecd2712f24a55cb2db81889c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 914dca383b8833c0ab507d8a77c10e0ca2f2cef1a238ea1180128c30b7b5093c
    role: context
  - path: pages/category/ecology.html
    sha256: 1f08f3fb6b1fd406baa6f66e72cd62d6b4d36748957acee867973c39f395d5f2
    role: context
  - path: pages/category/environment.html
    sha256: a0469e9b441ebe53d55e9d5b5cf072395ceac876175e9f8ed97a8344b5e1e17e
    role: context
  - path: pages/category/genomics.html
    sha256: f35bdfd2c0dbffd17b010d6ea7b50a2d2f4127465ab6d20a15c730fd84c1152d
    role: context
  - path: pages/category/metabolism.html
    sha256: 1517953dfac88f02031ed709026ef8f4d56a45644f702ea552390c36335d33df
    role: context
  - path: pages/category/morphology.html
    sha256: ab00955651bd0bc1e8dbe7511d64690ab34cde1a98e61d3d48ae267a8e7ad154
    role: context
  - path: pages/category/observation.html
    sha256: b03de7057501f910efa5ecf420e20f65958e040f03eef128380ffb179b390dbe
    role: context
  - path: pages/category/other.html
    sha256: 64a7456845068365a9440bac9b5ce5f1b2f11e057f7693cc2076b25251af67be
    role: context
  - path: pages/category/physiology.html
    sha256: 528fed52f4092f2d7b7d4ba538ab35eb3029a19c082cb0ce23591d5e8ab79964
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1c212f60bbd7b7e1e6477e85ed62ac851b06d91674590b1acc93e2fae06f9770
    role: context
  - path: pages/category/upper.html
    sha256: 39deae27757f0369d0fcd8b84e3518a5528d299d8958b30fbc738d02e4f9a4ab
    role: context
  - path: pages/data/traits.json
    sha256: 3c776d1e4494c5285a5a99ac8c1e830b0bcbcd5fde19d843f64fb3c27bc6c1aa
    role: context
  - path: pages/graph.html
    sha256: b033fee0cd4b160df3ab5abaf18869ef52c46a277a6963523937765847588135
    role: context
  - path: pages/index.html
    sha256: ee098fdc57ff88d986a5952c15ddc262be41fb8605d2d1b68fe80ef6718dc7b5
    role: context
  - path: pages/map.html
    sha256: 7f1749c2aac297e67e41c773d2f27c6597451c8275833b112518331cb6b575f2
    role: context
  - path: pages/sequence-map.html
    sha256: c4bb5793f1b08ac280ff571b64f5a2e68c7e3304411ab79b1ac2c358fd8626bf
    role: context
  - path: pages/traits/morphology/fungal_rhizomorph_formation.html
    sha256: 3957f3609a74406778687a5016ae72c446ef2134a956893df92eaaa1db1062a2
    role: context
  - path: pages/umap.html
    sha256: ce617c4c5fdc56ee7eb2f5ee28bed4c111010af84a915e520aef130f1e1b11fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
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
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1046b30fb137de954acaf898f58eb3e0042c15cbdbeeaaa0aad08ae42b73749c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_rhizomorph_formation-apex-research-2026-12-27.md
    sha256: 94913d3a961029b4b19633ee6a0c1f9657ef04ee3649092d0b9313afa75fe977
    role: context
  - path: research/fungal_rhizomorph_formation-apex-sources-2026-12-27.json
    sha256: c345496442a0e3a7edc5059b298c2688fd4f6005ca6fb876417dba870fd08279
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
  - path: reviews/structured/20261227T112445Z-rhizomorph-sections-and-field-form/review.md
    sha256: 42ac2898625590c538ddb467ed156df47746a383ba10f676ec07e86e4f57ca40
    role: context
  - path: reviews/structured/20261227T112445Z-rhizomorph-sections-and-field-form/review.yaml
    sha256: 8f9d45582cda61602e75734a2969c3e7f4c581346178056e83e7feff44148c9f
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_fungal_rhizomorph_formation_trait.py
    sha256: 2c2843c669415138fb743654d50f1f3043ca2e94d70b743cf5aebc4c811ea13b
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
  target_id: traitmech:000662
  path: data/traits/morphology/fungal_rhizomorph_formation.yaml
  label: fungal rhizomorph formation
  ownership_note: Compare the directly observed Armillaria gallica tip with the physical
    evidence for a mechanism of coordinated rhizomorph formation. Distinguish apical
    mucilage, interhyphal adhesion, and the force of an advancing tip.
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
  summary: The UniProt audit reported no findings for 642 uses.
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
  summary: The discussion distinguishes pressure at the tip from adhesion between
    hyphae. All 1,075 other discussions are unchanged.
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
  summary: All 407 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000662
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_rhizomorph_formation_trait.py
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
  summary: All 980 examples passed structural checks. Taxon resolution was checked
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
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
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
  summary: The validator accepted the discussion and rejected a missing reference
    and invalid values for support, status and kind.
  target_ids:
  - traitmech:000662
  command: Validate the proposed discussion and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both passages match the sources. An independent extraction of the Figure
    3 caption preserves the wording. The abstract distinguishes the rates for unbundled
    hyphae and rhizomorphs from the response to gel strength. The two images attributed
    to the 2009 study supply no independent replication.
  target_ids:
  - traitmech:000662
  command: Check the species, units, image captions and two new passages against the
    archived sources
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page contains all six examples and the two added passages. Only the
    rhizomorph record changed in the full export. Its priority row now counts six
    examples.
  target_ids:
  - traitmech:000662
  command: Compare the discussion, example, priority dashboard and full export with
    the saved record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 980 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000662
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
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
  summary: All 153 recorded inputs match the local source commit.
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
  summary: The example count changed in the rhizomorph row. All actions stayed the
    same. The same two assertions failed on the preceding revision, which also recommended
    combining 20 pH and salinity records.
  target_ids:
  - traitmech:000662
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_rhizomorph_formation.yaml
  locator: Definition, sixth canonical example and discussion of tip formation
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: The phenotype involves coordinated hyphal growth. The new example identifies
    Armillaria gallica and retains the limits on isolate provenance.
  snapshot_sha256: d75148bf71116024273a931e74bd145cd37472dbf136d3da0f2eb34cbfeac65d
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T112445Z-rhizomorph-sections-and-field-form/review.yaml
  locator: Finding on the origin of a shared growing tip
  accessed_at: '2026-12-27T21:40:53Z'
  support: context_only
  summary: The earlier review distinguishes a section through an established strand
    from the first association of growing hyphae.
  snapshot_sha256: 8f9d45582cda61602e75734a2969c3e7f4c581346178056e83e7feff44148c9f
- evidence_id: cord
  kind: record_content
  reference: data/traits/morphology/fungal_mycelial_cord_formation.yaml
  locator: Discussion of cord formation and the three edges of the Agaricus graph
  accessed_at: '2026-12-27T21:40:53Z'
  support: context_only
  summary: Among the other 1,129 exported records, the five DOI identifiers and four
    linked PubMed identifiers match only the cord record in reference and definition
    source fields. Its discussion cites Yafetto on branches adhering to a leading
    hypha. All three graph edges cite a separate study of Agaricus. The example cannot
    establish what the surface covering does in Armillaria.
  snapshot_sha256: d3076ff9c8e8a7048f66803aebb9e11a7ffa37197875f9480f8ccf106077b180
- evidence_id: taxonomy
  kind: authority
  reference: NCBITaxon:47427
  locator: Species name, rank and genus in the NCBI Taxonomy ontology dated 12 July
    2026
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: Armillaria gallica has species rank under Armillaria. The name resolves
    at species level. That resolution cannot identify the experimental stock.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: photo
  kind: primary_source
  reference: https://doi.org/10.5943/mycosphere/9/5/3
  locator: Yafetto (2018), Figure 1B on p. 985 compared with Figure 1A and Figure
    2 on p. 987
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: The author identifies the photographed tip as Armillaria gallica. The neighboring
    drawing depicts A. mellea. The whole plate in Figure 2 is identified to genus.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: surface
  kind: primary_source
  reference: https://doi.org/10.5943/mycosphere/9/5/3
  locator: Figure 3 on p. 987 and Figure 4 on p. 989, both credited to Yafetto et
    al. (2009)
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: The arrow marks the apical cup. The letters mu identify the covering along
    the strand. The fractured cross-section shows the internal organization at one
    stage. Neither view follows separate hyphae into a shared tip.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: growth
  kind: primary_source
  reference: https://doi.org/10.1016/j.fgb.2009.04.005
  locator: Yafetto, Davis and Money (2009), PMID 19427390, abstract, growth comparisons
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: Rhizomorphs and unbundled hyphae extended at 3.5 and 1.5 mm per day respectively.
    The rate of 7.4 mm per day refers to rhizomorphs under increased gel strength.
    The abstract gives no matching single-hypha value for that comparison.
  snapshot_sha256: 91a2e8d6825fe2550f647cda8509614c7690b50eca3e2164b216ac91ba3c6e1f
- evidence_id: pressure
  kind: primary_source
  reference: https://doi.org/10.1016/j.fgb.2009.04.005
  locator: PMID 19427390, abstract, osmolality, transducer and pressure comparison
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: The 760 kPa value estimates internal pressure from sap osmolality. The
    reported 40–300 kPa corresponds to the force exerted by growing tips and is comparable
    to the pressure exerted by individual hyphae.
  snapshot_sha256: 91a2e8d6825fe2550f647cda8509614c7690b50eca3e2164b216ac91ba3c6e1f
- evidence_id: pore
  kind: primary_source
  reference: https://doi.org/10.1016/j.mycres.2005.09.006
  locator: Pareek et al. (2006), PMID 16376531, abstract, two parts of an air pore
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: Patches of extracellular material connect parallel hyphae at the top of
    the air pore in A. luteobubalina. The authors describe the rhizomorph as originating
    from the pore.
  snapshot_sha256: 8ce58aa12d8f066fe46547954ea2e544b3e9943c42baadd5cad2d53a852e1c1c
- evidence_id: inventory
  kind: record_content
  reference: research/fungal_rhizomorph_formation-apex-sources-2026-12-27.json
  locator: Three reused sources, image attributions and two evidence passages
  accessed_at: '2026-12-27T21:40:53Z'
  support: supports
  summary: The review reproduces a micrograph from the mechanics paper. The second
    primary abstract concerns another species.
  snapshot_sha256: c345496442a0e3a7edc5059b298c2688fd4f6005ca6fb876417dba870fd08279
assessments:
- assessment_id: endpoint
  area: identity
  topic: Which structures belong to this trait?
  outcome: supported
  summary: An organized tip characterizes the coordinated growth considered here.
    Cord formation behind a diffuse margin and the formation of air pores are separate
    questions.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - record
  - cord
  - pore
- assessment_id: species
  area: grounding
  topic: Which material can be attributed to Armillaria gallica?
  outcome: supported
  summary: The abstract names the species, and the author identifies the tip in Figure
    1B. Use the culture as a species example. Leave the strain and the identity of
    the culture in Figure 2 open.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - taxonomy
  - photo
  - growth
- assessment_id: contrast
  area: evidence
  topic: Does the comparison isolate the effect of bundling?
  outcome: supported
  summary: The faster extension of the strand and its response to gel strength are
    separate observations. Combining the largest rate with the single-hypha value
    would change both the specimen and its environment.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - growth
  - pressure
- assessment_id: geometry
  area: evidence
  topic: Can the microscopy identify a binding material at the first contact?
  outcome: supported
  summary: The visible cup and sheath cover an existing tip. The image provides no
    direct test of protection or adhesion. A section across the strand also leaves
    the order of events unknown.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - surface
  - prior
  - inventory
- assessment_id: force
  area: graph
  topic: Which force did the authors measure?
  outcome: supported
  summary: The transducer registers the push by a growing tip. The pressure estimate
    concerns the sap. Neither measurement tests whether the hyphae resist separation
    from each other.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - growth
  - pressure
  - record
- assessment_id: boundary
  area: graph
  topic: Can the observation in the air pore supply the missing causal link?
  outcome: unknown
  summary: Assigning the extracellular patches to a rhizomorph apex would change both
    species and structure. The role of mucilage in bringing the first hyphae together
    remains unresolved.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - surface
  - pore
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
  description: The surface micrograph identifies a cup and sheath on a formed tip.
    The pressure measurements concern its advance. Evidence of hyphae joined by extracellular
    material comes from an air pore of a different species. The cause of coordinated
    assembly remains open.
  target_ids:
  - traitmech:000662
  field_paths:
  - causal_graphs
  - discussions#fungal-rhizomorph-formation-and-function
  evidence_ids:
  - record
  - surface
  - pressure
  - pore
  - prior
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
  - Distinguish a material joining adjacent hyphae inside the developing apex from
    a surface covering or extracellular patches in an air pore. Check the species
    and developmental stage of each observation.
links:
- research/fungal_rhizomorph_formation-apex-sources-2026-12-27.json
- research/fungal_rhizomorph_formation-apex-research-2026-12-27.md
- history/records/fungal_rhizomorph_formation/2026-12-27T213431Z-codex-aa442b.yaml
- research/fungal_rhizomorph_formation-field-sources-2026-12-26.json
- research/fungal_rhizomorph_formation-tissues-sources-2026-12-27.json
- data/traits/morphology/fungal_mycelial_cord_formation.yaml
- data/traits/upper/phenotype.yaml
- reviews/structured/20261227T112445Z-rhizomorph-sections-and-field-form/review.yaml
limitations:
- The primary papers were rechecked at abstract level. The illustrated review partly
  reproduces the 2009 paper. No newly inspected source identifies the strain used
  for the force measurement.
- The scope covers a single morphology class. It excludes the interpretation of infection,
  the origin of the central cavity and the broader nomenclature of fungal strands.
- The local catalog lookup returned no separate match by digest for these three objects.
  The archived copies match the earlier inventories.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- fungi
- rhizomorph
```
