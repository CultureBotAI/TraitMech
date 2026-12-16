# Transient swimming acceleration in Azospirillum brasilense Sp7

- Review: 20261216T171945Z-chemokinesis-sp7-swimming-speed
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T12:11:31Z
- Finished UTC: 2026-12-16T17:19:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The Sp7 evidence links CheY1 to the sign of the swimming speed response after an aeration change. The graph separates this component from changes in direction, cell contacts and models in other bacteria.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4b6989afabafda56ce53836b20e1bedfd2dda215.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000586 | data/traits/physiology/chemokinesis.yaml | maintained | chemokinesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000586 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000586 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000586 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000586 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000586 | The paired check verified 35 native files, one publisher text extraction and 26 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000586 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000586 | The live reference check passed for UniProtKB:Q8VL09. |
| live-abstract-attempt-1 | failed | False | traitmech:000586 | 6 absent from abstracts, 2 unresolved, 6 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000586 | 8 absent from abstracts, 1 unresolved, 5 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000586 | 2 unresolved, 7 absent from abstracts, 5 verified in abstracts. Each attempt encountered at least one HTTP 503 response. Taken together the attempts returned a result for every passage. Six matched the abstracts. The remaining eight were checked against article text, including two in the saved publisher extraction. |

## Scientific And Domain Assessments

### A speed-based definition

identity: supported. Targets: traitmech:000586.

The defining observation is speed modulation. Directional changes can accompany it, and neither net migration nor a change in clumping alone establishes this readout.

### The wild-type increase in speed

graph: supported. Targets: traitmech:000586.

Individual speed measurements, opposite responses in signaling mutants and restoration by a wild-type allele support a role for CheY1. Two spans of the publisher extraction were checked in the context of the Results.

### A sequence-specific identification

grounding: supported. Targets: traitmech:000586.

The exact 121-residue match, strain aliases and cluster context identify Q8VL09 as a CheY1 example. The kinase and methylesterase were assessed separately. The evidence does not assign this effect to every paralog.

### A natural strain and a laboratory comparison

evidence: supported. Targets: traitmech:000586.

The strain catalogue traces Sp7 to grass roots. The species identifier is distinct from the collection numbers. The independent YM4 observation remains qualified by the laboratory background.

### Where the molecular evidence ends

graph: supported. Targets: traitmech:000586.

Complementation supports the importance of the phosphorylation site. The assay does not demonstrate a molecular relay to a motor. A separate proposed metabolic explanation remains a hypothesis.

### Source coverage and record history

provenance: supported. Targets: traitmech:000586.

Twelve excerpts matched original files or indexed abstracts. Two new passages matched saved text from the publisher PDF. The manifest covers 19 files, with 4 awaiting receipt verification, 15 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/JB.00310-12; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Mutant analysis | supports | The authors link Che1 to a change in swimming velocity using mutants affecting several che genes. They connect this speed change to short-lived contact between cells. |
| source-2 | source:web:ckin-che1-2012-publisher-pdf-extraction; https://journals.asm.org/doi/pdf/10.1128/jb.00310-12 — Table 1 and gas-switch methods, lines 168–179 and 208–215 | supports | Sp7 is the parental strain. AB101 and AB102 carry disruptions of cheA1 and cheY1 respectively. The comparison is temporal. |
| source-3 | source:uniprot:Q8VL11-json; https://rest.uniprot.org/uniprotkb/Q8VL11.json — Protein identity | context_only | Q8VL11 matches the 1,129-residue archived CheA product. This is a separate member of the cluster from CheY. |
| source-4 | source:uniprot:Q8VL08-json; https://rest.uniprot.org/uniprotkb/Q8VL08.json — Protein identity | context_only | Q8VL08 matches the 394-residue archived CheB product. This is a separate member of the cluster from CheY. |
| source-5 | source:ncbi:nuccore-AF450326-gb; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Source and publication | context_only | ATCC 29145 is identified as Sp7. The cluster links to the original 2002 report. |
| source-6 | doi:10.3389/fmicb.2021.664826; https://pmc-oa-opendata.s3.amazonaws.com/PMC8100600.1/PMC8100600.1.xml — Introduction and Figure 1 caption | supports | CheY1 and CheA1 belong to the same cluster. CheY4 belongs to Che4. The other two discussed regulators are elsewhere. The authors cite prior work on speed and reversal responses. |
| source-7 | source:uniprot:Q8VL09-json; https://rest.uniprot.org/uniprotkb/Q8VL09.json — Entry audit | context_only | The predicted product at SIM66_13410 is unreviewed, version 97 and sequence version 1, in proteome UP001277471. |
| source-8 | doi:10.1111/j.1574-6968.2002.tb11061.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Original abstract and GenBank reference | supports | The authors describe five coding regions identified in a complementation study. The PMID matches the reference on AF450326.1. |
| source-9 | source:uniprot:Azospirillum-AF450326-CheYA1-json; https://rest.uniprot.org/uniprotkb/search — Search results | context_only | CheA, CheB and CheR entries match their deposited products exactly. CheB has a reviewed entry. This particular query did not return a CheY record. |
| source-10 | doi:10.1128/JB.00189-17; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract | supports | The authors distinguish the membrane and soluble forms of CheA1. They discuss Che1 control of transient increases in swimming speed and separate effects on cell length. |
| source-11 | source:dsmz:DSM-1690-catalogue-html; https://www.dsmz.de/collection/catalogue/details/culture/DSM-1690 — Catalogue, type strain and accession fields | context_only | The Sp 7 designation, DSM 1690 and ATCC 29145 identify the same Azospirillum brasilense type strain. |
| source-12 | doi:10.1038/s41396-021-01024-7; https://stockerlab.ethz.ch/wp-content/uploads/2022/03/141.-Cherry-Gao_Coral-Muscus.pdf — Discussion, page 3677 | context_only | The authors specify that the proposed explanation remains to be tested. |
| source-13 | doi:10.1038/ismej.2013.210; https://stockerlab.ethz.ch/wp-content/uploads/2015/03/49.-Garren_etal_ISME_2014.pdf — Discussion, page 1005 | supports | The authors distinguish a concentration-dependent speed response from bias in swimming direction. |
| source-14 | source:uniprot:proteomes-192-json; https://rest.uniprot.org/proteomes/search — Proteome type and strain | context_only | UP001277471 is the sole designated reference among the 28 records returned. Its 6410 proteins correspond to ATCC 29145, assembly GCA_033842335.1. |
| source-15 | doi:10.1128/JB.00020-16; https://www.ebi.ac.uk/europepmc/webservices/rest/search — MED abstract | supports | The authors distinguish the Che1 contribution to speed from Che4 control of reversal probability. They describe functional coordination and enhanced tracking of an oxygen gradient. |
| source-16 | doi:10.1073/pnas.1602307113; https://stockerlab.ethz.ch/wp-content/uploads/2017/05/89._Son_atall.pdf — SI Text page 3 of 9, right column | supports | The authors report a rise in mean swimming speed following a spatially uniform change. The separate numerical comparisons explicitly describe simulated perturbations. |
| source-17 | source:uniprot:UP001277471-protein-fasta; https://rest.uniprot.org/uniprotkb/stream — Response regulator | context_only | The 121 residues of AAL47023.1 match a single entry, Q8VL09 at SIM66_13410. CheW also matches exactly at SIM66_13405. |
| source-18 | source:uniprot:taxonomy-192-json; https://rest.uniprot.org/taxonomy/192.json — Taxonomic identity | context_only | Taxon 192 represents Azospirillum brasilense at species level. Its parent is taxon 191. |
| source-19 | doi:10.7717/peerj.17126; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract | supports | The named laboratory background is distinct from an unmodified natural exemplar. |

## Limits And Additional Notes

- The experiment supports a role for CheY1 in the wild-type acceleration. Signaling mutants can still change speed. The molecular connection between CheY1 and flagellar propulsion remains open.
- Two passages in the 2012 Results were verified against intact spans of a publisher PDF text extraction. Direct publisher requests failed and the PMC response was a challenge page. The extraction does not support independent measurements of the figure panels.
- The CheY1 assignment combines the experimental cluster, the type strain and a complete sequence match. The UniProt entry is predicted. The comparison does not establish that other related response regulators have the same function.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T171945Z-chemokinesis-sp7-swimming-speed
kind: record
repository: culturebotai/TraitMech
title: Transient swimming acceleration in Azospirillum brasilense Sp7
started_at: '2026-12-16T12:11:31Z'
finished_at: '2026-12-16T17:19:45Z'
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
summary: The Sp7 evidence links CheY1 to the sign of the swimming speed response after
  an aeration change. The graph separates this component from changes in direction,
  cell contacts and models in other bacteria.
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
    role: target
  - path: data/traits/physiology/gravitaxis.yaml
    sha256: 836349c900d024f21fd32144851f9c2434cc2cd3898fedb8de858bb8efd69349
    role: context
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
  - path: history/records/chemokinesis/2026-12-16T162404Z-codex-369cac.yaml
    sha256: 72b1b96a33d5f6ff5cf79c9fe15450965cfa698e19110abf70eb851743e68bec
    role: context
  - path: history/records/coenobium_formation/2026-10-07T015950Z-codex-37e330.yaml
    sha256: e7471a71e5a8fad9071620e61fd37e7b89838b236234da1db1be86203d855cc9
    role: context
  - path: history/records/gravitaxis/2026-10-04T022236Z-codex-1a0ec7.yaml
    sha256: f0650b3b7dbb9416f0e0e61b32091b3014fef834210d7db74bc662ead23267fb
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
  - path: pages/traits/physiology/chemokinesis.html
    sha256: 7528ddaded8cb68c513da92825167d45ce11520570bab7ffa1850d228cccbb29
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
  - path: research/chemokinesis-causal-research-2026-12-16.md
    sha256: 13f61fe7b4544a4bf6f195c9e644244930ade419271022d6af108a05edd5bf9e
    role: context
  - path: research/chemokinesis-causal-sources-2026-12-16.json
    sha256: 37e62c905aff9645132d43d8a31bc74bda752439fa493482708404707f1bbb0b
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
  path: data/traits/physiology/chemokinesis.yaml
  target_id: traitmech:000586
  label: chemokinesis
  ownership_note: Test transient changes in swimming speed separately from turning,
    clumping and taxis. Verify the identity of the signaling protein in the experimental
    taxon.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000586
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Direct biochemical coupling to the motor, the sufficiency of CheY1 and
      transfer to other species have not been established.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000586
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000586
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000586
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
  - traitmech:000586
  command: uv run --offline python .temp/causal-20261210/verify_responses_products_v1.py
    responses v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 35 native files, one publisher text extraction
    and 26 excerpt occurrences across the two records.
  target_ids:
  - traitmech:000586
  command: uv run --offline python .temp/causal-20261210/verify_responses_flagellar_sources_v1.py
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
  - traitmech:000586
  command: uv run --offline python .temp/causal-20261210/check_responses_candidates_v1.py
    responses check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q8VL09.
  target_ids:
  - traitmech:000586
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/ckin-canary --out .temp/causal-20261210/ckin-canary-uniprot.tsv
    --accession Q8VL09
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 6 absent from abstracts, 2 unresolved, 6 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000586
  command: just verify-snippets --record .temp/causal-20261210/ckin-record-draft.yaml
    --out .temp/causal-20261210/ckin-live-snippets.tsv --delay 40
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 8 absent from abstracts, 1 unresolved, 5 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000586
  command: just verify-snippets --record .temp/causal-20261210/ckin-record-draft.yaml
    --out .temp/causal-20261210/ckin-live-snippets-v2.tsv --delay 60
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 2 unresolved, 7 absent from abstracts, 5 verified in abstracts. Each attempt
    encountered at least one HTTP 503 response. Taken together the attempts returned
    a result for every passage. Six matched the abstracts. The remaining eight were
    checked against article text, including two in the saved publisher extraction.
  target_ids:
  - traitmech:000586
  command: just verify-snippets --record .temp/causal-20261210/ckin-record-draft.yaml
    --out .temp/causal-20261210/ckin-live-snippets-v3.tsv --delay 75
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/JB.00310-12
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Mutant analysis
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: The authors link Che1 to a change in swimming velocity using mutants affecting
    several che genes. They connect this speed change to short-lived contact between
    cells.
  snapshot_sha256: 9a8ab40c2c408cecda014f09efaf84c2f685168737332d4d708fe5d4a7132aff
- evidence_id: source-2
  kind: primary_source
  reference: source:web:ckin-che1-2012-publisher-pdf-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/jb.00310-12 — Table 1 and gas-switch
    methods, lines 168–179 and 208–215
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: Sp7 is the parental strain. AB101 and AB102 carry disruptions of cheA1
    and cheY1 respectively. The comparison is temporal.
  snapshot_sha256: 80600b56d188b6a042718edb49aee189545c91326d0be51481f49b6230b120d0
- evidence_id: source-3
  kind: database
  reference: source:uniprot:Q8VL11-json
  locator: https://rest.uniprot.org/uniprotkb/Q8VL11.json — Protein identity
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: Q8VL11 matches the 1,129-residue archived CheA product. This is a separate
    member of the cluster from CheY.
  snapshot_sha256: 4cd3abeea0fac592743b36ddb7c0c7f0e14e4611e820a7ad7b7b423db19decb5
- evidence_id: source-4
  kind: database
  reference: source:uniprot:Q8VL08-json
  locator: https://rest.uniprot.org/uniprotkb/Q8VL08.json — Protein identity
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: Q8VL08 matches the 394-residue archived CheB product. This is a separate
    member of the cluster from CheY.
  snapshot_sha256: 08eee931b128860ef4a0e6b69e35924911e1ea3954270ebb66d421e61b1bcb14
- evidence_id: source-5
  kind: database
  reference: source:ncbi:nuccore-AF450326-gb
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Source and
    publication
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: ATCC 29145 is identified as Sp7. The cluster links to the original 2002
    report.
  snapshot_sha256: a8f7b322d07180e374f02cc4ba94107126d8a9a8a38c4833a4079cfea78af09e
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.3389/fmicb.2021.664826
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8100600.1/PMC8100600.1.xml
    — Introduction and Figure 1 caption
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: CheY1 and CheA1 belong to the same cluster. CheY4 belongs to Che4. The
    other two discussed regulators are elsewhere. The authors cite prior work on speed
    and reversal responses.
  snapshot_sha256: 5d1a6acc7b3ee5324288af2fbce8790077b67a4ad5433324cbc3c265514a7fb4
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q8VL09-json
  locator: https://rest.uniprot.org/uniprotkb/Q8VL09.json — Entry audit
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: The predicted product at SIM66_13410 is unreviewed, version 97 and sequence
    version 1, in proteome UP001277471.
  snapshot_sha256: 662540f49ca8bf5a7cdb5929f3000e45fbd154e69dcbe87af599dcee9c3c477b
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1111/j.1574-6968.2002.tb11061.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Original abstract
    and GenBank reference
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: The authors describe five coding regions identified in a complementation
    study. The PMID matches the reference on AF450326.1.
  snapshot_sha256: aca3a1e7b27587ccae4ff0942058d1b44357d716ff5839d13f9933b02b57fc4b
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Azospirillum-AF450326-CheYA1-json
  locator: https://rest.uniprot.org/uniprotkb/search — Search results
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: CheA, CheB and CheR entries match their deposited products exactly. CheB
    has a reviewed entry. This particular query did not return a CheY record.
  snapshot_sha256: 3a15519f680547853c1a4a570d122f2e543d61f272690930a39142dfe27d43b6
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1128/JB.00189-17
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: The authors distinguish the membrane and soluble forms of CheA1. They discuss
    Che1 control of transient increases in swimming speed and separate effects on
    cell length.
  snapshot_sha256: 4364fb776ed638732bf1cdba965fbb543be1a1f0a899efec5d5c1dec71520ec8
- evidence_id: source-11
  kind: database
  reference: source:dsmz:DSM-1690-catalogue-html
  locator: https://www.dsmz.de/collection/catalogue/details/culture/DSM-1690 — Catalogue,
    type strain and accession fields
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: The Sp 7 designation, DSM 1690 and ATCC 29145 identify the same Azospirillum
    brasilense type strain.
  snapshot_sha256: 1899ac9ec9c043e44a934a8b4837c0cd71d73fcd787088789fac0ce6d6e70a6a
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1038/s41396-021-01024-7
  locator: https://stockerlab.ethz.ch/wp-content/uploads/2022/03/141.-Cherry-Gao_Coral-Muscus.pdf
    — Discussion, page 3677
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: The authors specify that the proposed explanation remains to be tested.
  snapshot_sha256: 6f2df8abf4249e0a2b24c7925f159f2dd79d5b53c15a713b171f458cd523e17b
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1038/ismej.2013.210
  locator: https://stockerlab.ethz.ch/wp-content/uploads/2015/03/49.-Garren_etal_ISME_2014.pdf
    — Discussion, page 1005
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: The authors distinguish a concentration-dependent speed response from bias
    in swimming direction.
  snapshot_sha256: 8136439bfd4666ecd72a6e4201dd8937f8ba2403ed3653e32567d29aa7c7dea3
- evidence_id: source-14
  kind: database
  reference: source:uniprot:proteomes-192-json
  locator: https://rest.uniprot.org/proteomes/search — Proteome type and strain
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: UP001277471 is the sole designated reference among the 28 records returned.
    Its 6410 proteins correspond to ATCC 29145, assembly GCA_033842335.1.
  snapshot_sha256: bf49a8ed28818c522d90c6ec74a5c80157f5ceae953937054c6024b0e1066659
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1128/JB.00020-16
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — MED abstract
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: The authors distinguish the Che1 contribution to speed from Che4 control
    of reversal probability. They describe functional coordination and enhanced tracking
    of an oxygen gradient.
  snapshot_sha256: 2b3b5d08aecd155c17038bdfff801407cc6e8350c71bd799b47a323a7a3ca863
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1073/pnas.1602307113
  locator: https://stockerlab.ethz.ch/wp-content/uploads/2017/05/89._Son_atall.pdf
    — SI Text page 3 of 9, right column
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: The authors report a rise in mean swimming speed following a spatially
    uniform change. The separate numerical comparisons explicitly describe simulated
    perturbations.
  snapshot_sha256: fdeda0426e9bf909f8e63044dfe08b9b91e9e8e755a2df3f3dddf0a2af9d941d
- evidence_id: source-17
  kind: database
  reference: source:uniprot:UP001277471-protein-fasta
  locator: https://rest.uniprot.org/uniprotkb/stream — Response regulator
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: The 121 residues of AAL47023.1 match a single entry, Q8VL09 at SIM66_13410.
    CheW also matches exactly at SIM66_13405.
  snapshot_sha256: 021f8b2f9d1578e6c7360af22b261af3aa33d208f54c07f16fd7956ddf2b62ac
- evidence_id: source-18
  kind: database
  reference: source:uniprot:taxonomy-192-json
  locator: https://rest.uniprot.org/taxonomy/192.json — Taxonomic identity
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: context_only
  summary: Taxon 192 represents Azospirillum brasilense at species level. Its parent
    is taxon 191.
  snapshot_sha256: 4ae89d2d600502172ee9ede912a0e747a3aeeb19ac5314e48eb683610c8ae63a
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.7717/peerj.17126
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract
  accessed_at: '2026-12-16T16:19:14.572733Z'
  support: supports
  summary: The named laboratory background is distinct from an unmodified natural
    exemplar.
  snapshot_sha256: e7fcfa648b9d32aa11538c9590321af91b8277d3e195460793f50c09c9d812d9
assessments:
- assessment_id: identity
  area: identity
  topic: A speed-based definition
  outcome: supported
  summary: The defining observation is speed modulation. Directional changes can accompany
    it, and neither net migration nor a change in clumping alone establishes this
    readout.
  target_ids:
  - traitmech:000586
  evidence_ids:
  - source-13
  - source-16
  - source-15
- assessment_id: response
  area: graph
  topic: The wild-type increase in speed
  outcome: supported
  summary: Individual speed measurements, opposite responses in signaling mutants
    and restoration by a wild-type allele support a role for CheY1. Two spans of the
    publisher extraction were checked in the context of the Results.
  target_ids:
  - traitmech:000586
  evidence_ids:
  - source-1
  - source-2
  - source-10
  - source-15
- assessment_id: regulator
  area: grounding
  topic: A sequence-specific identification
  outcome: supported
  summary: The exact 121-residue match, strain aliases and cluster context identify
    Q8VL09 as a CheY1 example. The kinase and methylesterase were assessed separately.
    The evidence does not assign this effect to every paralog.
  target_ids:
  - traitmech:000586
  evidence_ids:
  - source-7
  - source-5
  - source-6
  - source-8
  - source-9
  - source-14
  - source-17
  - source-3
  - source-4
- assessment_id: strain
  area: evidence
  topic: A natural strain and a laboratory comparison
  outcome: supported
  summary: The strain catalogue traces Sp7 to grass roots. The species identifier
    is distinct from the collection numbers. The independent YM4 observation remains
    qualified by the laboratory background.
  target_ids:
  - traitmech:000586
  evidence_ids:
  - source-18
  - source-11
  - source-2
  - source-19
  - source-16
- assessment_id: limits
  area: graph
  topic: Where the molecular evidence ends
  outcome: supported
  summary: Complementation supports the importance of the phosphorylation site. The
    assay does not demonstrate a molecular relay to a motor. A separate proposed metabolic
    explanation remains a hypothesis.
  target_ids:
  - traitmech:000586
  evidence_ids:
  - source-2
  - source-12
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Twelve excerpts matched original files or indexed abstracts. Two new passages
    matched saved text from the publisher PDF. The manifest covers 19 files, with
    4 awaiting receipt verification, 15 locally imported with publication pending.
    Each record has its own event history and a linked source revision. The check
    compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000586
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
  - source-18
  - source-19
findings: []
actions: []
links:
- research/chemokinesis-causal-sources-2026-12-16.json
- research/chemokinesis-causal-research-2026-12-16.md
- history/records/chemokinesis/2026-12-16T162404Z-codex-369cac.yaml
limitations:
- The experiment supports a role for CheY1 in the wild-type acceleration. Signaling
  mutants can still change speed. The molecular connection between CheY1 and flagellar
  propulsion remains open.
- Two passages in the 2012 Results were verified against intact spans of a publisher
  PDF text extraction. Direct publisher requests failed and the PMC response was a
  challenge page. The extraction does not support independent measurements of the
  figure panels.
- The CheY1 assignment combines the experimental cluster, the type strain and a complete
  sequence match. The UniProt entry is predicted. The comparison does not establish
  that other related response regulators have the same function.
tags:
- microbiology
- flagellar-function
- chemokinesis
- primary-evidence
```
