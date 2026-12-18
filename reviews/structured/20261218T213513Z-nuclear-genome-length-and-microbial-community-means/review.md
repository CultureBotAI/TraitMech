# Which genome does a length describe?

- Review: 20261218T213513Z-nuclear-genome-length-and-microbial-community-means
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T19:04:34Z
- Finished UTC: 2026-12-18T21:35:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Genome size is the sequence length of one copy of a specified genome. The graph distinguishes programmed changes during ciliate development, evolutionary changes in bacterial genome content and environmental estimates for microbial communities.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8d0376a8be86f16254c752c1af7b717b9ff9d9cd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000098 | data/traits/genomics/genome_size.yaml | maintained | genome size |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000098 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000098 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000098 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000098 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000098 | The source check verified the ontology, 17 retained files and 31 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000098 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000098 | The live reference check passed for UniProtKB:I7M1A7. |
| live-abstract-attempt-1 | passed | False | traitmech:000098 | 6 absent from abstracts, 25 verified in abstracts. The full articles provide the paired assembly lengths, the evidence for joined DNA flanks and the PDD1 locus map. The other studies contribute primary abstracts and a comparative review. |

## Scientific And Domain Assessments

### One genome copy is the unit of comparison

identity: supported. Targets: traitmech:000098.

The SB210 assemblies describe different genomes in the same strain. SS120 provides the length of a single circular bacterial chromosome. The obsolete METPO class and the properties for measured and estimated values are unsuitable as class replacements.

### Sequence loss can occur by two routes

graph: supported. Targets: traitmech:000098.

Localization and the timing of the functional requirement support a role for Pdd1p during removal of internal sequences. A separate study shows that specific small chromosomes disappear following breakage. Counting breakage products alone would not establish loss of DNA.

### Verify the PDD1 locus and distinguish the protein from its domain

grounding: supported. Targets: traitmech:000098.

Table 9 maps PDD1 to TTHERM_00125280. The reference proteome links this locus to I7M1A7. The older sequence lacks proteome membership and differs in length. The available chromodomain match describes only part of this protein.

### Individual sequences and community averages answer different questions

graph: supported. Targets: traitmech:000098.

The genome surveys distinguish coding sequence loss, intergenic spacing and gene content. The environmental studies address means across communities, including a change in direction along a broad soil pH gradient.

### Source coverage and record history

provenance: supported. Targets: traitmech:000098.

All 31 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 17 external files. External file counts are 10 awaiting receipt verification, 7 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.7554/elife.19090; https://pmc-oa-opendata.s3.amazonaws.com/PMC5182062.1/PMC5182062.1.xml — Abstract and Figure 1 | supports | Germline and somatic genomes of Tetrahymena differ after programmed DNA elimination. Sequences flanking internal segments are joined in the somatic genome. |
| source-2 | doi:10.1016/s0092-8674(00)81324-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Developing macronucleus | supports | The investigators localized Pdd1p to heterochromatic bodies containing DNA destined for removal. They distinguish this compartment from the old macronucleus. |
| source-3 | doi:10.1016/s1097-2765(00)80396-2; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Timing of expression | supports | The authors distinguish the contribution of early parental PDD1 expression from expression later in development. |
| source-4 | doi:10.1371/journal.pgen.1006403; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Chromosome breakage | supports | Development produces many small chromosomes with different fates. |
| source-5 | source:uniprot:ttherm-00125280-json; https://rest.uniprot.org/uniprotkb/search — Locus and proteome | context_only | The single match I7M1A7 is an unreviewed SB210 reference in proteome UP000009168 with a locus name and a general description. |
| source-6 | doi:10.1371/journal.pone.0004429; https://pmc-oa-opendata.s3.amazonaws.com/PMC2636879.1/PMC2636879.1.xml — Table 9, note c | supports | The authors list PDD1 as the first of five genes and match it to TTHERM_00125280. |
| source-7 | source:uniprot:q94996-json; https://rest.uniprot.org/uniprotkb/Q94996.json — Entry and name | context_only | Unreviewed Q94996 links PDD1 to Pdd1p in taxon 5911. The entry is version 100 and the sequence version is 1. |
| source-8 | source:interpro:ipr023780-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023780/ — Metadata | context_only | InterPro classifies IPR023780 as a domain. |
| source-9 | doi:10.1038/nrmicro3331; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Comparison of genome reductions | supports | The article describes reduced genomes in both endosymbionts with small effective populations and marine cyanobacteria with large populations. |
| source-10 | doi:10.1073/pnas.1733211100; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Sequence and annotations | supports | Prochlorococcus marinus SS120 has one circular chromosome of 1,751,080 base pairs. The authors report 1,884 predicted protein-coding genes and one rRNA operon. |
| source-11 | doi:10.1038/ismej.2014.60; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Alternative explanations of reduced length | supports | The review distinguishes selection for nutrient economy in large populations from loss through drift in a small population. |
| source-12 | doi:10.1126/science.1114057; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Genome comparison | supports | The study reports a small genome, few paralogs and unusually short intergenic regions in Pelagibacter. |
| source-13 | doi:10.1371/journal.pone.0088837; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Ancestral comparison | supports | The phylogenetic study infers substantial gene loss early in the history of Prochlorococcus. It compares twelve genomes with six from marine Synechococcus. |
| source-14 | doi:10.1038/s41564-023-01465-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Community comparison | supports | The authors compared genomic traits inferred from terrestrial metagenomes. |
| source-15 | doi:10.1038/s41467-023-36988-x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Population sampled | supports | Marine metagenomes support an estimate of the mean genome size of planktonic prokaryotes in each sample. |
| source-16 | doi:10.1002/advs.77591; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Soil gradient | supports | The authors distinguish a decline in average genome size towards neutral pH from an increase in alkaline soils. |
| source-17 | doi:10.1038/s41559-024-02357-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Evolutionary comparison | supports | The authors inferred historical gene transfers by comparing gene and species trees. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000188, METPO:1000136, METPO:2000711, METPO:2000712 | supports | The release identifies the parent as quality. A search by name and exact synonyms did not identify an active METPO class for the local trait. The local assignment and its connection to this parent are TraitMech decisions. The former genome size class is obsolete. Two datatype properties distinguish size values from estimates and cannot serve as class identifiers. |

## Limits And Additional Notes

- The ciliate experiments support a requirement for Pdd1p during elimination. They neither identify Pdd1p as the nuclease nor place it upstream of every loss of a minichromosome.
- The reference protein in SB210 has an extra stretch of 26 residues relative to Q94996. The locus mapping identifies the reference, while the studies of function concern Pdd1p in the species.
- The direction of an environmental association can depend on the range of conditions and the way community means are estimated. These associations do not measure sequence changes within a cell.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T213513Z-nuclear-genome-length-and-microbial-community-means
kind: record
repository: culturebotai/TraitMech
title: Which genome does a length describe?
started_at: '2026-12-17T19:04:34Z'
finished_at: '2026-12-18T21:35:13Z'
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
summary: Genome size is the sequence length of one copy of a specified genome. The
  graph distinguishes programmed changes during ciliate development, evolutionary
  changes in bacterial genome content and environmental estimates for microbial communities.
source:
  git_revision: 8d0376a8be86f16254c752c1af7b717b9ff9d9cd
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
    sha256: a129a1209ebe30c354bba774abd5705764e47b83a9a1cca3dfd6b5799041ef63
    role: context
  - path: app/dashboard/priority.json
    sha256: e949db846c73cd1a0659248f8c76215645de7c397ea14303bc15d35bf93bc212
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
  - path: data/traits/genomics/genome_size.yaml
    sha256: 52ebcc90b569a3f41053061131e80d394c26e9261a0f94414908333f8b271cbf
    role: target
  - path: data/traits/genomics/genome_streamlining.yaml
    sha256: 9d918013d21917e6a068b2d44936ccba8db4eb734fd1483416d5f30ace1f5cb9
    role: context
  - path: data/traits/genomics/ploidy.yaml
    sha256: f188792872d1dc78923c458fe68165cf6e876461389b12a4dcbd331bdf5d2a3b
    role: context
  - path: data/traits/genomics/rrna_operon_copy_number.yaml
    sha256: 0605647c46700af7c0f7678e8dd45655882b92b7c302c19edaca7070da1f946b
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
    role: context
  - path: data/traits/physiology/chemotaxis.yaml
    sha256: 798b1ea83df7fa07070163e7022bfc0dd20858fbd81cce04394b01f2442a8d77
    role: context
  - path: data/traits/physiology/lithoheterotrophic.yaml
    sha256: d5c40dd87b6d7b3ffbc527937ef278247b5fefe68c0d97f854a4bdaddc01ae8f
    role: context
  - path: data/traits/physiology/nutrient_adaptation.yaml
    sha256: cc2283d5bdad3b8f3af0b747f37cd9da3b511483125f4f1512f4f433229f9a04
    role: context
  - path: data/traits/physiology/oligotrophic.yaml
    sha256: 2cd62880a6fe5297034ec759a569a23e8b1ed8f24790ece0d0a4da0e7f21bde7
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
  - path: history/records/genome_size/2026-12-18T202131Z-codex-149cc6.yaml
    sha256: fdff6a4f8b8f2ae85b08b37b67b43b43cf40f3666e60cc5da70cc78090237883
    role: context
  - path: history/records/genome_streamlining/2026-08-26T092710Z-codex-789d95.yaml
    sha256: 7c4536e84418631e103c9d54c63531910c58187fd396025b6f8867998b1b2860
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 275885d67f3ea1b9c843e4cf55860e0e797ac77c90221f6ca728319d0d485d7f
    role: context
  - path: pages/category/physiology.html
    sha256: 71576623571c07f2cac7b6a2f66dff2cbe42e9a0a77a610c0acc8bbc0129cb9c
    role: context
  - path: pages/data/traits.json
    sha256: 7eda27ecab0cd0b8cdca08c976c7cd9c01d6d247b440a6a1ffdd382b7f57f87b
    role: context
  - path: pages/traits/genomics/genome_size.html
    sha256: 2c5c3f5fd362d37b45b40950b43c0b804362e834e4c5af575d46a0ace80cb22d
    role: context
  - path: proposals/metpo_traitmech_v7/metpo_proposal_classes_robot.tsv
    sha256: 99e779afa894363b32966bd15415417035d246970aab02931ce896f37c910a73
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 2404bc7f33bb7e444dd83c4a44f389d1b9b9452a5f78dc314812d55dc8549d40
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: fb3248b79717be82a48e0a3739d48f98031b85e178f862a865b5dab11b6b7475
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a6523a9dbcc016fb3a5bf085b72286b69f258fbbe8b59f224b86e9f008d5e8e1
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d3ea067cdf8a1428dfc9313c00281e6bf290e47cc0b3c27dff0ed027558d1f78
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b2bf8388115d39aedd3ede95dd2acc4b7f37d2794959c73367212064def7f2df
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4b77936a01be1146d3df4903b38876b67c59f1ac26614b6c01e69e64303075ee
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: adc7c4fe0bb8b1cbc7e8fc6a9cedba2657f7a1de05d6ebc56ccf9dba57bcec7d
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 95921d1d4874bff28c0c630c297a6eb1c645c813c056b900f2d99517031e35b9
    role: context
  - path: research/automixis-causal-research-2026-12-16.md
    sha256: 9cf8262d4c7e283ce6683f7fe9c1c099cbeac34ebcdb08c8ed8a5cd5b1649e83
    role: context
  - path: research/automixis-causal-sources-2026-12-16.json
    sha256: 6a21ad81181e0ac3c2b8e673701954323ea10abb9625dfc53161e427727443a1
    role: context
  - path: research/cell_width_very_small-causal-research-2026-12-17.md
    sha256: 496f37b9ad9caa5650f3f38b5e5614560235dba5b981d4f7f7a265edd5b046be
    role: context
  - path: research/cell_width_very_small-causal-sources-2026-12-17.json
    sha256: 130eca81726b08e120555f0583944fc8cf84f557860c1878a83ad6f1a6a84dd5
    role: context
  - path: research/fungal_nematophagy-causal-sources-2026-12-14.json
    sha256: 41203757f41e478caed2821f4d10ec5ea29aa91311fe1502b936ab56cae51e7f
    role: context
  - path: research/generalist-causal-sources-2026-12-17.json
    sha256: c77e00bfdfb851b799ddb9df28bd93604a7066dc08deb59c9d21962a8490d230
    role: context
  - path: research/genome_size-causal-research-2026-12-18.md
    sha256: 3a9df9b1ac9130549b29215ee41960f245c5d76d446b6a1701bf922d270eae59
    role: context
  - path: research/genome_size-causal-sources-2026-12-18.json
    sha256: ce0a75c4259b545d337857acc8ec4ce773c40229c4342e2579c9653c99539005
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/specialist-causal-sources-2026-12-17.json
    sha256: e50c737b213719df129592cad2ba696a886b0bf4c353910544450027aac873fc
    role: context
  - path: research/tetrapolar_mating_system-causal-sources-2026-12-15.json
    sha256: a749cf7646244f37b31337d0943ea88dc6900ea6fb4da8be0cea723c9fdce935
    role: context
  - path: research/traits/ecology/endosymbiosis-deep-research-falcon.md
    sha256: 820d08acd650d7cc907ed2174a4d3c8e91b1b72807e5de0ea1d22cf3b08dab8d
    role: context
  - path: research/traits/ecology/habitat_association-deep-research-falcon.md
    sha256: bd97f0253fd544c285291b6d381deb9291940a3fa192388f36c831d01abcb078
    role: context
  - path: research/traits/ecology/parasitism-deep-research-falcon.md
    sha256: c5a8eab006bf8895b993ca3d153dbea75b2aedc525cfeab1fc061af7255b54de
    role: context
  - path: research/traits/ecology/soil_dwelling-deep-research-falcon.md
    sha256: 10a039398e81d05e5867fe98daa30280131deb2f233e2fcf2547b27938b1e951
    role: context
  - path: research/traits/ecology/symbiosis-deep-research-falcon.md
    sha256: fb384daaf8fba83204067f2578993093867475e8a4ae8dfa0f89cd91d8097b3b
    role: context
  - path: research/traits/environment/ionizing_radiation_tolerant-deep-research-falcon.md
    sha256: 4be48a7af3011dcce42622a6c2c9247bcce4d0c902aa64f5f7c9189ca8eb13e3
    role: context
  - path: research/traits/genomics/codon_usage_bias-deep-research-falcon.md
    sha256: c05bf0d39eaaef2b4c2c0e4f8ecf22ced69ff3e1ac1fb2753be370a6c8823ea0
    role: context
  - path: research/traits/genomics/gc_content-deep-research-falcon.md
    sha256: b59df6fa90c9ec9b6e747ee0fc9f7c34fb4895c33cfe575355fe34215da62bae
    role: context
  - path: research/traits/genomics/gc_high-deep-research-falcon.md
    sha256: 23be16c0bad4cceb49b082e5eb95baee64c42919919eaaf902369f00e5821f18
    role: context
  - path: research/traits/genomics/gc_low-deep-research-falcon.md
    sha256: 634c3bc142f879828dc4fb1599db383001274186d7adea5a5e56e4d20b376ee6
    role: context
  - path: research/traits/genomics/gc_mid2-deep-research-falcon.md
    sha256: 4575b05d23c93a7d2d6ce83b15fe0a919589f39bdc1a4756e0e831a1417085b6
    role: context
  - path: research/traits/genomics/genome_size-deep-research-falcon.md
    sha256: cce78dd505aa136765ccab0f3af6b981332c5d0420f3efbb4a9bff68a8e26e84
    role: context
  - path: research/traits/genomics/genome_streamlining-deep-research-falcon.md
    sha256: e6d557128f7485c7396a2a3fd0d0428e4567ac9dd486242912fd84bae2e24792
    role: context
  - path: research/traits/genomics/pangenome_openness-deep-research-falcon.md
    sha256: d1173c72e181c7f6dc4ac7b8136303aa6b534e2984a33c6ac582a72407ed0674
    role: context
  - path: research/traits/genomics/ploidy-deep-research-falcon.md
    sha256: 24b187e63342be9dee90100bfb6a270184fe137d74229ed1d4d059c3ec19adaa
    role: context
  - path: research/traits/genomics/rrna_operon_copy_number-deep-research-falcon.md
    sha256: d2153fa5459dd51aa4a2e0b1d69050ac752f54c7257dfb1c30dd45fca8f9f583
    role: context
  - path: research/traits/genomics/transposable_element-deep-research-falcon.md
    sha256: af68b8fba5533be957399803e8d4390f326ed096daaa43f241d563619500c373
    role: context
  - path: research/traits/metabolism/proteorhodopsin_phototrophy-deep-research-falcon.md
    sha256: 1b05b6f5c6b9f8916ab1679ad2d2d670d28a9c6634171e41a5f116efd940af17
    role: context
  - path: research/traits/morphology/cell_length-deep-research-falcon.md
    sha256: a69bdb761089b827615ced67484e79318d69a4818a73309eab1c2188f61fcbab
    role: context
  - path: research/traits/morphology/cell_length_very_small-deep-research-falcon.md
    sha256: 2a24e88444a4c3c784a70cc6af2df5f42d6a87293089201b73452fc182be9948
    role: context
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/morphology/disc_shaped-deep-research-falcon.md
    sha256: aed74fd4a52bab7789766ffa58dca7754674b43e56f84317eea5d32f284a7b8b
    role: context
  - path: research/traits/physiology/copiotrophic-deep-research-falcon.md
    sha256: 2f317d9860bbf33ac74e1c7e594ddf4a1ff33f49346129b104b593b8c167f2dd
    role: context
  - path: research/traits/physiology/nutrient_adaptation-deep-research-falcon.md
    sha256: ebda338359e6e220e4060eda883cea5a2b6f8500f431c4015634dbd7e74741f4
    role: context
  - path: research/traits/physiology/oligotrophic-deep-research-falcon.md
    sha256: e6fa641f2fec5ce37472fe6d534987ce913991311d6b66526b822d806d9c07f0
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
  - path: reviews/structured/20261025T214500Z-cycle5-stage5-remediated-records-review/review.yaml
    sha256: dc770e7aeed301cb5442ebff05a9289a8a930a5e83944d044874455e75144a0b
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
  - path: reviews/structured/20261217T134705Z-rod-width-and-local-variation/review.yaml
    sha256: 47092e810abfed9a23029fad0bd6b8c0296e66eb6f3476f93a632a646132f236
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_automixis_trait.py
    sha256: 72cc2408bcf655a5bef12f0e2cdec7392a2d9b92e2ed1db1ac8615707eea8b41
    role: context
  - path: scripts/add_coccolith_production_trait.py
    sha256: 3cc44a1aa92ecaa24b442393b6934b33b4ca9392611ce09b18440085045bdcb0
    role: context
  - path: scripts/add_heterokaryosis_trait.py
    sha256: a9d249dc5bcc45ed0993f0ed6c8c14e31840a9e6ec0f22d3c79564b4da921fe4
    role: context
  - path: scripts/add_heterothallism_trait.py
    sha256: 38f78895989e5fba9af23499b0ea406c2ef20ba29030c60d3d95a3aec22dcfbe
    role: context
  - path: scripts/add_homothallism_trait.py
    sha256: 55ca1485df9740901e4dbb53824e1dc42389929fdd43bb2914bdd2983bcc05b9
    role: context
  - path: scripts/add_lanthivirin_system_trait.py
    sha256: 67bf374f70aa426557ee40be5c5c4f0a54ee4344ae0dee268fe43d2f3f75cbdc
    role: context
  - path: scripts/add_mating_type_switching_trait.py
    sha256: 984ed4b37a60f07ba2f46bbd44f4581146a9acece0b4e093b5e3680cc8a167eb
    role: context
  - path: scripts/add_parasexuality_trait.py
    sha256: 2d9a68d0c74102cce880cc5dbb44101f805c6d9d521dd941eb3de8e9f9ab6888
    role: context
  - path: scripts/add_pseudohyphal_growth_trait.py
    sha256: 17bc335a28e9a47687b096d29443b1d272717b0c3a9a51a5a641dee6934df26e
    role: context
  - path: scripts/add_tetrapolar_mating_trait.py
    sha256: 3a4cde978f58c493b5a204060b90a6b1d9244c618ebc5af93c9262cc700996b8
    role: context
  - path: scripts/add_unisexual_reproduction_trait.py
    sha256: 706cda98405516993d94c3317ad67c874c997b24e30220ff1b6e30a6d2ee51a1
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
    sha256: 4725eff3656bacc93bf520fee5855aed1b6738b7b71f3fa56423ae06a8020522
    role: context
  - path: scripts/connect_soil_dwelling_graph_183.py
    sha256: 8859ec1a06573e82995d427fa4127d3da5bec6687ededca3d962db42abb052ef
    role: context
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/review_soil_dwelling_graph_183.py
    sha256: 17bcf631620cb26cb0f99d373541f5775e66b1972ec01c4d8df2b29f88338a32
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
  path: data/traits/genomics/genome_size.yaml
  target_id: traitmech:000098
  label: genome size
  ownership_note: Compare the length of finished microbial genomes with the number
    of gene families present. Distinguish an evolutionary interpretation from measured
    sequence length.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000098
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The record omits a fixed decrease of mean genome size with soil pH and
      a universal increase with ocean depth. The studies also do not justify assigning
      the same net increase in DNA length to each inferred historical gene exchange.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000098
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000098
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000098
  command: uv run --offline python .temp/causal-20261210/inspect_genomemeasures_final_v1.py
    genomemeasures v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000098
  command: uv run --offline python .temp/causal-20261210/verify_genomemeasures_products_v1.py
    genomemeasures v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 17 retained files and 31 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000098
  command: uv run --offline python .temp/causal-20261210/verify_genomemeasures_genomics_sources_v1.py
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
  - traitmech:000098
  command: uv run --offline python .temp/causal-20261210/check_genomemeasures_candidates_v126.py
    genomemeasures check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:I7M1A7.
  target_ids:
  - traitmech:000098
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/genlength-canary --out .temp/causal-20261210/genlength-canary-uniprot.tsv
    --accession I7M1A7
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 6 absent from abstracts, 25 verified in abstracts. The full articles provide
    the paired assembly lengths, the evidence for joined DNA flanks and the PDD1 locus
    map. The other studies contribute primary abstracts and a comparative review.
  target_ids:
  - traitmech:000098
  command: just verify-snippets --record .temp/causal-20261210/genlength-record-draft.yaml
    --out .temp/causal-20261210/genlength-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.7554/elife.19090
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5182062.1/PMC5182062.1.xml
    — Abstract and Figure 1
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: Germline and somatic genomes of Tetrahymena differ after programmed DNA
    elimination. Sequences flanking internal segments are joined in the somatic genome.
  snapshot_sha256: b7dfa06b1b996c87a17ad53fbde81ed4c9a8a042d10e7815cd4bed217622096c
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1016/s0092-8674(00)81324-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Developing
    macronucleus
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The investigators localized Pdd1p to heterochromatic bodies containing
    DNA destined for removal. They distinguish this compartment from the old macronucleus.
  snapshot_sha256: 7c7586679a30a0cb388c255f46a1e98c554ce75867adbf4fc7098d86b04194ad
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/s1097-2765(00)80396-2
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Timing of expression
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The authors distinguish the contribution of early parental PDD1 expression
    from expression later in development.
  snapshot_sha256: 312ef3926e47d00a3bc189f5a1df9482b89cd62e7647a1460fccd9ffb6ee685f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006403
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Chromosome
    breakage
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: Development produces many small chromosomes with different fates.
  snapshot_sha256: e212de7f7869d76cfb6a21ae243c8f66f442d9be381f85d1ae428934e9a373d9
- evidence_id: source-5
  kind: database
  reference: source:uniprot:ttherm-00125280-json
  locator: https://rest.uniprot.org/uniprotkb/search — Locus and proteome
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: context_only
  summary: The single match I7M1A7 is an unreviewed SB210 reference in proteome UP000009168
    with a locus name and a general description.
  snapshot_sha256: 0a8aa697d3c1099c8df8a745cee0cd2bb69c11a940ec9425737f352b8afe39c5
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1371/journal.pone.0004429
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2636879.1/PMC2636879.1.xml
    — Table 9, note c
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The authors list PDD1 as the first of five genes and match it to TTHERM_00125280.
  snapshot_sha256: c8f70bf5c81795fed835ef67309ac8273fbd6c0ebb7af9ff58f54aa9f973b771
- evidence_id: source-7
  kind: database
  reference: source:uniprot:q94996-json
  locator: https://rest.uniprot.org/uniprotkb/Q94996.json — Entry and name
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: context_only
  summary: Unreviewed Q94996 links PDD1 to Pdd1p in taxon 5911. The entry is version
    100 and the sequence version is 1.
  snapshot_sha256: e405d5cf98d11442ddaa5572f31c340c0829a8788a0898b30c77731109b22feb
- evidence_id: source-8
  kind: database
  reference: source:interpro:ipr023780-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023780/ — Metadata
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: context_only
  summary: InterPro classifies IPR023780 as a domain.
  snapshot_sha256: 58ac75dfed37f582410f59cd2afeb83f748a499af1f9f57142b37fbf2ad6a4e0
- evidence_id: source-9
  kind: authority
  reference: doi:10.1038/nrmicro3331
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Comparison
    of genome reductions
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The article describes reduced genomes in both endosymbionts with small
    effective populations and marine cyanobacteria with large populations.
  snapshot_sha256: d9af717e458c8bcd6af8aefccd78f38b0bfdd4d96a18ba3e290921ecb5f7041b
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1073/pnas.1733211100
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Sequence and
    annotations
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: Prochlorococcus marinus SS120 has one circular chromosome of 1,751,080
    base pairs. The authors report 1,884 predicted protein-coding genes and one rRNA
    operon.
  snapshot_sha256: bcfef94db9badd7774ec19e45c10fad30691739271a36d6f5ee006f9ec344398
- evidence_id: source-11
  kind: authority
  reference: doi:10.1038/ismej.2014.60
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Alternative
    explanations of reduced length
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The review distinguishes selection for nutrient economy in large populations
    from loss through drift in a small population.
  snapshot_sha256: 17ca75d46f0b9f27e39d9dd4f7561d24bcbb1079adf3600a60e6603b79e96347
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1126/science.1114057
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Genome comparison
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The study reports a small genome, few paralogs and unusually short intergenic
    regions in Pelagibacter.
  snapshot_sha256: a907cf1a6b73e14a14f0040bde1abfd24013b2ae6fdd7c4a4b440ef3cdea9c98
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1371/journal.pone.0088837
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Ancestral comparison
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The phylogenetic study infers substantial gene loss early in the history
    of Prochlorococcus. It compares twelve genomes with six from marine Synechococcus.
  snapshot_sha256: a758e15b463a4ec6766dbbeb6f2d1fd241e1dd35784201cdf554ec2c4cb6afc3
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1038/s41564-023-01465-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Community comparison
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The authors compared genomic traits inferred from terrestrial metagenomes.
  snapshot_sha256: 130481d3614153e8925cc32b96689c09bc81c614e8e2338358bf734a087cd624
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1038/s41467-023-36988-x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Population
    sampled
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: Marine metagenomes support an estimate of the mean genome size of planktonic
    prokaryotes in each sample.
  snapshot_sha256: 7c14e5b601b576cd210f9ee58fb0db8873441f873b3ee1ed7aff2fc6bc3ba79c
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1002/advs.77591
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Soil gradient
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The authors distinguish a decline in average genome size towards neutral
    pH from an increase in alkaline soils.
  snapshot_sha256: 6610f2a5283197aa0967a346da3a230c5ea72b69e38e7645d585be310f7edcc8
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1038/s41559-024-02357-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Evolutionary
    comparison
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The authors inferred historical gene transfers by comparing gene and species
    trees.
  snapshot_sha256: 27323cd97a45a4d86372ca5058c5c9f77c943248945089f1732f4fd8fa4fc0fc
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000188, METPO:1000136, METPO:2000711, METPO:2000712
  accessed_at: '2026-12-18T20:19:08.635626Z'
  support: supports
  summary: The release identifies the parent as quality. A search by name and exact
    synonyms did not identify an active METPO class for the local trait. The local
    assignment and its connection to this parent are TraitMech decisions. The former
    genome size class is obsolete. Two datatype properties distinguish size values
    from estimates and cannot serve as class identifiers.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: meaning
  area: identity
  topic: One genome copy is the unit of comparison
  outcome: supported
  summary: The SB210 assemblies describe different genomes in the same strain. SS120
    provides the length of a single circular bacterial chromosome. The obsolete METPO
    class and the properties for measured and estimated values are unsuitable as class
    replacements.
  target_ids:
  - traitmech:000098
  evidence_ids:
  - source-1
  - source-10
  - source-9
  - release-metpo
- assessment_id: development
  area: graph
  topic: Sequence loss can occur by two routes
  outcome: supported
  summary: Localization and the timing of the functional requirement support a role
    for Pdd1p during removal of internal sequences. A separate study shows that specific
    small chromosomes disappear following breakage. Counting breakage products alone
    would not establish loss of DNA.
  target_ids:
  - traitmech:000098
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-1
  - release-metpo
- assessment_id: locus
  area: grounding
  topic: Verify the PDD1 locus and distinguish the protein from its domain
  outcome: supported
  summary: Table 9 maps PDD1 to TTHERM_00125280. The reference proteome links this
    locus to I7M1A7. The older sequence lacks proteome membership and differs in length.
    The available chromodomain match describes only part of this protein.
  target_ids:
  - traitmech:000098
  evidence_ids:
  - source-6
  - source-5
  - source-7
  - source-8
  - source-3
  - release-metpo
- assessment_id: scales
  area: graph
  topic: Individual sequences and community averages answer different questions
  outcome: supported
  summary: The genome surveys distinguish coding sequence loss, intergenic spacing
    and gene content. The environmental studies address means across communities,
    including a change in direction along a broad soil pH gradient.
  target_ids:
  - traitmech:000098
  evidence_ids:
  - source-12
  - source-13
  - source-17
  - source-15
  - source-14
  - source-16
  - source-11
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 31 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 17 external files. External file counts are 10 awaiting
    receipt verification, 7 locally imported with publication pending. Each record
    has its own event history and a linked source revision. The check compared generated
    pages and search entries with the written records.
  target_ids:
  - traitmech:000098
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - release-metpo
findings: []
actions: []
links:
- research/genome_size-causal-sources-2026-12-18.json
- research/genome_size-causal-research-2026-12-18.md
- history/records/genome_size/2026-12-18T202131Z-codex-149cc6.yaml
limitations:
- The ciliate experiments support a requirement for Pdd1p during elimination. They
  neither identify Pdd1p as the nuclease nor place it upstream of every loss of a
  minichromosome.
- The reference protein in SB210 has an extra stretch of 26 residues relative to Q94996.
  The locus mapping identifies the reference, while the studies of function concern
  Pdd1p in the species.
- The direction of an environmental association can depend on the range of conditions
  and the way community means are estimated. These associations do not measure sequence
  changes within a cell.
tags:
- microbiology
- microbial-physiology
- genome_size
- primary-evidence
```
