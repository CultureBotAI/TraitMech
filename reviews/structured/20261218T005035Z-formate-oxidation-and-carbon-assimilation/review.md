# Where methanol carbon goes in two methylotrophs

- Review: 20261218T005035Z-formate-oxidation-and-carbon-assimilation
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T05:42:40Z
- Finished UTC: 2026-12-18T00:50:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Methylorubrum extorquens AM1 channels most methanol carbon through formate. Bacillus methanolicus MGA3 can assimilate formaldehyde into a sugar phosphate.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c5ffae84c322b460fae99e1e387dd06983d73478.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000651 | data/traits/physiology/methylotrophic.yaml | maintained | methylotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000651 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000651 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000651 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000651 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000651 | The source check verified 17 retained files and 34 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000651 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000651 | The live reference check passed for UniProtKB:P16027. |
| live-abstract-attempt-1 | failed | False | METPO:1000651 | 34 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000651 | 34 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000651 | 33 unresolved, 1 verified in abstracts. The full AM1 studies resolve the main branch point and the enzyme measurements. The Bacillus studies offer separate evidence from isotope labeling and protein abundance. Bibliographic metadata for the chapter establish the organism only. The live abstract service returned timeouts and HTTP 503 across 3 attempts. The final check left 12 references unresolved. The retained sources provide the evidence for the excerpts. |
| Follow-up comparison with indexed abstracts | passed | False | METPO:1000651 | Europe PMC matched 16 of 34 excerpts in indexed abstracts. The indexed abstracts did not contain 18 excerpts. The original sources support all 34 excerpts. The manifest preserves the earlier index checks. |

## Scientific And Domain Assessments

### What constitutes methylotrophic growth

identity: supported. Targets: METPO:1000651.

The species review identifies growth using reduced single-carbon compounds. In the AM1 enzyme study methanol serves as sole carbon source. Mere oxidation of an alcohol or a gene prediction does not establish this capacity.

### Which AM1 protein oxidizes methanol

grounding: supported. Targets: METPO:1000651.

The gene paper identifies moxF as encoding the large chain. The sequence record also uses mxaF. Structural evidence supports the quinone cofactor. The requirement for this particular calcium-dependent enzyme changes with the availability of lanthanum.

### Why formate appears at a branch point

graph: supported. Targets: METPO:1000651.

The AM1 flux analysis favors a route through formate before assimilation. Carbon reaches a folate carrier or is oxidized to carbon dioxide. Cells missing the three enzymes examined in the early study retained some oxidation capacity. The later study followed labeled formate to carbon dioxide and identified a fourth system.

### How a two-carbon acceptor is regenerated

graph: supported. Targets: METPO:1000651.

A folate derivative donates a carbon unit to glycine. Transfer of the amino group from serine to glyoxylate regenerates glycine and releases hydroxypyruvate. AM1 gene and enzyme studies support the transaminase and downstream reductase.

### Where the second organism differs

graph: supported. Targets: METPO:1000651.

A soluble NAD-dependent enzyme can produce formaldehyde in Bacillus. Proteomics identifies changes with carbon supply. Dynamic isotope labeling independently supports assimilatory and dissimilatory use of the sugar phosphate pathway.

### Which earlier sources have narrower scope

identity: supported. Targets: METPO:1000651.

The aromatic alcohol study examines a different organism. The Cytobacillus paper reports pathway predictions. The chapter record concerns an enzyme from Methylosinus. The AM1 and MGA3 studies supply direct evidence for the selected reactions.

### Source coverage and record history

provenance: supported. Targets: METPO:1000651.

All 34 excerpt occurrences matched the retained sources. The manifest covers 17 files, with 4 locally imported with publication pending, 13 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/0378-1119(90)90457-3; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, assignment of moxF | supports | The AM1 study assigns moxF to a large subunit of methanol dehydrogenase. |
| source-2 | source:uniprot:p16027-json; https://rest.uniprot.org/uniprotkb/P16027.json — Reviewed entry, gene and references | context_only | The older gene name moxF and synonym mxaF identify one AM1 protein. The entry cites the original AM1 gene paper. |
| source-3 | doi:10.1007/s00253-014-6240-3; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first sentence | supports | A reduced C1 compound such as methanol can supply both carbon and energy for growth. |
| source-4 | doi:10.1128/jb.00228-08; https://pmc.ncbi.nlm.nih.gov/articles/PMC2447001/ — Introduction and Figure 1 | supports | Methanol carbon can reach formate via formaldehyde. The authors contrast direct formaldehyde condensation with processing through formate. |
| source-5 | doi:10.1371/journal.pone.0013001; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2948502/fullTextXML — Introduction, three stages | supports | Methanol oxidation occurs in the periplasm. Formaldehyde carbon reaches formate on a pterin carrier and can enter the serine cycle via methylene tetrahydrofolate. |
| source-6 | doi:10.3389/fbioe.2021.787791; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8741260/fullTextXML — Introduction, routes of formaldehyde assimilation | supports | The authors distinguish serine, ribulose monophosphate and xylulose monophosphate routes. They describe the paired synthase and isomerase in the ribulose monophosphate route. |
| source-7 | doi:10.1107/s0907444904026964; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, crystal structure | supports | The authors resolve the PQQ cofactor within the enzyme and report its ring conformation. |
| source-8 | doi:10.1128/jb.176.7.1957-1968.1994; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, gene assignment | supports | The authors report hprA sequence and associate sgaA with serine glyoxylate aminotransferase. |
| source-9 | doi:10.1111/mmi.13200; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, isotope experiments | supports | Dynamic carbon labeling supported conversion of formaldehyde by both assimilation and dissimilation through the ribulose monophosphate cycle. |
| source-10 | doi:10.1002/pmic.201300515; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, physiological background | supports | The authors describe a facultative methylotroph with a soluble NAD-dependent enzyme and the ability to grow on methanol alone. |
| source-11 | doi:10.1128/jb.186.1.22-28.2004; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, growth phenotypes | supports | Any one of the three systems studied supported growth on formate. Even cells lacking all three could grow on methanol. |
| source-12 | doi:10.1128/jb.00937-15; https://pmc.ncbi.nlm.nih.gov/articles/PMC4859578/ — Introduction, large subunit | supports | MxaF binds calcium and PQQ. The authors describe methanol oxidation to formaldehyde in the periplasm. |
| source-13 | doi:10.1128/msphere.00685-24; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11520305/fullTextXML — Abstract, organism and substrate | context_only | The main experiment uses a nonmethylotroph growing with 2-phenylethanol. |
| source-14 | doi:10.1007/s00284-022-03141-8; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, genome annotation | context_only | The authors infer potential for two routes of one-carbon assimilation from the BNO1 genome. |
| source-15 | doi:10.1016/b978-0-443-13307-7.00014-1; https://api.crossref.org/works/10.1016/B978-0-443-13307-7.00014-1 — Title and metadata | context_only | The chapter concerns methanol dehydrogenase regulation in Methylosinus trichosporium OB3b. The indexed record has no abstract. |
| source-16 | doi:10.1128/msystems.00248-24; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11237726/fullTextXML — Pangenome survey, serine pathway | supports | The survey reports widespread occurrence of the aminotransferase and reductase and describes isozyme diversity. |
| source-17 | doi:10.1128/jb.01229-07; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, carbon tracer | supports | Cells lacking three recognized enzymes still produced labeled carbon dioxide from labeled formate. They could still grow on methanol despite losing growth on formate. |

## Limits And Additional Notes

- The need for the MxaF subunit in AM1 depends on metal availability. A study of aromatic alcohol use in Pseudomonas supplies background on a different organism.
- The early formate study examined three enzyme systems. The later study identified a fourth and demonstrated residual formate oxidation.
- The serine cycle reactions shown cover entry and regeneration of glycine. Other reactions maintain the supply of glyoxylate and provide additional carbon.
- In MGA3, the ribulose monophosphate cycle can also support dissimilation. The graph shows the assimilatory route.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T005035Z-formate-oxidation-and-carbon-assimilation
kind: record
repository: culturebotai/TraitMech
title: Where methanol carbon goes in two methylotrophs
started_at: '2026-12-17T05:42:40Z'
finished_at: '2026-12-18T00:50:35Z'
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
summary: Methylorubrum extorquens AM1 channels most methanol carbon through formate.
  Bacillus methanolicus MGA3 can assimilate formaldehyde into a sugar phosphate.
source:
  git_revision: c5ffae84c322b460fae99e1e387dd06983d73478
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
    sha256: 48f116659233617c0eef1b1db4cb858e7aa67f7fdd9bb7ed8b88b265e704a4a1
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
  - path: data/traits/physiology/methanotrophic.yaml
    sha256: 8e419ac7f2914f097e793bd2406089c33d0783ad1b3e8ec0fce81ae5a2ac0717
    role: context
  - path: data/traits/physiology/methylotrophic.yaml
    sha256: e5383d687d6ed9b8bb8d07708b7240320c0b793013078119348ca6ea7dbbae60
    role: target
  - path: data/traits/physiology/mixotrophic.yaml
    sha256: e8bb5cdf85ac3cdfbf4d165103dd91474b652bcf99a0de5b563f2c8f72cdd0a2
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
  - path: history/records/methanotrophic/2026-08-31T111601Z-codex-e4fa78.yaml
    sha256: 75b643683cc1253eb47ecda1aab8737c39c2c4d07e70b4aaff90c748bcccb4a9
    role: context
  - path: history/records/methylotrophic/2026-08-31T111602Z-codex-d2587e.yaml
    sha256: 7bc4ce3681fc11803e37f03a74634ab20577edeee068ff1f1b876dbf5b16f7c2
    role: context
  - path: history/records/methylotrophic/2026-12-17T232544Z-codex-9649b6.yaml
    sha256: 887ebeb62fc8b420c94db77dfc0718d237c08e26b4f8a96eb8f74a594eddc546
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 17ffff1220a344b247660f900a2372b8cfda32a80d7f86f1f0061938ad8ddf8d
    role: context
  - path: pages/category/physiology.html
    sha256: 27d8eae3c020deabd6111a3d810741ac79a77f94e94fb386bf0d54922a3a3b38
    role: context
  - path: pages/data/traits.json
    sha256: 883cb6419e0a59ee679ea9fca390322a48e2d7ebc8be185b5563d4798473c89a
    role: context
  - path: pages/traits/physiology/methylotrophic.html
    sha256: 6cfd8975f970ddb1c68cd2ec1e8dfd5fe485f65c9bd88b3c1b9d1f596391917a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 487a6d34c8d83058c0b0641536bb3e6b21c1022108f4b633839f0a8b14a088f3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: badcc14bdf55e7ac47a7ce664a27c5a0725a799279f44e56580b9cf72c5b77fe
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4f86a9bfa3af32c65090964cab8f26a3430e36a5a845e8cb33e3ac0f9d570057
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2600b86919369374618ce8a7b58d435a8ea645fed6b1064883c79a022ee9b3d6
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 563067a214d254cb7f69c5935b6ddd632b898787eadfb210eb80ce60a8f3abb2
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c4623b37877cebc14076aba3de33d373c7e126160a20b61b13ecd34452849175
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
    sha256: 969338c99864c8f5624370de931640a4c509aaa357760ebbc6f4488f547c19ce
    role: context
  - path: research/carbon-fixation-cbb-causal-research-2026-12-12.md
    sha256: abb73b62a2b631ae66b6417d0d5cd35c1511627eb2a0312a7387719340f71efe
    role: context
  - path: research/carbon-fixation-cbb-causal-sources-2026-12-12.json
    sha256: 09214c0951e7955473da48158bd004f55968717a15474aa51259288497bc1ec9
    role: context
  - path: research/iron-oxidation-causal-sources-2026-12-11.json
    sha256: 8f27f9270f12fe548c65529b673194fd001357ec60c614a597bf071259fa45d1
    role: context
  - path: research/methanol-causal-sources-2026-12-11.json
    sha256: d90e1ae28d838f50f0989bef6838b6be0615d2dc16c937ec8da3c6950b2ef020
    role: context
  - path: research/methylotrophic-causal-research-2026-12-17.md
    sha256: 64e6b44df18ae4a02b0fed5ae5e27282af5438e939516ff9513178f97d93ab85
    role: context
  - path: research/methylotrophic-causal-sources-2026-12-17.json
    sha256: c3afcec0e7bf5ed5d89388051e976ac4cb6ca77534501da1384a68c93d19965f
    role: context
  - path: research/pexophagy-causal-sources-2026-12-14.json
    sha256: 6efbbbfb7c2531821122219648ec8ec808cf351805f1e007336a5d06b1aca170
    role: context
  - path: research/phagotrophy-causal-sources-2026-12-14.json
    sha256: f4700a5dcbe73935002576f150db9052f482cbcb33d4b289330cb8a5c8f1205a
    role: context
  - path: research/photoautotrophic-causal-sources-2026-12-12.json
    sha256: 597d88b7103a9c995d6eeb129019b5754f19cccb6bf2c63af3eafe0a66d6c282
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
  - path: research/phototrophic-causal-sources-2026-12-12.json
    sha256: f3053e30ffb7f403405fe2e7627a26c0963a707927a1a186e69fb8d9a390e67d
    role: context
  - path: research/reductive-tca-causal-research-2026-12-12.md
    sha256: bba6bc495bd0ede2e39542bf5b9a4bb15b60e485b467c326c3f7fb1c1c6c1a92
    role: context
  - path: research/reductive-tca-causal-sources-2026-12-12.json
    sha256: 7092b375d712944b286c0b5b0596cebae1ae779c62d01beb56c5338998263dae
    role: context
  - path: research/three-hydroxypropionate-bicycle-causal-research-2026-12-12.md
    sha256: 1c477d4a8c21a71ed2b25154a5ca2c61465b15d6550d42526f40c87c832fe937
    role: context
  - path: research/three-hydroxypropionate-bicycle-causal-sources-2026-12-12.json
    sha256: f6fcd2fd78a3e701e230a2a2a98b544445cda205073c0322facca9a5e7621f1d
    role: context
  - path: research/traits/ecology/endosymbiosis-deep-research-falcon.md
    sha256: 820d08acd650d7cc907ed2174a4d3c8e91b1b72807e5de0ea1d22cf3b08dab8d
    role: context
  - path: research/traits/environment/facultatively_acidophilic-deep-research-falcon.md
    sha256: befabd655371153fb4506a76d90899d468d470644d0a44b9bd8f501f18e46719
    role: context
  - path: research/traits/environment/obligately_acidophilic-deep-research-falcon.md
    sha256: b3bdab20d6bce87d55b4d08850f5125f2d32127a3536cc41e937d132158394b8
    role: context
  - path: research/traits/environment/ph_delta_very_low-deep-research-falcon.md
    sha256: a79d5e0b939e89852167ffff769b51b22942180ea448e84b226ba8639e9fac09
    role: context
  - path: research/traits/environment/ph_optimum_mid1-deep-research-falcon.md
    sha256: 03536cd2526a154ee64144724d160f542ac1c01a52585a3822c61b00320995c0
    role: context
  - path: research/traits/environment/ph_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 0a8c037495ad9253ad9778e004c19ff04b272a14cca3f9177be90e9a864d8751
    role: context
  - path: research/traits/genomics/genome_streamlining-deep-research-falcon.md
    sha256: e6d557128f7485c7396a2a3fd0d0428e4567ac9dd486242912fd84bae2e24792
    role: context
  - path: research/traits/metabolism/acetogenesis-deep-research-falcon.md
    sha256: aedfc63b2c3e312527f9a3f0df5a5d9b159a824c283fb22c07bc2297e7d8e460
    role: context
  - path: research/traits/metabolism/aerobic_respiration-deep-research-falcon.md
    sha256: e2e3062f2c310e5f438c01eea2cdc0b4e34326ab0e47e00a8f50d38e28c4b8ef
    role: context
  - path: research/traits/metabolism/anaerobic_oxidation_of_methane-deep-research-falcon.md
    sha256: 58a3d349410fcb97257da915047e98e7d545266d72b08cec566c3a83b241d5db
    role: context
  - path: research/traits/metabolism/anoxygenic_photosynthesis-deep-research-falcon.md
    sha256: ee0c3c9aab5d849681d4272e787489e3946a1b94ce74e7785d6728de29646dd7
    role: context
  - path: research/traits/metabolism/calvin_benson_bassham_cycle-deep-research-falcon.md
    sha256: a897121e4afd41bcf86e736a883a553102b24e49ab443c7d888d68a2f3c4686b
    role: context
  - path: research/traits/metabolism/carbon_fixation-deep-research-falcon.md
    sha256: 8342c5b0fd79ba3376826555388ba98f9bbf2139b3865369289fed9fc000e1a4
    role: context
  - path: research/traits/metabolism/chitinolysis-deep-research-falcon.md
    sha256: 087085ec44960eedfecaecf64565171f81c6d0cc1831ac5bba28547fe55903b3
    role: context
  - path: research/traits/metabolism/denitrification-deep-research-falcon.md
    sha256: d84320369a2ecbe0a972cfd28dc6cbfd3f7f7249af0c4aa7b5bc8cd3cdd0d2e9
    role: context
  - path: research/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: ec228125a053247b8b732c2cd957c5e86a2faba4e123e829198d3240b2c30e5c
    role: context
  - path: research/traits/metabolism/electron_transfer-deep-research-falcon.md
    sha256: 796bd8d89fcdf7933dccf1d1beeb55c811e39ebaaedd2282629413f3ed159aa4
    role: context
  - path: research/traits/metabolism/iron_oxidation-deep-research-falcon.md
    sha256: 514e4fa73fbb8166d8c1134c83fafc2ded39590c187f9a6b90196184a50b168a
    role: context
  - path: research/traits/metabolism/methanogenesis-deep-research-falcon.md
    sha256: ffa0ee4cf8003190b8acf904e17f12b1b5a1ca2b59e6353b4fc90c0049aff69e
    role: context
  - path: research/traits/metabolism/reductive_tca_cycle-deep-research-falcon.md
    sha256: f233b85519833aaa3ea846db58d7aae54b9b91312a9aa4a1a98e639b3cc45736
    role: context
  - path: research/traits/metabolism/respiration-deep-research-falcon.md
    sha256: d7e48eecdfc2ed624424f1218c566f1c74921789aa13cf540372678d7ddcf57f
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
  - path: research/traits/morphology/pink_pigmented-deep-research-falcon.md
    sha256: b96e0a4c72caaf483ebe898cff0f826ca8142f75ab344a939d3369ab81dcbfb0
    role: context
  - path: research/traits/morphology/polyphosphate_granule-deep-research-falcon.md
    sha256: 65aa95188edbc181aac1056c2df4dfb5a3e3e1f9adc72543154cc2897c918bf4
    role: context
  - path: research/traits/physiology/autotrophic-deep-research-falcon.md
    sha256: e8b2d51357f6121f37ef0a720f32d6fda59b4b27d6e50d498b846c18666e8a6f
    role: context
  - path: research/traits/physiology/autotrophic-edison-literature-meta.yaml
    sha256: 844d38459783dc5c867b316385112f2dfd31c17ad5851286667461b6b76e5d78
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
  - path: scripts/add_kleptoplasty_trait.py
    sha256: fcfab3e0948fa53f820f8ddfecd020ffb7390c47b7bd368e44e4a25284fe4b5e
    role: context
  - path: scripts/add_methyl_based_methanogenesis_trait.py
    sha256: 6c6647b74ec5d41521e168a2ce410e102a298982fa043fac5ef39ff305de17fc
    role: context
  - path: scripts/add_phagotrophy_trait.py
    sha256: b56b40117b4eeef96948f27dfd97cbe07e3f84a88954f5edfbd2ead018f399dc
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
  - path: scripts/audit_research_groundings.py
    sha256: a48e12292096856bc351bbacf0a5d02f2b65141be964612940afb3e5105374b6
    role: context
  - path: scripts/connect_final_physiology_graphs_183.py
    sha256: aa71499dffffdb32af6dd2de2c64b3f719a859bdd5fa1f705d3e22e2a60d8703
    role: context
  - path: scripts/connect_metabolism_pathway_spines_183.py
    sha256: 42b34f03b893a3bf7a57beb4167553f89d7cf4cb1b066b3039c5d770f495d6c3
    role: context
  - path: scripts/connect_remaining_physiology_graphs_183.py
    sha256: 4a238c2582772e54ccfb887eb7457e9008e89abbaaa7d9807ce13299cf6da0ea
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
  path: data/traits/physiology/methylotrophic.yaml
  target_id: METPO:1000651
  label: methylotrophic
  ownership_note: Check methanol oxidation and carbon assimilation in different methylotrophs.
    Distinguish the substrate of each activity from the entry point into a pathway.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000651
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: These are examples of growth on methanol. Other reduced one-carbon substrates
      can enter different reactions.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000651
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000651
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000651
  command: uv run --offline python .temp/causal-20261210/inspect_onecarbon_final_v1.py
    onecarbon v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000651
  command: uv run --offline python .temp/causal-20261210/verify_onecarbon_products_v58.py
    onecarbon v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 17 retained files and 34 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1000651
  command: uv run --offline python .temp/causal-20261210/verify_onecarbon_carbon_sources_v58.py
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
  - METPO:1000651
  command: uv run --offline python .temp/causal-20261210/check_onecarbon_candidates_v58.py
    onecarbon check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P16027.
  target_ids:
  - METPO:1000651
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/methone-canary --out .temp/causal-20261210/methone-canary-uniprot.tsv
    --accession P16027
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 34 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000651
  command: just verify-snippets --record .temp/causal-20261210/methone-record-draft.yaml
    --out .temp/causal-20261210/methone-live-snippets.tsv --delay 73
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 34 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000651
  command: just verify-snippets --record .temp/causal-20261210/methone-record-draft.yaml
    --out .temp/causal-20261210/methone-live-snippets-v2.tsv --delay 145
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 33 unresolved, 1 verified in abstracts. The full AM1 studies resolve the
    main branch point and the enzyme measurements. The Bacillus studies offer separate
    evidence from isotope labeling and protein abundance. Bibliographic metadata for
    the chapter establish the organism only. The live abstract service returned timeouts
    and HTTP 503 across 3 attempts. The final check left 12 references unresolved.
    The retained sources provide the evidence for the excerpts.
  target_ids:
  - METPO:1000651
  command: just verify-snippets --record .temp/causal-20261210/methone-record-draft.yaml
    --out .temp/causal-20261210/methone-live-snippets-v3.tsv --delay 217
  exit_code: 2
  expected_exit_code: 0
- check_id: curated-abstract-recheck
  name: Follow-up comparison with indexed abstracts
  status: passed
  required: false
  summary: Europe PMC matched 16 of 34 excerpts in indexed abstracts. The indexed
    abstracts did not contain 18 excerpts. The original sources support all 34 excerpts.
    The manifest preserves the earlier index checks.
  target_ids:
  - METPO:1000651
  command: just verify-snippets --record data/traits/physiology/methanotrophic.yaml
    --record data/traits/physiology/methylotrophic.yaml --record data/traits/physiology/mixotrophic.yaml
    --out .temp/causal-20261210/onecarbon-abstract-recheck-v96.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/0378-1119(90)90457-3
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, assignment
    of moxF
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: The AM1 study assigns moxF to a large subunit of methanol dehydrogenase.
  snapshot_sha256: 47c30441858caa96c5741679f6742ca90eb8f537670118ce5b9ab20511a8c7c9
- evidence_id: source-2
  kind: database
  reference: source:uniprot:p16027-json
  locator: https://rest.uniprot.org/uniprotkb/P16027.json — Reviewed entry, gene and
    references
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: context_only
  summary: The older gene name moxF and synonym mxaF identify one AM1 protein. The
    entry cites the original AM1 gene paper.
  snapshot_sha256: 27420e90a3a5031ad791518f580900140677c0411c4a3ad81c138f708223ffde
- evidence_id: source-3
  kind: authority
  reference: doi:10.1007/s00253-014-6240-3
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first
    sentence
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: A reduced C1 compound such as methanol can supply both carbon and energy
    for growth.
  snapshot_sha256: 937851c56fdcd32d44f74b11a875b3930b73e2319f64bf6631f4e625fcfecd4d
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/jb.00228-08
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2447001/ — Introduction and Figure
    1
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: Methanol carbon can reach formate via formaldehyde. The authors contrast
    direct formaldehyde condensation with processing through formate.
  snapshot_sha256: 32c079b7bac4ae0d30d93b4b168cfe3a83934d2180fd46534094434b8fa3e890
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1371/journal.pone.0013001
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2948502/fullTextXML
    — Introduction, three stages
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: Methanol oxidation occurs in the periplasm. Formaldehyde carbon reaches
    formate on a pterin carrier and can enter the serine cycle via methylene tetrahydrofolate.
  snapshot_sha256: 93d854fb2828ef65c93ce9cb094facba99d6e42ead7e1f8a7f4a2b5f6ee0457c
- evidence_id: source-6
  kind: authority
  reference: doi:10.3389/fbioe.2021.787791
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8741260/fullTextXML
    — Introduction, routes of formaldehyde assimilation
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: The authors distinguish serine, ribulose monophosphate and xylulose monophosphate
    routes. They describe the paired synthase and isomerase in the ribulose monophosphate
    route.
  snapshot_sha256: c0953d685b9214901c4fc4bade05356c9689bbcec84ae8699583fc8c32dda65d
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1107/s0907444904026964
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, crystal
    structure
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: The authors resolve the PQQ cofactor within the enzyme and report its ring
    conformation.
  snapshot_sha256: 7d4c3c9afb1c2a1d355bf6d01d8cf29a95f5898fe23f3dbe60fb9560e510b382
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1128/jb.176.7.1957-1968.1994
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, gene
    assignment
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: The authors report hprA sequence and associate sgaA with serine glyoxylate
    aminotransferase.
  snapshot_sha256: dd5ca58f5752582e87bb037052fa29e1cafdd19423d43e10c463b276343d1b6d
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1111/mmi.13200
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, isotope
    experiments
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: Dynamic carbon labeling supported conversion of formaldehyde by both assimilation
    and dissimilation through the ribulose monophosphate cycle.
  snapshot_sha256: 3c5d75093a63f843bdf1a483ece4ca4505819c630300ab673b0556c833acf9e6
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1002/pmic.201300515
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, physiological
    background
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: The authors describe a facultative methylotroph with a soluble NAD-dependent
    enzyme and the ability to grow on methanol alone.
  snapshot_sha256: 17254ef3a867772e887638a43a74b2fd62bdc3edc29da3d5eb8f5c03edfa24a7
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1128/jb.186.1.22-28.2004
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, growth
    phenotypes
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: Any one of the three systems studied supported growth on formate. Even
    cells lacking all three could grow on methanol.
  snapshot_sha256: 79cc1e9d663afbed212e6d8e75f7f2f0c9cdc5889e60021cfa4c04bb7709220a
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/jb.00937-15
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4859578/ — Introduction, large
    subunit
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: MxaF binds calcium and PQQ. The authors describe methanol oxidation to
    formaldehyde in the periplasm.
  snapshot_sha256: 65b29a8a10fb15468abaa07eed5e13fc5e8c788e2dfc18a56cc53040362646be
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1128/msphere.00685-24
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11520305/fullTextXML
    — Abstract, organism and substrate
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: context_only
  summary: The main experiment uses a nonmethylotroph growing with 2-phenylethanol.
  snapshot_sha256: 504ed1961ae37b4f2750a14655f51d12d937ec27d32e4a6c5f8552165ad5fdf6
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1007/s00284-022-03141-8
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, genome
    annotation
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: context_only
  summary: The authors infer potential for two routes of one-carbon assimilation from
    the BNO1 genome.
  snapshot_sha256: dd74bd5009df8e34530591783c80f47303389d01a09eae97d87a9442eefea5e1
- evidence_id: source-15
  kind: database
  reference: doi:10.1016/b978-0-443-13307-7.00014-1
  locator: https://api.crossref.org/works/10.1016/B978-0-443-13307-7.00014-1 — Title
    and metadata
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: context_only
  summary: The chapter concerns methanol dehydrogenase regulation in Methylosinus
    trichosporium OB3b. The indexed record has no abstract.
  snapshot_sha256: 267d31734a9da1466cab856508613e975e125ca1eba0000b3a7c496977638215
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1128/msystems.00248-24
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11237726/fullTextXML
    — Pangenome survey, serine pathway
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: The survey reports widespread occurrence of the aminotransferase and reductase
    and describes isozyme diversity.
  snapshot_sha256: c0d19a2790a84d782ae03b7aa7fca74994c2568b13ed969e1a4bd80246750caa
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1128/jb.01229-07
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, carbon
    tracer
  accessed_at: '2026-12-17T23:21:24.511324Z'
  support: supports
  summary: Cells lacking three recognized enzymes still produced labeled carbon dioxide
    from labeled formate. They could still grow on methanol despite losing growth
    on formate.
  snapshot_sha256: c32d57a7b48a1c28e28953d1e5b950981d746ef9476388822ffd7870df916efa
assessments:
- assessment_id: scope
  area: identity
  topic: What constitutes methylotrophic growth
  outcome: supported
  summary: The species review identifies growth using reduced single-carbon compounds.
    In the AM1 enzyme study methanol serves as sole carbon source. Mere oxidation
    of an alcohol or a gene prediction does not establish this capacity.
  target_ids:
  - METPO:1000651
  evidence_ids:
  - source-3
  - source-5
- assessment_id: largechain
  area: grounding
  topic: Which AM1 protein oxidizes methanol
  outcome: supported
  summary: The gene paper identifies moxF as encoding the large chain. The sequence
    record also uses mxaF. Structural evidence supports the quinone cofactor. The
    requirement for this particular calcium-dependent enzyme changes with the availability
    of lanthanum.
  target_ids:
  - METPO:1000651
  evidence_ids:
  - source-1
  - source-2
  - source-7
  - source-12
- assessment_id: formate
  area: graph
  topic: Why formate appears at a branch point
  outcome: supported
  summary: The AM1 flux analysis favors a route through formate before assimilation.
    Carbon reaches a folate carrier or is oxidized to carbon dioxide. Cells missing
    the three enzymes examined in the early study retained some oxidation capacity.
    The later study followed labeled formate to carbon dioxide and identified a fourth
    system.
  target_ids:
  - METPO:1000651
  evidence_ids:
  - source-4
  - source-11
  - source-17
- assessment_id: cycle
  area: graph
  topic: How a two-carbon acceptor is regenerated
  outcome: supported
  summary: A folate derivative donates a carbon unit to glycine. Transfer of the amino
    group from serine to glyoxylate regenerates glycine and releases hydroxypyruvate.
    AM1 gene and enzyme studies support the transaminase and downstream reductase.
  target_ids:
  - METPO:1000651
  evidence_ids:
  - source-5
  - source-8
  - source-16
- assessment_id: bacillus
  area: graph
  topic: Where the second organism differs
  outcome: supported
  summary: A soluble NAD-dependent enzyme can produce formaldehyde in Bacillus. Proteomics
    identifies changes with carbon supply. Dynamic isotope labeling independently
    supports assimilatory and dissimilatory use of the sugar phosphate pathway.
  target_ids:
  - METPO:1000651
  evidence_ids:
  - source-10
  - source-9
  - source-6
- assessment_id: earlier
  area: identity
  topic: Which earlier sources have narrower scope
  outcome: supported
  summary: The aromatic alcohol study examines a different organism. The Cytobacillus
    paper reports pathway predictions. The chapter record concerns an enzyme from
    Methylosinus. The AM1 and MGA3 studies supply direct evidence for the selected
    reactions.
  target_ids:
  - METPO:1000651
  evidence_ids:
  - source-13
  - source-14
  - source-15
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 34 excerpt occurrences matched the retained sources. The manifest covers
    17 files, with 4 locally imported with publication pending, 13 awaiting receipt
    verification. Each record has its own event history and a linked source revision.
    The check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000651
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
- research/methylotrophic-causal-sources-2026-12-17.json
- research/methylotrophic-causal-research-2026-12-17.md
- history/records/methylotrophic/2026-12-17T232544Z-codex-9649b6.yaml
limitations:
- The need for the MxaF subunit in AM1 depends on metal availability. A study of aromatic
  alcohol use in Pseudomonas supplies background on a different organism.
- The early formate study examined three enzyme systems. The later study identified
  a fourth and demonstrated residual formate oxidation.
- The serine cycle reactions shown cover entry and regeneration of glycine. Other
  reactions maintain the supply of glyoxylate and provide additional carbon.
- In MGA3, the ribulose monophosphate cycle can also support dissimilation. The graph
  shows the assimilatory route.
tags:
- microbiology
- microbial-physiology
- methylotrophic
- primary-evidence
```
