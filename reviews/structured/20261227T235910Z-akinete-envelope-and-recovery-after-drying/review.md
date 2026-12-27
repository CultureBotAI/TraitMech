# Akinete envelopes and recovery after drying

- Review: 20261227T235910Z-akinete-envelope-and-recovery-after-drying
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T23:48:24Z
- Finished UTC: 2026-12-27T23:59:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In Trichormus variabilis, loss of the laminated envelope layers coincides with weaker outgrowth after drying. Akinetes from both strains formed filaments without prior drying. The evidence supports a contribution of the layers and leaves the physical route open. The Chroococcidiopsis example separately documents recovery by colony formation.

## Scope And Provenance

Review the definition, current examples, evidence, both graphs, protein reference, open questions and treatment of the prior claims for desiccation tolerance.

Selection: The previous graph combined several proposed mechanisms without excerpts. Existing evidence on the akinete envelope includes a direct comparison of recovery after drying.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a72ed59fde4cc877436d19af28a516f2bd0ce0af.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000010 | data/traits/environment/desiccation_tolerant.yaml | maintained | desiccation tolerant |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000010 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000010 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000010 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000010 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000010 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000010 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000010 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000010 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000010 | The UniProt audit reported no findings for 644 uses. |
| ground nodes | passed | True | traitmech:000010 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000010 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000010 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000010 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000010 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000010 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000010 | The discussion index gained two open questions linked to the two graphs. |
| validate history | passed | True | traitmech:000010 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000010 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000010 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000010 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000010 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000010 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000010 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000010 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000010 | All 983 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000010 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000010 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000010 | Both parses locate 16 excerpts in 14 paragraphs of six sources. The comparison also covers ten control passages, all ten earlier edges and Garg Figures 3, 4 and 5. |
| rendered | passed | True | traitmech:000010 | Both graphs are connected. All eleven nodes, ten edges, evidence entries, two example taxa and the protein example match the record. The check covered HTML and embedded data. Interactive behavior was outside its scope. |
| taxonomy | passed | True | traitmech:000010 | All 983 examples resolve. The 88 label differences elsewhere are unchanged. Both named strains resolve. The protein example and the akinete example agree at NCBITaxon:240292. |
| qc | passed | True | traitmech:000010 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000010 | All 123 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000010 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000010 | Only the desiccation tolerance row changed. The old graph had three components. Both replacements have one component and the new action is CURATE_ROOT. Both versions propose the same 20 pH and salinity combinations and fail the same two assertions. |

## Scientific And Domain Assessments

### What counts as desiccation tolerance?

identity: supported. Targets: traitmech:000010.

Renewed growth after extreme water loss and rehydration meets the definition. A reversible arrest is relevant context. Active growth at low water activity answers a separate question. A specific protective process need not be built into the definition.

### What does a colony establish?

evidence: supported. Targets: traitmech:000010.

The result establishes growth from a viable unit. The aggregate convention and the mixture of live and dead cells rule out assigning the same outcome to every starting cell. The CCMEE 029 example is limited to the stated exposure.

### What do the observations have in common?

graph: supported. Targets: traitmech:000010.

Five associations relate drying, reversible arrest, cellular response, viability, recovery and colony growth. The final edge identifies the phenotype. The separate strain comparison supports variation in recovery. It cannot assign the envelope mechanism to Chroococcidiopsis.

### Is the protein reference appropriate?

grounding: supported. Targets: traitmech:000010.

Ava_2595 links the name used in the article to Q3M9X6 in Trichormus variabilis ATCC 29413. This is a reference for the strain background. It does not verify the exact sequence of the FD stock or its derivative.

### What links HglB to a particular envelope structure?

graph: supported. Targets: traitmech:000010.

The missing lipid signal, band and lamellae agree while the outer polysaccharide remains. This supports a contribution to formation of the glycolipid layers without assigning an exact enzymatic reaction or a separate composition to each lamella.

### Could delayed differentiation explain the result?

evidence: supported. Targets: traitmech:000010.

The delay is real. Mature cultures later produced filaments with similar timing under unstressed conditions. That observation weighs against a complete inability to germinate. Residual differences in maturation and effects of the insertion on nearby genes remain possible.

### What supports a role for the laminated layers in desiccation tolerance?

graph: supported. Targets: traitmech:000010.

Wild-type akinetes retain stronger outgrowth after drying than either comparator. The mutant retains some growth. The graph describes a contribution and uses renewed growth as the defining observation. A decrease in water loss remains a hypothesis.

### Can survival percentages be recovered from the plate?

quantity: supported. Targets: traitmech:000010.

Matching chlorophyll does not establish equal numbers of mature akinetes. The spots integrate survival, germination and later proliferation. The image does not provide individual probabilities or a count of independent replicates.

### Do the terms and relations preserve the distinction between observation and mechanism?

grounding: supported. Targets: traitmech:000010.

The observational graph separates viability from proliferation. The mechanistic graph names the specific envelope structures and describes both the formation process and its output. The trait node retains the record identifier in each graph.

### How are the previous claims treated?

provenance: supported. Targets: traitmech:000010.

The earlier graph had three components and lacked edge excerpts. The original references and reasons for each change remain in the inventory. Candidate roles for repair, protein protection and glass formation are open questions for other organisms. The current evidence does not disprove them.

### Can the evidence be traced on the page?

provenance: supported. Targets: traitmech:000010.

Both strain examples, all ten edges and the protein example match the source record and their evidence entries. The source inventory supplies locations and digests for the archived material.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/desiccation_tolerant.yaml; Definition, examples, two graphs and two open discussions | supports | The definition requires survival of severe water loss followed by renewed growth. It leaves the protective process open. Each graph ends with an observation that meets the definition. |
| related | reviews/structured/20261210T195716Z-akinete-envelope-causal-graph/review.yaml; Akinete development and envelope formation | supports | The related record connects the glycolipid to formation of the akinete envelope. A separate comparison of outgrowth after drying is needed here. |
| history | research/traits/environment/desiccation_tolerant-deep-research-falcon.md; Scope of the earlier synthesis, especially section 8 | supports | The earlier report discusses protective molecules and limits of inference across taxa. It motivated the search for a comparison within one organism. It does not serve as primary evidence for a new edge. |
| study | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2021.645028/full; Strains, Results and legends to Figures 3–5 | supports | The authors studied the FD lineage of Anabaena variabilis ATCC 29413. They identified the disrupted locus as Ava_2595 and compared the mutant DR752 with the parental strain. The article describes outgrowth at matched chlorophyll loads. |
| development | https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g003.webp; Panels A and B with the Results on germination | supports | Differentiation was delayed. Later cultures of both strains contained mature-looking akinetes. In the absence of prior drying both produced filaments and the authors report similar timing of division and pigment recovery. |
| layers | https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g004.webp; Panels A–C with the Results on glycolipids | supports | The outline in the lipid stain, a specific thin-layer chromatography band and two laminated layers are missing in the mutant. Electron microscopy still shows the outer polysaccharide layer. |
| recovery | https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g005.webp; Panel A, comparison before and after drying | supports | Both strains show outgrowth in the controls. After drying, wild-type akinetes show stronger outgrowth than mutant akinetes or wild-type vegetative cells. Some growth remains in the mutant. |
| neighbor | https://pmc-oa-opendata.s3.amazonaws.com/PMC8064123.1/Data_Sheet_1.pdf; Supplementary Figure S3 caption read alongside the article | supports | The comparison of downstream hetN expression concerns heterocyst differentiation. This limits interpretation of the insertion without identifying the contribution of hetN in akinetes. |
| protein | UniProtKB:Q3M9X6; Archived search result for Ava_2595, entry 107, sequence 1 | supports | The single hit is an unreviewed 506-residue protein in the ATCC 29413 proteome UP000002533. The locus and taxon match. The paper supplies the name hglB. The database description does not establish the substrate. |
| colonies | https://pmc-oa-opendata.s3.amazonaws.com/PMC4669540.1/PMC4669540.1.xml; Methods on aggregate scoring and Results on the vacuum-only comparison | supports | Previously dried Chroococcidiopsis sp. CCMEE 029 formed colonies after rehydration in the vacuum-only comparison. The study counted a cell aggregate as one unit. Results differed under combined exposures. |
| integrity | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18931823&amp;retmode=xml; Indexed abstract, single-cell observations | supports | Dried aggregates included live and dead cells together. Membrane integrity and metabolic activity after rehydration offer evidence about individual cells that cannot be recovered from the colony count. |
| revival | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=37944070&amp;retmode=xml; Indexed abstract, comparison of two cyanobacteria | supports | The authors describe recovery in an endolithic Chroococcidiopsis isolate and a loss of that capacity in the Synechocystis comparison. The abstract does not establish a shared route of protection. |
| growth | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=21145608&amp;retmode=xml; Indexed abstract, opening comparison and growth at reduced water activity | supports | Xeromyces growth at reduced water activity provides a comparison for the definition. The observation concerns active growth under a water limitation. |
| arrest | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=35208886&amp;retmode=xml; PubMed abstract of the anhydrobiosis review, DOI:10.3390/microorganisms10020432 | supports | Anhydrobiosis describes the reversible suspension of metabolism during severe water loss in certain organisms. It cannot be assumed for every dried cell. |
| go | GO; GO:0008283 and GO:0071465 | supports | The terms distinguish proliferation of a population from the broader cellular response to desiccation. |
| viability | PATO; PATO:0000169 | supports | Viability describes a quality of the cells and remains separate from a subsequent increase in cell number. |
| relations | RO; RO:0002326 and RO:0002234 | supports | A contributory role leaves other factors open. The output of layer formation is the laminated structure. |
| inventory | research/desiccation_tolerant-akinete-envelope-sources-2026-12-27.json; Source representations, passages and earlier claims | supports | The inventory records the locations of all sixteen excerpts, the dispositions of all ten prior edges, both earlier record citations and the former genus-level example. |
| render | pages/traits/environment/desiccation_tolerant.html; Examples, discussion links, embedded graphs and rendered evidence | supports | The two graphs have distinct endpoints for recovery, with the same trait identifier. Only the akinete graph includes the protein example. Both open questions link to their respective graphs. |

## Limits And Additional Notes

- This is a self-review using locally archived material. The inspection covered Garg Figures 3, 4 and 5A and the Supplementary Figure S3 caption. The colony study was read in XML. The remaining four publications were available for this review as abstracts.
- The insertion comparison lacks genetic rescue. The downstream expression assay concerns heterocysts. The plate does not separate survival during drying from germination and subsequent growth. Water flux was not measured.
- The former references that were set aside were not all checked against their originals. The discussion preserves the questions without generalizing one cyanobacterial mechanism.
- The offline product check skipped 122 entries without adapters. Two optional priority assertions failed on both the parent and source corpora.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T235910Z-akinete-envelope-and-recovery-after-drying
kind: record
repository: CultureBotAI/TraitMech
title: Akinete envelopes and recovery after drying
started_at: '2026-12-27T23:48:24Z'
finished_at: '2026-12-27T23:59:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the figures with the article, checked each
    excerpt separately and verified both graphs against the committed record and page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In Trichormus variabilis, loss of the laminated envelope layers coincides
  with weaker outgrowth after drying. Akinetes from both strains formed filaments
  without prior drying. The evidence supports a contribution of the layers and leaves
  the physical route open. The Chroococcidiopsis example separately documents recovery
  by colony formation.
scope:
  description: Review the definition, current examples, evidence, both graphs, protein
    reference, open questions and treatment of the prior claims for desiccation tolerance.
  selection: The previous graph combined several proposed mechanisms without excerpts.
    Existing evidence on the akinete envelope includes a direct comparison of recovery
    after drying.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000010
source:
  git_revision: a72ed59fde4cc877436d19af28a516f2bd0ce0af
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
    sha256: cbc88491c4c2284e9549158a41777120fe5ab464c9a3b90b6af8112ac117aea7
    role: context
  - path: app/dashboard/priority.json
    sha256: 25b45bbbeb7f0d2df08819b34d3ef5b8619c7a72bb5e9da5681a426549902dad
    role: context
  - path: app/discussions/data.js
    sha256: 39b29951d6f6e46cc288703cc42051f0d6ab1f72853be8462b8afba5e9c3f868
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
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
  - path: dashboard/coverage.png
    sha256: baf1c0afd9de1a9c86bfc930923eef1b1a2bc94a0ea1540e06b5478a74811380
    role: context
  - path: dashboard/index.html
    sha256: 3bd0fdfb7b6f5f71cf541b0152a32a851d32577b8c40a97a10e941615bac95a3
    role: context
  - path: data/traits/environment/desiccation_tolerant.yaml
    sha256: f2950133348b436ff1b4321a4a96c5615c52abd0868a9a6e2cd24931db9f8576
    role: target
  - path: data/traits/morphology/akinete.yaml
    sha256: 0c07548572094fc2da65ac9edbe7995347d498b582cf2711e6d6a312d4b540f5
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
  - path: history/records/akinete/2026-09-14T154954Z-codex-106b3c.yaml
    sha256: d39ac069196a6d0bfc0894b588d0526b9f9b121e2871b893d325abbeca3e5453
    role: context
  - path: history/records/akinete/2026-12-10T194344Z-codex-8e9eef.yaml
    sha256: 59c3a1989c843bc41585f856546d76bf0853d99026dca0bfe0ce838500679d85
    role: context
  - path: history/records/desiccation_tolerant/2026-12-27T235153Z-codex-4aeebc.yaml
    sha256: 94da26d12dbcd98090cf082874afcae25ac1f03ce6ec7c8fbe066d3570ba0a0b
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
    sha256: 4e61f2c58ca41008184d137b3bc7c7da06d5944bfcd287ef3bdbd80af229b6e6
    role: context
  - path: pages/category/ecology.html
    sha256: 1679a890420c067cf258eb4776947ff9c671ffb158f59b99258785e98353ce9c
    role: context
  - path: pages/category/environment.html
    sha256: 485b34f5faa909e35f89b2ec8b79368d8e0cd7a07c429d218664761e30d65ca6
    role: context
  - path: pages/category/genomics.html
    sha256: 07d0c1a040f039896270c9fb74d9d548d0895c8d14cc5d5f4faa83bb67ea745b
    role: context
  - path: pages/category/metabolism.html
    sha256: cfe8975188238922ea32f955c99e1585576e610e59344673868150f8051b211f
    role: context
  - path: pages/category/morphology.html
    sha256: fd392f5da5ace66efa6616c1641b660251ee0d2f2474602d9c83c9a677c3cd03
    role: context
  - path: pages/category/observation.html
    sha256: d8188255ea05a7c5257e74a5ce5c450891bf729e1cb716ee7560935d8f441918
    role: context
  - path: pages/category/other.html
    sha256: c7ee3b0e1eb1b6b79ffed355daaea07f24ccb9cddb899d6383c57fdcca111926
    role: context
  - path: pages/category/physiology.html
    sha256: ebf8324c3306fa94aac2a0665dd11c8094dbbd3a6f36ce8af4956e3feb847f92
    role: context
  - path: pages/category/quantitative_property.html
    sha256: c392e10c01912d872a26aa34628ffc988008140699bf79f2c8d8e2f8544e5579
    role: context
  - path: pages/category/upper.html
    sha256: 0d5b181d95f58980de5291da615bc9a3d05b056bcd1bb9da0d4324b431dcd1b9
    role: context
  - path: pages/data/traits.json
    sha256: 1888b679bfc6647325e87f5ed5573c456d525bf848b085981bde74af225a767f
    role: context
  - path: pages/graph.html
    sha256: 714b6ff9de6273e535a0d99d6e6f68b38de8e7777da1ac7acd711cc6a6cfd565
    role: context
  - path: pages/index.html
    sha256: 4aa7d363e8f75eebc736c003239c8410d038e64eee945200b5778444cdbac9f4
    role: context
  - path: pages/map.html
    sha256: 9b7a203c5b4915b28ab7c68192acdfb505fde2063021928a887dc133b7d34b3d
    role: context
  - path: pages/sequence-map.html
    sha256: 3a5d14d0b79b45c5ea4d9d5b652d3332a9bf8513cfcab367e5987a417ace04e6
    role: context
  - path: pages/traits/environment/desiccation_tolerant.html
    sha256: a2e57df57d22785c7c4778468c17c8bf3ac28f75a7b80e052774cafa5ffd1dfd
    role: context
  - path: pages/traits/morphology/akinete.html
    sha256: bf8686887c8515b7ab7ae685024f5b144dcbcb895a95776777b2f5344882c1a1
    role: context
  - path: pages/umap.html
    sha256: dd913d04c697845b9d9bec2b5867bf72531d2c2bfa68918ec91c7447c0297926
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 5b5324c049eddcaa52bb81f0ff92b4f01d1b17b43cb539a2008145df4341573d
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 707ad1e942d991673762ae237d66a20473ac14f612804ad9e4cf7322d17ecd92
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3bd02c2bc822bb743f188bfe6de79dcf8363e3a9c1af1704695a10526095291e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 4b19a6f8561c259bd4aa3ec207f71fef28ed7f74ed1742ff91d067d5514181c0
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9d8ae15a12460d72f0e02c12e9cce81535082ea2590d87e017fdc7785d2a7625
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: eb21f081bbfbb9466f32415b0c429b175a68cc5fe4548c891f4ae1db8b4c98f8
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
    sha256: f3938c4fbec57527edb5dff915c3c4014bf7342c83a22ced806fae24864523b5
    role: context
  - path: research/akinete-causal-curation-2026-12-10.md
    sha256: 499c0499635a2a9516bd5b446ccba1787731110f226c9c8e4be8b918b3d8d5fc
    role: context
  - path: research/akinete-causal-sources-2026-12-10.json
    sha256: 744a517f4e8850cb319316b3c59ce8800b7dc6fe1581e62124af7efca532843f
    role: context
  - path: research/desiccation_tolerant-akinete-envelope-research-2026-12-27.md
    sha256: 55b00fb022b412dc58e9bd11f138c384c4dabd859772489fb771cda26f9f69e0
    role: context
  - path: research/desiccation_tolerant-akinete-envelope-sources-2026-12-27.json
    sha256: 0f4ed75dcfb2147dc1f855f48185699f5dbbe488af23e36a69444ce1fbb5e7da
    role: context
  - path: research/traits/environment/desiccation_tolerant-deep-research-falcon.md
    sha256: d3a5a3352f99083f91ae85276c81e033439e1aae27b369b2d8a785727c94abef
    role: context
  - path: reviews/structured/20261210T195716Z-akinete-envelope-causal-graph/review.md
    sha256: 79338714629baf79dafa2dca5b5bd3cc2dd8e835d6d908f176e662107005434d
    role: context
  - path: reviews/structured/20261210T195716Z-akinete-envelope-causal-graph/review.yaml
    sha256: d5d416747fc257ce19ab6d5f5522ea899af15fccd2e98d976396291190ce427c
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_akinete_trait.py
    sha256: ee4a826f3942e31ca2665decf049637c28666e9ed6019e7d96883c7d9d486a06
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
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
  target_id: traitmech:000010
  path: data/traits/environment/desiccation_tolerant.yaml
  label: desiccation tolerant
  ownership_note: Assess whether the cyanobacterial envelope evidence supports recovery
    after drying. Separate stress survival from ordinary germination, and distinguish
    direct cell observations from a general model.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 644 uses.
  target_ids:
  - traitmech:000010
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions linked to the two graphs.
  target_ids:
  - traitmech:000010
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000010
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
  - traitmech:000010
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
  - traitmech:000010
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000010
  command: just validate data/traits/environment/desiccation_tolerant.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000010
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
  - traitmech:000010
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
  - traitmech:000010
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000010
  command: just validate-strict data/traits/environment/desiccation_tolerant.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 983 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000010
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
  - traitmech:000010
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed graph, coverage, predicate, discussion and excerpt
    checks. Validation rejected the deletion of a subject, predicate or evidence reference
    and the use of an invalid scope.
  target_ids:
  - traitmech:000010
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both parses locate 16 excerpts in 14 paragraphs of six sources. The comparison
    also covers ten control passages, all ten earlier edges and Garg Figures 3, 4
    and 5.
  target_ids:
  - traitmech:000010
  command: Check exact passages using two parsers and compare the evidence with the
    original figures
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both graphs are connected. All eleven nodes, ten edges, evidence entries,
    two example taxa and the protein example match the record. The check covered HTML
    and embedded data. Interactive behavior was outside its scope.
  target_ids:
  - traitmech:000010
  command: Compare the generated page and discussion index with the committed record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 983 examples resolve. The 88 label differences elsewhere are unchanged.
    Both named strains resolve. The protein example and the akinete example agree
    at NCBITaxon:240292.
  target_ids:
  - traitmech:000010
  command: Resolve the complete example list against the pinned local taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000010
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 123 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000010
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
  - traitmech:000010
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the desiccation tolerance row changed. The old graph had three components.
    Both replacements have one component and the new action is CURATE_ROOT. Both versions
    propose the same 20 pH and salinity combinations and fail the same two assertions.
  target_ids:
  - traitmech:000010
  command: Compare the two priority tables and run the two failed assertions on both
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/desiccation_tolerant.yaml
  locator: Definition, examples, two graphs and two open discussions
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The definition requires survival of severe water loss followed by renewed
    growth. It leaves the protective process open. Each graph ends with an observation
    that meets the definition.
  snapshot_sha256: f2950133348b436ff1b4321a4a96c5615c52abd0868a9a6e2cd24931db9f8576
- evidence_id: related
  kind: prior_review
  reference: reviews/structured/20261210T195716Z-akinete-envelope-causal-graph/review.yaml
  locator: Akinete development and envelope formation
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The related record connects the glycolipid to formation of the akinete
    envelope. A separate comparison of outgrowth after drying is needed here.
  snapshot_sha256: d5d416747fc257ce19ab6d5f5522ea899af15fccd2e98d976396291190ce427c
- evidence_id: history
  kind: record_content
  reference: research/traits/environment/desiccation_tolerant-deep-research-falcon.md
  locator: Scope of the earlier synthesis, especially section 8
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The earlier report discusses protective molecules and limits of inference
    across taxa. It motivated the search for a comparison within one organism. It
    does not serve as primary evidence for a new edge.
  snapshot_sha256: d3a5a3352f99083f91ae85276c81e033439e1aae27b369b2d8a785727c94abef
- evidence_id: study
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2021.645028/full
  locator: Strains, Results and legends to Figures 3–5
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The authors studied the FD lineage of Anabaena variabilis ATCC 29413. They
    identified the disrupted locus as Ava_2595 and compared the mutant DR752 with
    the parental strain. The article describes outgrowth at matched chlorophyll loads.
  snapshot_sha256: c74639c32e756846443d524c9b35e2fc0c5af507d629e6b3a4fd7e034a8c0d01
- evidence_id: development
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g003.webp
  locator: Panels A and B with the Results on germination
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: Differentiation was delayed. Later cultures of both strains contained mature-looking
    akinetes. In the absence of prior drying both produced filaments and the authors
    report similar timing of division and pigment recovery.
  snapshot_sha256: 6a2c43efa580a0392861431020726e62279d1b8a98cbac5316f49bf0038011cf
- evidence_id: layers
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g004.webp
  locator: Panels A–C with the Results on glycolipids
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The outline in the lipid stain, a specific thin-layer chromatography band
    and two laminated layers are missing in the mutant. Electron microscopy still
    shows the outer polysaccharide layer.
  snapshot_sha256: 5677b3c38b06a20e78d8f138298432fb860034bbfad44bde9c19b73e37173223
- evidence_id: recovery
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g005.webp
  locator: Panel A, comparison before and after drying
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: Both strains show outgrowth in the controls. After drying, wild-type akinetes
    show stronger outgrowth than mutant akinetes or wild-type vegetative cells. Some
    growth remains in the mutant.
  snapshot_sha256: 5947685b4d5699d79765dffbf041556053c4cbb3e3600ef7b52f16815565039f
- evidence_id: neighbor
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC8064123.1/Data_Sheet_1.pdf
  locator: Supplementary Figure S3 caption read alongside the article
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The comparison of downstream hetN expression concerns heterocyst differentiation.
    This limits interpretation of the insertion without identifying the contribution
    of hetN in akinetes.
  snapshot_sha256: 05eb2e1bafbb847d033945425a8dc1bc56353e3713eb4bcf82cc93d3e98b5e14
- evidence_id: protein
  kind: database
  reference: UniProtKB:Q3M9X6
  locator: Archived search result for Ava_2595, entry 107, sequence 1
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The single hit is an unreviewed 506-residue protein in the ATCC 29413 proteome
    UP000002533. The locus and taxon match. The paper supplies the name hglB. The
    database description does not establish the substrate.
  snapshot_sha256: 71de24b8dd04c114bf0a00d0b9eba349555ee94410670c6ecd58e695d6d851e1
- evidence_id: colonies
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4669540.1/PMC4669540.1.xml
  locator: Methods on aggregate scoring and Results on the vacuum-only comparison
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: Previously dried Chroococcidiopsis sp. CCMEE 029 formed colonies after
    rehydration in the vacuum-only comparison. The study counted a cell aggregate
    as one unit. Results differed under combined exposures.
  snapshot_sha256: c658996c94c79deb179a77795ebc40343ed3a5d7b708c841fcad24e73e70b685
- evidence_id: integrity
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18931823&retmode=xml
  locator: Indexed abstract, single-cell observations
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: Dried aggregates included live and dead cells together. Membrane integrity
    and metabolic activity after rehydration offer evidence about individual cells
    that cannot be recovered from the colony count.
  snapshot_sha256: de08b68353e9012f876e883dd5dca2059ed8b6595b4cf0231e68dc275ca46b0a
- evidence_id: revival
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37944070&retmode=xml
  locator: Indexed abstract, comparison of two cyanobacteria
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The authors describe recovery in an endolithic Chroococcidiopsis isolate
    and a loss of that capacity in the Synechocystis comparison. The abstract does
    not establish a shared route of protection.
  snapshot_sha256: 187c6d27d63b3ce68fc922d41415a4cb14d04f79a547f3c7c65d6b04af0894f8
- evidence_id: growth
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21145608&retmode=xml
  locator: Indexed abstract, opening comparison and growth at reduced water activity
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: Xeromyces growth at reduced water activity provides a comparison for the
    definition. The observation concerns active growth under a water limitation.
  snapshot_sha256: 6c93a93b9efa6d4b953b072c2343558587511681b2ca6bed2e2ca0d7fc4b6583
- evidence_id: arrest
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35208886&retmode=xml
  locator: PubMed abstract of the anhydrobiosis review, DOI:10.3390/microorganisms10020432
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: Anhydrobiosis describes the reversible suspension of metabolism during
    severe water loss in certain organisms. It cannot be assumed for every dried cell.
  snapshot_sha256: 60411f2ada9c07f5755ebbcdf3ab8f594359c436f1d5a6fc69a31a6dac922899
- evidence_id: go
  kind: database
  reference: GO
  locator: GO:0008283 and GO:0071465
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The terms distinguish proliferation of a population from the broader cellular
    response to desiccation.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: viability
  kind: database
  reference: PATO
  locator: PATO:0000169
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: Viability describes a quality of the cells and remains separate from a
    subsequent increase in cell number.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002326 and RO:0002234
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: A contributory role leaves other factors open. The output of layer formation
    is the laminated structure.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: inventory
  kind: record_content
  reference: research/desiccation_tolerant-akinete-envelope-sources-2026-12-27.json
  locator: Source representations, passages and earlier claims
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The inventory records the locations of all sixteen excerpts, the dispositions
    of all ten prior edges, both earlier record citations and the former genus-level
    example.
  snapshot_sha256: 0f4ed75dcfb2147dc1f855f48185699f5dbbe488af23e36a69444ce1fbb5e7da
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/desiccation_tolerant.html
  locator: Examples, discussion links, embedded graphs and rendered evidence
  accessed_at: '2026-12-27T23:59:10Z'
  support: supports
  summary: The two graphs have distinct endpoints for recovery, with the same trait
    identifier. Only the akinete graph includes the protein example. Both open questions
    link to their respective graphs.
  snapshot_sha256: a2e57df57d22785c7c4778468c17c8bf3ac28f75a7b80e052774cafa5ffd1dfd
assessments:
- assessment_id: identity
  area: identity
  topic: What counts as desiccation tolerance?
  outcome: supported
  summary: Renewed growth after extreme water loss and rehydration meets the definition.
    A reversible arrest is relevant context. Active growth at low water activity answers
    a separate question. A specific protective process need not be built into the
    definition.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - record
  - arrest
  - growth
  - colonies
  - recovery
- assessment_id: evidence
  area: evidence
  topic: What does a colony establish?
  outcome: supported
  summary: The result establishes growth from a viable unit. The aggregate convention
    and the mixture of live and dead cells rule out assigning the same outcome to
    every starting cell. The CCMEE 029 example is limited to the stated exposure.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - colonies
  - integrity
- assessment_id: context
  area: graph
  topic: What do the observations have in common?
  outcome: supported
  summary: Five associations relate drying, reversible arrest, cellular response,
    viability, recovery and colony growth. The final edge identifies the phenotype.
    The separate strain comparison supports variation in recovery. It cannot assign
    the envelope mechanism to Chroococcidiopsis.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - record
  - colonies
  - revival
  - arrest
  - integrity
- assessment_id: locus
  area: grounding
  topic: Is the protein reference appropriate?
  outcome: supported
  summary: Ava_2595 links the name used in the article to Q3M9X6 in Trichormus variabilis
    ATCC 29413. This is a reference for the strain background. It does not verify
    the exact sequence of the FD stock or its derivative.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - study
  - protein
  - related
- assessment_id: envelope
  area: graph
  topic: What links HglB to a particular envelope structure?
  outcome: supported
  summary: The missing lipid signal, band and lamellae agree while the outer polysaccharide
    remains. This supports a contribution to formation of the glycolipid layers without
    assigning an exact enzymatic reaction or a separate composition to each lamella.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - layers
  - study
  - related
  - protein
- assessment_id: timing
  area: evidence
  topic: Could delayed differentiation explain the result?
  outcome: supported
  summary: The delay is real. Mature cultures later produced filaments with similar
    timing under unstressed conditions. That observation weighs against a complete
    inability to germinate. Residual differences in maturation and effects of the
    insertion on nearby genes remain possible.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - development
  - study
  - neighbor
- assessment_id: phenotype
  area: graph
  topic: What supports a role for the laminated layers in desiccation tolerance?
  outcome: supported
  summary: Wild-type akinetes retain stronger outgrowth after drying than either comparator.
    The mutant retains some growth. The graph describes a contribution and uses renewed
    growth as the defining observation. A decrease in water loss remains a hypothesis.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - recovery
  - development
  - layers
  - neighbor
  - study
- assessment_id: units
  area: quantity
  topic: Can survival percentages be recovered from the plate?
  outcome: supported
  summary: Matching chlorophyll does not establish equal numbers of mature akinetes.
    The spots integrate survival, germination and later proliferation. The image does
    not provide individual probabilities or a count of independent replicates.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - study
  - recovery
  - development
- assessment_id: terms
  area: grounding
  topic: Do the terms and relations preserve the distinction between observation and
    mechanism?
  outcome: supported
  summary: The observational graph separates viability from proliferation. The mechanistic
    graph names the specific envelope structures and describes both the formation
    process and its output. The trait node retains the record identifier in each graph.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - go
  - viability
  - relations
  - record
- assessment_id: prior
  area: provenance
  topic: How are the previous claims treated?
  outcome: supported
  summary: The earlier graph had three components and lacked edge excerpts. The original
    references and reasons for each change remain in the inventory. Candidate roles
    for repair, protein protection and glass formation are open questions for other
    organisms. The current evidence does not disprove them.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - history
  - inventory
  - record
- assessment_id: display
  area: provenance
  topic: Can the evidence be traced on the page?
  outcome: supported
  summary: Both strain examples, all ten edges and the protein example match the source
    record and their evidence entries. The source inventory supplies locations and
    digests for the archived material.
  target_ids:
  - traitmech:000010
  evidence_ids:
  - render
  - record
  - inventory
findings: []
actions: []
links:
- research/desiccation_tolerant-akinete-envelope-sources-2026-12-27.json
- research/desiccation_tolerant-akinete-envelope-research-2026-12-27.md
- history/records/desiccation_tolerant/2026-12-27T235153Z-codex-4aeebc.yaml
- data/traits/morphology/akinete.yaml
- research/akinete-causal-sources-2026-12-10.json
- research/traits/environment/desiccation_tolerant-deep-research-falcon.md
- reviews/structured/20261210T195716Z-akinete-envelope-causal-graph/review.yaml
- research/akinete-causal-curation-2026-12-10.md
limitations:
- This is a self-review using locally archived material. The inspection covered Garg
  Figures 3, 4 and 5A and the Supplementary Figure S3 caption. The colony study was
  read in XML. The remaining four publications were available for this review as abstracts.
- The insertion comparison lacks genetic rescue. The downstream expression assay concerns
  heterocysts. The plate does not separate survival during drying from germination
  and subsequent growth. Water flux was not measured.
- The former references that were set aside were not all checked against their originals.
  The discussion preserves the questions without generalizing one cyanobacterial mechanism.
- The offline product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both the parent and source corpora.
tags:
- microbiology
- desiccation
- akinetes
```
