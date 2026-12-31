# How a stiffness gradient biases amoeboid movement

- Review: 20261216T211712Z-durotaxis-confined-amoebae
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T08:48:34Z
- Finished UTC: 2026-12-16T21:17:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Confined Dictyostelium cells migrate preferentially toward the stiff side of a substrate. Myosin II helps generate force for movement. The experiments leave its role in gradient detection unresolved.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 799db8c1807e8b288bd17f819cb437cd4be359e8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000596 | data/traits/physiology/durotaxis.yaml | maintained | durotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000596 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000596 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000596 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000596 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000596 | The source check verified 35 native files and 30 excerpt occurrences. |
| candidate-science | passed | True | traitmech:000596 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000596 | The live reference check passed for UniProtKB:P08799. |
| live-abstract-attempt-1 | failed | False | traitmech:000596 | 8 absent from abstracts, 2 unresolved, 4 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | passed | False | traitmech:000596 | 8 absent from abstracts, 1 unresolved, 5 verified in abstracts. The source checks matched each excerpt to the original files. The abstract comparison omits passages that only appear in full text. Europe PMC could not resolve the Physarum citation. The publisher abstract deposited with Crossref provided an exact match. |

## Scientific And Domain Assessments

### Migration along a stiffness gradient

identity: supported. Targets: traitmech:000596.

The direction of the measured response is positive. Movement toward softer material is also within the class. A plasmodial observation does not establish the same cellular mechanism.

### Forces in confined migration

graph: supported. Targets: traitmech:000596.

Force measurements and the myosin heavy-chain deletion connect contractility with crawling. These comparisons used chemical guidance. They do not test detection of a stiffness gradient.

### Directional index and movement

graph: supported. Targets: traitmech:000596.

Figure 4D shows a bias toward the stiffer side. The movie illustrates the movement and restarts its clock for the second condition. A lack of significant differences for two other measurements cannot establish equality.

### The inhibitor is not target-specific

evidence: supported. Targets: traitmech:000596.

The inhibitor affected speed and the directional index. Other experiments found effects even in cells lacking myosin II. The workbook description identifies the relevant plots but contains no replicate-level values.

### Genus-level example and species-level motor reference

grounding: supported. Targets: traitmech:000596.

The imaged cells are identified to genus in the stiffness paper. A culture citation does not resolve their identity. P08799 represents mhcA in the independent Dictyostelium discoideum work.

### Source coverage and record history

provenance: supported. Targets: traitmech:000596.

All 14 excerpt occurrences matched original files or indexed abstracts. The manifest covers 12 files, with 10 awaiting receipt verification, 2 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1080/19420889.2021.1872917; https://pmc-oa-opendata.s3.amazonaws.com/PMC7849737.1/PMC7849737.1.xml — Results, Figure 1d and e | supports | The investigators observed a pronounced motility defect in cells lacking myosin II heavy chain. These cells did not fully enter the lower channels. The reported speed comparison used different channel heights for the two populations. |
| source-2 | doi:10.1038/s41563-022-01294-2; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract | supports | The authors discuss positive and negative directionality in a nonmicrobial context and interpret the result through a model of optimal stiffness. |
| source-3 | doi:10.1016/j.bpj.2014.11.3478; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, force microscopy | supports | Chemotaxing Dictyostelium cells exert forces consistent with contributions from axial actomyosin contraction and cortical tension. The authors link the balance to migration speed. |
| source-4 | source:uniprot:taxonomy-5782-json; https://rest.uniprot.org/taxonomy/5782.json — Taxonomic identity | context_only | Dictyostelium is recorded as a genus under Dictyosteliaceae. The name covers the cells identified in Figure 4 of the gradient study at that resolution. |
| source-5 | doi:10.7554/eLife.96821; https://pmc-oa-opendata.s3.amazonaws.com/PMC11643633.1/PMC11643633.1.xml — Results on amoeboid durotaxis, Figure 4A–D | supports | Confined Dictyostelium cells migrated preferentially toward the stiffer side on gradient gels. The authors compared these with uniform substrates. The caption distinguishes three biological replicates from the tracks within each experiment. |
| source-6 | source:pmc:PMC11643633-elife-96821-fig4-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11643633.1/elife-96821-fig4.jpg — Figure 4A–D | context_only | The tracks and angular histograms favor the stiffer side on the gradient. The y-axis forward migration index differs from the uniform condition. The two velocity and persistence comparisons are marked nonsignificant. |
| source-7 | source:pmc:PMC11643633-elife-96821-video17-mp4; https://pmc-oa-opendata.s3.amazonaws.com/PMC11643633.1/elife-96821-video17.mp4 — Movie and caption | context_only | The uniform sequence runs through frame 256 and the gradient sequence starts at frame 257, where the displayed clock restarts. Each ends at 14 minutes 45 seconds on the recorded clock. The caption describes 60 frames in each condition. The archived encoding has more presentation frames than those source observations. |
| source-8 | doi:10.3389/fcell.2022.835185; https://pmc-oa-opendata.s3.amazonaws.com/PMC8855053.1/PMC8855053.1.xml — Cell culture | context_only | Li and colleagues describe cells derived from Ax2 (Ka), deletion lines and cultures carrying constructs. Different cells can share broadly similar maintenance conditions. |
| source-9 | source:uniprot:P08799-json; https://rest.uniprot.org/uniprotkb/P08799.json — Locus and sequence | context_only | The reviewed protein is the 2116-residue product of mhcA, dictyBase DDB_G0286355 and Gene 8625606. It belongs to UP000002195. The entry is version 211 with sequence version 3. |
| source-10 | doi:10.1088/1361-6463/adb6b8; https://api.crossref.org/works/10.1088/1361-6463/adb6b8 — Publisher-deposited abstract | supports | The authors describe tracking plasmodial nodes as the organism expands on agar. The response favors stiffer regions. Simulations contribute to their interpretation of the gradient dependence. |
| source-11 | source:dryad:8cz8w9h1x-landing-page; https://datadryad.org/dataset/doi%3A10.5061/dryad.8cz8w9h1x — README, Plot_data.xlsx | context_only | The authors identify the plot workbook as a source for panels 4D through F and give the velocity unit. The file link resolves to Dryad identifier 3670612. |
| source-12 | doi:10.1073/pnas.0409528102; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, myosin II-dependent functions | supports | The authors observe inhibition of several processes known to depend on myosin II. The effects of inactive myosin on other functions can complicate interpretation even when the protein is present. |

## Limits And Additional Notes

- The authors identify the cells used in the gradient experiment to genus. A cited culture method does not establish their strain or species.
- The genetic comparison in D. discoideum concerns movement under chemical guidance. The inhibitor comparison on the gradient cannot isolate a directional effect of myosin II.
- The movie and published plot were inspected. The Dryad landing page identifies the workbook, but the source data were not reanalyzed. The Physarum evidence is limited to the publisher abstract.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T211712Z-durotaxis-confined-amoebae
kind: record
repository: culturebotai/TraitMech
title: How a stiffness gradient biases amoeboid movement
started_at: '2026-12-16T08:48:34Z'
finished_at: '2026-12-16T21:17:12Z'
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
summary: Confined Dictyostelium cells migrate preferentially toward the stiff side
  of a substrate. Myosin II helps generate force for movement. The experiments leave
  its role in gradient detection unresolved.
source:
  git_revision: 799db8c1807e8b288bd17f819cb437cd4be359e8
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
    sha256: 2ca3e633ebf1e35bbb1f4fd47a42e091d4b18830c75dc7c7ba4ccd29cff96896
    role: context
  - path: app/dashboard/priority.json
    sha256: 23bcab180db9c6f62a608cded02e45b968b0ec3a2dafa76c437fa0b193d1f6b6
    role: context
  - path: app/discussions/data.js
    sha256: 3ae9abfbf7010efec2ae2eabd00c7aabc580b2cba9974be846d5b5571ce28eee
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/durotaxis.yaml
    sha256: a92f8d092eda2fbf830d84e57cb271ab24999d6e82c60e990f62e617a32c1ec7
    role: target
  - path: data/traits/physiology/gravikinesis.yaml
    sha256: 33e962c8ffcc060a3ff1f13260a9ef6d891021860e2483138c83cb89fa3a9b55
    role: context
  - path: data/traits/physiology/gyrotaxis.yaml
    sha256: 47aceca2500dead956ebede4b3e1416e2b2f4f3bc9b0d4212144f847fd201e4e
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
  - path: history/records/durotaxis/2026-10-04T120347Z-codex-3de17e.yaml
    sha256: 517b83f700d829cbad781ea52308126f11ef4620ad2c99e7989154b8b489fe26
    role: context
  - path: history/records/durotaxis/2026-10-04T123944Z-codex-7f7b7d.yaml
    sha256: 7f1184fbf221e60d2c47f4549ff9b7126db5232a9a971b35d575f7f159af4372
    role: context
  - path: history/records/durotaxis/2026-12-16T195334Z-codex-c2e601.yaml
    sha256: 8987b98a652a164e1067374bc71896b9b7359e51008a3d5642458b3c0f073545
    role: context
  - path: history/records/gravikinesis/2026-10-04T032415Z-codex-c847dd.yaml
    sha256: ad4d220450c2909aaf9e10d216f439c1c6c020e9e4da36ca48b5fd8c5af89412
    role: context
  - path: history/records/gyrotaxis/2026-10-04T011922Z-codex-f70d7f.yaml
    sha256: 793f651e3c937d05a6fc82c0e7e714e1c0f993c3486d8fc656d4696e95cc697b
    role: context
  - path: history/records/gyrotaxis/2026-10-04T014312Z-codex-e3aeb6.yaml
    sha256: e7ac11a433fe074a97511e16d9a10af07c2ca5f88d58105378d4f7f115570096
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 56c324a69d2da5a5aadb2ff584805fc875fd364ec1c2cf8e619955f150963746
    role: context
  - path: pages/category/physiology.html
    sha256: e530c6c7d379cdf9bad130057d6e93f88f62472b5bdc3a269dd18c8dcac5cd16
    role: context
  - path: pages/data/traits.json
    sha256: 00b585f309fbbc96250c84cf665136ad289ef5204fba4bc9b81929ce73997667
    role: context
  - path: pages/traits/physiology/durotaxis.html
    sha256: 01d5c95195773bae3f98d88a8015ed2740f7217403e71b2cab4ee92cf1928c5f
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 863ea4b24a53520b79a4273a7bd6fe88bbab1056e3f610341f9fd09d3a7bd88f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9e0c5738e170082cf760cd7a791576199708a99a3feee1c8bca8af925abbc48e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 69d99c168bb1892716b167c12f16445ad2070bae318bc83d0210de9051b3f354
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 7f350ce97e76739821e9597ec8ef68c255a16344b5b6aacf55ceecec60961c0f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 65ffa92df9642e46e33a7202564cdd0b0d76e16881dad9335cd0e16b9e112f00
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 8f95e5852c7fae335f456f74b4ae16d6ae6680c0ad1f7586832111e0028593dc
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
  - path: reports/uniprot_grounding_audit.tsv
    sha256: a547bf5d11c5ce6d00aa479b39f69ec611cd9ae46938c1313f150ea796571ed2
    role: context
  - path: research/durotaxis-causal-research-2026-12-16.md
    sha256: 12ec3059ce3cb7aeb2c15f5fb2b4fb795f4ff4d3c043b491d477e655d71c6151
    role: context
  - path: research/durotaxis-causal-sources-2026-12-16.json
    sha256: 6d8ba94f2edfbecff95f7979fe8de1d5d3920cbab49643f2e07b30303e7f8b37
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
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
  - path: scripts/add_durotaxis_trait.py
    sha256: 297f4636637c6a9c3421a903f1fdcbb5ac3c120f343a6bb5503300b9326da9e5
    role: context
  - path: scripts/add_gravikinesis_trait.py
    sha256: e741117cd6cd899daf4d3148651fce9a7917756f63effb11dcaa1a9fd88f9866
    role: context
  - path: scripts/add_gyrotaxis_trait.py
    sha256: d099667dafb1b187fd2f394461483fd92a60b0236e22cce3d6f329f54545e25e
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
  path: data/traits/physiology/durotaxis.yaml
  target_id: traitmech:000596
  label: durotaxis
  ownership_note: Separate microbial comparisons from mammalian interventions and
    modeling.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000596
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The strain of the gradient-tested cells, a molecular sensor of substrate
      stiffness and a new species assignment for Physarum remain unresolved.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000596
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000596
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000596
  command: uv run --offline python .temp/causal-20261210/inspect_mechanics_final_v1.py
    mechanics v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000596
  command: uv run --offline python .temp/causal-20261210/verify_mechanics_products_v1.py
    mechanics v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 35 native files and 30 excerpt occurrences.
  target_ids:
  - traitmech:000596
  command: uv run --offline python .temp/causal-20261210/verify_mechanics_steering_sources_v1.py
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
  - traitmech:000596
  command: uv run --offline python .temp/causal-20261210/check_mechanics_candidates_v1.py
    mechanics check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P08799.
  target_ids:
  - traitmech:000596
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/duro-canary-v2 --out .temp/causal-20261210/duro-canary-uniprot-v2.tsv
    --accession P08799
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 8 absent from abstracts, 2 unresolved, 4 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000596
  command: just verify-snippets --record .temp/causal-20261210/duro-record-draft-v2.yaml
    --out .temp/causal-20261210/duro-live-snippets.tsv --delay 65
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: passed
  required: false
  summary: 8 absent from abstracts, 1 unresolved, 5 verified in abstracts. The source
    checks matched each excerpt to the original files. The abstract comparison omits
    passages that only appear in full text. Europe PMC could not resolve the Physarum
    citation. The publisher abstract deposited with Crossref provided an exact match.
  target_ids:
  - traitmech:000596
  command: just verify-snippets --record .temp/causal-20261210/duro-record-draft-v2.yaml
    --out .temp/causal-20261210/duro-live-snippets-v2.tsv --delay 106
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1080/19420889.2021.1872917
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7849737.1/PMC7849737.1.xml
    — Results, Figure 1d and e
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The investigators observed a pronounced motility defect in cells lacking
    myosin II heavy chain. These cells did not fully enter the lower channels. The
    reported speed comparison used different channel heights for the two populations.
  snapshot_sha256: 65c3af39d8493c557dd91dafb359284f59f61fcf0466137257fe46bdd1e8d95b
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41563-022-01294-2
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The authors discuss positive and negative directionality in a nonmicrobial
    context and interpret the result through a model of optimal stiffness.
  snapshot_sha256: c189cba4516688bebe1c4871a18d0a3e601a9445dcfb83fddd3f51a6474bc9f2
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/j.bpj.2014.11.3478
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, force
    microscopy
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: Chemotaxing Dictyostelium cells exert forces consistent with contributions
    from axial actomyosin contraction and cortical tension. The authors link the balance
    to migration speed.
  snapshot_sha256: bf13bf7351143bb34d34693888737b7e3006cb8551cf52b05d7bbd45d9520b5d
- evidence_id: source-4
  kind: database
  reference: source:uniprot:taxonomy-5782-json
  locator: https://rest.uniprot.org/taxonomy/5782.json — Taxonomic identity
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: Dictyostelium is recorded as a genus under Dictyosteliaceae. The name covers
    the cells identified in Figure 4 of the gradient study at that resolution.
  snapshot_sha256: 3e42922997a81c5f2b66b449b6c2821622e1cfca1868b34d8b82acda4ff2b103
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.7554/eLife.96821
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11643633.1/PMC11643633.1.xml
    — Results on amoeboid durotaxis, Figure 4A–D
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: Confined Dictyostelium cells migrated preferentially toward the stiffer
    side on gradient gels. The authors compared these with uniform substrates. The
    caption distinguishes three biological replicates from the tracks within each
    experiment.
  snapshot_sha256: d39552e9864ebc89cc6a766fba16067d58d7c528450c7f8e2db1ba565fe83db0
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC11643633-elife-96821-fig4-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11643633.1/elife-96821-fig4.jpg
    — Figure 4A–D
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The tracks and angular histograms favor the stiffer side on the gradient.
    The y-axis forward migration index differs from the uniform condition. The two
    velocity and persistence comparisons are marked nonsignificant.
  snapshot_sha256: 907ded43a41b22d0df8f0fd92f843a8e2cc32019f1507d5e446aca46deeac5c2
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC11643633-elife-96821-video17-mp4
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11643633.1/elife-96821-video17.mp4
    — Movie and caption
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The uniform sequence runs through frame 256 and the gradient sequence starts
    at frame 257, where the displayed clock restarts. Each ends at 14 minutes 45 seconds
    on the recorded clock. The caption describes 60 frames in each condition. The
    archived encoding has more presentation frames than those source observations.
  snapshot_sha256: 81e7c61886c7ff9bb0b37a830438190fc3259d9e0f8ee758470e5946113a257c
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.3389/fcell.2022.835185
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8855053.1/PMC8855053.1.xml
    — Cell culture
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: Li and colleagues describe cells derived from Ax2 (Ka), deletion lines
    and cultures carrying constructs. Different cells can share broadly similar maintenance
    conditions.
  snapshot_sha256: edc78a5b236a49388b5cca5dc8346eea07c937abcbcad93a3906b0d2407aa044
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P08799-json
  locator: https://rest.uniprot.org/uniprotkb/P08799.json — Locus and sequence
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The reviewed protein is the 2116-residue product of mhcA, dictyBase DDB_G0286355
    and Gene 8625606. It belongs to UP000002195. The entry is version 211 with sequence
    version 3.
  snapshot_sha256: 0bf039003cdb5d2d858a9f41e58e6cea6189abe77b37f10826974f83d9f8acd7
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1088/1361-6463/adb6b8
  locator: https://api.crossref.org/works/10.1088/1361-6463/adb6b8 — Publisher-deposited
    abstract
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The authors describe tracking plasmodial nodes as the organism expands
    on agar. The response favors stiffer regions. Simulations contribute to their
    interpretation of the gradient dependence.
  snapshot_sha256: 902ae91f90adde131d0077d1c721deb9486d522ca3532217d4f551f87f9b8dfe
- evidence_id: source-11
  kind: primary_source
  reference: source:dryad:8cz8w9h1x-landing-page
  locator: https://datadryad.org/dataset/doi%3A10.5061/dryad.8cz8w9h1x — README, Plot_data.xlsx
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The authors identify the plot workbook as a source for panels 4D through
    F and give the velocity unit. The file link resolves to Dryad identifier 3670612.
  snapshot_sha256: e77317b1a634f3e383d25751d63a08d987bcad9b5627e4dd54078820ffedb034
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1073/pnas.0409528102
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, myosin
    II-dependent functions
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The authors observe inhibition of several processes known to depend on
    myosin II. The effects of inactive myosin on other functions can complicate interpretation
    even when the protein is present.
  snapshot_sha256: 04b93199ad58ddf6f98f265e9af4bc2887fb734bcaa7a9f10e41509acff7c758
assessments:
- assessment_id: definition
  area: identity
  topic: Migration along a stiffness gradient
  outcome: supported
  summary: The direction of the measured response is positive. Movement toward softer
    material is also within the class. A plasmodial observation does not establish
    the same cellular mechanism.
  target_ids:
  - traitmech:000596
  evidence_ids:
  - source-5
  - source-10
  - source-2
- assessment_id: motor
  area: graph
  topic: Forces in confined migration
  outcome: supported
  summary: Force measurements and the myosin heavy-chain deletion connect contractility
    with crawling. These comparisons used chemical guidance. They do not test detection
    of a stiffness gradient.
  target_ids:
  - traitmech:000596
  evidence_ids:
  - source-3
  - source-1
- assessment_id: direction
  area: graph
  topic: Directional index and movement
  outcome: supported
  summary: Figure 4D shows a bias toward the stiffer side. The movie illustrates the
    movement and restarts its clock for the second condition. A lack of significant
    differences for two other measurements cannot establish equality.
  target_ids:
  - traitmech:000596
  evidence_ids:
  - source-6
  - source-7
  - source-5
- assessment_id: specificity
  area: evidence
  topic: The inhibitor is not target-specific
  outcome: supported
  summary: The inhibitor affected speed and the directional index. Other experiments
    found effects even in cells lacking myosin II. The workbook description identifies
    the relevant plots but contains no replicate-level values.
  target_ids:
  - traitmech:000596
  evidence_ids:
  - source-5
  - source-12
  - source-11
- assessment_id: reference
  area: grounding
  topic: Genus-level example and species-level motor reference
  outcome: supported
  summary: The imaged cells are identified to genus in the stiffness paper. A culture
    citation does not resolve their identity. P08799 represents mhcA in the independent
    Dictyostelium discoideum work.
  target_ids:
  - traitmech:000596
  evidence_ids:
  - source-5
  - source-8
  - source-4
  - source-9
  - source-1
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 14 excerpt occurrences matched original files or indexed abstracts.
    The manifest covers 12 files, with 10 awaiting receipt verification, 2 locally
    imported with publication pending. Each record has its own event history and a
    linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000596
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
findings: []
actions: []
links:
- research/durotaxis-causal-sources-2026-12-16.json
- research/durotaxis-causal-research-2026-12-16.md
- history/records/durotaxis/2026-12-16T195334Z-codex-c2e601.yaml
limitations:
- The authors identify the cells used in the gradient experiment to genus. A cited
  culture method does not establish their strain or species.
- The genetic comparison in D. discoideum concerns movement under chemical guidance.
  The inhibitor comparison on the gradient cannot isolate a directional effect of
  myosin II.
- The movie and published plot were inspected. The Dryad landing page identifies the
  workbook, but the source data were not reanalyzed. The Physarum evidence is limited
  to the publisher abstract.
tags:
- microbiology
- microbial-motility
- durotaxis
- primary-evidence
```
