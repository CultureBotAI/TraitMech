# When sulfur disproportionation supports growth

- Review: 20261218T071300Z-sulfur-conversion-products-and-growth
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T08:47:32Z
- Finished UTC: 2026-12-18T07:13:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three settings support different conclusions. Sulfate and sulfide can form without detectable bacterial growth. An archaeal enzyme uses oxygen. Two purified activities account for a separate set of tetrathionate reactions.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6ab6d28388e47926114f686da0eefc73176d0931.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000806 | data/traits/metabolism/disproportionation.yaml | maintained | Disproportionation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000806 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000806 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000806 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000806 | The rendered graphs and their search entries match the traits. The elemental sulfur mapping now resolves to CHEBI:33403. All other mappings, unrelated protein uses and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000806 | The source check verified 9 retained files and 37 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000806 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000806 | The live reference check passed for UniProtKB:P29082. |
| live-abstract-attempt-1 | failed | False | METPO:1000806 | 24 unresolved, 5 absent from abstracts, 8 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | passed | False | METPO:1000806 | 32 verified in abstracts, 5 absent from abstracts. The isolate descriptions, sulfite studies and nonenzymatic controls support distinct parts of the graph. The articles on the two tetrathionate reactions address the chemical comparison. |

## Scientific And Domain Assessments

### Simultaneous oxidation and reduction

identity: supported. Targets: METPO:1000806.

The isolate produced hydrogen sulfide and sulfate from elemental sulfur. The original and later names of the organism refer to strain SB164P1. The chemical mapping identifies the elemental substance instead of a sulfur atom.

### A chemical endpoint can precede growth

graph: supported. Targets: METPO:1000806.

The Desulfocapsa comparison and the two additional isolates distinguish production of sulfate and sulfide from a detectable rise in biomass. Sulfide scavenging affected growth differently on elemental sulfur and thiosulfate.

### What the extract resolves

graph: supported. Targets: METPO:1000806.

The authors detected sulfite as an intermediate, proposed an entry step on thiosulfate and described two oxidative routes. They did not identify the first step on elemental sulfur. The role of dissimilatory sulfite reductase remained open.

### An oxygen-dependent activity in an archaeon

grounding: supported. Targets: METPO:1000806.

P29082 links both organism names to Acidianus ambivalens. The structure identifies the multimer. The purification study connects oxygen and sulfur to both sulfite and hydrogen sulfide. Controls implicate a secondary chemical reaction in most of the thiosulfate formation.

### Separate enzyme reactions

graph: supported. Targets: METPO:1000806.

The Allochromatium study identifies a cytochrome that forms tetrathionate. A hydrolase from another organism converted tetrathionate to thiosulfate, sulfur and sulfate. These results do not establish that one cell performed both reactions.

### Source coverage and record history

provenance: supported. Targets: METPO:1000806.

All 37 excerpt occurrences matched the retained sources. The manifest covers 9 files, with 8 locally imported with publication pending, 1 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/aem.64.1.119-125.1998; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, products | supports | Strain SB164P1 yielded hydrogen sulfide and sulfate from elemental sulfur. The authors also describe growth on thiosulfate and sulfite. |
| source-2 | source:uniprot:p29082-json; https://rest.uniprot.org/uniprotkb/P29082.json — Identity | context_only | Reviewed entry version 103, sequence version 3, gives the 309-residue product of sor from Acidianus ambivalens. |
| source-3 | doi:10.1126/science.1120306; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, organism and activity | supports | The archaeal enzyme catalyzes oxygen-dependent sulfur disproportionation. Structural work describes a hollow assembly with twenty-four subunits. |
| source-4 | doi:10.1023/a:1024255830925; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, intermediate and oxidative branch | supports | The authors report sulfite as an intermediate and distinguish direct oxidation to sulfate from a route involving APS reductase and ATP sulfurylase. |
| source-5 | doi:10.1128/jb.171.3.1638-1643.1989; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — PubMed abstract, first two sentences | supports | The purified enzyme produced sulfite and hydrogen sulfide from sulfur in the presence of oxygen. The authors also detected thiosulfate. |
| source-6 | doi:10.1128/msystems.00954-22; https://pmc-oa-opendata.s3.amazonaws.com/PMC9948710.1/PMC9948710.1.xml — Introduction and Results, Figures 3 and 4 | supports | The authors distinguish one substrate serving as both donor and acceptor from oxidation or reduction alone. In strains ST-27 and ST-29, elemental sulfur gave sulfate and dissolved sulfide in the absence of ferrihydrite. The strains only grew on sulfur in its presence. The same dependence did not hold on thiosulfate. |
| source-7 | doi:10.4056/sigs.3777412; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain and metabolic specialization | supports | The paper identifies SB164P1 as DSM 10523. It describes elemental sulfur as both an electron donor and an acceptor and includes thiosulfate and sulfite among growth substrates. |
| source-8 | doi:10.1111/j.1462-2920.2012.02820.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, enzyme identification | supports | The authors identified TsdA as the enzyme that produces tetrathionate from thiosulfate. The recombinant protein was a diheme cytochrome. |
| source-9 | doi:10.1111/j.1432-1033.1997.00678.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, substrate and products | supports | The authors measured the conversion of tetrathionate to thiosulfate, sulfur and sulfate. They detected insoluble sulfur by scattering. |

## Limits And Additional Notes

- Thiosulfate reductase is a proposed entry enzyme in the Desulfocapsa example. The entry reaction on elemental sulfur and the partition between sulfite oxidation routes remain open.
- Product measurements from a purified archaeal enzyme do not identify an anaerobic bacterial growth mechanism. The SOR 24-mer is separate from its catalytic activity.
- The TsdA and hydrolase studies used different organisms. Their results do not establish a complete pathway or a growth phenotype in either organism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T071300Z-sulfur-conversion-products-and-growth
kind: record
repository: culturebotai/TraitMech
title: When sulfur disproportionation supports growth
started_at: '2026-12-17T08:47:32Z'
finished_at: '2026-12-18T07:13:00Z'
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
summary: Three settings support different conclusions. Sulfate and sulfide can form
  without detectable bacterial growth. An archaeal enzyme uses oxygen. Two purified
  activities account for a separate set of tetrathionate reactions.
source:
  git_revision: 6ab6d28388e47926114f686da0eefc73176d0931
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
    sha256: 1149e5ef0cbc2beebe608bb8dba730393c5b37aae94c8189053b9895ab287b9c
    role: context
  - path: app/dashboard/priority.json
    sha256: afe13e0ef116a4eb9b0dddedd2ff2f934097e0cc1356a5392cb70148cf7446ca
    role: context
  - path: app/discussions/data.js
    sha256: b80bccf80f55fc13e66cafccdf965572c3128df2add95093adc68bb781f26024
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/metabolism/disproportionation.yaml
    sha256: 5cda7805b7a13a1d80a0c1b1705b510a65fec1e7a4a94cfd759ef933e32e277a
    role: target
  - path: data/traits/metabolism/electron_transfer.yaml
    sha256: 2b77c6e7020173928977035ed9aa36b1385f19a8b1d9db018155caa41031546a
    role: context
  - path: data/traits/metabolism/syntrophy.yaml
    sha256: 0591fdce0c3967e8a220bd675f87b33bae654cf797031d232abdef2f0875c62d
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
  - path: history/records/disproportionation/2026-12-18T055305Z-codex-886f2e.yaml
    sha256: b33fcf2f67fe769bb3e2e7e398c486aeaeaf749d85a00f939e9bc128159b0707
    role: context
  - path: history/records/electron_transfer/2026-08-31T121505Z-codex-c8c185.yaml
    sha256: 32ef5b65dc5123c8dfc1c1a828bc0232b49bf53af77d78b1932bf7791af3365d
    role: context
  - path: history/records/electron_transfer/2026-12-11T154939Z-codex-4964e2.yaml
    sha256: b62a21327951872d091784fce1d745ed8c5d63d62cad6ac833168419414ca327
    role: context
  - path: history/records/syntrophy/2026-08-31T082507Z-codex-8fd9eb.yaml
    sha256: e723181428387a4b7f1996c175b34366332536442a8517afa9f309c444367c89
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 5f09ab4d01a435b8def29c2922542e4e55b1ab1e12a8acbbb6d75db6a62c6fdc
    role: context
  - path: pages/category/metabolism.html
    sha256: 86065c8270ad996ba46fd34bde75cab770bbc7794fc2b12633533b6f1bb07e4b
    role: context
  - path: pages/data/traits.json
    sha256: 6527f7498dcb6225cbe572c2e5b24bc665149c8413b11ec0e0a59fc2ed82c06d
    role: context
  - path: pages/traits/metabolism/disproportionation.html
    sha256: e938bbc7c62f392744071dbc2ac6342b99a8ba5ebb99412d4600e0e4253c9d29
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: d2e2241fd7e13b703ee30b4ee3062a5d67b0b3145ae0ae17253b78a312c323bc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c25e4922be0c444d35ea14cdb5504f5360e76444b564e6b56849c21a3e9f13c6
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: bf283cfcd2fe448ae0105611c6edc2c8a1954f1ed55a5b118215198d11e33d88
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 655471b387c41d71254d7bba00a3052f36856ddbf1b287914afa665ae416e53e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3578a8668ca6d8eb3a2fb1726e356cd41f445ba022f8f75791d852ca88beb34a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 7d15303f54e24bc19a3ef2d502fb699140fd09cdf2bf98d2b03847acf4860249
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
    sha256: 89b3874de16e4d3a2457d2c748079bd5dd3c699c0fdbc172b0d5e6cafdb957d5
    role: context
  - path: research/cable_bacteria_metabolism-causal-sources-2026-12-16.json
    sha256: dcc46b74b905a37ad6a64760ed2fa1b624465a0ce481776360ad9f29ce6d1bd7
    role: context
  - path: research/chemoorganoheterotrophic-causal-sources-2026-12-17.json
    sha256: 9e1a3cf6ef9c1db8634df1d2fabfdc32308f8e5ed103e95c7a306c336ed6d795
    role: context
  - path: research/chemoorganotrophic-causal-sources-2026-12-17.json
    sha256: 8edc4a0154a5f352edd2b401a27bb61a06386c798a320f5775d9c17e1468a90b
    role: context
  - path: research/chemotrophic-causal-sources-2026-12-17.json
    sha256: 1d81bb2f46d14a11e4cc65c6c3e9041dc05b197e757099df24d2ec7c5efba6fe
    role: context
  - path: research/disproportionation-causal-research-2026-12-18.md
    sha256: 1c5c5e3279a2e494ea43701f6ddc0419129552b6581431af4087ef74793deb20
    role: context
  - path: research/disproportionation-causal-sources-2026-12-18.json
    sha256: 1d4f87b48ffff2b10ea174f06593c6657465cfaec06519ae6de8887cc5516279
    role: context
  - path: research/manganese-oxidation-causal-research-2026-12-11.md
    sha256: d902479253d129407e2a51240a8e6923eabe649df3e1a407cfc6c8f368e87196
    role: context
  - path: research/manganese-oxidation-causal-sources-2026-12-11.json
    sha256: 0e4c1f48a18b3e83ef20592675000c1d6f812fbf3d018b3b81dec7c72d8a172c
    role: context
  - path: research/metal-respiration-causal-research-2026-12-11.md
    sha256: 6b40c3373db05f7c9c5c39ce3cd308e582b5700f32db5c051cd064a53fae1567
    role: context
  - path: research/metal-respiration-causal-sources-2026-12-11.json
    sha256: a7cb651f1288848617881f8e5ffc8a3a3458208966f316ec9bea3ed96f7fe1c0
    role: context
  - path: research/organotrophic-causal-sources-2026-12-17.json
    sha256: eae7cb3e02b43e60359015f3c12eea433905a6eda9c513db5960be9f3aaa8fc7
    role: context
  - path: research/oxidase_activity-causal-sources-2026-12-17.json
    sha256: f5b63d530eb44400e6ed8dfbf0ca9a289f6e9da5b45e8026c9ad3c05649f789f
    role: context
  - path: research/oxidase_test-causal-sources-2026-12-16.json
    sha256: e0c1b6e23021fce27d5aaa13d7b7edd5aa269aa70f481b828f064d989c49317e
    role: context
  - path: research/traits/ecology/mutualism-deep-research-falcon.md
    sha256: c4b37cc9fc2ea802718472e672ff92a6a712dab64832ea0c860263c2ee6d5bd1
    role: context
  - path: research/traits/ecology/nutritional_fungal_mycoparasitism-source-verification.json
    sha256: c3f4956b4b5af4ac2d89f681028610c51b9cab3a6c1a6821a09d8eec5c3a6e98
    role: context
  - path: research/traits/environment/anaerobic-deep-research-falcon.md
    sha256: 88d19a671c32cb835159227abc0f17de7a8c531be56afa45717d35f79012fdea
    role: context
  - path: research/traits/metabolism/anaerobic_oxidation_of_methane-deep-research-falcon.md
    sha256: 58a3d349410fcb97257da915047e98e7d545266d72b08cec566c3a83b241d5db
    role: context
  - path: research/traits/metabolism/anaerobic_respiration-deep-research-falcon.md
    sha256: a1f2069cc3030fbede5354dbe4855ac6038394b57930cbc0bc1d4c9381611077
    role: context
  - path: research/traits/metabolism/cable_bacteria_metabolism-deep-research-falcon.md
    sha256: 48ca40d4b7401830bc64253487dceead5bf4e7d01ca0cf2f167c48f35ac2d3e1
    role: context
  - path: research/traits/metabolism/calvin_benson_bassham_cycle-deep-research-falcon.md
    sha256: a897121e4afd41bcf86e736a883a553102b24e49ab443c7d888d68a2f3c4686b
    role: context
  - path: research/traits/metabolism/disproportionation-deep-research-falcon.md
    sha256: 38fbe336f2fe2320e05a7862f639baf1e3287653ef26df7fca68082a43a73aab
    role: context
  - path: research/traits/metabolism/dissimilatory_iron_reduction-deep-research-falcon.md
    sha256: f8b738d8ee38a22376dc6bcbba3bd5f090973ef7f9e5ff2eeb25104abb4004ed
    role: context
  - path: research/traits/metabolism/dissimilatory_manganese_reduction-deep-research-falcon.md
    sha256: 5a41e60792774cd56215785c4abb0238e4ef87b892f5aaf89ea58bf8b0298a90
    role: context
  - path: research/traits/metabolism/dissimilatory_metal_reduction-deep-research-falcon.md
    sha256: 94981cbe6339a1eb75b1140d33be98403787193feb893f6ae4738516e435a4d1
    role: context
  - path: research/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium-deep-research-falcon.md
    sha256: 7c393531bf799b1840aaf7d14879008f9e5ce9c9467853245c831f7aa8cf1f2f
    role: context
  - path: research/traits/metabolism/dissimilatory_sulfate_reduction-deep-research-falcon.md
    sha256: 512b1f20ded4b982bc68f5d3f9b071eaa1217b98573b9439b24edb55d80ef24c
    role: context
  - path: research/traits/metabolism/electron_transfer-deep-research-falcon.md
    sha256: 796bd8d89fcdf7933dccf1d1beeb55c811e39ebaaedd2282629413f3ed159aa4
    role: context
  - path: research/traits/metabolism/manganese_oxidation-deep-research-falcon.md
    sha256: c4546861f931cb10bf1d842dedd8327790079c8b5c93d22f12d6d0553ec48a76
    role: context
  - path: research/traits/metabolism/methanogenesis-deep-research-falcon.md
    sha256: ffa0ee4cf8003190b8acf904e17f12b1b5a1ca2b59e6353b4fc90c0049aff69e
    role: context
  - path: research/traits/metabolism/oxidative_phosphorylation-deep-research-falcon.md
    sha256: eb40a54df2883eb826cf256de7386125a7c02915ba54cd0641bad3e1c7c6f926
    role: context
  - path: research/traits/metabolism/phototrophy-deep-research-falcon.md
    sha256: dbe835193f5e1ad658c3fe8eed13835f68361eefa7e9c58a59c31dc48a55fc1f
    role: context
  - path: research/traits/metabolism/respiration-deep-research-falcon.md
    sha256: d7e48eecdfc2ed624424f1218c566f1c74921789aa13cf540372678d7ddcf57f
    role: context
  - path: research/traits/metabolism/starch_degradation-deep-research-falcon.md
    sha256: 70705c733a038b6e150573486f7fbbed05182f5b6fc256100aadf890a7160ef5
    role: context
  - path: research/traits/metabolism/sulfur_oxidation-deep-research-falcon.md
    sha256: 7137eedd3be3f83a0d47cf3f271e962531a02622897a2658a0cc8594292d82fa
    role: context
  - path: research/traits/metabolism/syntrophy-deep-research-falcon.md
    sha256: 001464829806e8abe1925b9bcfbbc87e94c38a9f0b829731dcbd314ee54e11c2
    role: context
  - path: research/traits/physiology/bacterial_flagellar_filament_internalization-allocation.json
    sha256: a23cee3e54a2075352cdbf4032a972803044d664889cbcd62689d55762103a02
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/chemoautotrophic-deep-research-falcon.md
    sha256: 489edfefd0069222736c8ba2e133aa3f55c646d974c3dd80a699ca64c598d3bf
    role: context
  - path: research/traits/physiology/chemolithoautotrophic-deep-research-falcon.md
    sha256: c321cacc92686e0252b3fc04237f7311bab5ec5b3cac60e3dbc9021b173e1385
    role: context
  - path: research/traits/physiology/chemoorganoheterotrophic-deep-research-falcon.md
    sha256: 199ee4c9ac7b6daaf3d1d1febdc1305eab59a2a45c5db4d81345bd07de078db9
    role: context
  - path: research/traits/physiology/lithotrophic-deep-research-falcon.md
    sha256: 55264a779fc1e9badbf78a7e8761af55814b0f30b257a42faa186ae8e47a1af6
    role: context
  - path: research/traits/physiology/methanotrophic-deep-research-falcon.md
    sha256: c8700e7c1479fed61a2110f880612c96cbdfb251de793f9a3262eaf490a10953
    role: context
  - path: research/traits/physiology/photoheterotrophic-deep-research-falcon.md
    sha256: 50952fdef6b1c63e9694827e080f18edc59f9d26e484ad245e50d7d3aa809446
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
  - path: scripts/connect_final_metabolism_graphs_183.py
    sha256: db95ba7d496fa7d8ea0ce0841738be02d59298c9d30c543d8aa2f367af7a1492
    role: context
  - path: scripts/connect_metabolism_two_component_graphs_183.py
    sha256: bd63272e122ce687a415f4790f1a8041065de9e91fa07430011947331b5decd4
    role: context
  - path: scripts/connect_phototrophy_graphs_183.py
    sha256: afdea1c107faa1d90b7f91adef4084cda801b8b60d139067e3796ab7b92c1fdc
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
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
targets:
- kind: maintained
  path: data/traits/metabolism/disproportionation.yaml
  target_id: METPO:1000806
  label: Disproportionation
  ownership_note: Assess paired oxidized and reduced products in anaerobic disproportionation
    separately from oxygen-dependent sulfur oxygenase reductase chemistry.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000806
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The evidence does not warrant a single universal anaerobic enzyme, a mandatory
      cellular contact step or a claim of complete stoichiometry.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000806
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000806
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000806
  command: uv run --offline python .temp/causal-20261210/inspect_redox_final_v1.py
    redox v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. The elemental
    sulfur mapping now resolves to CHEBI:33403. All other mappings, unrelated protein
    uses and the ontology lock were preserved.
  target_ids:
  - METPO:1000806
  command: uv run --offline python .temp/causal-20261210/verify_redox_products_v1.py
    redox v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 9 retained files and 37 excerpt occurrences for
    this record.
  target_ids:
  - METPO:1000806
  command: uv run --offline python .temp/causal-20261210/verify_redox_partners_sources_v1.py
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
  - METPO:1000806
  command: uv run --offline python .temp/causal-20261210/check_redox_candidates_v1.py
    redox check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P29082.
  target_ids:
  - METPO:1000806
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/splitred-canary-v2 --out .temp/causal-20261210/splitred-canary-uniprot-v2.tsv
    --accession P29082
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 24 unresolved, 5 absent from abstracts, 8 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1000806
  command: just verify-snippets --record .temp/causal-20261210/splitred-record-draft-v2.yaml
    --out .temp/causal-20261210/splitred2-live-snippets.tsv --delay 7
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: passed
  required: false
  summary: 32 verified in abstracts, 5 absent from abstracts. The isolate descriptions,
    sulfite studies and nonenzymatic controls support distinct parts of the graph.
    The articles on the two tetrathionate reactions address the chemical comparison.
  target_ids:
  - METPO:1000806
  command: just verify-snippets --record .temp/causal-20261210/splitred-record-draft-v2.yaml
    --out .temp/causal-20261210/splitred2-live-snippets-v2.tsv --delay 17
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/aem.64.1.119-125.1998
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, products
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: Strain SB164P1 yielded hydrogen sulfide and sulfate from elemental sulfur.
    The authors also describe growth on thiosulfate and sulfite.
  snapshot_sha256: 99260e763269c5d9586ca2da3191ebe9d1adf573e0971560b4c850713f219e7a
- evidence_id: source-2
  kind: database
  reference: source:uniprot:p29082-json
  locator: https://rest.uniprot.org/uniprotkb/P29082.json — Identity
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: context_only
  summary: Reviewed entry version 103, sequence version 3, gives the 309-residue product
    of sor from Acidianus ambivalens.
  snapshot_sha256: ec4ed0668f6b766424c5711157df84176d53aa42c18f6b5ebfd96d093d3ab10b
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1126/science.1120306
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, organism
    and activity
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: The archaeal enzyme catalyzes oxygen-dependent sulfur disproportionation.
    Structural work describes a hollow assembly with twenty-four subunits.
  snapshot_sha256: 893153cf8c06cc44af79b4338d95657ad65dedbaa88f51054ed17adf44894af4
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1023/a:1024255830925
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, intermediate
    and oxidative branch
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: The authors report sulfite as an intermediate and distinguish direct oxidation
    to sulfate from a route involving APS reductase and ATP sulfurylase.
  snapshot_sha256: ba69c45834c33e1ce14dda147fbe74fcf98861ca9b68d318eee8ea08891d866b
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/jb.171.3.1638-1643.1989
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — PubMed abstract,
    first two sentences
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: The purified enzyme produced sulfite and hydrogen sulfide from sulfur in
    the presence of oxygen. The authors also detected thiosulfate.
  snapshot_sha256: f2f1a6da685577715a14cc7cf327f92811604c3017d614586e13d08e433294f0
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/msystems.00954-22
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9948710.1/PMC9948710.1.xml
    — Introduction and Results, Figures 3 and 4
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: The authors distinguish one substrate serving as both donor and acceptor
    from oxidation or reduction alone. In strains ST-27 and ST-29, elemental sulfur
    gave sulfate and dissolved sulfide in the absence of ferrihydrite. The strains
    only grew on sulfur in its presence. The same dependence did not hold on thiosulfate.
  snapshot_sha256: ed96a535af7ccbb0eb492b7380a5504492fb4e41a2b0d2426185e0074fff5f2c
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.4056/sigs.3777412
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain
    and metabolic specialization
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: The paper identifies SB164P1 as DSM 10523. It describes elemental sulfur
    as both an electron donor and an acceptor and includes thiosulfate and sulfite
    among growth substrates.
  snapshot_sha256: b82ca5453c928498f310dfd338a4e28a232670e58a96d0b708ce392d6755e83f
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1111/j.1462-2920.2012.02820.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, enzyme
    identification
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: The authors identified TsdA as the enzyme that produces tetrathionate from
    thiosulfate. The recombinant protein was a diheme cytochrome.
  snapshot_sha256: 44d63b603bce11c4eb60f7cfd53f162bdd07ccaae69aca975910f986f803efb7
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1997.00678.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, substrate
    and products
  accessed_at: '2026-12-18T05:49:14.673081Z'
  support: supports
  summary: The authors measured the conversion of tetrathionate to thiosulfate, sulfur
    and sulfate. They detected insoluble sulfur by scattering.
  snapshot_sha256: 47b64c1e520ed60ef44b217b2aa1073e59ca94b0ea5b763514f275276ca1bb33
assessments:
- assessment_id: definition
  area: identity
  topic: Simultaneous oxidation and reduction
  outcome: supported
  summary: The isolate produced hydrogen sulfide and sulfate from elemental sulfur.
    The original and later names of the organism refer to strain SB164P1. The chemical
    mapping identifies the elemental substance instead of a sulfur atom.
  target_ids:
  - METPO:1000806
  evidence_ids:
  - source-1
  - source-7
- assessment_id: growth
  area: graph
  topic: A chemical endpoint can precede growth
  outcome: supported
  summary: The Desulfocapsa comparison and the two additional isolates distinguish
    production of sulfate and sulfide from a detectable rise in biomass. Sulfide scavenging
    affected growth differently on elemental sulfur and thiosulfate.
  target_ids:
  - METPO:1000806
  evidence_ids:
  - source-1
  - source-6
- assessment_id: intermediate
  area: graph
  topic: What the extract resolves
  outcome: supported
  summary: The authors detected sulfite as an intermediate, proposed an entry step
    on thiosulfate and described two oxidative routes. They did not identify the first
    step on elemental sulfur. The role of dissimilatory sulfite reductase remained
    open.
  target_ids:
  - METPO:1000806
  evidence_ids:
  - source-4
- assessment_id: enzyme
  area: grounding
  topic: An oxygen-dependent activity in an archaeon
  outcome: supported
  summary: P29082 links both organism names to Acidianus ambivalens. The structure
    identifies the multimer. The purification study connects oxygen and sulfur to
    both sulfite and hydrogen sulfide. Controls implicate a secondary chemical reaction
    in most of the thiosulfate formation.
  target_ids:
  - METPO:1000806
  evidence_ids:
  - source-2
  - source-3
  - source-5
- assessment_id: tetrathionate
  area: graph
  topic: Separate enzyme reactions
  outcome: supported
  summary: The Allochromatium study identifies a cytochrome that forms tetrathionate.
    A hydrolase from another organism converted tetrathionate to thiosulfate, sulfur
    and sulfate. These results do not establish that one cell performed both reactions.
  target_ids:
  - METPO:1000806
  evidence_ids:
  - source-8
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 37 excerpt occurrences matched the retained sources. The manifest covers
    9 files, with 8 locally imported with publication pending, 1 awaiting receipt
    verification. Each record has its own event history and a linked source revision.
    The check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000806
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
findings: []
actions: []
links:
- research/disproportionation-causal-sources-2026-12-18.json
- research/disproportionation-causal-research-2026-12-18.md
- history/records/disproportionation/2026-12-18T055305Z-codex-886f2e.yaml
limitations:
- Thiosulfate reductase is a proposed entry enzyme in the Desulfocapsa example. The
  entry reaction on elemental sulfur and the partition between sulfite oxidation routes
  remain open.
- Product measurements from a purified archaeal enzyme do not identify an anaerobic
  bacterial growth mechanism. The SOR 24-mer is separate from its catalytic activity.
- The TsdA and hydrolase studies used different organisms. Their results do not establish
  a complete pathway or a growth phenotype in either organism.
tags:
- microbiology
- microbial-metabolism
- disproportionation
- primary-evidence
```
