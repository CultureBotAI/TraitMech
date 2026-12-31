# How flagellar waveform contributes to upward swimming

- Review: 20261216T171929Z-gravitaxis-chlamydomonas-waveform
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T08:48:22Z
- Finished UTC: 2026-12-16T17:19:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A comparison of two slow-swimming mutants distinguishes the direction of swimming from its speed. The I1 defect affects the propulsive stroke and is compatible with a stronger upward bias. The evidence leaves the cause of that increase partly open.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4b6989afabafda56ce53836b20e1bedfd2dda215.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000584 | data/traits/physiology/gravitaxis.yaml | maintained | gravitaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000584 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000584 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000584 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000584 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000584 | The paired check verified 26 native files and 24 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000584 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000584 | The live reference check passed for UniProtKB:Q9SMH3. |
| live-abstract-attempt-1 | passed | False | traitmech:000584 | 4 absent from abstracts, 7 verified in abstracts. Four excerpts absent from the indexed abstracts matched primary article text. The direct checks use the full text or indexed abstract appropriate to each passage. |

## Scientific And Domain Assessments

### Swimming relative to gravity

identity: supported. Targets: traitmech:000584.

The upward response is one direction of gravitaxis. Video tracking and the comparison with collective patterning separate bias in trajectories from changes in speed and population structure.

### Loss and partial restoration of I1

graph: supported. Targets: traitmech:000584.

The null mutation compromises assembly. Some truncated products leave two of the three structural lobes. The comparison with wild type separates forward speed from the number of beats per second.

### The two slow swimmers differ in direction

graph: supported. Targets: traitmech:000584.

The ida1 group shows a stronger bias than wild type. The weaker response in oda2 and the distinction between outer-arm alleles limit generalization. Mechanical turning is supported independently.

### Other mechanisms and organisms

evidence: supported. Targets: traitmech:000584.

Motile mutants with directional defects leave physiological control open. The supplementary length comparison in Euglena does not prove equivalence, and Paramecium body shape is a different explanation.

### Chain identity and taxon

grounding: supported. Targets: traitmech:000584.

Q9SMH3 identifies the I1 alpha chain at species level under DHC1, PF9 and IDA1. The separate Euglena protein search does not establish an interchangeable reference.

### Source coverage and record history

provenance: supported. Targets: traitmech:000584.

All 11 excerpt occurrences matched original files or indexed abstracts. The manifest covers 17 files, with 2 locally imported with publication pending, 15 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy3055 and second candidate query | context_only | The native taxonomy record is active at species rank for Chlamydomonas reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory strains separately, including 137c/CC-125 and CC-620/621. This does not establish identity among experimental stocks. The second all-annotation query returns zero results and spelling suggestions for other names. Those suggestions are not accepted as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains separate work. |
| source-2 | source:uniprot:B5THA2-json; https://rest.uniprot.org/uniprotkb/B5THA2.json — Transcript identity | context_only | The unreviewed 148-residue record links the paper’s EU935858 to ACH72985.1 in taxon 3039. Entry version 47 and sequence version 1 report evidence at transcript level. |
| source-3 | source:uniprot:Q9SMH3-json; https://rest.uniprot.org/uniprotkb/Q9SMH3.json — Sequence and gene names | context_only | The 4625-residue DHC1 product is reviewed at entry version 129 and sequence version 1. PF9 and IDA1 are synonyms. Genomic links include AJ243806 and U61364. |
| source-4 | source:uniprot:3055-DHC1-PF9-IDA1-ODA2-DHC15-json; https://rest.uniprot.org/uniprotkb/search — DHC1 | context_only | The reviewed entry Q9SMH3 identifies IDA1 and PF9 as synonyms of DHC1. The 4625-residue alpha heavy chain is part of inner arm I1. The record cites PMID 10459015. |
| source-5 | doi:10.2108/zs150015; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, waveform and speed | supports | The ida1 mutant displayed altered beat geometry. The oda2 mutant retained a normal waveform at lower frequency. Both swam at less than half the wild-type speed. |
| source-6 | doi:10.1128/ec.00102-08; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract | context_only | The authors distinguish an outer arm loss in oda2 from a truncated gamma chain in oda2-t. The latter still has partially functional arms. The two strains cannot be treated as the same perturbation. |
| source-7 | doi:10.1093/pcp/pcg134; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Mutants in the scientific abstract | supports | The ptx3 mutant had weakened gravitaxis while ptx1 retained a normal response. The backward swimmers mbo1 and mbo2 lacked a clear bias. |
| source-8 | doi:10.1091/mbc.8.4.607; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mutant and assembly | supports | The authors report a deletion within Dhc1, a null phenotype by Northern analysis and failure of pf9-3 axonemes to assemble I1 by structural and biochemical tests. |
| source-9 | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf — Table II | supports | With outer arms present the table reports mean swimming velocities of 150.3 for wild type, 73.4 for pf9-2, 72.3 for pf9-3, 136.9 for G4+OA and 136.7 for E2+OA. Beat frequencies for the five groups are much closer together. The directional assay is phototaxis. |
| source-10 | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml — Sequence analysis and rescue | supports | The 4625-residue alpha heavy chain of inner arm I1 is encoded at the PF9/IDA1 locus. The rescue screen combined pf9-2 with an outer arm defect. Sinking of double mutants with short paralyzed flagella does not measure active gravitaxis. |
| source-11 | doi:10.1038/s41598-018-26046-8; https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.pdf — Figure 3 | context_only | The schematic and two-hybrid plates test the relationship of the flagellar protein with CaM2. This comparison does not measure direction sensing or motor activity in vivo. |
| source-12 | source:pmc:PMC5954063-41598_2018_26046_MOESM1_ESM-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/41598_2018_26046_MOESM1_ESM.pdf — Supplementary Figure 5 | context_only | Panel c counts fluorescent spots. The flagellar length comparison appears in panel e and carries a nonsignificant label. It cannot show equivalence of flagellar function. |
| source-13 | doi:10.1038/s41598-018-26046-8; https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.xml — Introduction and Results on gravitaxis, Figure 4 | supports | Under the reported conditions most controls swam upward. The two EgPCDUF4201 knockdowns lost directional alignment. The authors compare the outcome with loss of CaM2 function. The phenotype is a directional bias among swimming cells. |
| source-14 | doi:10.1242/jeb.050666; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, trajectories | supports | Paramecium showed upward curvature of swimming paths compatible with mechanical orientation. The authors suggest that body asymmetry could account for the rate of orientation. |
| source-15 | source:uniprot:proteomes-3039-json; https://rest.uniprot.org/proteomes/search — Proteomes search response | context_only | The taxonomy_id:3039 query returned an empty results array. This does not supply a proteome assignment for B5THA2. |
| source-16 | doi:10.1242/jeb.205989; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, model assumptions | supports | The density model assumes a spherical bottom-heavy cell with negligible flagella. The shape model includes the flagella. |
| source-17 | doi:10.1086/314205; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, observation | supports | The investigators used computer analysis to study directional swimming in Chlamydomonas and distinguished orientation relative to gravity from speed. |

## Limits And Additional Notes

- The motor assembly, directional swimming and passive reorientation results come from separate studies. The comparison cannot attribute the entire change in direction to a single waveform feature.
- Upward swimming persists without intact I1. The data leave room for physiological control in addition to passive turning. Neither the chain nor the arm is established as a gravity receptor.
- The reference identifies DHC1 at species rank. The older mutant names do not imply identical alleles across experiments. The graph does not transfer the protein interpretation to other genera.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T171929Z-gravitaxis-chlamydomonas-waveform
kind: record
repository: culturebotai/TraitMech
title: How flagellar waveform contributes to upward swimming
started_at: '2026-12-16T08:48:22Z'
finished_at: '2026-12-16T17:19:29Z'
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
summary: A comparison of two slow-swimming mutants distinguishes the direction of
  swimming from its speed. The I1 defect affects the propulsive stroke and is compatible
  with a stronger upward bias. The evidence leaves the cause of that increase partly
  open.
source:
  git_revision: 4b6989afabafda56ce53836b20e1bedfd2dda215
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: .gitignore
    sha256: cc4ba9ad8d436655b9864f010d15f1532e0ae7071e7bf057df2ffb0634f3a05b
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 0ec766b2ae944c59f87e98cebda6e6594e8d387e8273a8ca9ceff372861c3a92
    role: context
  - path: app/dashboard/priority.json
    sha256: d33a4010ea062b6665c0206046290d4a09aaa884f681cb70d20b26cb6f0eaad7
    role: context
  - path: app/discussions/data.js
    sha256: 9a15ea4f73b5038f236aa45ad1ee32056f82f55c563066e66c5b20890f2f75cb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/cable_bacteria_metabolism.yaml
    sha256: a00a45c65d1aaadead992fba2afd37bae2e8e52f202c88a07fcb8fd6ff7ed36f
    role: context
  - path: data/traits/morphology/coenobium_formation.yaml
    sha256: 6d821167cae82819375d2998972332084d0149f0db5b0d00719543ebedb04960
    role: context
  - path: data/traits/morphology/palmelloid_formation.yaml
    sha256: 8f7b4430f6c3cc7fe84e6a8983bbfb20c8eee24469a5b4a33e052ef1358a1635
    role: context
  - path: data/traits/other/osmotic_tolerance.yaml
    sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
    role: context
  - path: data/traits/physiology/chemokinesis.yaml
    sha256: 2f4699c8c3d4f79baacf38f5725f48397fc46504b784437affd97daf5bb241cf
    role: context
  - path: data/traits/physiology/gravitaxis.yaml
    sha256: 836349c900d024f21fd32144851f9c2434cc2cd3898fedb8de858bb8efd69349
    role: target
  - path: data/traits/physiology/gravitropism.yaml
    sha256: 5716face21faea6c62807b4162342d6c5ef21e41e7ab7d277ef9f77d6ae82d32
    role: context
  - path: data/traits/physiology/viscotaxis.yaml
    sha256: c4c43c7199bd098ed1fc2f0845521a24d735a7b538569d1b37d9fb5047effb08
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
  - path: history/records/chemokinesis/2026-10-04T040839Z-codex-444061.yaml
    sha256: 7f325781fbc0e72e1828ac2c3ee1443c176d409a2bac9c154e666744908fbd1c
    role: context
  - path: history/records/coenobium_formation/2026-10-07T015950Z-codex-37e330.yaml
    sha256: e7471a71e5a8fad9071620e61fd37e7b89838b236234da1db1be86203d855cc9
    role: context
  - path: history/records/gravitaxis/2026-10-04T022236Z-codex-1a0ec7.yaml
    sha256: f0650b3b7dbb9416f0e0e61b32091b3014fef834210d7db74bc662ead23267fb
    role: context
  - path: history/records/gravitaxis/2026-12-16T162339Z-codex-e6ea87.yaml
    sha256: 8582967c0f5133d2c871845efc6ac070cd65cc34f48362c80f199c7bccddf2eb
    role: context
  - path: history/records/gravitropism/2026-10-04T153928Z-codex-c87cd2.yaml
    sha256: 00356d12115a0bf145a8575fde10871db05f3821388d7784afde9ed271d30544
    role: context
  - path: history/records/gravitropism/2026-10-04T160925Z-codex-57a28c.yaml
    sha256: f88dbf4e2dd4d669254f1c07c94d7519ff3e782105fadb015108d3b5b78e383d
    role: context
  - path: history/records/osmotic_tolerance/2026-09-11T105145Z-codex-afc23f.yaml
    sha256: 3324b4420757211d2bb854a9acfbbface19cd046523023892800478cf1fc8802
    role: context
  - path: history/records/palmelloid_formation/2026-10-07T004714Z-codex-8e7daa.yaml
    sha256: 512a0aba5e59d510c6efa8a7ca08c0a4dccb6e83aa16f0e8eb1d98ba8dae4bac
    role: context
  - path: history/records/palmelloid_formation/2026-10-07T005927Z-codex-f28435.yaml
    sha256: 3982819291e37f479b742cc825fddba95ba90ef48d76673b1efe1272dc0a2991
    role: context
  - path: history/records/viscotaxis/2026-10-04T093658Z-codex-392fd5.yaml
    sha256: 3d93515b416a515ff0a26c55b6ee68234e759e146f93a5d5122ffd16da55bff9
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 5dd6c9b4480ca227a221a8a16a9163dad603c7bbf6388560eb03e401e04107ce
    role: context
  - path: pages/category/physiology.html
    sha256: 0332a954b14695f436f5f6e1f4ebb044331cd9cafc94350104aecc217a98bbe0
    role: context
  - path: pages/data/traits.json
    sha256: a8313d2a2586ffbcb20ff8c68688ae1891a6d3b9b4cff4776420bf7247aa88fb
    role: context
  - path: pages/traits/physiology/gravitaxis.html
    sha256: 9565f70d74d5932a24f80f4e3ddb260f5eae69b652468c60918b8be257c5ca10
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 77cebd0b884b88b87a32ee7b466a8fa13f9a54cfad0f45d258e242e0f199cbe3
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: a89ad91bcafd224704bd57c22844a10ba52f155a4893b6d132a194a71440c1fb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 68b1f7037afe6214b88e73d1931a77cb327891e5a6ae753a608a56990846b123
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 796fde4c91c00628dbf263d1407d714de45dbfc33d54b26b7e12e5afeccc39f7
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 056e1706a14d77e8a23ea2420a6a1c6b50637baad70a056c5bdcba853c71ccf0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 88b78cdd60df74880c4a82e6d9a243c23326f02dcf9e159a5aab45b773c14aaf
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 3b51e72e93dd9b5014fa138f7e0f8234d892b531faf2295084d4d6bd3321950c
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/trait_graph_audit_manifest.tsv
    sha256: 6a3af8921d07875e64a711649ce8fbb3cd0e036681ab525c582140de5c2a28eb
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b3cd4ad4c1bfb192e63d64b6c8b222dd9a7bc7a333ce9ac3a8049ac9a0e939be
    role: context
  - path: research/gravitaxis-causal-research-2026-12-16.md
    sha256: ee44816809abf7b7ca3a6e2028b063d80174da8f4bddf4e36a40e51d4688bc2f
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-16.json
    sha256: 9c72e97856358dd17b35fd9e399e5350fb12912040a0a8f218b5d26677e88e54
    role: context
  - path: research/photokinesis-causal-sources-2026-12-12.json
    sha256: a6fa8bf1cd5f18f7f973dd93a4739aaab9d16c9ae8e06d8a39b0c1548c17b8cd
    role: context
  - path: research/traits/ecology/free_living-deep-research-rosalind.md
    sha256: 7d624729048be7da41dc80c7653832552e9b797cdcea09ebfec5065a191c53a0
    role: context
  - path: research/traits/ecology/nitrogen_fixing_symbiosis-deep-research-falcon.md
    sha256: 572ea0c6910655f00cbb4e862082f151761d4f59f05599d7aaeef3d073b2539d
    role: context
  - path: research/traits/ecology/soil_dwelling-deep-research-falcon.md
    sha256: 10a039398e81d05e5867fe98daa30280131deb2f233e2fcf2547b27938b1e951
    role: context
  - path: research/traits/environment/euryhaline-deep-research-falcon.md
    sha256: 1dc40f51615ce21409d15e2cded8a87cf25cbe21ba528ac38275583b51273b06
    role: context
  - path: research/traits/environment/halophily_preference-deep-research-falcon.md
    sha256: 91b50dd3ee25112e982658beebd3c16f98ae85b77e76e144be0c62e7c91c9dbe
    role: context
  - path: research/traits/environment/halotolerant-deep-research-falcon.md
    sha256: 21918dcda47254d435804be36612295c0c6052677007c87b14853c07e18cc08f
    role: context
  - path: research/traits/environment/salinity_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: fa9148f286bf731a9a98aade9dc523ee4809fe4a9bf77e23da129af7b1eabf9d
    role: context
  - path: research/traits/environment/xerophilic-deep-research-falcon.md
    sha256: c1640b4ec0c5e59b76be2b674d9b85c899ed27fa2fb275422e6b49ac622baa50
    role: context
  - path: research/traits/metabolism/cable_bacteria_metabolism-deep-research-falcon.md
    sha256: 48ca40d4b7401830bc64253487dceead5bf4e7d01ca0cf2f167c48f35ac2d3e1
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/chemotaxis-deep-research-falcon.md
    sha256: 86b3b35bf2b7c2ddb22b643347fb86ade295421e67ca905be097a70b89c0981a
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_resorption-source-verification.json
    sha256: 546ed21f2c6b3abed59883db4a357a64e31641d97c319cca08c11cf1fa1995bd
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
  - path: scripts/add_chemokinesis_trait.py
    sha256: e401798a923b8076bb5c9f2a3c50c31dad457c117af6698a94ded638ec8ed511
    role: context
  - path: scripts/add_coenobium_formation_trait.py
    sha256: f5a158fcc7be20ee0dca037427c5f34562715d789cbaaa9f3c276b95c2659f38
    role: context
  - path: scripts/add_gravitaxis_trait.py
    sha256: 8ba86487020ce98517ec57272d80abaec41400a5d3cbe835768bbfd286ae2b11
    role: context
  - path: scripts/add_gravitropism_trait.py
    sha256: df2a50ede719c008e4315e15d17a750b4e373f1f0c6dc41f6fcb45f5a1cccd30
    role: context
  - path: scripts/add_palmelloid_formation_trait.py
    sha256: 451f36e0648aa1f7d0a82010cba249b17479c370ad51d0f64f3da8d60b54b6bf
    role: context
  - path: scripts/add_viscotaxis_trait.py
    sha256: 639b40289488a88028d2a1a8362d437cc133fc1262520cbead84cdb49f37dda9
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
  - path: scripts/enrich_osmotic_tolerance_trait.py
    sha256: e9bd97c1de4b68f3fce654c5dd57c39cd6eac80f6e82f6d2a2409a9b89427783
    role: context
  - path: scripts/fulltext_access.py
    sha256: f03026be6bc017fa4b765dc056098dd306b82bbb4719b4b415b1c832c5bec54b
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
  - path: templates/trait_causal_graph_research.md
    sha256: 2593b0f04b5a6c10e285c235672e6bd9f9e347389108579883b3b4de69a41a59
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/gravitaxis.yaml
  target_id: traitmech:000584
  label: gravitaxis
  ownership_note: Separate gravity-dependent changes in swimming direction from passive
    alignment and changes in speed.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000584
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The full directional response of every mutant, a gravity receptor and
      the molecular mechanisms of the other genera remain outside the demonstrated
      pathway.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000584
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/inspect_responses_final_v1.py
    responses v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/verify_responses_products_v1.py
    responses v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 26 native files and 24 excerpt occurrences across
    the two records.
  target_ids:
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/verify_responses_algalmotility_sources_v1.py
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
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/check_responses_candidates_v1.py
    responses check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q9SMH3.
  target_ids:
  - traitmech:000584
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/gravi-canary --out .temp/causal-20261210/gravi-canary-uniprot.tsv
    --accession Q9SMH3
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 4 absent from abstracts, 7 verified in abstracts. Four excerpts absent
    from the indexed abstracts matched primary article text. The direct checks use
    the full text or indexed abstract appropriate to each passage.
  target_ids:
  - traitmech:000584
  command: just verify-snippets --record .temp/causal-20261210/gravi-record-draft.yaml
    --out .temp/causal-20261210/gravi-live-snippets.tsv --delay 10
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy3055 and
    second candidate query
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: The native taxonomy record is active at species rank for Chlamydomonas
    reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory
    strains separately, including 137c/CC-125 and CC-620/621. This does not establish
    identity among experimental stocks. The second all-annotation query returns zero
    results and spelling suggestions for other names. Those suggestions are not accepted
    as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains
    separate work.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: source-2
  kind: database
  reference: source:uniprot:B5THA2-json
  locator: https://rest.uniprot.org/uniprotkb/B5THA2.json — Transcript identity
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: The unreviewed 148-residue record links the paper’s EU935858 to ACH72985.1
    in taxon 3039. Entry version 47 and sequence version 1 report evidence at transcript
    level.
  snapshot_sha256: 70f27e3a7cf425fd6e3fa3461c078bbf253df788602e8c16f9ef508da2a21e01
- evidence_id: source-3
  kind: database
  reference: source:uniprot:Q9SMH3-json
  locator: https://rest.uniprot.org/uniprotkb/Q9SMH3.json — Sequence and gene names
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: The 4625-residue DHC1 product is reviewed at entry version 129 and sequence
    version 1. PF9 and IDA1 are synonyms. Genomic links include AJ243806 and U61364.
  snapshot_sha256: 00ef23a156b891dbf6d8ee098bb8158ea51beaeb2d239f626ceccbee509357c6
- evidence_id: source-4
  kind: database
  reference: source:uniprot:3055-DHC1-PF9-IDA1-ODA2-DHC15-json
  locator: https://rest.uniprot.org/uniprotkb/search — DHC1
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: The reviewed entry Q9SMH3 identifies IDA1 and PF9 as synonyms of DHC1.
    The 4625-residue alpha heavy chain is part of inner arm I1. The record cites PMID
    10459015.
  snapshot_sha256: 99c64fad18293db1f223d7cd04a0ad47aa11b9ffe31fbf1c12ebdffb2795e25f
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.2108/zs150015
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, waveform
    and speed
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: The ida1 mutant displayed altered beat geometry. The oda2 mutant retained
    a normal waveform at lower frequency. Both swam at less than half the wild-type
    speed.
  snapshot_sha256: fd4550f1c9f0110f4f13c201a60630843b956a78846d8760ab9ed5013c37f354
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/ec.00102-08
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: The authors distinguish an outer arm loss in oda2 from a truncated gamma
    chain in oda2-t. The latter still has partially functional arms. The two strains
    cannot be treated as the same perturbation.
  snapshot_sha256: d28cbe29672eaddc339029b55c04ce7664823eb6ceb2e12126870afb230c1363
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1093/pcp/pcg134
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Mutants in the
    scientific abstract
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: The ptx3 mutant had weakened gravitaxis while ptx1 retained a normal response.
    The backward swimmers mbo1 and mbo2 lacked a clear bias.
  snapshot_sha256: fe2f276d9dc333333295e60535c5bbf0afe55e049874482dd0bfdd222e97d31a
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1091/mbc.8.4.607
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mutant
    and assembly
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: The authors report a deletion within Dhc1, a null phenotype by Northern
    analysis and failure of pf9-3 axonemes to assemble I1 by structural and biochemical
    tests.
  snapshot_sha256: 83ebff660ddf9b762159c1c0c7470580f4224ea9e61b773cf88dc919ed68a92b
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf
    — Table II
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: With outer arms present the table reports mean swimming velocities of 150.3
    for wild type, 73.4 for pf9-2, 72.3 for pf9-3, 136.9 for G4+OA and 136.7 for E2+OA.
    Beat frequencies for the five groups are much closer together. The directional
    assay is phototaxis.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml
    — Sequence analysis and rescue
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: The 4625-residue alpha heavy chain of inner arm I1 is encoded at the PF9/IDA1
    locus. The rescue screen combined pf9-2 with an outer arm defect. Sinking of double
    mutants with short paralyzed flagella does not measure active gravitaxis.
  snapshot_sha256: 55ddabac60b4f08565aa844ba37a6dc573351e58a92ecc51685f0478a17a53f8
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1038/s41598-018-26046-8
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.pdf
    — Figure 3
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: The schematic and two-hybrid plates test the relationship of the flagellar
    protein with CaM2. This comparison does not measure direction sensing or motor
    activity in vivo.
  snapshot_sha256: e78bf0219f7144c4aed61a7f4d33889e598a5d7a3a87983e4f93a6673603aa27
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:PMC5954063-41598_2018_26046_MOESM1_ESM-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/41598_2018_26046_MOESM1_ESM.pdf
    — Supplementary Figure 5
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: Panel c counts fluorescent spots. The flagellar length comparison appears
    in panel e and carries a nonsignificant label. It cannot show equivalence of flagellar
    function.
  snapshot_sha256: 4cac861d453112e3afa83b6c34c15bf1fce721fceae41d7263ec4c4c937c87f8
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1038/s41598-018-26046-8
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.xml
    — Introduction and Results on gravitaxis, Figure 4
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: Under the reported conditions most controls swam upward. The two EgPCDUF4201
    knockdowns lost directional alignment. The authors compare the outcome with loss
    of CaM2 function. The phenotype is a directional bias among swimming cells.
  snapshot_sha256: d0f81d9f0edd777a16bfc6cd400c3ecae555dbbc896a4cd3b4296704e9fb9fa4
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1242/jeb.050666
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, trajectories
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: Paramecium showed upward curvature of swimming paths compatible with mechanical
    orientation. The authors suggest that body asymmetry could account for the rate
    of orientation.
  snapshot_sha256: 64fbfaede8f592355e483a2d01ad8108af7e3c336c0a6486b34def05468a6a46
- evidence_id: source-15
  kind: database
  reference: source:uniprot:proteomes-3039-json
  locator: https://rest.uniprot.org/proteomes/search — Proteomes search response
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: context_only
  summary: The taxonomy_id:3039 query returned an empty results array. This does not
    supply a proteome assignment for B5THA2.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1242/jeb.205989
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, model
    assumptions
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: The density model assumes a spherical bottom-heavy cell with negligible
    flagella. The shape model includes the flagella.
  snapshot_sha256: 18041260f8c2a3efffbc3fcf5190ddbdd5b095262053c9a753d151e675d4b25f
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1086/314205
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, observation
  accessed_at: '2026-12-16T16:17:10.566390Z'
  support: supports
  summary: The investigators used computer analysis to study directional swimming
    in Chlamydomonas and distinguished orientation relative to gravity from speed.
  snapshot_sha256: 99b26a5c994424d45558d3cda32642fbce49beceece8097030c254d2d0c823d7
assessments:
- assessment_id: definition
  area: identity
  topic: Swimming relative to gravity
  outcome: supported
  summary: The upward response is one direction of gravitaxis. Video tracking and
    the comparison with collective patterning separate bias in trajectories from changes
    in speed and population structure.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - source-17
  - source-5
- assessment_id: assembly
  area: graph
  topic: Loss and partial restoration of I1
  outcome: supported
  summary: The null mutation compromises assembly. Some truncated products leave two
    of the three structural lobes. The comparison with wild type separates forward
    speed from the number of beats per second.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - source-8
  - source-10
  - source-9
- assessment_id: direction
  area: graph
  topic: The two slow swimmers differ in direction
  outcome: supported
  summary: The ida1 group shows a stronger bias than wild type. The weaker response
    in oda2 and the distinction between outer-arm alleles limit generalization. Mechanical
    turning is supported independently.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - source-5
  - source-16
  - source-6
- assessment_id: scope
  area: evidence
  topic: Other mechanisms and organisms
  outcome: supported
  summary: Motile mutants with directional defects leave physiological control open.
    The supplementary length comparison in Euglena does not prove equivalence, and
    Paramecium body shape is a different explanation.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - source-7
  - source-13
  - source-11
  - source-12
  - source-14
- assessment_id: reference
  area: grounding
  topic: Chain identity and taxon
  outcome: supported
  summary: Q9SMH3 identifies the I1 alpha chain at species level under DHC1, PF9 and
    IDA1. The separate Euglena protein search does not establish an interchangeable
    reference.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - source-4
  - source-3
  - source-1
  - source-2
  - source-15
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 11 excerpt occurrences matched original files or indexed abstracts.
    The manifest covers 17 files, with 2 locally imported with publication pending,
    15 awaiting receipt verification. Each record has its own event history and a
    linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000584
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
findings: []
actions: []
links:
- research/gravitaxis-causal-sources-2026-12-16.json
- research/gravitaxis-causal-research-2026-12-16.md
- history/records/gravitaxis/2026-12-16T162339Z-codex-e6ea87.yaml
limitations:
- The motor assembly, directional swimming and passive reorientation results come
  from separate studies. The comparison cannot attribute the entire change in direction
  to a single waveform feature.
- Upward swimming persists without intact I1. The data leave room for physiological
  control in addition to passive turning. Neither the chain nor the arm is established
  as a gravity receptor.
- The reference identifies DHC1 at species rank. The older mutant names do not imply
  identical alleles across experiments. The graph does not transfer the protein interpretation
  to other genera.
tags:
- microbiology
- algal-motility
- gravitaxis
- primary-evidence
```
