# Glycerol production and colony growth during glucose stress

- Review: 20261216T171940Z-osmotic-tolerance-yeast-glycerol
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T11:48:41Z
- Finished UTC: 2026-12-16T17:19:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph joins the regulation of Gpd1 and glycerol production to an independent measurement of colony growth under glucose stress. The bacterial comparator and the yeast strain example are reported separately.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4b6989afabafda56ce53836b20e1bedfd2dda215.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1007073 | data/traits/other/osmotic_tolerance.yaml | maintained | osmotic tolerance |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1007073 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1007073 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1007073 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1007073 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1007073 | The paired check verified 23 native files, one strain-context extraction and 23 excerpt occurrences across the two records. |
| candidate-science | passed | True | METPO:1007073 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1007073 | The live reference check passed for UniProtKB:Q00055. |
| live-abstract-attempt-1 | failed | False | METPO:1007073 | 4 absent from abstracts, 5 verified in abstracts, 3 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | passed | False | METPO:1007073 | 4 absent from abstracts, 8 verified in abstracts. The initial lookup of Lee et al. returned HTTP 503. The retry resolved all four articles, matching eight excerpts in abstracts. Four occurrences matched the full articles, including the bacterial passage cited twice. |

## Scientific And Domain Assessments

### Nonionic osmotic stress

identity: supported. Targets: METPO:1007073.

The glucose study measures growth under sustained exposure. A separate bacterial spot assay compares sorbitol with ionic stress. Both support the scope of the definition.

### Regulation and metabolic function

graph: supported. Targets: METPO:1007073.

The deletion and regulatory experiments connect Gpd1 to glycerol synthesis and to osmotic sensitivity. The graph distinguishes the enzyme from its activity and preserves additional stress responses.

### Colony formation under high glucose

graph: supported. Targets: METPO:1007073.

The matched comparison concerns colonies forming on glucose plates. Intracellular glycerol was measured separately under salt stress. Recovery after a short exposure answers a different question.

### Strains and assay endpoints

evidence: supported. Targets: METPO:1007073.

NCYC 87 is a separate strain from BY4741. Its tabulated inhibitory endpoint and the discrepancy in assay duration are explicit. The bacterial assay used 110spc4, a derivative of USDA 110.

### The S288c reference

grounding: supported. Targets: METPO:1007073.

The protein example supplies the S288c identity and versions. The deletion study uses the matching systematic locus in a different laboratory background. The species example makes no claim about its exact protein sequence.

### Source coverage and record history

provenance: supported. Targets: METPO:1007073.

All 12 excerpt occurrences matched original files or indexed abstracts. The manifest covers 13 files, with 7 awaiting receipt verification, 6 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:pmc:PMC6333755-Data_Sheet_2-PDF; https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_2.PDF — Table S2, page 1 | supports | The glycerol measurement used a salt series. At 0.8 M salt, wild type and the gpd1 deletion differ. At zero salt their means are similar. At 1.4 M salt the mutant columns are blank, not measurements of zero. |
| source-2 | source:uniprot:Q00055-json; https://rest.uniprot.org/uniprotkb/Q00055.json — Identity | context_only | Q00055 maps GPD1 to YDL022W, the locus identified in the isogenic deletion comparison. The reference is S288c, taxon 559292, with 391 residues, entry 229 and sequence 4. |
| source-3 | doi:10.1128/mcb.14.6.4135-4144.1994; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Primary abstract | supports | Gpd1 contributes to glycerol production in Saccharomyces cerevisiae. The loss-of-function phenotype links low glycerol with osmotic sensitivity. |
| source-4 | source:pmc:PMC6333755-Data_Sheet_1-PDF; https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_1.PDF — Page 1 and Methods | supports | Table S1 states two weeks in its header. The main MIC methods give 28 days. Both describe YEPD at pH 4 and 25 degrees Celsius. The columns report inhibitory endpoints and corresponding medium water activities, not growth at the stated concentrations. |
| source-5 | doi:10.1128/mBio.00390-21; https://pmc-oa-opendata.s3.amazonaws.com/PMC8092242.1/PMC8092242.1.pdf — Figure 2, control and sorbitol panels | supports | Control growth was visible in all three columns. On sorbitol the wild type shows more growth than either mutant. The caption identifies 110spc4, 8404 and 9871 in that order. |
| source-6 | doi:10.1128/mBio.00390-21; https://pmc-oa-opendata.s3.amazonaws.com/PMC8092242.1/PMC8092242.1.xml — Results on trehalose and stress | supports | The authors distinguish the sorbitol challenge from ionic stresses. The control and two mutants were compared by spot growth. |
| source-7 | doi:10.3389/fmicb.2019.00924; https://pmc-oa-opendata.s3.amazonaws.com/PMC6515984.1/PMC6515984.1.xml — Abstract and Introduction | supports | The authors sequenced 110spc4 and identify USDA 110 as its parent. This explains the related strain names without treating them as interchangeable. |
| source-8 | source:ncyc:87-catalogue-html; https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-87 — Catalogue fields | context_only | NCYC 87 is a distillery yeast deposited through ATCC in May 1947. NCYC includes ATCC 9763 and CBS 2978 in its list of equivalent designations. |
| source-9 | doi:10.1128/MCB.00897-12; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Results summary | supports | Hyperosmotic shock promotes Gpd1 activation in association with dephosphorylation and greater glycerol production. The authors distinguish this response from nutrient-dependent regulation of Gpd2. |
| source-10 | doi:10.3389/fmicb.2018.03238; https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.pdf — Figure 6A, right panel | supports | The blue squares for the gpd1 deletion fall sharply at glucose concentrations where the wild type still makes colonies. The tps1 curve begins to drop earlier. The chronic readout is the fraction forming colonies at 28 days. Panel B concerns salt. |
| source-11 | doi:10.3389/fmicb.2018.03238; https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.xml — Yeast Strains | supports | The authors compare BY4741 to matched mutants, identifying the GPD1 locus as YDL022W and distinguishing the TPS1 control. |
| source-12 | source:uniprot-taxonomy:4932-json; https://rest.uniprot.org/taxonomy/4932.json — Native taxonomy4932 | context_only | Species identity is Saccharomyces cerevisiae. This is distinct from the S288c reference protein taxon559292 and from exact marked laboratory backgrounds. Species membership does not establish universal pexophagy under all conditions or natural prevalence. |
| source-13 | source:uniprot:taxonomy-559292-json; https://rest.uniprot.org/taxonomy/559292 — Authority and resolution | context_only | Active strain-level authority 559292 names S. cerevisiae S288c and lists BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory lineage identifier does not identify the exact genomic FLAG, inducible AGY714 derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate or lineage-wide phenotype is implied. |

## Limits And Additional Notes

- The glucose study measures colony formation and acute survival in separate experiments. Its measurements of intracellular glycerol used a salt series. The high-glucose data therefore support a contribution from the pathway without quantifying mediation by glycerol.
- The yeast strain survey and the GPD1 comparison use different backgrounds. The supplement and the main Methods give different durations for the survey. The reported MIC marks inhibition.
- The bacterial strain with a combined deletion does not identify the individual contribution of each trehalose-pathway gene. No yeast protein function is transferred to that bacterium.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T171940Z-osmotic-tolerance-yeast-glycerol
kind: record
repository: culturebotai/TraitMech
title: Glycerol production and colony growth during glucose stress
started_at: '2026-12-16T11:48:41Z'
finished_at: '2026-12-16T17:19:40Z'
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
summary: The graph joins the regulation of Gpd1 and glycerol production to an independent
  measurement of colony growth under glucose stress. The bacterial comparator and
  the yeast strain example are reported separately.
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
    role: target
  - path: data/traits/physiology/chemokinesis.yaml
    sha256: 2f4699c8c3d4f79baacf38f5725f48397fc46504b784437affd97daf5bb241cf
    role: context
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
  - path: history/records/osmotic_tolerance/2026-12-16T162358Z-codex-872311.yaml
    sha256: 4172f7739a271664e307775bcc0bffc178996b13ba95cda32f2f046b6ae243a6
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
  - path: pages/traits/other/osmotic_tolerance.html
    sha256: 256b644e748864ad98f6960b38ad1cc438c67d5d7bbcaba5347a7cf9ff251a58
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
  - path: research/osmotic_tolerance-causal-research-2026-12-16.md
    sha256: d5e5382a2dd66897b722f5fb6d7e33d6fc80342f180c1791fdbcb320e7447ed5
    role: context
  - path: research/osmotic_tolerance-causal-sources-2026-12-16.json
    sha256: 613132ac1c6901fbb5d97c3147a8a98768e1649998395a4691f8313057371aa7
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
  path: data/traits/other/osmotic_tolerance.yaml
  target_id: METPO:1007073
  label: osmotic tolerance
  ownership_note: Distinguish growth under nonionic osmotic pressure from a salt-specific
    effect or transient survival. Check primary evidence for the role of endogenous
    glycerol in yeast.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1007073
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Concentrations of glycerol on the high-glucose plates, the share of the
      effect mediated by glycerol and the individual gene contributions in the bacterial
      assay were not established.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007073
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1007073
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1007073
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
  - METPO:1007073
  command: uv run --offline python .temp/causal-20261210/verify_responses_products_v1.py
    responses v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 23 native files, one strain-context extraction
    and 23 excerpt occurrences across the two records.
  target_ids:
  - METPO:1007073
  command: uv run --offline python .temp/causal-20261210/verify_responses_adaptive_sources_v1.py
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
  - METPO:1007073
  command: uv run --offline python .temp/causal-20261210/check_responses_candidates_v1.py
    responses check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q00055.
  target_ids:
  - METPO:1007073
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/osmtol-canary-v2 --out .temp/causal-20261210/osmtol-canary-uniprot.tsv
    --accession Q00055
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 4 absent from abstracts, 5 verified in abstracts, 3 unresolved. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1007073
  command: just verify-snippets --record .temp/causal-20261210/osmtol-record-draft-v2.yaml
    --out .temp/causal-20261210/osmtol-live-snippets.tsv --delay 40
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: passed
  required: false
  summary: 4 absent from abstracts, 8 verified in abstracts. The initial lookup of
    Lee et al. returned HTTP 503. The retry resolved all four articles, matching eight
    excerpts in abstracts. Four occurrences matched the full articles, including the
    bacterial passage cited twice.
  target_ids:
  - METPO:1007073
  command: just verify-snippets --record .temp/causal-20261210/osmtol-record-draft-v2.yaml
    --out .temp/causal-20261210/osmtol-live-snippets-v2.tsv --delay 55
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:pmc:PMC6333755-Data_Sheet_2-PDF
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_2.PDF
    — Table S2, page 1
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: The glycerol measurement used a salt series. At 0.8 M salt, wild type and
    the gpd1 deletion differ. At zero salt their means are similar. At 1.4 M salt
    the mutant columns are blank, not measurements of zero.
  snapshot_sha256: f9d8f9efdcabaca738fc8858abdbbdd84a393cbe908ae245b898618a2e980bce
- evidence_id: source-2
  kind: database
  reference: source:uniprot:Q00055-json
  locator: https://rest.uniprot.org/uniprotkb/Q00055.json — Identity
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: context_only
  summary: Q00055 maps GPD1 to YDL022W, the locus identified in the isogenic deletion
    comparison. The reference is S288c, taxon 559292, with 391 residues, entry 229
    and sequence 4.
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/mcb.14.6.4135-4144.1994
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Primary abstract
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: Gpd1 contributes to glycerol production in Saccharomyces cerevisiae. The
    loss-of-function phenotype links low glycerol with osmotic sensitivity.
  snapshot_sha256: 746af3dae49282d4d3ecadfc28a1e0b287436d23388d07a5024eb677006c0d9f
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC6333755-Data_Sheet_1-PDF
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_1.PDF
    — Page 1 and Methods
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: Table S1 states two weeks in its header. The main MIC methods give 28 days.
    Both describe YEPD at pH 4 and 25 degrees Celsius. The columns report inhibitory
    endpoints and corresponding medium water activities, not growth at the stated
    concentrations.
  snapshot_sha256: b040d0e006d4a324556ee7421da57ecf71429a9bc7bc929de89f28921cd4acdd
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/mBio.00390-21
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8092242.1/PMC8092242.1.pdf
    — Figure 2, control and sorbitol panels
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: Control growth was visible in all three columns. On sorbitol the wild type
    shows more growth than either mutant. The caption identifies 110spc4, 8404 and
    9871 in that order.
  snapshot_sha256: 22805b6d5ea1e2629f324840d949508642fe39c060ae5a0e5ab197bf494e0236
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/mBio.00390-21
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8092242.1/PMC8092242.1.xml
    — Results on trehalose and stress
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: The authors distinguish the sorbitol challenge from ionic stresses. The
    control and two mutants were compared by spot growth.
  snapshot_sha256: aee2f8c4b7cfe0078e486489d31f83620de096561bb21c4821f4d96295d0a653
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.3389/fmicb.2019.00924
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6515984.1/PMC6515984.1.xml
    — Abstract and Introduction
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: The authors sequenced 110spc4 and identify USDA 110 as its parent. This
    explains the related strain names without treating them as interchangeable.
  snapshot_sha256: f9bdaef8d05ee276a49bb01458735250bbe3963533430d4b4b19228f8dc06143
- evidence_id: source-8
  kind: database
  reference: source:ncyc:87-catalogue-html
  locator: https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-87 — Catalogue
    fields
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: context_only
  summary: NCYC 87 is a distillery yeast deposited through ATCC in May 1947. NCYC
    includes ATCC 9763 and CBS 2978 in its list of equivalent designations.
  snapshot_sha256: ca6778a589f2d9a8813715cba3462415c62eb40496a880754429260b90ff2c38
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/MCB.00897-12
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Results summary
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: Hyperosmotic shock promotes Gpd1 activation in association with dephosphorylation
    and greater glycerol production. The authors distinguish this response from nutrient-dependent
    regulation of Gpd2.
  snapshot_sha256: b753975a8a91545a5e3d687ec8654b7a45dca518ba3cc2621cfe46334c909145
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.3389/fmicb.2018.03238
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.pdf
    — Figure 6A, right panel
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: The blue squares for the gpd1 deletion fall sharply at glucose concentrations
    where the wild type still makes colonies. The tps1 curve begins to drop earlier.
    The chronic readout is the fraction forming colonies at 28 days. Panel B concerns
    salt.
  snapshot_sha256: d89ab70a2bd14f98948715ec767c9d851bef9735995c3da30f7ecf5d84173650
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.3389/fmicb.2018.03238
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.xml
    — Yeast Strains
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: supports
  summary: The authors compare BY4741 to matched mutants, identifying the GPD1 locus
    as YDL022W and distinguishing the TPS1 control.
  snapshot_sha256: f99200d393e7c8e24cd2ba38081129729038a8847d2b02a4a44fa762e74dacf7
- evidence_id: source-12
  kind: database
  reference: source:uniprot-taxonomy:4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json — Native taxonomy4932
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: context_only
  summary: Species identity is Saccharomyces cerevisiae. This is distinct from the
    S288c reference protein taxon559292 and from exact marked laboratory backgrounds.
    Species membership does not establish universal pexophagy under all conditions
    or natural prevalence.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: source-13
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: https://rest.uniprot.org/taxonomy/559292 — Authority and resolution
  accessed_at: '2026-12-16T16:18:02.522368Z'
  support: context_only
  summary: Active strain-level authority 559292 names S. cerevisiae S288c and lists
    BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory
    lineage identifier does not identify the exact genomic FLAG, inducible AGY714
    derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate
    or lineage-wide phenotype is implied.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
assessments:
- assessment_id: definition
  area: identity
  topic: Nonionic osmotic stress
  outcome: supported
  summary: The glucose study measures growth under sustained exposure. A separate
    bacterial spot assay compares sorbitol with ionic stress. Both support the scope
    of the definition.
  target_ids:
  - METPO:1007073
  evidence_ids:
  - source-11
  - source-6
  - source-5
- assessment_id: enzyme
  area: graph
  topic: Regulation and metabolic function
  outcome: supported
  summary: The deletion and regulatory experiments connect Gpd1 to glycerol synthesis
    and to osmotic sensitivity. The graph distinguishes the enzyme from its activity
    and preserves additional stress responses.
  target_ids:
  - METPO:1007073
  evidence_ids:
  - source-3
  - source-9
  - source-2
- assessment_id: growth
  area: graph
  topic: Colony formation under high glucose
  outcome: supported
  summary: The matched comparison concerns colonies forming on glucose plates. Intracellular
    glycerol was measured separately under salt stress. Recovery after a short exposure
    answers a different question.
  target_ids:
  - METPO:1007073
  evidence_ids:
  - source-11
  - source-10
  - source-1
- assessment_id: example
  area: evidence
  topic: Strains and assay endpoints
  outcome: supported
  summary: NCYC 87 is a separate strain from BY4741. Its tabulated inhibitory endpoint
    and the discrepancy in assay duration are explicit. The bacterial assay used 110spc4,
    a derivative of USDA 110.
  target_ids:
  - METPO:1007073
  evidence_ids:
  - source-8
  - source-4
  - source-11
  - source-7
  - source-5
- assessment_id: reference
  area: grounding
  topic: The S288c reference
  outcome: supported
  summary: The protein example supplies the S288c identity and versions. The deletion
    study uses the matching systematic locus in a different laboratory background.
    The species example makes no claim about its exact protein sequence.
  target_ids:
  - METPO:1007073
  evidence_ids:
  - source-12
  - source-13
  - source-2
  - source-11
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 12 excerpt occurrences matched original files or indexed abstracts.
    The manifest covers 13 files, with 7 awaiting receipt verification, 6 locally
    imported with publication pending. Each record has its own event history and a
    linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - METPO:1007073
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
findings: []
actions: []
links:
- research/osmotic_tolerance-causal-sources-2026-12-16.json
- research/osmotic_tolerance-causal-research-2026-12-16.md
- history/records/osmotic_tolerance/2026-12-16T162358Z-codex-872311.yaml
limitations:
- The glucose study measures colony formation and acute survival in separate experiments.
  Its measurements of intracellular glycerol used a salt series. The high-glucose
  data therefore support a contribution from the pathway without quantifying mediation
  by glycerol.
- The yeast strain survey and the GPD1 comparison use different backgrounds. The supplement
  and the main Methods give different durations for the survey. The reported MIC marks
  inhibition.
- The bacterial strain with a combined deletion does not identify the individual contribution
  of each trehalose-pathway gene. No yeast protein function is transferred to that
  bacterium.
tags:
- microbiology
- fungal-physiology
- osmotic-tolerance
- primary-evidence
```
