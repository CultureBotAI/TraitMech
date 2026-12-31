# When does a nutrient response explain a growth strategy?

- Review: 20261218T200357Z-scarce-nutrients-and-recovery-in-marine-bacteria
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T18:03:07Z
- Finished UTC: 2026-12-18T20:03:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The parent trait describes adaptation to nutrient supply. Three isolates illustrate a binding and uptake mechanism, a regulatory contribution to recovery and a response to additional resources despite growth at low supply.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 315f3fdae9b977afb73e0d5ab40dfeee860035cf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000731 | data/traits/physiology/nutrient_adaptation.yaml | maintained | nutrient adaptation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000731 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000731 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000731 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000731 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000731 | The source check verified the ontology, 12 retained files and 21 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000731 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000731 | The live reference check passed for UniProtKB:Q4FKZ8, UniProtKB:P55133. |
| live-abstract-attempt-1 | passed | False | METPO:1000731 | 12 verified in abstracts, 9 absent from abstracts. The indexed records cover uptake, regulation of recovery and the ribosome comparison. The archived articles provide locus-specific binding evidence, the strain classification and details of the contrasting growth profiles. |

## Scientific And Domain Assessments

### Nutrient supply and substrate identity

identity: supported. Targets: METPO:1000731.

The marine comparison distinguishes growth favored at different concentrations. RB2256 can use carbon from several organic compounds and exploit an increase in nutrient supply despite its ability to grow under limitation.

### Acquisition at low supply

graph: supported. Targets: METPO:1000731.

Direct binding to SAR11_1336 and uptake by whole cells concern separate measurements. Together they support dilute solute capture in a marine oligotroph.

### Recovery and established growth

graph: supported. Targets: METPO:1000731.

Stringent control affected the time to regrowth of S14 in a specific nutrient context. The ribosome comparison in RB2256 shows that other organisms also respond to enrichment.

### Strain and protein assignments

grounding: supported. Targets: METPO:1000731.

The protein entries resolve the two loci. Substrate measurements supersede a predicted name for SAR11_1336. The source connecting S14 with its RelA sequence also places that protein within a wider family.

### Source coverage and record history

provenance: supported. Targets: METPO:1000731.

All 21 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 12 external files. External file counts are 10 locally imported with publication pending, 2 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.0903507106; https://pmc.ncbi.nlm.nih.gov/articles/PMC2739866/ — Comparison of the isolates preceding Table 1 | supports | The authors identify Photobacterium angustum S14 as a marine copiotroph with rapid growth at high nutrient availability. Sphingopyxis alaskensis RB2256 can grow on dilute substrates. Both are heterotrophs. |
| source-2 | doi:10.1038/s41586-024-07924-w; https://pmc-oa-opendata.s3.amazonaws.com/PMC11485210.1/PMC11485210.1.xml — Abstract and introduction, body paragraph 4 (zero based) | supports | The authors examine the contribution of periplasmic binding proteins to solute uptake in the marine oligotroph Candidatus Pelagibacter ubique HTCC1062. |
| source-3 | source:uniprot:sar11-1336-htcc1062-json; https://rest.uniprot.org/uniprotkb/search — Entry and locus | context_only | The only returned entry maps SAR11_1336 to Q4FKZ8 in HTCC1062, taxon 335992, proteome UP000002528. The unreviewed entry is version 85 with sequence version 1. |
| source-4 | source:interpro:ipr006059-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006059/ — Identity | context_only | Q4FKZ8 maps to IPR006059, a family of bacterial extracellular solute-binding proteins. |
| source-5 | doi:10.1111/1462-2920.14649; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, uptake comparison | supports | HTCC1062 and HTCC7211 cells showed half-saturation of glycine betaine uptake at about one nanomolar. Competition measurements indicate that multiple related solutes use the transport system. |
| source-6 | doi:10.1038/ismej.2009.52; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, physiology of RB2256 | supports | RB2256 grows as a heterotroph under nutrient limitation. It uses several organic sources of carbon and can also benefit from greater nutrient availability. |
| source-7 | source:uniprot:q1j422-json; https://rest.uniprot.org/uniprotkb/Q1J422.json — Entry status, organism, gene and proteome | context_only | Q1J422, entry version 99, maps the ordered locus Sala_3198 to the plasmid component of UP000006578 in RB2256. The corresponding protein on CP000357 is ABF54901.1. |
| source-8 | doi:10.1128/jb.176.19.5897-5903.1994; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Initial response | supports | RNA and protein synthesis rose initially and subsequently declined as the stringent response began. |
| source-9 | doi:10.1128/jb.176.19.5949-5957.1994; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Amino acid limitation | supports | Loss of RelA function coincided with the absence of ppGpp accumulation during amino acid limitation and with relaxed RNA control. |
| source-10 | source:uniprot:p55133-json; https://rest.uniprot.org/uniprotkb/P55133.json — Identity and literature | context_only | Reviewed entry P55133, version 125 and sequence version 1, identifies RelA in S14, also called CCUG 15956. Its reference links the accession to PMID 7928955. |
| source-11 | source:interpro:ipr004811-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004811/ — Identity | context_only | IPR004811 denotes the RelA/SpoT family and agrees with the cross reference in P55133. |
| source-12 | doi:10.1128/aem.64.11.4433-4438.1998; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Gene copies and ribosome counts | supports | The authors report a single rRNA operon in RB2256. The number of ribosomes per cell correlated with its slow growth, but the comparison changed when counts were normalized by volume. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000731, METPO:1000631 | supports | The active METPO label, definition and asserted parent match this record. The examples distinguish responses to nutrient concentration from the chemical identity of a nutrient. |

## Limits And Additional Notes

- The examples span different organisms. Their protein activities cannot be assembled into one pathway within a single cell.
- Recovery time, established growth rate, binding affinity and whole-cell uptake measure different outcomes. They do not establish a universal concentration threshold or trade-off.
- The number of ribosomes per cell depends on size. The reported association with growth rate does not identify a causal effect of the number of ribosomal RNA operons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T200357Z-scarce-nutrients-and-recovery-in-marine-bacteria
kind: record
repository: culturebotai/TraitMech
title: When does a nutrient response explain a growth strategy?
started_at: '2026-12-17T18:03:07Z'
finished_at: '2026-12-18T20:03:57Z'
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
summary: The parent trait describes adaptation to nutrient supply. Three isolates
  illustrate a binding and uptake mechanism, a regulatory contribution to recovery
  and a response to additional resources despite growth at low supply.
source:
  git_revision: 315f3fdae9b977afb73e0d5ab40dfeee860035cf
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
    sha256: d7872640fcbd7fc661c770f9b628f89664c672f3bd3fc7e8445f92873f233a49
    role: context
  - path: app/dashboard/priority.json
    sha256: 694b70c7309ca4b4a709570ea7fadf3d70b2f2c4c4bf0be556592d08e7d19a89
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
  - path: data/traits/physiology/copiotrophic.yaml
    sha256: 46175d43a0c4ea7945a812cb8f42ae00195d5a60705498448fd7bb16843c3e0c
    role: context
  - path: data/traits/physiology/lithoheterotrophic.yaml
    sha256: d5c40dd87b6d7b3ffbc527937ef278247b5fefe68c0d97f854a4bdaddc01ae8f
    role: context
  - path: data/traits/physiology/mixotrophic.yaml
    sha256: e8bb5cdf85ac3cdfbf4d165103dd91474b652bcf99a0de5b563f2c8f72cdd0a2
    role: context
  - path: data/traits/physiology/nutrient_adaptation.yaml
    sha256: cc2283d5bdad3b8f3af0b747f37cd9da3b511483125f4f1512f4f433229f9a04
    role: target
  - path: data/traits/physiology/oligotrophic.yaml
    sha256: 2cd62880a6fe5297034ec759a569a23e8b1ed8f24790ece0d0a4da0e7f21bde7
    role: context
  - path: data/traits/physiology/trophic_type.yaml
    sha256: 11301c6b626b9e99baecf7893cb50faaac7caf0fd7b86caf32fe6ec823981d58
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
  - path: history/records/nutrient_adaptation/2026-12-18T183552Z-codex-601bb1.yaml
    sha256: fedd49fa019a6cf0ddffbfcb68f144b6d24a68298330610d433edc6429cd775e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 197849a0c0cb7b42c5d88ece37ddfc22791415ce8775ed4b1274fbb270bd2e29
    role: context
  - path: pages/category/physiology.html
    sha256: d6150573c698a1ea37e9f38dd3eb64b272355bb860bcabfc010431baf37f8c23
    role: context
  - path: pages/data/traits.json
    sha256: 3bbbe97c3148f2920f4272f026d8790956b18835f2a8db156e89531dd84a0f95
    role: context
  - path: pages/traits/physiology/nutrient_adaptation.html
    sha256: f9736caa2769d132682184f6cc2ecf307e7cdd2b105a37dbaf47cb5eddc7efee
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 2c5ce41d07a2c021803ff2a114b0c4a7972649e921075903c730257d2a8ed334
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8492c680ddcc2df3cb2a44e05f1a31b24062b74ae1d8aa618837fe90a6794b86
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 648de4a1add79b0069edd256804da6a4be3f28c16c4cf75df46c6aeef18252c7
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e12d7c7f576d5186b2bb3a46aece4534889827f8e121f0aefd764df6648f12c4
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f4409acd4f02bd666f28ea9dc3ae492474f2ad5d4b989847bc36ae8275e1473a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 11977b7cc72fdcc48a5a48c25fa08c8af7c5c373b5faaa10ba77fcfbe4f63eed
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 49e04c7aae7c3d7ad3c8c2f139d7921721d7ea70cdd2df5257c020978b26e63d
    role: context
  - path: research/nitrification-causal-curation-2026-12-10.md
    sha256: 56f74024e269cc242d71b79f5b3106abeece5376af18c371b0629d7bf3c65c45
    role: context
  - path: research/nutrient_adaptation-causal-research-2026-12-18.md
    sha256: 4daff2804247bdc3bd8d8366ff492f0602bd5a684e84a013a67e70f8107f8b1f
    role: context
  - path: research/nutrient_adaptation-causal-sources-2026-12-18.json
    sha256: fa00268e4afb474aa0d50ecb4dd182e78baa0070c1e83b3704372e01fc397e23
    role: context
  - path: research/traits/ecology/free_living-deep-research-falcon.md
    sha256: a14575f54f8e6e51aa5eb680f05f2a331c4bdc4fc0dd93cd0cc18ccd7e06b40a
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
  - path: research/traits/genomics/rrna_operon_copy_number-deep-research-falcon.md
    sha256: d2153fa5459dd51aa4a2e0b1d69050ac752f54c7257dfb1c30dd45fca8f9f583
    role: context
  - path: research/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: f98dca7aa9a218df7305df16fdcc1538c14f8cbc54fb4b718dbde1a6014a3635
    role: context
  - path: research/traits/morphology/cell_length_very_small-deep-research-falcon.md
    sha256: 2a24e88444a4c3c784a70cc6af2df5f42d6a87293089201b73452fc182be9948
    role: context
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/physiology/autotrophic-deep-research-falcon.md
    sha256: e8b2d51357f6121f37ef0a720f32d6fda59b4b27d6e50d498b846c18666e8a6f
    role: context
  - path: research/traits/physiology/autotrophic-edison-literature-meta.yaml
    sha256: 844d38459783dc5c867b316385112f2dfd31c17ad5851286667461b6b76e5d78
    role: context
  - path: research/traits/physiology/carboxydotrophic-deep-research-falcon.md
    sha256: 8ff82863410e4f527cc513a980d901148a2725874b703ab16a6351dbe6752fc4
    role: context
  - path: research/traits/physiology/chemoautolithotrophic-deep-research-falcon.md
    sha256: e5cf21c5dc3a1df9af102f1c8e4e55dbfa9ac64eab0e88ee3c3007c85bb8a292
    role: context
  - path: research/traits/physiology/chemoautotrophic-deep-research-falcon.md
    sha256: 489edfefd0069222736c8ba2e133aa3f55c646d974c3dd80a699ca64c598d3bf
    role: context
  - path: research/traits/physiology/chemoheterotrophic-deep-research-falcon.md
    sha256: 7dc6a613e8d3102770bfcf3b12dd3f72864edd3e7bbe7f376933940b14a36b58
    role: context
  - path: research/traits/physiology/chemolithoautotrophic-deep-research-falcon.md
    sha256: c321cacc92686e0252b3fc04237f7311bab5ec5b3cac60e3dbc9021b173e1385
    role: context
  - path: research/traits/physiology/chemolithoheterotrophic-deep-research-falcon.md
    sha256: b51af77c071d1242580b933d595dedc9fec7ab78ad522745140f4ff1b27feaf2
    role: context
  - path: research/traits/physiology/chemolithotrophic-deep-research-falcon.md
    sha256: acccab940e50f3e45a87200281c9c507c9324f5c9981ff65869c17abf951971d
    role: context
  - path: research/traits/physiology/chemoorganoheterotrophic-deep-research-falcon.md
    sha256: 199ee4c9ac7b6daaf3d1d1febdc1305eab59a2a45c5db4d81345bd07de078db9
    role: context
  - path: research/traits/physiology/chemoorganotrophic-deep-research-falcon.md
    sha256: 49be77196d6089056d193f04c0317dae9ca9f17ff824d2002f592807de7fc475
    role: context
  - path: research/traits/physiology/chemotrophic-deep-research-falcon.md
    sha256: 82540367a5d65a57111a5997ec1408ef772d76d3c04d46755a0fc8491f33663d
    role: context
  - path: research/traits/physiology/copiotrophic-deep-research-falcon.md
    sha256: 2f317d9860bbf33ac74e1c7e594ddf4a1ff33f49346129b104b593b8c167f2dd
    role: context
  - path: research/traits/physiology/dormancy-deep-research-falcon.md
    sha256: 9ceda2bc5429e20d987cd362bd194047f54c964327a01a0ce25ef2bb0b232f45
    role: context
  - path: research/traits/physiology/heterotrophic-deep-research-falcon.md
    sha256: 9e12fb2940d10ba6dd935746ca310daa01550f053ebdaf20d1b4088f4eca5178
    role: context
  - path: research/traits/physiology/hydrogenotrophic-deep-research-falcon.md
    sha256: da651f04e67adad6ba07f808397e867334061f066835b4c6818af43dc5f61b3c
    role: context
  - path: research/traits/physiology/lithoautotrophic-deep-research-falcon.md
    sha256: fe809b468adc1ba1fd5acd192e63e69c4a9b86040c59b21161f65b92ebff15e8
    role: context
  - path: research/traits/physiology/lithoheterotrophic-deep-research-falcon.md
    sha256: 9658a23e6acbbc6f15351fa0aeda834770c0b09d5cdee56329257a14192c48f3
    role: context
  - path: research/traits/physiology/lithotrophic-deep-research-falcon.md
    sha256: 55264a779fc1e9badbf78a7e8761af55814b0f30b257a42faa186ae8e47a1af6
    role: context
  - path: research/traits/physiology/methanotrophic-deep-research-falcon.md
    sha256: c8700e7c1479fed61a2110f880612c96cbdfb251de793f9a3262eaf490a10953
    role: context
  - path: research/traits/physiology/methylotrophic-deep-research-falcon.md
    sha256: f414682f212af2dd4734d557766726060dec61e91e85c03198ce2c4134fb806d
    role: context
  - path: research/traits/physiology/mixotrophic-deep-research-falcon.md
    sha256: b81062244fc3208369cd4cfe1ff486084b79d6148099752a6435ec4acaf3d47f
    role: context
  - path: research/traits/physiology/nutrient_adaptation-deep-research-falcon.md
    sha256: ebda338359e6e220e4060eda883cea5a2b6f8500f431c4015634dbd7e74741f4
    role: context
  - path: research/traits/physiology/oligotrophic-deep-research-falcon.md
    sha256: e6fa641f2fec5ce37472fe6d534987ce913991311d6b66526b822d806d9c07f0
    role: context
  - path: research/traits/physiology/organoheterotrophic-deep-research-falcon.md
    sha256: 1ac9a269b8803bc23eeea56057d9bb0fddd674f6568cbb2be38b648a8387da09
    role: context
  - path: research/traits/physiology/organotrophic-deep-research-falcon.md
    sha256: 2ce3e9c1a599e6d1bef3ffbd50b4acbb252ecea6e4e5702d2394ce5d8eaf479d
    role: context
  - path: research/traits/physiology/photoautotrophic-deep-research-falcon.md
    sha256: f199d810479d08ff8f4718f97c03799e35429472340f09d76afb9903fd9976e5
    role: context
  - path: research/traits/physiology/photoheterotrophic-deep-research-falcon.md
    sha256: 50952fdef6b1c63e9694827e080f18edc59f9d26e484ad245e50d7d3aa809446
    role: context
  - path: research/traits/physiology/photolithoautotrophic-deep-research-falcon.md
    sha256: c3dfe6a061f379f8e8060949511458de304359d47a136bfda1174e59b55a9d4d
    role: context
  - path: research/traits/physiology/photolithotrophic-deep-research-falcon.md
    sha256: f719d4f4264e011ed3555dbaf7ad8459c00690289ab9daba37b942294262738a
    role: context
  - path: research/traits/physiology/photoorganoheterotrophic-deep-research-falcon.md
    sha256: afa7a5b610815b04abae0ecdeef176080804dbc85a61e819cba8571312e4002f
    role: context
  - path: research/traits/physiology/phototrophic-deep-research-falcon.md
    sha256: b2128f1d1d27e45e043898112f839ec28162cdf0f4afd5af8b25e186ceedde85
    role: context
  - path: research/traits/physiology/trophic_type-deep-research-falcon.md
    sha256: 33a07c3fa89e9e8f92a38b381676ceabd2c3c92f388990b061f03e604cb643c3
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
  - path: scripts/add_aerobic_anoxygenic_phototrophy_trait.py
    sha256: c06987da2594df286ce4599626bc64b79627a93b23ad1d787782f9f4839bc0df
    role: context
  - path: scripts/add_carbon_source_memory_trait.py
    sha256: 290cbffea8a884d60116a69aaf44069fecbd91b6df71cc176458264638ced777
    role: context
  - path: scripts/add_diauxic_growth_trait.py
    sha256: f0cf4542aa80216e4f0e5b25a0bc6a3dc510d6c0a99301eaa58b0886de9ff6c6
    role: context
  - path: scripts/add_environmental_anticipation_trait.py
    sha256: 4b3f4a40302d2d534af9b5e4df429001387a4d2dd94a08fa122db31834f88d1d
    role: context
  - path: scripts/add_fungal_nematophagy_trait.py
    sha256: 25d795459263fc08b7e8dcc2169056c7af0c5d86dc530638f9d7b69676608711
    role: context
  - path: scripts/add_kleptoplasty_trait.py
    sha256: fcfab3e0948fa53f820f8ddfecd020ffb7390c47b7bd368e44e4a25284fe4b5e
    role: context
  - path: scripts/add_phagocytosis_trait.py
    sha256: 33c234f98be3a1c73cf2aaf217fafd1156ff12cb9811dc6965333ccfe8096701
    role: context
  - path: scripts/add_phagotrophy_trait.py
    sha256: b56b40117b4eeef96948f27dfd97cbe07e3f84a88954f5edfbd2ead018f399dc
    role: context
  - path: scripts/add_photoferrotrophy_trait.py
    sha256: cc0e7dfb7234e00defe1f12876d526a32dd8c1fc59ef37df7f74e9d15f100506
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
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/connect_soil_dwelling_graph_183.py
    sha256: 8859ec1a06573e82995d427fa4127d3da5bec6687ededca3d962db42abb052ef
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
  path: data/traits/physiology/nutrient_adaptation.yaml
  target_id: METPO:1000731
  label: nutrient adaptation
  ownership_note: Separate adaptation to the availability of nutrients from adaptation
    to a particular form of carbon. Test evidence from natural marine bacteria.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000731
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Keep the contrasting ecological strategies and replace the generic sequence
      from sensing to allocation and genome reduction with specific observations.
      A change in ribosome count is retained as an association. The publications do
      not show that one regulatory gene or genome size determines which strategy an
      organism follows.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000731
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000731
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000731
  command: uv run --offline python .temp/causal-20261210/inspect_nutrients_final_v1.py
    nutrients v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000731
  command: uv run --offline python .temp/causal-20261210/verify_nutrients_products_v1.py
    nutrients v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 12 retained files and 21 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000731
  command: uv run --offline python .temp/causal-20261210/verify_nutrients_nutrition_sources_v1.py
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
  - METPO:1000731
  command: uv run --offline python .temp/causal-20261210/check_nutrients_candidates_v126.py
    nutrients check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q4FKZ8, UniProtKB:P55133.
  target_ids:
  - METPO:1000731
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/nutrfit-canary-v2 --out .temp/causal-20261210/nutrfit-canary-uniprot-v2.tsv
    --accession Q4FKZ8 --accession P55133
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 12 verified in abstracts, 9 absent from abstracts. The indexed records
    cover uptake, regulation of recovery and the ribosome comparison. The archived
    articles provide locus-specific binding evidence, the strain classification and
    details of the contrasting growth profiles.
  target_ids:
  - METPO:1000731
  command: just verify-snippets --record .temp/causal-20261210/nutrfit-record-draft-v2.yaml
    --out .temp/causal-20261210/nutrfit-live-snippets-v2.tsv --delay 26
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.0903507106
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2739866/ — Comparison of the isolates
    preceding Table 1
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: The authors identify Photobacterium angustum S14 as a marine copiotroph
    with rapid growth at high nutrient availability. Sphingopyxis alaskensis RB2256
    can grow on dilute substrates. Both are heterotrophs.
  snapshot_sha256: 645cced38362281771e4b692007a1f34ebd4a44471a27753f3097ec51e96ebc5
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41586-024-07924-w
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11485210.1/PMC11485210.1.xml
    — Abstract and introduction, body paragraph 4 (zero based)
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: The authors examine the contribution of periplasmic binding proteins to
    solute uptake in the marine oligotroph Candidatus Pelagibacter ubique HTCC1062.
  snapshot_sha256: 7caa140643ee982d3e9eb0f25c2863feae9498e7fb425c98914aa58414fc1597
- evidence_id: source-3
  kind: database
  reference: source:uniprot:sar11-1336-htcc1062-json
  locator: https://rest.uniprot.org/uniprotkb/search — Entry and locus
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: context_only
  summary: The only returned entry maps SAR11_1336 to Q4FKZ8 in HTCC1062, taxon 335992,
    proteome UP000002528. The unreviewed entry is version 85 with sequence version
    1.
  snapshot_sha256: d5f4d76b6579a8604cf4b8ae6d5e50badd1e1b3dc47302378997bcdcadf7d8fd
- evidence_id: source-4
  kind: database
  reference: source:interpro:ipr006059-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006059/ — Identity
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: context_only
  summary: Q4FKZ8 maps to IPR006059, a family of bacterial extracellular solute-binding
    proteins.
  snapshot_sha256: 2621cb2d0a2ae86f60b9e7749da9b3db25cbe9e4756fed06224fc698edfa3978
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1111/1462-2920.14649
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, uptake
    comparison
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: HTCC1062 and HTCC7211 cells showed half-saturation of glycine betaine uptake
    at about one nanomolar. Competition measurements indicate that multiple related
    solutes use the transport system.
  snapshot_sha256: b2168a1444680f3ddae053bf305f5daa09b0a16a3c9b026498d9efcfcb587979
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1038/ismej.2009.52
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, physiology
    of RB2256
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: RB2256 grows as a heterotroph under nutrient limitation. It uses several
    organic sources of carbon and can also benefit from greater nutrient availability.
  snapshot_sha256: 17dccf3175d2007e42f3cc88659a2711381012a12ed86bf45e166ef9770ed1e7
- evidence_id: source-7
  kind: database
  reference: source:uniprot:q1j422-json
  locator: https://rest.uniprot.org/uniprotkb/Q1J422.json — Entry status, organism,
    gene and proteome
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: context_only
  summary: Q1J422, entry version 99, maps the ordered locus Sala_3198 to the plasmid
    component of UP000006578 in RB2256. The corresponding protein on CP000357 is ABF54901.1.
  snapshot_sha256: f72c0fe6ffec162447a6832f646c92d4d5f0732ac171896ba8e9493204946e16
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1128/jb.176.19.5897-5903.1994
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Initial response
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: RNA and protein synthesis rose initially and subsequently declined as the
    stringent response began.
  snapshot_sha256: 5bea75bb2415060ae9f6bbb7e9abd3f01b82635e658b1ec456511cbf6795f63a
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/jb.176.19.5949-5957.1994
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Amino acid
    limitation
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: Loss of RelA function coincided with the absence of ppGpp accumulation
    during amino acid limitation and with relaxed RNA control.
  snapshot_sha256: cf9917c4ab425ae6a23e8978ef2ba8fad7770b33d0195576824244c4bfe671f1
- evidence_id: source-10
  kind: database
  reference: source:uniprot:p55133-json
  locator: https://rest.uniprot.org/uniprotkb/P55133.json — Identity and literature
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: context_only
  summary: Reviewed entry P55133, version 125 and sequence version 1, identifies RelA
    in S14, also called CCUG 15956. Its reference links the accession to PMID 7928955.
  snapshot_sha256: 813fe43d9e00a542767f1ddec8543ecae3dc8ffa62f96f7096c97ddf5374cc8c
- evidence_id: source-11
  kind: database
  reference: source:interpro:ipr004811-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004811/ — Identity
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: context_only
  summary: IPR004811 denotes the RelA/SpoT family and agrees with the cross reference
    in P55133.
  snapshot_sha256: 3597bc822df5f213c8d62e1e18a1701ded310bd1bbe46a3de9b3846e71af95c5
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/aem.64.11.4433-4438.1998
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Gene copies
    and ribosome counts
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: The authors report a single rRNA operon in RB2256. The number of ribosomes
    per cell correlated with its slow growth, but the comparison changed when counts
    were normalized by volume.
  snapshot_sha256: 7d8906ad4066640210dbe8f416e555ecad1faec26f278fb02b06346f4cd63487
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000731, METPO:1000631
  accessed_at: '2026-12-18T18:32:37.089633Z'
  support: supports
  summary: The active METPO label, definition and asserted parent match this record.
    The examples distinguish responses to nutrient concentration from the chemical
    identity of a nutrient.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: meaning
  area: identity
  topic: Nutrient supply and substrate identity
  outcome: supported
  summary: The marine comparison distinguishes growth favored at different concentrations.
    RB2256 can use carbon from several organic compounds and exploit an increase in
    nutrient supply despite its ability to grow under limitation.
  target_ids:
  - METPO:1000731
  evidence_ids:
  - source-1
  - source-6
  - source-7
  - release-metpo
- assessment_id: capture
  area: graph
  topic: Acquisition at low supply
  outcome: supported
  summary: Direct binding to SAR11_1336 and uptake by whole cells concern separate
    measurements. Together they support dilute solute capture in a marine oligotroph.
  target_ids:
  - METPO:1000731
  evidence_ids:
  - source-2
  - source-5
  - source-4
  - release-metpo
- assessment_id: recovery
  area: graph
  topic: Recovery and established growth
  outcome: supported
  summary: Stringent control affected the time to regrowth of S14 in a specific nutrient
    context. The ribosome comparison in RB2256 shows that other organisms also respond
    to enrichment.
  target_ids:
  - METPO:1000731
  evidence_ids:
  - source-9
  - source-8
  - source-12
  - source-1
  - release-metpo
- assessment_id: identities
  area: grounding
  topic: Strain and protein assignments
  outcome: supported
  summary: The protein entries resolve the two loci. Substrate measurements supersede
    a predicted name for SAR11_1336. The source connecting S14 with its RelA sequence
    also places that protein within a wider family.
  target_ids:
  - METPO:1000731
  evidence_ids:
  - source-3
  - source-4
  - source-2
  - source-10
  - source-11
  - source-9
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 21 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 12 external files. External file counts are 10 locally
    imported with publication pending, 2 awaiting receipt verification. Each record
    has its own event history and a linked source revision. The check compared generated
    pages and search entries with the written records.
  target_ids:
  - METPO:1000731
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
  - release-metpo
findings: []
actions: []
links:
- research/nutrient_adaptation-causal-sources-2026-12-18.json
- research/nutrient_adaptation-causal-research-2026-12-18.md
- history/records/nutrient_adaptation/2026-12-18T183552Z-codex-601bb1.yaml
limitations:
- The examples span different organisms. Their protein activities cannot be assembled
  into one pathway within a single cell.
- Recovery time, established growth rate, binding affinity and whole-cell uptake measure
  different outcomes. They do not establish a universal concentration threshold or
  trade-off.
- The number of ribosomes per cell depends on size. The reported association with
  growth rate does not identify a causal effect of the number of ribosomal RNA operons.
tags:
- microbiology
- microbial-physiology
- nutrient_adaptation
- primary-evidence
```
