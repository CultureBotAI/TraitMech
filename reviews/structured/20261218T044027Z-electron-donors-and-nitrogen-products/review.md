# Which compounds supply electrons to lithotrophs

- Review: 20261218T044027Z-electron-donors-and-nitrogen-products
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T07:07:41Z
- Finished UTC: 2026-12-18T04:40:27Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

This record concerns the use of inorganic electron donors for energy. The definition leaves the source of biomass carbon open.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 093b35cde4d096f909ba3f56e8a8b5c1b17ab523.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000649 | data/traits/physiology/lithotrophic.yaml | maintained | lithotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000649 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000649 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000649 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000649 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000649 | The source check verified 15 retained files and 36 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000649 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000649 | The live reference check passed for UniProtKB:Q04507, UniProtKB:Q50925. |
| live-abstract-attempt-1 | failed | False | METPO:1000649 | 36 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000649 | 24 verified in abstracts, 4 unresolved, 8 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000649 | 21 verified in abstracts, 11 absent from abstracts, 4 unresolved. The comparison uses the corrected enzyme study, intact-cell observations, two reviewed protein records and independent measurements of alternative donors. The live abstract service returned HTTP 503, HTTP 504 and gateway timeouts across 3 attempts. The final check left 1 reference unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### What makes these organisms lithotrophic

identity: supported. Targets: METPO:1000649.

Ammonia, ferrous iron and hydrogen can supply energy. In each case inorganic donor oxidation establishes the relevant nutritional role. The requirement does not extend to a particular source of carbon.

### The first oxidation

grounding: supported. Targets: METPO:1000649.

An alpha subunit sequence maps to two amoA loci. The reaction of the assembled enzyme consumes oxygen and produces hydroxylamine. The review of electron transfer supplies the first reaction and evidence for respiration.

### Assignment of hydroxylamine oxidoreductase

grounding: supported. Targets: METPO:1000649.

The reviewed sequence maps to three hao genes. Its functional summary gives the historical endpoint of nitrite. Direct measurements found a three-electron oxidation to nitric oxide. The correction concerns an energetic expression.

### Nitrite in cells and nitric oxide in assays

graph: supported. Targets: METPO:1000649.

The cell study did not require freely released nitric oxide as an intermediate. Nitrite remains the endpoint of the overall process. The assignment to individual reactions is deliberately incomplete.

### Alternative energy sources

graph: supported. Targets: METPO:1000649.

Nitrospira oxidized hydrogen and expressed nitrite oxidoreductase. A separate study detected changes in respiratory carriers and formation of ferric ions in Acidithiobacillus. These observations belong to separate branches.

### The measured sulfur conversion

graph: supported. Targets: METPO:1000649.

The Thiobacillus genome establishes a range of possible sulfur oxidation functions. Independent turnover measurements support thiosulfate oxidation to sulfate with nitrate respiration. GO:0019416 describes a different product.

### Source coverage and record history

provenance: supported. Targets: METPO:1000649.

All 36 excerpt occurrences matched the retained sources. The manifest covers 15 files, with 15 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.1704504114; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, last three sentences | supports | The authors report three-electron oxidation to nitric oxide by HAO. In the aerobic assay they attribute nitrite formation to oxidation of nitric oxide by oxygen. |
| source-2 | doi:10.1128/aem.02173-22; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cell suspension observations | supports | Removing detectable nitric oxide did not immediately stop ammonia oxidation in either bacterium examined. The measurements in N. europaea show different amounts of free nitric oxide relative to net nitrite production. |
| source-3 | doi:10.1073/pnas.1812827115; https://pmc.ncbi.nlm.nih.gov/articles/PMC6126776/ — Correction, original paper identifier and expression 3 | context_only | The authors replace an expression involving nitric oxide formation and revise its free-energy interpretation. The corrected text still treats subsequent oxidation as a separate step. |
| source-4 | source:uniprot:q50925-json; https://rest.uniprot.org/uniprotkb/Q50925.json — Gene names, loci and sequence | context_only | Entry 156 maps a single 570-residue sequence, version 2, to hao1, hao2 and hao3 in ATCC 19718. |
| source-5 | doi:10.1038/s41396-022-01265-0; https://pmc-oa-opendata.s3.amazonaws.com/PMC9381531.1/PMC9381531.1.xml — Introduction, paragraph 1 | supports | The review of prior physiology describes aerobic nitrite oxidation by nitrite oxidoreductase in Nitrospira. It distinguishes use of other donors from this conversion. |
| source-6 | source:uniprot:q04507-json; https://rest.uniprot.org/uniprotkb/Q04507.json — Names, organism and gene mappings | context_only | The reviewed ATCC 19718 entry covers both amoA1 at NE0944 and amoA2 at NE2063. The two loci share one accession. |
| source-7 | doi:10.1128/jb.175.8.2436-2444.1993; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first two sentences | supports | The authors report two copies of the gene for the 32 kDa polypeptide and provide the complete sequence of one. |
| source-8 | doi:10.1016/s0005-2728(00)00171-7; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — First equation | supports | The AMO reaction consumes ammonia, molecular oxygen and electrons and produces hydroxylamine. |
| source-9 | doi:10.1128/jb.188.4.1473-1488.2006; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, organism and metabolism | supports | Thiobacillus denitrificans ATCC 25259 is described as a sulfur oxidizer that can couple donor oxidation to denitrification. |
| source-10 | DOI:10.1128/JB.00568-06; https://pmc.ncbi.nlm.nih.gov/articles/PMC1595532/ — Abstract and metabolic activity measurements in Methods, retained text lines 150 and 164 | supports | The study compared thiosulfate use by Thiobacillus denitrificans under aerobic and denitrifying conditions. The authors measured thiosulfate, sulfate and nitrate and reported comparable thiosulfate oxidation rates. |
| source-11 | doi:10.1128/jb.185.9.2759-2773.2003; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first sentence | supports | The authors describe growth supported by energy and reducing equivalents obtained from net ammonia oxidation to nitrite. |
| source-12 | doi:10.1128/aem.00294-16; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, organism and physiological response | supports | Oxidation of ammonia supplies energy for growth on carbon dioxide. The authors distinguish maintenance costs from energy available for growth. |
| source-13 | doi:10.1186/1471-2180-10-229; https://pmc-oa-opendata.s3.amazonaws.com/PMC2942843.1/PMC2942843.1.xml — Introduction | supports | Oxidation of ferrous iron and reduced inorganic sulfur compounds supplies energy and reducing power. This is background in the operon study. |
| source-14 | doi:10.1074/jbc.m115.657551; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, reduction and reoxidation | supports | The periplasmic carriers and membrane cytochrome monitored in cells were reduced as iron(II) was supplied and reoxidized in an oxygen-dependent process. |
| source-15 | doi:10.1186/s12934-022-01962-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC9636797.1/PMC9636797.1.xml — Introduction, organism description | supports | The paper names hydrogen as electron donor, oxygen as acceptor and the Calvin cycle as the route of carbon dioxide fixation. |

## Limits And Additional Notes

- The direct product in the enzyme assay is nitric oxide. Whether it must become a free intermediate in cells remains unresolved.
- The two sequence records each cover several loci. Neither identifies the copy responsible for a particular measurement.
- The sulfur comparison is available as a retained rendering of the article. It does not resolve flux through individual Sox proteins.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T044027Z-electron-donors-and-nitrogen-products
kind: record
repository: culturebotai/TraitMech
title: Which compounds supply electrons to lithotrophs
started_at: '2026-12-17T07:07:41Z'
finished_at: '2026-12-18T04:40:27Z'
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
summary: This record concerns the use of inorganic electron donors for energy. The
  definition leaves the source of biomass carbon open.
source:
  git_revision: 093b35cde4d096f909ba3f56e8a8b5c1b17ab523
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
    sha256: 11bb747445fb58ef5b5eeb2ce8b6bf3eb8b8a445b05547982ad5042421989502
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
  - path: data/traits/physiology/autotrophic.yaml
    sha256: 297eda8befa59ce510d37b91649199a449ef6555c8019fb0686238b88d4381dd
    role: context
  - path: data/traits/physiology/chemoautolithotrophic.yaml
    sha256: 49a3d20196b4263d08895a7c5defc5ef29dfab4519f80f785a79a3b4c61e341d
    role: context
  - path: data/traits/physiology/chemoautotrophic.yaml
    sha256: 5efafd5c5dd36b5ce225617e735e5f98d1af84e78a3b3c811555e210a9f386cf
    role: context
  - path: data/traits/physiology/chemolithoautotrophic.yaml
    sha256: 3e0a8682901ec90664aec14b8687a1ce20ba2db0a944ca420971203542eef0d8
    role: context
  - path: data/traits/physiology/chemolithotrophic.yaml
    sha256: 995a64e68094245e71bcd351f20e4cc36e668825201a5211319cbc120865a6a8
    role: context
  - path: data/traits/physiology/lithoautotrophic.yaml
    sha256: f299f3f27e55ec2dff7fdd3e9c19bccb78d4f9bff203be39d16942869dc318cf
    role: context
  - path: data/traits/physiology/lithotrophic.yaml
    sha256: 3d2cb9ae48f3588dcb5418083b725e86edbc90b5a6a98b551d03a60f0b20795d
    role: target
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
  - path: history/records/autotrophic/2026-08-31T104600Z-codex-8d79cc.yaml
    sha256: f21cabda0645e741da10bbf2e7acc207ecd2122fb245236d9a5fbbbb334ebf42
    role: context
  - path: history/records/chemolithotrophic/2026-08-31T114601Z-codex-63e135.yaml
    sha256: e0734c2cc3a5c952cd76c140132a66b12b813c4964522b5c5589df4bcf91c055
    role: context
  - path: history/records/lithoautotrophic/2026-08-31T114603Z-codex-6b0c0d.yaml
    sha256: 9cc5b5f213e23f4caa1223e9131023479f4bc4c3cb93ae485c68831d634ec745
    role: context
  - path: history/records/lithotrophic/2026-08-30T203443Z-codex-06f2aa.yaml
    sha256: ccd74c0deb10cf3b10585ec910b877dedf824f72b47ee30546cd2bac903eab34
    role: context
  - path: history/records/lithotrophic/2026-12-18T032917Z-codex-f4a60a.yaml
    sha256: 8deb52e958d60d8c6385a7d8d5a2b9c0e30cc1b46d8ecd2df949e9c5805d0333
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 7beddb9c2cffdd1d9dba906e7cc1b6ceb0278b3626c778d130c56a60a96cbfd3
    role: context
  - path: pages/category/physiology.html
    sha256: f8a19b0a409b91d607e0282110e37d04592b045da1fa8f622281f296e966482a
    role: context
  - path: pages/data/traits.json
    sha256: 26a8e7edaea46c94902ff689561bd4a67efe21964aeb63217414f8df3aa376f7
    role: context
  - path: pages/traits/physiology/lithotrophic.html
    sha256: 32f2bc9c764c17a9727669f1d394ea63351db3424a4231e8d9582abf977d2ed6
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: d80dc8f8b45c1987427e30111c6c73718e27773ad941e7d1f48f2a128ee99ef9
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f759642201ceb681d431dc08706adfbffe96ab026c86dec9bd885593074494ce
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 99b3faf8e14873f6b27c7ef72cc1df330dfd9b8783aa6429bcbc0efcfedeb581
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: cd5e1b732071c96e40895008e66744b6e58ec0c1f909b80a5fdb90ded543a81e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e18995f3acab7b9125e14193c0fdfde777389d0fb8d22d52c63ac0ce5fc2b5ec
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: fa00127a10b1bf40f6e58fcc979b286c8654e8a2411ac07a14073c050c0b49a6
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
    sha256: 2efe545ac9ae65163c5404bf6f9d620b39d21aba7e118efb4994279ac2c13e10
    role: context
  - path: research/acetogenic-causal-research-2026-12-12.md
    sha256: beb22db506a9178681cc8cdf38ae4e1a5631518d1934d6e8eade15533deee558
    role: context
  - path: research/aerobic-anoxygenic-phototrophy-causal-research-2026-12-12.md
    sha256: 02622d7c867e8984af2268eb20b56af181803ee5df7e6fc8c76d61a144a8d938
    role: context
  - path: research/aerobic-anoxygenic-phototrophy-causal-sources-2026-12-12.json
    sha256: 3749577c2fc216f0043bc8bc58810368b652886d1cc22b5de2f1adc02f1d9a24
    role: context
  - path: research/carbon-fixation-cbb-causal-research-2026-12-12.md
    sha256: abb73b62a2b631ae66b6417d0d5cd35c1511627eb2a0312a7387719340f71efe
    role: context
  - path: research/carbon-fixation-cbb-causal-sources-2026-12-12.json
    sha256: 09214c0951e7955473da48158bd004f55968717a15474aa51259288497bc1ec9
    role: context
  - path: research/dark-sulfur-causal-research-2026-12-11.md
    sha256: 7dbcae891bcbad6f8ab628a1d804140d7aa565d255bece6eacbe94053fe81293
    role: context
  - path: research/dark-sulfur-causal-sources-2026-12-11.json
    sha256: 1496b3a683150b04dc2356adb9fcdb8caf18636c0dfce5d801087a6cf3b59b1f
    role: context
  - path: research/dicarboxylate-four-hydroxybutyrate-causal-sources-2026-12-12.json
    sha256: b80f3f73afb21350cfa41d71dcf77c2ea899cfc3269ea0c221628b1f8c72ff68
    role: context
  - path: research/dmso-causal-sources-2026-12-11.json
    sha256: 586fb7843e57f0f284827f0540bda8e39f81238288ab5424b9da2af524f45ffa
    role: context
  - path: research/lithotrophic-causal-research-2026-12-18.md
    sha256: 67516d6f74e7968b788ae857cd1b2cde9af865498fa295bd6f1031b4c292c96f
    role: context
  - path: research/lithotrophic-causal-sources-2026-12-18.json
    sha256: 55e7a22d5cb13466074232d40cebf16de287975e27b4e1737375c8292f7e708d
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/photoautotrophic-causal-research-2026-12-12.md
    sha256: 77a095de81c75b4d662496b3865a5a9f491e213167d2d67ca855341690d73ddb
    role: context
  - path: research/photoautotrophic-causal-sources-2026-12-12.json
    sha256: 597d88b7103a9c995d6eeb129019b5754f19cccb6bf2c63af3eafe0a66d6c282
    role: context
  - path: research/photoferrotrophy-causal-sources-2026-12-12.json
    sha256: 678cae8adf07e91d93060f52ee2519d3913d0398a4743381bfef1203ba604176
    role: context
  - path: research/photoheterotrophic-causal-sources-2026-12-12.json
    sha256: 82957ccbfba3cf7130439ef46b455635d33aa3780eae8e696ae8090a4c1251b0
    role: context
  - path: research/photolithoautotrophic-causal-research-2026-12-12.md
    sha256: dc8af2b16841b020d54088b92a669ed13e27e5644458d812cdccc82177a56f45
    role: context
  - path: research/photolithoautotrophic-causal-sources-2026-12-12.json
    sha256: c6c18dc960b674f66c5498a0608502e154004366d589b7b0b77d5f0722f8434a
    role: context
  - path: research/photolithotrophic-causal-research-2026-12-12.md
    sha256: f824cbc5d5f12e5901b236b0b2d1551e918a93de0d64c95101df4f326bf7a9bd
    role: context
  - path: research/photolithotrophic-causal-sources-2026-12-12.json
    sha256: 2f0a38bac495b36a03199bd69b5f7326cd6e1e3f56ffe1774f040f5ed81d0dcc
    role: context
  - path: research/photoorganoheterotrophic-causal-sources-2026-12-12.json
    sha256: ebdeff745d0f3d2c02fee2b8c646358d09db3c1e9e4d22495de6493b593927b3
    role: context
  - path: research/photosynthesis-causal-sources-2026-12-12.json
    sha256: 8c33072795dbebfa4aecf7dcfc083a7c763010de59a375f5d007eee00a175b97
    role: context
  - path: research/phototrophic-causal-sources-2026-12-12.json
    sha256: f3053e30ffb7f403405fe2e7627a26c0963a707927a1a186e69fb8d9a390e67d
    role: context
  - path: research/phototrophy-causal-sources-2026-12-12.json
    sha256: e54b8323954aa7663975960b83f77e160abb78af0eb9250d25630244951d4bd4
    role: context
  - path: research/reductive-tca-causal-sources-2026-12-12.json
    sha256: 7092b375d712944b286c0b5b0596cebae1ae779c62d01beb56c5338998263dae
    role: context
  - path: research/sulfur-parent-causal-sources-2026-12-11.json
    sha256: a7c72c686b24d4032b0fe54381762264f3a8fb3039ed2056eb97e3a883de67d9
    role: context
  - path: research/three-hydroxypropionate-bicycle-causal-sources-2026-12-12.json
    sha256: f6fcd2fd78a3e701e230a2a2a98b544445cda205073c0322facca9a5e7621f1d
    role: context
  - path: research/three-hydroxypropionate-four-hydroxybutyrate-causal-sources-2026-12-12.json
    sha256: a60aa0bd1fd046d179d2cb4aa3a80896242573d0524f44903e7cc362c7a2f87d
    role: context
  - path: research/traits/environment/extreme_hyperthermophilic-deep-research-falcon.md
    sha256: f2329ea4ed1800b1d27535955cf19c6f5bbadc0ad5894460840201fddab2a0af
    role: context
  - path: research/traits/metabolism/acetogenesis-deep-research-falcon.md
    sha256: aedfc63b2c3e312527f9a3f0df5a5d9b159a824c283fb22c07bc2297e7d8e460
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
  - path: research/traits/metabolism/cable_bacteria_metabolism-deep-research-falcon.md
    sha256: 48ca40d4b7401830bc64253487dceead5bf4e7d01ca0cf2f167c48f35ac2d3e1
    role: context
  - path: research/traits/metabolism/calvin_benson_bassham_cycle-deep-research-falcon.md
    sha256: a897121e4afd41bcf86e736a883a553102b24e49ab443c7d888d68a2f3c4686b
    role: context
  - path: research/traits/metabolism/carbon_fixation-deep-research-falcon.md
    sha256: 8342c5b0fd79ba3376826555388ba98f9bbf2139b3865369289fed9fc000e1a4
    role: context
  - path: research/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: ec228125a053247b8b732c2cd957c5e86a2faba4e123e829198d3240b2c30e5c
    role: context
  - path: research/traits/metabolism/disproportionation-deep-research-falcon.md
    sha256: 38fbe336f2fe2320e05a7862f639baf1e3287653ef26df7fca68082a43a73aab
    role: context
  - path: research/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium-deep-research-falcon.md
    sha256: 7c393531bf799b1840aaf7d14879008f9e5ce9c9467853245c831f7aa8cf1f2f
    role: context
  - path: research/traits/metabolism/homoacetogenesis-deep-research-falcon.md
    sha256: f5c07f1f1f7df68c8ba35f76e55b02abd16bfbf1a293312698347d5d763092dc
    role: context
  - path: research/traits/metabolism/iron_oxidation-deep-research-falcon.md
    sha256: 514e4fa73fbb8166d8c1134c83fafc2ded39590c187f9a6b90196184a50b168a
    role: context
  - path: research/traits/metabolism/oxygenic_photosynthesis-deep-research-falcon.md
    sha256: 4de8bdf6a0e46c1d3e9bb7c244447fd9b91809963ce69756e3fd727e45324cd2
    role: context
  - path: research/traits/metabolism/photosynthesis-deep-research-falcon.md
    sha256: bf987d575fdff169c5826789162bb0e494d22e8c396a13fd4a7e70c0bdbe1b50
    role: context
  - path: research/traits/metabolism/phototrophy-deep-research-falcon.md
    sha256: dbe835193f5e1ad658c3fe8eed13835f68361eefa7e9c58a59c31dc48a55fc1f
    role: context
  - path: research/traits/metabolism/proteorhodopsin_phototrophy-deep-research-falcon.md
    sha256: 1b05b6f5c6b9f8916ab1679ad2d2d670d28a9c6634171e41a5f116efd940af17
    role: context
  - path: research/traits/metabolism/reductive_tca_cycle-deep-research-falcon.md
    sha256: f233b85519833aaa3ea846db58d7aae54b9b91312a9aa4a1a98e639b3cc45736
    role: context
  - path: research/traits/metabolism/sulfur_oxidation-deep-research-falcon.md
    sha256: 7137eedd3be3f83a0d47cf3f271e962531a02622897a2658a0cc8594292d82fa
    role: context
  - path: research/traits/metabolism/three_hydroxypropionate_bicycle-deep-research-falcon.md
    sha256: 6b27f6b3b11b1d7abd9d76658a65661558c71065e15e74ef127db80ef72e4ca1
    role: context
  - path: research/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: f98dca7aa9a218df7305df16fdcc1538c14f8cbc54fb4b718dbde1a6014a3635
    role: context
  - path: research/traits/metabolism/wood_ljungdahl_pathway-deep-research-falcon.md
    sha256: 41ea6b687c8d5ec828ee5d7eac86be88efb54047511c9f99853c7f1b360405ed
    role: context
  - path: research/traits/metabolism/wood_ljungdahl_pathway-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: 40aba2a1ae3b050f920a882754ac9a47d05da053533527fd033f0308332cff1e
    role: context
  - path: research/traits/morphology/carboxysome-deep-research-falcon.md
    sha256: 97bbca96c575dc76c63a0ee504fc47a1b2190ec9d639481a03200764a49cfaac
    role: context
  - path: research/traits/morphology/cell_length_very_small-deep-research-falcon.md
    sha256: 2a24e88444a4c3c784a70cc6af2df5f42d6a87293089201b73452fc182be9948
    role: context
  - path: research/traits/morphology/intracellular_inclusion-deep-research-falcon.md
    sha256: 88d37a77f578d50ddb34a6aff55b62cb98861879d48f49b2f4a1c04cd883618f
    role: context
  - path: research/traits/morphology/sulfur_globule-deep-research-falcon.md
    sha256: 989fc28727c9d1f4ef8c7a8b6e1b7505b9b9b174ff5a1ebf9cf882554f30571a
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
  - path: research/traits/physiology/mixotrophic-deep-research-falcon.md
    sha256: b81062244fc3208369cd4cfe1ff486084b79d6148099752a6435ec4acaf3d47f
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
  - path: research/traits/physiology/trophic_type-deep-research-falcon.md
    sha256: 33a07c3fa89e9e8f92a38b381676ceabd2c3c92f388990b061f03e604cb643c3
    role: context
  - path: research/traits/upper/biological_process-deep-research-falcon.md
    sha256: 9fde45ef6544bae54779142c28e77d597c6ce8e7d88072f95c096803d888a17f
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
  - path: reviews/structured/20261025T130000Z-cycle4-stage5-remediated-records-review/review.yaml
    sha256: 0087f8dc82f87dd7b35ff332ba23bee3dfd476dd3ff6bad11a533ed359339612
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
  - path: scripts/add_arsenite_oxidation_trait.py
    sha256: 9e157f4247c3b50ac2362319e03b788a627f5a0c36bbc0b3178702fc16bca3ca
    role: context
  - path: scripts/add_faprotax_synonyms.py
    sha256: f0fdee608949555ee009bb8fe97abb1093de2d6d6c924be37f658635ff3b63df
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
  - path: scripts/connect_final_metabolism_graphs_183.py
    sha256: db95ba7d496fa7d8ea0ce0841738be02d59298c9d30c543d8aa2f367af7a1492
    role: context
  - path: scripts/connect_final_physiology_graphs_183.py
    sha256: aa71499dffffdb32af6dd2de2c64b3f719a859bdd5fa1f705d3e22e2a60d8703
    role: context
  - path: scripts/connect_lithotrophic_graph.py
    sha256: a96314fe43a498d0ccd5087b2c11f74855433a0a94da34826e0d89fe50dea9fe
    role: context
  - path: scripts/connect_photoautotrophic_graph.py
    sha256: 96a724fd298e36f80d3e083eeee40f272b598561ee5fa7754674209dff896904
    role: context
  - path: scripts/connect_phototrophy_graphs_183.py
    sha256: afdea1c107faa1d90b7f91adef4084cda801b8b60d139067e3796ab7b92c1fdc
    role: context
  - path: scripts/connect_trophic_physiology_graphs_183.py
    sha256: 7189bebab88866f9f4bb2cdfa8ccf4e1a2c6e3086d7c37c5b04dbdc53685e1a4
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/research_trait_edison.py
    sha256: 0eb387b49d04645f1bd9759f2668e5315f3d347977fb569744aca2be67064cc6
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
  path: data/traits/physiology/lithotrophic.yaml
  target_id: METPO:1000649
  label: lithotrophic
  ownership_note: Distinguish the product of isolated hydroxylamine oxidoreductase
    from the net end product in intact bacteria. Check which findings apply across
    inorganic electron donors.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000649
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The graph omits a speculative catalyst between nitric oxide and nitrite.
      It does not link the study organisms by a presumed exchange of metabolites.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000649
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000649
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000649
  command: uv run --offline python .temp/causal-20261210/inspect_inorganic_final_v1.py
    inorganic v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000649
  command: uv run --offline python .temp/causal-20261210/verify_inorganic_products_v105.py
    inorganic v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 15 retained files and 36 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1000649
  command: uv run --offline python .temp/causal-20261210/verify_inorganic_carbonsupply_sources_v105.py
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
  - METPO:1000649
  command: uv run --offline python .temp/causal-20261210/check_inorganic_candidates_v105.py
    inorganic check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q04507, UniProtKB:Q50925.
  target_ids:
  - METPO:1000649
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/inorgdon-canary-v2 --out .temp/causal-20261210/inorgdon-canary-uniprot-v2.tsv
    --accession Q04507 --accession Q50925
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 36 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000649
  command: just verify-snippets --record .temp/causal-20261210/inorgdon-record-draft-v2.yaml
    --out .temp/causal-20261210/inorgdon-live-snippets.tsv --delay 7
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 24 verified in abstracts, 4 unresolved, 8 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1000649
  command: just verify-snippets --record .temp/causal-20261210/inorgdon-record-draft-v2.yaml
    --out .temp/causal-20261210/inorgdon-live-snippets-v2.tsv --delay 17
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 21 verified in abstracts, 11 absent from abstracts, 4 unresolved. The comparison
    uses the corrected enzyme study, intact-cell observations, two reviewed protein
    records and independent measurements of alternative donors. The live abstract
    service returned HTTP 503, HTTP 504 and gateway timeouts across 3 attempts. The
    final check left 1 reference unresolved. The retained sources provide the evidence
    for the excerpts.
  target_ids:
  - METPO:1000649
  command: just verify-snippets --record .temp/causal-20261210/inorgdon-record-draft-v2.yaml
    --out .temp/causal-20261210/inorgdon-live-snippets-v3.tsv --delay 27
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.1704504114
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, last
    three sentences
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The authors report three-electron oxidation to nitric oxide by HAO. In
    the aerobic assay they attribute nitrite formation to oxidation of nitric oxide
    by oxygen.
  snapshot_sha256: cd8ed3364229e637635bbf8a3773ed1d4a57eb9713581036732e83f957256ea7
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/aem.02173-22
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cell
    suspension observations
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: Removing detectable nitric oxide did not immediately stop ammonia oxidation
    in either bacterium examined. The measurements in N. europaea show different amounts
    of free nitric oxide relative to net nitrite production.
  snapshot_sha256: 832920bf0decf86eb56a290b56662f28d48709db7f1a93a1e9c40efeca5dde28
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.1812827115
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6126776/ — Correction, original
    paper identifier and expression 3
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: context_only
  summary: The authors replace an expression involving nitric oxide formation and
    revise its free-energy interpretation. The corrected text still treats subsequent
    oxidation as a separate step.
  snapshot_sha256: f0c173258a9b98fd16f2b1aac29ec16e954003396ee714eceb814a7464cba6f7
- evidence_id: source-4
  kind: database
  reference: source:uniprot:q50925-json
  locator: https://rest.uniprot.org/uniprotkb/Q50925.json — Gene names, loci and sequence
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: context_only
  summary: Entry 156 maps a single 570-residue sequence, version 2, to hao1, hao2
    and hao3 in ATCC 19718.
  snapshot_sha256: abf2bf3c6df06840402f34ae76e445e3ad11cf81e8a4cfd64b4faa4a05422fc1
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1038/s41396-022-01265-0
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9381531.1/PMC9381531.1.xml
    — Introduction, paragraph 1
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The review of prior physiology describes aerobic nitrite oxidation by nitrite
    oxidoreductase in Nitrospira. It distinguishes use of other donors from this conversion.
  snapshot_sha256: 2340832eccf889737af6e6718d8a46638c682eb3bba3e075e0545b0233fcb4bc
- evidence_id: source-6
  kind: database
  reference: source:uniprot:q04507-json
  locator: https://rest.uniprot.org/uniprotkb/Q04507.json — Names, organism and gene
    mappings
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: context_only
  summary: The reviewed ATCC 19718 entry covers both amoA1 at NE0944 and amoA2 at
    NE2063. The two loci share one accession.
  snapshot_sha256: 2846f6cf32a662a26a28675fa896f85b7b130829b40e40630daf88ec87bbee76
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/jb.175.8.2436-2444.1993
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first
    two sentences
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The authors report two copies of the gene for the 32 kDa polypeptide and
    provide the complete sequence of one.
  snapshot_sha256: 596ad39a6a52e0e33c31820d52f79a65a8fe34f6245af3a66c0495d00b9bf453
- evidence_id: source-8
  kind: authority
  reference: doi:10.1016/s0005-2728(00)00171-7
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — First equation
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The AMO reaction consumes ammonia, molecular oxygen and electrons and produces
    hydroxylamine.
  snapshot_sha256: 0f82d60b3512718fc4576899996e3828dc4d6c5f9977aff17fc66aab302e2109
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/jb.188.4.1473-1488.2006
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, organism
    and metabolism
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: Thiobacillus denitrificans ATCC 25259 is described as a sulfur oxidizer
    that can couple donor oxidation to denitrification.
  snapshot_sha256: 1d7985d201a492322b030f17cc21659085774a44c32ae77c8d15d319d61d3681
- evidence_id: source-10
  kind: primary_source
  reference: DOI:10.1128/JB.00568-06
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1595532/ — Abstract and metabolic
    activity measurements in Methods, retained text lines 150 and 164
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The study compared thiosulfate use by Thiobacillus denitrificans under
    aerobic and denitrifying conditions. The authors measured thiosulfate, sulfate
    and nitrate and reported comparable thiosulfate oxidation rates.
  snapshot_sha256: 21a41f01e4dda95321818a1278223c1b547a7e14b54f301a5beec136d6902fa1
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1128/jb.185.9.2759-2773.2003
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first
    sentence
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The authors describe growth supported by energy and reducing equivalents
    obtained from net ammonia oxidation to nitrite.
  snapshot_sha256: a677c1f4cbd8df6924c1084380cdb0ce5bfa2270b9af9ce0d16e8203f08c2345
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/aem.00294-16
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, organism
    and physiological response
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: Oxidation of ammonia supplies energy for growth on carbon dioxide. The
    authors distinguish maintenance costs from energy available for growth.
  snapshot_sha256: e8a16db8a56c177718dbc7df6aeaf2524eb6dac12fab5ea9bc7c54ae133a086f
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1186/1471-2180-10-229
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2942843.1/PMC2942843.1.xml
    — Introduction
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: Oxidation of ferrous iron and reduced inorganic sulfur compounds supplies
    energy and reducing power. This is background in the operon study.
  snapshot_sha256: c979ae599f80451a58a0bdfd7edc1cd5070ac00d137fb78a003b5314ea922d7c
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1074/jbc.m115.657551
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, reduction
    and reoxidation
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The periplasmic carriers and membrane cytochrome monitored in cells were
    reduced as iron(II) was supplied and reoxidized in an oxygen-dependent process.
  snapshot_sha256: 0c7735c444e6992ba07646ab6d0afcad60c7c21e4394d6cb85873f5df48dd004
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1186/s12934-022-01962-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9636797.1/PMC9636797.1.xml
    — Introduction, organism description
  accessed_at: '2026-12-18T03:25:46.864067Z'
  support: supports
  summary: The paper names hydrogen as electron donor, oxygen as acceptor and the
    Calvin cycle as the route of carbon dioxide fixation.
  snapshot_sha256: f5096aadb23f5b1830b1bf3b99e28d5a8062869704cc4665b511b9329d5ef4a0
assessments:
- assessment_id: definition
  area: identity
  topic: What makes these organisms lithotrophic
  outcome: supported
  summary: Ammonia, ferrous iron and hydrogen can supply energy. In each case inorganic
    donor oxidation establishes the relevant nutritional role. The requirement does
    not extend to a particular source of carbon.
  target_ids:
  - METPO:1000649
  evidence_ids:
  - source-11
  - source-13
  - source-15
- assessment_id: amo
  area: grounding
  topic: The first oxidation
  outcome: supported
  summary: An alpha subunit sequence maps to two amoA loci. The reaction of the assembled
    enzyme consumes oxygen and produces hydroxylamine. The review of electron transfer
    supplies the first reaction and evidence for respiration.
  target_ids:
  - METPO:1000649
  evidence_ids:
  - source-6
  - source-7
  - source-8
- assessment_id: hao
  area: grounding
  topic: Assignment of hydroxylamine oxidoreductase
  outcome: supported
  summary: The reviewed sequence maps to three hao genes. Its functional summary gives
    the historical endpoint of nitrite. Direct measurements found a three-electron
    oxidation to nitric oxide. The correction concerns an energetic expression.
  target_ids:
  - METPO:1000649
  evidence_ids:
  - source-4
  - source-1
  - source-3
- assessment_id: net
  area: graph
  topic: Nitrite in cells and nitric oxide in assays
  outcome: supported
  summary: The cell study did not require freely released nitric oxide as an intermediate.
    Nitrite remains the endpoint of the overall process. The assignment to individual
    reactions is deliberately incomplete.
  target_ids:
  - METPO:1000649
  evidence_ids:
  - source-2
  - source-12
  - source-1
- assessment_id: donors
  area: graph
  topic: Alternative energy sources
  outcome: supported
  summary: Nitrospira oxidized hydrogen and expressed nitrite oxidoreductase. A separate
    study detected changes in respiratory carriers and formation of ferric ions in
    Acidithiobacillus. These observations belong to separate branches.
  target_ids:
  - METPO:1000649
  evidence_ids:
  - source-5
  - source-14
- assessment_id: sulfur
  area: graph
  topic: The measured sulfur conversion
  outcome: supported
  summary: The Thiobacillus genome establishes a range of possible sulfur oxidation
    functions. Independent turnover measurements support thiosulfate oxidation to
    sulfate with nitrate respiration. GO:0019416 describes a different product.
  target_ids:
  - METPO:1000649
  evidence_ids:
  - source-9
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 36 excerpt occurrences matched the retained sources. The manifest covers
    15 files, with 15 locally imported with publication pending. Each record has its
    own event history and a linked source revision. The check compared generated pages
    and search entries with the written records.
  target_ids:
  - METPO:1000649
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
findings: []
actions: []
links:
- research/lithotrophic-causal-sources-2026-12-18.json
- research/lithotrophic-causal-research-2026-12-18.md
- history/records/lithotrophic/2026-12-18T032917Z-codex-f4a60a.yaml
limitations:
- The direct product in the enzyme assay is nitric oxide. Whether it must become a
  free intermediate in cells remains unresolved.
- The two sequence records each cover several loci. Neither identifies the copy responsible
  for a particular measurement.
- The sulfur comparison is available as a retained rendering of the article. It does
  not resolve flux through individual Sox proteins.
tags:
- microbiology
- microbial-physiology
- lithotrophic
- primary-evidence
```
