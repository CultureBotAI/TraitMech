# Why pink cells can have different walls

- Review: 20261219T140137Z-gram-negative-reaction-and-envelope-structure
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T05:10:45Z
- Finished UTC: 2026-12-19T14:01:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph links loss of primary color to the pink or reddish reaction. The comparative microscopy report describes loss of a labeled complex in Escherichia coli. A second study found that a negative reaction can occur in rods with a wall of the Gram-positive type.

## Scope And Provenance

The staining reaction, microscopy evidence, species example, ontology labels, history and generated pages.

Selection: This review covers the definition and each edge of the current graph for one reaction class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e36a8fbf4b7ae968595f23195e2477577d63101f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000699 | data/traits/morphology/gram_negative.yaml | maintained | gram negative |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000699 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000699 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000699 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000699 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000699 | The source check verified the ontology, 7 retained files and 11 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000699 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000699 | 8 verified in abstracts, 3 absent from abstracts. Eight of eleven excerpts matched the indexed abstracts. The three remaining passages about counterstaining and color matched the retained PMC article. |

## Scientific And Domain Assessments

### Check what the phenotype records

identity: supported. Targets: METPO:1000699.

The reviewed class is a child of the Gram stain term. Loss of primary color is the relevant observation. The structural review describes an envelope common among bacteria with this designation.

### Identify the marker in the comparison

graph: supported. Targets: METPO:1000699.

The companion papers describe a dye precipitate and the analogue used for microscopy. Escherichia coli lost both internal and surface marker. The authors saw the outer membrane detach at the same time.

### Trace the visible color

graph: supported. Targets: METPO:1000699.

When little of the primary dye remains, the counterstain supplies the observed color. The review includes alternative dyes, so the node denotes the role of a second dye.

### Check the boundary of the anatomical claim

grounding: supported. Targets: METPO:1000699.

Thin sections of Arthrobacter globiformis rods showed a Gram-positive type of wall despite a negative stain. The older name for Crystallibacter crystallopoietes is listed in the taxonomic file. The outer membrane node is specific to the E. coli example.

### Separate the visible result from its explanation

evidence: supported. Targets: METPO:1000699.

The negative reaction describes the observed color. The METPO definition describes a common envelope, but the contrast between rods and cocci shows why membrane count cannot be inferred from color alone.

### Source coverage and record history

provenance: supported. Targets: METPO:1000699.

The 11 passages used in this assessment matched the original sources. The manifest covers the pinned ontology and 7 external files. External file counts are 6 awaiting receipt verification, 1 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41579-019-0201-x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=31142822&amp;retmode=xml — Abstract, opening sentence | supports | The review describes a common envelope organization with an inner and outer membrane. That structural description supplies context for the term Gram-negative. |
| source-2 | doi:10.3109/10520299609117151; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8724440&amp;retmode=xml — Abstract, discussion of contrasting dye retention | supports | The review connects a relatively thick wall to retention of the dye complex and links the contrasting reaction to loss of dye from the cell. |
| source-3 | doi:10.1128/jb.156.2.846-858.1983; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=6195148&amp;retmode=xml — Abstract, contrast between the two species | supports | Internal marker remained in Bacillus subtilis when the surface precipitate was lost. In Escherichia coli the authors saw loss at both locations and disruption of the outer membrane. |
| source-4 | doi:10.1128/jb.156.2.837-845.1983; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=6195147&amp;retmode=xml — Abstract, explanation of the precipitate and comparison with the marker | supports | The usual dye forms an insoluble precipitate in cells of both reaction types. The electron-dense marker gives an analogous complex. The contrast in color therefore cannot be assigned to the presence of precipitate in only one group. |
| source-5 | doi:10.1128/microbiolspec.gpp3-0044-2018; https://pmc.ncbi.nlm.nih.gov/articles/PMC11086966/ — Historical introduction, HTML paragraph 8 (zero-based) | supports | The review links the purple appearance to retained stain. Pink or reddish color appears with the second dye when little or no primary color remains. |
| source-6 | doi:10.1128/jb.114.1.378-389.1973; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=4121451&amp;retmode=xml — Abstract, transition cells and comparison with A. globiformis | supports | The authors found a positive coccus and an apparently negative projection in the same transition cell. Gram-negative A. globiformis rods had a Gram-positive type of wall in thin section. |
| source-7 | source:ncbi:taxonomy-gram-reactions-four-species-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1665,37928,1423,562&amp;retmode=xml — Taxon 562, 1665, 37928, ScientificName and Rank | context_only | NCBI Taxonomy places Escherichia coli (562, canonical example), Arthrobacter globiformis (1665), and Crystallibacter crystallopoietes (37928) at species rank. The cited paper uses the earlier name Arthrobacter crystallopoietes. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000699 | supports | METPO places this reaction under Gram stain. Its description links the color outcome to an envelope type. The reaction alone cannot establish the membrane structure in every organism. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000014 | supports | Color describes the pink or red appearance of the stained cells. Membrane structure needs separate support. |
| release-go | GO releases/2026-07-26; go.obo — GO:0005618, GO:0009275, GO:0009276, GO:0019867 | supports | The envelope, wall and division site terms identify cellular structures. The microscopy papers establish which structures were associated with the reported reactions. |
| release-chebi | CHEBI 254; chebi.obo — CHEBI:41688, CHEBI:77181, CHEBI:8005 | supports | The release distinguishes the chloride salt from the crystal violet cation. Neither term alone describes the intracellular precipitate. |

## Limits And Additional Notes

- The microscopy comparison followed a platinum marker in E. coli. It distinguishes deposits in the authors’ images without establishing where free crystal violet resides.
- The wall of a particular negatively staining cell cannot be classified from the visible reaction alone. The microscopy contrast also concerns cells changing shape.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T140137Z-gram-negative-reaction-and-envelope-structure
kind: record
repository: culturebotai/TraitMech
title: Why pink cells can have different walls
started_at: '2026-12-18T05:10:45Z'
finished_at: '2026-12-19T14:01:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The graph links loss of primary color to the pink or reddish reaction. The
  comparative microscopy report describes loss of a labeled complex in Escherichia
  coli. A second study found that a negative reaction can occur in rods with a wall
  of the Gram-positive type.
source:
  git_revision: e36a8fbf4b7ae968595f23195e2477577d63101f
  state: git_commit
  inputs:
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: 3bb4366bbbded761d74a65efaa3d2ed6d13aee194ffd5d8c396136c2f856acb2
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/gram_negative.yaml
    sha256: c21ee6c12ae06a9baf002bbb3b0ab80c3210113bbbf30c688a62c44654234793
    role: target
  - path: data/traits/morphology/gram_positive.yaml
    sha256: 8f566864d7f522273d2fb37ab98c96d210d998f8c06a155e1adc0cea2742b325
    role: context
  - path: data/traits/morphology/gram_stain.yaml
    sha256: 60f83094e141e00f1a86bde7b23cab09bde9c53137bd1f82df2bc62ef9cf130a
    role: context
  - path: data/traits/morphology/gram_variable.yaml
    sha256: 619e3c2c7cb6bda49b0598e41c96eaf94467d2501224e18abc45a8e4417708fa
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/gram_negative/2026-12-19T123915Z-codex-fd3095.yaml
    sha256: cb8741a2ca075babc3191f9630d3a49cff43d119e47a8d4f94c965424f0be690
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: d33cae38a07b4ae4fefe8b6a5f48f8aeff16b72a5f756eefeb8aa6da799d3144
    role: context
  - path: pages/category/morphology.html
    sha256: 9b5a2f257f38b28ade5eb049858115cfb05b161f8d7741997c1f2250d8a5f6c5
    role: context
  - path: pages/category/physiology.html
    sha256: 9d7df9a12e4503fce806b82b904897e7a6c875ab954ffd8c66b66842a6432b00
    role: context
  - path: pages/data/traits.json
    sha256: e46cc6d03ba05d1811e13b2be738d1b3a6354d0d9724a5753785fe95edb22739
    role: context
  - path: pages/traits/morphology/gram_negative.html
    sha256: 829aceb9fad1bf2faa99e47fa68da0b221be793266831b5cb208e2f32c055299
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 253c8e54eb897bdf5a6d739d53debcbe0ebf14616dcc15fc81d6b0e34b8f33cf
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: bdc6ea190373ce912df4391816c80a379e2cce8469cd55ce2299584d1f2f232e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a44106db43348a2511291093932b25f73358012081c6c55863540b1d7610ecd9
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2795b95fa416bb6d4e57054fbd862207d01e5a5e99351b5dc5d8442f5b7c0241
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 98f307886044895292ff2673e7af3a5bd69bb84efc0f2492df3a1c53b31cedf1
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/alpha_mannosidase_activity-causal-sources-2026-12-13.json
    sha256: a47fb5e0f98a1a4e273cb58f12fc46b1eda4631fdf99326d05e3c99fde3c9697
    role: context
  - path: research/bacterial_mycophagy-causal-sources-2026-12-14.json
    sha256: 749c276f0a2914b6769a293e334a0b9873d6baa2ce979bcf99c8cd0f35231754
    role: context
  - path: research/beta_galactosidase_activity-causal-sources-2026-12-13.json
    sha256: 87962f8f556f2129ca1cdc3adba026a60e03111bfd21fa4377ef2d988f573b46
    role: context
  - path: research/beta_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: d81e94283f19b56bdb88adfdc512289e96ce26402095d50a1ce815a5c15216eb
    role: context
  - path: research/collective-predation-causal-curation-2026-12-11.md
    sha256: 449869758ad5351c8edfcee792f574a8e6e59de3f5c7d3f8989e40871c49c333
    role: context
  - path: research/gram_negative-causal-research-2026-12-19.md
    sha256: a8c2bad377383fc3435fbc3cb57bd7216354d11dadf826a7e115a5945a424e17
    role: context
  - path: research/gram_negative-causal-sources-2026-12-19.json
    sha256: 71c1d6cdd0e767cd45b38f74ac32a93ede3ffa7630a29f9c60b25dfabf43c9c2
    role: context
  - path: research/lecithinase_activity-causal-sources-2026-12-13.json
    sha256: bcffbf8b416c9271faba517f54341e083cc51fcf1844d8f99fbd761dcbed368e
    role: context
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
    role: context
  - path: research/traits/ecology/animal_pathogen-deep-research-falcon.md
    sha256: fafcaa4b0e0df39997876ace93df196db8b9a5ead69d923d377ad827f299b340
    role: context
  - path: research/traits/ecology/biofilm_formation-deep-research-falcon.md
    sha256: 4cb06b719efcf8d2ba0441b6e6b07ad3530feaba66ddd3a8598044b278ff6cce
    role: context
  - path: research/traits/ecology/gut_associated-deep-research-falcon.md
    sha256: 4c1e69c7ba863ad8299bc05dcfb4db9790c82838d83c8a654a9c5a16bb150e65
    role: context
  - path: research/traits/ecology/pathogenic_to_host-deep-research-falcon.md
    sha256: 1ed6a9dfdfdab722d0fb1a21da184cbbb32191332120aea4651fed3d27096a6a
    role: context
  - path: research/traits/ecology/plant_pathogen-deep-research-falcon.md
    sha256: 123cf4c58bc637a174c6cf1627f0d7f2deb823f71b5e938495c3dfad101c5f20
    role: context
  - path: research/traits/ecology/predatory_bacterium-deep-research-falcon.md
    sha256: 736d89e901c0bc5c2933e61e128791ecaf7a84d7b40e0362fdfb9229ec450935
    role: context
  - path: research/traits/environment/acidotolerant-deep-research-falcon.md
    sha256: f83edcf4abd962ba42afdcdf1900bc7911a65f2b5b15ac7604bf1404ec038080
    role: context
  - path: research/traits/environment/aerobic-deep-research-falcon.md
    sha256: 21a412b2e75d51fa1fd36e2ca20c2358bf95232bf8431c10ff22185f8ffbbfbc
    role: context
  - path: research/traits/environment/aerobic-edison-literature-meta.yaml
    sha256: d5de366248da3237e4cb85e9aab0a3919f4a03436e224ac08526a4d59c97384b
    role: context
  - path: research/traits/environment/cadmium_tolerant-deep-research-falcon.md
    sha256: 628b8317475de5ec44061901b0ce34471382bba70008676cd3ec59df32b7bf44
    role: context
  - path: research/traits/environment/copper_tolerant-deep-research-falcon.md
    sha256: a13f3a85b8bf51a8148e9b13f033409c2e837800c9d47ab1ac0faaf746960d4d
    role: context
  - path: research/traits/environment/desiccation_tolerant-deep-research-falcon.md
    sha256: d3a5a3352f99083f91ae85276c81e033439e1aae27b369b2d8a785727c94abef
    role: context
  - path: research/traits/environment/facultatively_aerobic-deep-research-falcon.md
    sha256: 47b1718ab68925a26210ba01a3016f36b15ae6fa60d6f818d635bc14b532387a
    role: context
  - path: research/traits/environment/facultatively_anaerobic-deep-research-falcon.md
    sha256: f0ceb3198305897de66642929899d6094669befa07f4565e6f1d5833ef7d7eee
    role: context
  - path: research/traits/environment/mercury_tolerant-deep-research-falcon.md
    sha256: a977f36798ccc1fdbf5de072cac06d98e63f0997693aea8a4f4a9858d0085c73
    role: context
  - path: research/traits/environment/mesophilic-deep-research-falcon.md
    sha256: 85c0d3e0045c2d7e7ccab6bcdd9cb24a626b42194fa98197d4650358991f01db
    role: context
  - path: research/traits/environment/metal_tolerant-deep-research-falcon.md
    sha256: 7ea51cb18101fc734faf9378b86abfef0c722bd83997bb29e425a6e88a263940
    role: context
  - path: research/traits/environment/microaerotolerant-deep-research-falcon.md
    sha256: bdebcec9da0b72c05b4f211242d2ad4ae62bde1e63327ffb63234789d5f4d704
    role: context
  - path: research/traits/environment/nacl_delta_low-deep-research-falcon.md
    sha256: 8c74224a6e672b640e52cce6990de3806348184b09407c4604aed6b11976b188
    role: context
  - path: research/traits/environment/nacl_optimum_low-deep-research-falcon.md
    sha256: 8d10987347c5c4de961e46a75270be81aa782bee5b0f83488798aaa837ada656
    role: context
  - path: research/traits/environment/nacl_optimum_mid2-deep-research-falcon.md
    sha256: 509d6484046dd01c1e03d13fe70e7526a4c15bc6ef51ffa5d0a51aea4c937a5e
    role: context
  - path: research/traits/environment/nacl_range_low-deep-research-falcon.md
    sha256: 910a002785e114ca591170caf3be0ffc069802a1aea49d153b5fc6aee6830567
    role: context
  - path: research/traits/environment/obligately_acidophilic-deep-research-falcon.md
    sha256: b3bdab20d6bce87d55b4d08850f5125f2d32127a3536cc41e937d132158394b8
    role: context
  - path: research/traits/environment/obligately_alkaphilic-deep-research-falcon.md
    sha256: 4c3ec1b2c17dd34816ccbc06a854a590bceee195817bc1aff0864c0da4ca5773
    role: context
  - path: research/traits/environment/ph_delta_mid1-deep-research-falcon.md
    sha256: bb57bc018563a36061b87067734760d2a3ae450afc4afa3fa8024750d0a213d7
    role: context
  - path: research/traits/environment/psychrotolerant-deep-research-falcon.md
    sha256: 86d68a88622ba59e17281caeb6f172e5d2721c64ef9293fe91e6b837611068cb
    role: context
  - path: research/traits/environment/radiotolerant-deep-research-falcon.md
    sha256: e4f948fc8160b0f55dfbb1aca53a0f2e26f6fa3f21a278c896fc61f87fc49a1c
    role: context
  - path: research/traits/environment/slightly_halophilic-deep-research-falcon.md
    sha256: 469aebe312af23337b2388eb1b9cee1fdca31d87abf0a111edc7e01adf3664a6
    role: context
  - path: research/traits/environment/temperature_delta_low-deep-research-falcon.md
    sha256: fa208faf5999733a4fa73941c3baf4237f24c626bdc8c1a699579175d3bba210
    role: context
  - path: research/traits/environment/temperature_optimum_mid1-deep-research-falcon.md
    sha256: c2f2110483e480e51bb8e32559d59470d6de1494262009273b5f36328b4cb388
    role: context
  - path: research/traits/environment/temperature_optimum_mid2-deep-research-falcon.md
    sha256: 566ee887525ddef81dd024e7c3e9684093194c086ebba166a5a5fc16b20cae33
    role: context
  - path: research/traits/environment/temperature_optimum_mid4-deep-research-falcon.md
    sha256: 279ba9abc7c2b28b72b0f24a3bd372b976121bc9e28087c5c1ea44dd3d1acdd4
    role: context
  - path: research/traits/environment/temperature_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 5b87a257a707581ddbffa00c15de2bd3741ddf592a7a5dd4d45cea7f1acf038e
    role: context
  - path: research/traits/environment/temperature_preference-deep-research-falcon.md
    sha256: 2d198f87d2ccb7759ae7b9e0653208d945187eb8bed6e6eb046e5d38ca4f8721
    role: context
  - path: research/traits/environment/temperature_range_mid1-deep-research-falcon.md
    sha256: 28dd2c073148c442458d3feee820d5d4d33c6ab3ed0f886d94061112ffe0e8c1
    role: context
  - path: research/traits/environment/temperature_range_mid2-deep-research-falcon.md
    sha256: fcfa93d90e3ef895bd20d0dcb52aef05f95048b42b74a56d7b9e4b2800739558
    role: context
  - path: research/traits/environment/thermophilic-deep-research-falcon.md
    sha256: 61e73e6d7d44e0d9d4752e19c864e5b0d1e8094777bbdfa208c08847ea1d3af2
    role: context
  - path: research/traits/environment/zinc_tolerant-deep-research-falcon.md
    sha256: 0549dcc8da3c2f99f4dc7572fac72e75dd71c0a7e4fe22f8199f6dc9b683d54c
    role: context
  - path: research/traits/genomics/gc_high-deep-research-falcon.md
    sha256: 23be16c0bad4cceb49b082e5eb95baee64c42919919eaaf902369f00e5821f18
    role: context
  - path: research/traits/genomics/genomic_island-deep-research-falcon.md
    sha256: 4b8f488941d027b7ded38046dc2dcf8234ffea81693aa6166c1b64d5945cdfac
    role: context
  - path: research/traits/genomics/mobile_genetic_element-deep-research-falcon.md
    sha256: 805bef378f959c494e7c5a36b8d8419c824d132850e3958efa2d6fa6dd710ce7
    role: context
  - path: research/traits/metabolism/aerobic_respiration-deep-research-falcon.md
    sha256: e2e3062f2c310e5f438c01eea2cdc0b4e34326ab0e47e00a8f50d38e28c4b8ef
    role: context
  - path: research/traits/metabolism/anaerobic_respiration-deep-research-falcon.md
    sha256: a1f2069cc3030fbede5354dbe4855ac6038394b57930cbc0bc1d4c9381611077
    role: context
  - path: research/traits/metabolism/anoxygenic_photosynthesis-deep-research-falcon.md
    sha256: ee0c3c9aab5d849681d4272e787489e3946a1b94ce74e7785d6728de29646dd7
    role: context
  - path: research/traits/metabolism/chitinolysis-deep-research-falcon.md
    sha256: 087085ec44960eedfecaecf64565171f81c6d0cc1831ac5bba28547fe55903b3
    role: context
  - path: research/traits/metabolism/disproportionation-deep-research-falcon.md
    sha256: 38fbe336f2fe2320e05a7862f639baf1e3287653ef26df7fca68082a43a73aab
    role: context
  - path: research/traits/metabolism/electron_transfer-deep-research-falcon.md
    sha256: 796bd8d89fcdf7933dccf1d1beeb55c811e39ebaaedd2282629413f3ed159aa4
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-deep-research-falcon.md
    sha256: 6d81b4c007d634a2e920a3e4de6ce87c3ae18dbb528f935377695fecc24a46c9
    role: context
  - path: research/traits/metabolism/lignin_degradation-deep-research-falcon.md
    sha256: 6175a1f3fd53b8a262307c38d1c7d2464756de7def9f76a8fcbd1c180375437f
    role: context
  - path: research/traits/metabolism/oxidative_phosphorylation-deep-research-falcon.md
    sha256: eb40a54df2883eb826cf256de7386125a7c02915ba54cd0641bad3e1c7c6f926
    role: context
  - path: research/traits/metabolism/starch_degradation-deep-research-falcon.md
    sha256: 70705c733a038b6e150573486f7fbbed05182f5b6fc256100aadf890a7160ef5
    role: context
  - path: research/traits/metabolism/xylan_degradation-deep-research-falcon.md
    sha256: ec113659a273d8c050e75549cfbbf0084d0d5761e1e3977bc3542f20ebdd453e
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/capsule-deep-research-falcon.md
    sha256: 89225d088e2d3b6f6f41348446e2cdb8a7770983f9ff639e238668a058ac45bc
    role: context
  - path: research/traits/morphology/cell_length_large-deep-research-falcon.md
    sha256: 0eec0d1d8ab0ac186d6b3f1b03b4d9606e56de2506074f8518f5789eac87b000
    role: context
  - path: research/traits/morphology/cell_length_very_small-deep-research-falcon.md
    sha256: 2a24e88444a4c3c784a70cc6af2df5f42d6a87293089201b73452fc182be9948
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
    role: context
  - path: research/traits/morphology/cell_width_large-deep-research-falcon.md
    sha256: 30ad7f8aaf774c5c5695966da270a79deab1cf18a7cdd57c75cf195444b97744
    role: context
  - path: research/traits/morphology/cell_width_small-deep-research-falcon.md
    sha256: 42b0011b954ec79a7f08453ad97cd1cf8754c96a682eb1902b1ef97bd2cbcace
    role: context
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/crescent_shaped-deep-research-falcon.md
    sha256: 7be7b459661d321727d8000fa47f87dcba284695b3dff2a2c3a7fd757f884f1d
    role: context
  - path: research/traits/morphology/curved_shaped-deep-research-falcon.md
    sha256: f536ca9a5f284ddd173788dedbaae2a0afa6a2f25285797badf54dc617ccd26c
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/filament_shaped-deep-research-falcon.md
    sha256: 95ad9008d00d46aab05e9f127b69091ff0f40936df21a7035654a2ccc98d49ed
    role: context
  - path: research/traits/morphology/flask_shaped-deep-research-falcon.md
    sha256: 954ba246d7da0691d8075694c7aab389b9a91b5826d4869ddd8c68eec946d877
    role: context
  - path: research/traits/morphology/fusiform_shaped-deep-research-falcon.md
    sha256: ef686102fe217eb0026a1e6092efef90db76c856e59e9c84c50ead302a0df751
    role: context
  - path: research/traits/morphology/gram_negative-deep-research-falcon.md
    sha256: 9fb19e9d1299538218d2de9f3bc92c5469c20a84216b7798370d21336396227b
    role: context
  - path: research/traits/morphology/gram_positive-deep-research-falcon.md
    sha256: 43bb73d164141e7e29a3efb2c2b4486796169d38a5aaa856b635c783aa175f31
    role: context
  - path: research/traits/morphology/gram_stain-deep-research-falcon.md
    sha256: 40d37e0195a57e5e28818b9bf0cd52059ca986f200d98ae66522fe7823bdea98
    role: context
  - path: research/traits/morphology/gram_variable-deep-research-falcon.md
    sha256: 13eeccd3c59ca1623cbe0062b48be99cbb39415f520f9f27ba07b4b304297e40
    role: context
  - path: research/traits/morphology/green_pigmented-deep-research-falcon.md
    sha256: cc0ccc2616edb2c6102fd7eb0c135f788619b4236879c8bc01bbb7abfcd17e5e
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/lophotrichous-deep-research-falcon.md
    sha256: aca55c2e2f4ed8013f63abd07d831cd99bcd38935ec70949011b7eddf4871cf1
    role: context
  - path: research/traits/morphology/non_motile-deep-research-falcon.md
    sha256: d1639479ba94e14f1006fc4d66650f4acd1ab19daa84e0eecac33c544cd4f8a6
    role: context
  - path: research/traits/morphology/non_spore_forming-deep-research-falcon.md
    sha256: 49442c651cb9e82cce6d855ba339d4c0dbddd70fee346a85bab35fa4061a702d
    role: context
  - path: research/traits/morphology/peritrichous-deep-research-falcon.md
    sha256: fc30f98c5d7fde886d21bfd434aa1e87290f7335b785716b08029ebc432e57af
    role: context
  - path: research/traits/morphology/pleomorphic_shaped-deep-research-falcon.md
    sha256: 0ce99da8052fde4befbd70752455ebb91b0276917fcbc98849e97267f26ae0ec
    role: context
  - path: research/traits/morphology/rod_shaped-deep-research-falcon.md
    sha256: 446d4610556aaf1bea541f9d57d243666514e2b493ac4a5a5964101fed3c3790
    role: context
  - path: research/traits/morphology/sarcina_arrangement-deep-research-falcon.md
    sha256: 256871716702086ff57deeb8bd891de0190dc30e1a096e8136a9522fe925b7dd
    role: context
  - path: research/traits/morphology/spindle_shaped-deep-research-falcon.md
    sha256: fa6c14fd2fbc14bfbc763c6f5255d0cde588f54930c9b39cab06235f4fa0bdb8
    role: context
  - path: research/traits/morphology/spiral_shaped-deep-research-falcon.md
    sha256: d11c01b60d18f4b4776ff7e6a35eebc775277b9da6c407ef289a031050a66122
    role: context
  - path: research/traits/morphology/streptococcus_arrangement-deep-research-falcon.md
    sha256: 0be8f40f51ee6c200b28c5998634afd46b4d0003826aba9982f621ea2edea5c2
    role: context
  - path: research/traits/morphology/swarming_motility-deep-research-falcon.md
    sha256: 8685c9c5fb9d56eddccade9c7e14b977783cba8421430a362e39ca5f210fc700
    role: context
  - path: research/traits/morphology/twitching_motility-deep-research-falcon.md
    sha256: 25d29c5cdcc3c4b48a0361d0b3d2f5d01e4ad3a778c2d5dff9b265eaab94942c
    role: context
  - path: research/traits/morphology/vibrio_shaped-deep-research-falcon.md
    sha256: 0c3e0c0cb3a894dbfb60309623affde2f0742736ddc4e52190f0addf71b24d59
    role: context
  - path: research/traits/physiology/antibiotic_resistance-deep-research-falcon.md
    sha256: d3fa45cdd58187d512b5e3b6524ae3b9fd445eed08ac99f819b5c2f4f186177a
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/chemotrophic-deep-research-falcon.md
    sha256: 82540367a5d65a57111a5997ec1408ef772d76d3c04d46755a0fc8491f33663d
    role: context
  - path: research/traits/physiology/heterotrophic-deep-research-falcon.md
    sha256: 9e12fb2940d10ba6dd935746ca310daa01550f053ebdaf20d1b4088f4eca5178
    role: context
  - path: research/traits/physiology/methylotrophic-deep-research-falcon.md
    sha256: f414682f212af2dd4734d557766726060dec61e91e85c03198ce2c4134fb806d
    role: context
  - path: research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
    sha256: aa3d0c7d9fd9365e62fbe38552e1a112d0e36cee811090cdd2a681beddbc98ab
    role: context
  - path: research/traits/physiology/nematode_repelling_activity-source-verification.json
    sha256: 4e3f2529c9123d3612d62775fb3d5e850cdc9cde88d871b7c0dc8c05f7d8c48b
    role: context
  - path: research/traits/physiology/oxidative_stress_response-deep-research-falcon.md
    sha256: db2484fede3c7fb2440df1b5e2d64a2f628814b3e1c9462d7c4711fcff6b9886
    role: context
  - path: research/traits/physiology/viable_but_nonculturable_state-deep-research-falcon.md
    sha256: 5ad531e60b96a3a85945aa78ab5cacd8afe0938774954b69b7a48e11d83007fe
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_abialpha_system_trait.py
    sha256: 669b3081afe7f452739bae0d97cf2b92a5f0a436dd081afcfff77e7d357afc03
    role: context
  - path: scripts/add_abik_system_trait.py
    sha256: 41a29d3d9c1825d5ab539f3ae7de973e43b7df40c3ba374b2ebd3399bff4bd0d
    role: context
  - path: scripts/add_abiq_system_trait.py
    sha256: 678a54fba1c38fa315f6cc3eebe6fd39dac36d131c30df10848a572672a3642e
    role: context
  - path: scripts/add_arsenate_respiration_trait.py
    sha256: 676717198ca03fed1e268653d085e2b0da09d88a3a15ad1b4be2b69d1c0f270f
    role: context
  - path: scripts/add_bsta_system_trait.py
    sha256: bfa8799ff33406056e3028aa8adbe17891e073c7f27434fa28f94411c0c44d47
    role: context
  - path: scripts/add_dpd_system_trait.py
    sha256: 1ff31dc4f0be08a2c58cad539e4c17afbf8d02d3daeb77b6f3bfbe5ffaaaee04
    role: context
  - path: scripts/add_gaps4_system_trait.py
    sha256: 2f6f10d069e8062e75759cd11b4e74b34a4686ed353b9f5d6861512bd0c5c41e
    role: context
  - path: scripts/add_gaps6_system_trait.py
    sha256: 0a32f5cc35986c849044739e2766d79d65824d32d3d890ee625d2d9dc3a745ac
    role: context
  - path: scripts/add_hailong_system_trait.py
    sha256: 5d08b051a70f9e00aa4148f85c48ad6bd2459f4fe9edd9e184001c31ac48cfbd
    role: context
  - path: scripts/add_heat_shock_response_trait.py
    sha256: 359af09c3e8a77c1fa4143638a3c85daa221d9966a829a35bd4d5574448b9b7b
    role: context
  - path: scripts/add_lecithinase_activity_trait.py
    sha256: 0edac18bedd6dbb8a13050f2be31d564229d36b817f184c6fb42508762652a84
    role: context
  - path: scripts/add_nematode_egg_hatching_stimulatory_activity_trait.py
    sha256: 916ebe2f0ec05a4f96fe1dc5463743b8ba16ddf0e4e0a1a63eae701b89c70909
    role: context
  - path: scripts/add_replicative_aging_trait.py
    sha256: 9e1f9095ed68aa2d12c799334a8c5c6f7d6758de8b0d78bd85d64ffd7743b743
    role: context
  - path: scripts/add_selenate_respiration_trait.py
    sha256: e34bf139883b8f763e4c429717fd2b62c84fd72a9dbef4d2c97043f1d28f48bf
    role: context
  - path: scripts/add_toxin_system_trait.py
    sha256: 6ad63bc375cc3d9a72cd6db58c34f7bfc920434b09bfa99cbf01cfb4979a881e
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/enrich_coagulase_negative_trait.py
    sha256: dcdbad88e4e2e9fc3ae9c8919a4022c10fe94ba3160f282a01b1fd6249838595
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_gram_stain_graph_183.py
    sha256: 5f6acdfc3a89a282795942234413193ed94b15bf5bb4a72e77c1fb027aeb6c00
    role: context
  - path: scripts/review_mesophilic_graph_183.py
    sha256: 46f9548808936268217a5e078fc1fa64d74cc2eeb69863ab6f3bb0da21e2b59c
    role: context
  - path: scripts/review_ph_delta_mid2_graph_183.py
    sha256: a7fcd17ebe8668b31f47c78b655ba908ffd537c3422f9bb2fd1cf3a66145b6c6
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/gram_negative.yaml
  target_id: METPO:1000699
  label: gram negative
  ownership_note: Separate the Gram-negative staining result from claims about every
    cell envelope. Check direct observations of dye loss and counterstain color.
scope:
  description: The staining reaction, microscopy evidence, species example, ontology
    labels, history and generated pages.
  selection: This review covers the definition and each edge of the current graph
    for one reaction class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000699
  exclusions:
  - target: Envelope architecture inferred from color alone
    reason: The comparison does not establish the membrane architecture of all organisms
      with this staining outcome.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000699
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000699
  command: uv run --offline python .temp/causal-20261210/inspect_gramreactions_final_v227.py
    gramreactions v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000699
  command: uv run --offline python .temp/causal-20261210/verify_gramreactions_products_v227.py
    gramreactions v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 7 retained files and 11 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000699
  command: uv run --offline python .temp/causal-20261210/verify_gramreactions_morphology_sources_v227.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - METPO:1000699
  command: uv run --offline python .temp/causal-20261210/check_gramreactions_candidates_v227.py
    gramreactions check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 8 verified in abstracts, 3 absent from abstracts. Eight of eleven excerpts
    matched the indexed abstracts. The three remaining passages about counterstaining
    and color matched the retained PMC article.
  target_ids:
  - METPO:1000699
  command: just verify-snippets --record .temp/causal-20261210/gramloss-record-draft-v4.yaml
    --out .temp/causal-20261210/gramloss-live-snippets-v4.tsv --delay 18
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1038/s41579-019-0201-x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31142822&retmode=xml
    — Abstract, opening sentence
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: The review describes a common envelope organization with an inner and outer
    membrane. That structural description supplies context for the term Gram-negative.
  snapshot_sha256: 78265a298c7bb0bdee49c8b464230922a538b58ff5b170161bdf88a966c9fbac
- evidence_id: source-2
  kind: authority
  reference: doi:10.3109/10520299609117151
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8724440&retmode=xml
    — Abstract, discussion of contrasting dye retention
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: The review connects a relatively thick wall to retention of the dye complex
    and links the contrasting reaction to loss of dye from the cell.
  snapshot_sha256: 194ce7d9f4a2d594485ebd9dc709842b4990dc1b7e32a0a72d3c99f31cc43091
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/jb.156.2.846-858.1983
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6195148&retmode=xml
    — Abstract, contrast between the two species
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: Internal marker remained in Bacillus subtilis when the surface precipitate
    was lost. In Escherichia coli the authors saw loss at both locations and disruption
    of the outer membrane.
  snapshot_sha256: c961939597bb47a29ee587441788f9e2bbdc541feff3a38dff29cc505be83574
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/jb.156.2.837-845.1983
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6195147&retmode=xml
    — Abstract, explanation of the precipitate and comparison with the marker
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: The usual dye forms an insoluble precipitate in cells of both reaction
    types. The electron-dense marker gives an analogous complex. The contrast in color
    therefore cannot be assigned to the presence of precipitate in only one group.
  snapshot_sha256: 62d7b320bdd7c6d66963d86b6ba4ca9f4a92716e2b305b293305ad696875a9e2
- evidence_id: source-5
  kind: authority
  reference: doi:10.1128/microbiolspec.gpp3-0044-2018
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11086966/ — Historical introduction,
    HTML paragraph 8 (zero-based)
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: The review links the purple appearance to retained stain. Pink or reddish
    color appears with the second dye when little or no primary color remains.
  snapshot_sha256: 6166e38d4099310d4c459965c0f80accd055aba837667117ce6c98f0f8da7b98
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jb.114.1.378-389.1973
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=4121451&retmode=xml
    — Abstract, transition cells and comparison with A. globiformis
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: The authors found a positive coccus and an apparently negative projection
    in the same transition cell. Gram-negative A. globiformis rods had a Gram-positive
    type of wall in thin section.
  snapshot_sha256: 4a74a6eaebdd9b681a217c37bbf000825ca165b6eba4f1377c7fd1512e26867b
- evidence_id: source-7
  kind: database
  reference: source:ncbi:taxonomy-gram-reactions-four-species-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1665,37928,1423,562&retmode=xml
    — Taxon 562, 1665, 37928, ScientificName and Rank
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: context_only
  summary: NCBI Taxonomy places Escherichia coli (562, canonical example), Arthrobacter
    globiformis (1665), and Crystallibacter crystallopoietes (37928) at species rank.
    The cited paper uses the earlier name Arthrobacter crystallopoietes.
  snapshot_sha256: fc6c3d0760c8f69e361bc2d5a27c251a2fa76a9b9330c28d258475622267d07d
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000699
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: METPO places this reaction under Gram stain. Its description links the
    color outcome to an envelope type. The reaction alone cannot establish the membrane
    structure in every organism.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000014
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: Color describes the pink or red appearance of the stained cells. Membrane
    structure needs separate support.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0005618, GO:0009275, GO:0009276, GO:0019867
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: The envelope, wall and division site terms identify cellular structures.
    The microscopy papers establish which structures were associated with the reported
    reactions.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: release-chebi
  kind: authority
  reference: CHEBI 254
  locator: chebi.obo — CHEBI:41688, CHEBI:77181, CHEBI:8005
  accessed_at: '2026-12-19T12:35:47.215893Z'
  support: supports
  summary: The release distinguishes the chloride salt from the crystal violet cation.
    Neither term alone describes the intracellular precipitate.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
assessments:
- assessment_id: reaction
  area: identity
  topic: Check what the phenotype records
  outcome: supported
  summary: The reviewed class is a child of the Gram stain term. Loss of primary color
    is the relevant observation. The structural review describes an envelope common
    among bacteria with this designation.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - source-2
  - source-1
  - release-metpo
- assessment_id: marker
  area: graph
  topic: Identify the marker in the comparison
  outcome: supported
  summary: The companion papers describe a dye precipitate and the analogue used for
    microscopy. Escherichia coli lost both internal and surface marker. The authors
    saw the outer membrane detach at the same time.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - source-4
  - source-3
  - source-7
  - release-metpo
- assessment_id: pink
  area: graph
  topic: Trace the visible color
  outcome: supported
  summary: When little of the primary dye remains, the counterstain supplies the observed
    color. The review includes alternative dyes, so the node denotes the role of a
    second dye.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - release-pato
  - release-chebi
  - source-5
  - release-metpo
- assessment_id: exception
  area: grounding
  topic: Check the boundary of the anatomical claim
  outcome: supported
  summary: Thin sections of Arthrobacter globiformis rods showed a Gram-positive type
    of wall despite a negative stain. The older name for Crystallibacter crystallopoietes
    is listed in the taxonomic file. The outer membrane node is specific to the E.
    coli example.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - source-6
  - source-7
  - release-go
  - source-3
  - release-metpo
- assessment_id: wording
  area: evidence
  topic: Separate the visible result from its explanation
  outcome: supported
  summary: The negative reaction describes the observed color. The METPO definition
    describes a common envelope, but the contrast between rods and cocci shows why
    membrane count cannot be inferred from color alone.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - release-metpo
  - source-2
  - source-1
  - source-6
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: The 11 passages used in this assessment matched the original sources. The
    manifest covers the pinned ontology and 7 external files. External file counts
    are 6 awaiting receipt verification, 1 locally imported with publication pending.
    Each record has its own event history and a linked source revision. The check
    compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - release-metpo
  - release-pato
  - release-go
  - release-chebi
findings: []
actions: []
links:
- research/gram_negative-causal-sources-2026-12-19.json
- research/gram_negative-causal-research-2026-12-19.md
- history/records/gram_negative/2026-12-19T123915Z-codex-fd3095.yaml
limitations:
- The microscopy comparison followed a platinum marker in E. coli. It distinguishes
  deposits in the authors’ images without establishing where free crystal violet resides.
- The wall of a particular negatively staining cell cannot be classified from the
  visible reaction alone. The microscopy contrast also concerns cells changing shape.
tags:
- microbiology
- microbial-morphology
- gram_negative
- primary-evidence
```
