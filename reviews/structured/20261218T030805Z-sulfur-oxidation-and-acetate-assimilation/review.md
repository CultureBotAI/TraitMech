# How sulfur oxidation can support growth on organic carbon

- Review: 20261218T030805Z-sulfur-oxidation-and-acetate-assimilation
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T06:51:39Z
- Finished UTC: 2026-12-18T03:08:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph traces electrons from reduced sulfur and distinguishes acetate carbon in biomass. A marine hydrogen oxidizer illustrates a second inorganic donor.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5878a3b4848ea69ccf44f733de6e724f9411f449.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000638 | data/traits/physiology/chemolithoheterotrophic.yaml | maintained | chemolithoheterotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000638 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000638 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000638 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000638 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000638 | The source check verified 11 retained files and 27 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000638 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000638 | The live reference check passed for UniProtKB:Q1J422. |
| live-abstract-attempt-1 | failed | False | METPO:1000638 | 27 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000638 | 27 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000638 | 27 unresolved. The native article and Figure 4 identify the isolate comparisons. The indexed abstracts distinguish thiosulfate responses from the separate SoxF evidence. The live abstract service returned HTTP 503 across 3 attempts. The final check left 7 references unresolved. The retained sources provide the evidence for the excerpts. |
| abstract-followup | passed | False | METPO:1000638 | Europe PMC resolved all 7 references in this record on a later attempt. The abstracts contain 8 of its 27 passages. The other 19 passages were verified directly in the cited originals. |

## Scientific And Domain Assessments

### Energy and carbon are different requirements

identity: supported. Targets: METPO:1000638.

The iron study describes the two roles. The Kentron study combines isotopes with evidence of organic compound transport and the absence of known fixation pathways. The symbiont evidence is indirect, while PSE-93 provides an isotope incorporation measurement.

### What the marine isolate incorporated

graph: supported. Targets: METPO:1000638.

The isolate incorporated labeled acetate into biomass. Nitrate reduction and acetate assimilation continued at lower rates without added sulfide. This supports a facultative contribution of the reduced inorganic substrate.

### Where sulfate formation was measured

graph: supported. Targets: METPO:1000638.

In the enrichment ENR_C4 some of the added sulfide appeared as sulfate. Nitrate remained stable in the absence of organic matter and declined when organic matter became available. The measurements concern the enrichment as a whole.

### Expression, yield and enzyme evidence

graph: supported. Targets: METPO:1000638.

MED193 showed greater yield on acetate with thiosulfate and higher expression of soxB and soxY. In a separate organism the SoxF comparison showed partial recovery of sulfur oxidation after complementation. A reconstituted system did not show that effect.

### The RB2256 reference and gas measurement

grounding: supported. Targets: METPO:1000638.

A locus in the figure caption ties the unreviewed sequence to the strain. The comparison between growing and stationary cells separates transcription from consumption of the gas. Neither observation establishes a specific quinone acceptor.

### Source coverage and record history

provenance: supported. Targets: METPO:1000638.

All 27 excerpt occurrences matched the retained sources. The manifest covers 11 files, with 7 locally imported with publication pending, 4 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41598-021-81412-3; https://pmc-oa-opendata.s3.amazonaws.com/PMC7835226.1/PMC7835226.1.xml — Growth comparison, Figure 3 | supports | The paper distinguishes growth on glucose from growth on inorganic carbon in a modified strain of Mariprofundus ferrooxydans. |
| source-2 | doi:10.1038/s41564-023-01322-0; https://pmc-oa-opendata.s3.amazonaws.com/PMC10305171.1/PMC10305171.1.xml — Results, isolate comparison | supports | RB2256 consumed hydrogen aerobically below the atmospheric mixing ratio. Two other isolates with hydrogenase genes showed little uptake. |
| source-3 | source:pmc:10305171-41564-2023-1322-fig5-html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC10305171.1/41564_2023_1322_Fig5_HTML.jpg — Panels a and b | context_only | The two harvests correspond to growth and a late stationary phase. The growing cells have more hucL transcripts per unit dry mass. |
| source-4 | source:uniprot:q1j422-json; https://rest.uniprot.org/uniprotkb/Q1J422.json — Entry status, organism, gene and proteome | context_only | Q1J422, entry version 99, maps the ordered locus Sala_3198 to the plasmid component of UP000006578 in RB2256. The corresponding protein on CP000357 is ABF54901.1. |
| source-5 | doi:10.1128/aem.01344-19; https://pmc.ncbi.nlm.nih.gov/articles/PMC6881792/ — Abstract and genomic analysis | supports | The PSE-93 genome encodes a Sox system and sulfide-quinone reductase. Gene content suggests candidate activities. |
| source-6 | source:pmc:6881792-aem-01344-19-f0004-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5622/6881792/4ade8767e71c/AEM.01344-19-f0004.jpg — Panels a to c | context_only | The red cell counts remain near the detection limit in the bicarbonate comparison. Cells increase in both acetate comparisons, with faster nitrate depletion in the presence of sulfide. |
| source-7 | doi:10.1038/s41467-025-56588-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC11782648.1/PMC11782648.1.xml — Results and Figure 3 | supports | Several reconstructed genomes were enriched in heavy DNA when organic carbon carried the label. Some carry genes for sulfide oxidation and nitrate reduction. The authors caution that genome recovery was incomplete. |
| source-8 | source:pmc:11782648-41467-2025-56588-fig4-html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11782648.1/41467_2025_56588_Fig4_HTML.jpg — Panel b | context_only | During the interval with sulfide, sulfide and nitrate fall while sulfate increases. The time course also shows consumption of organic matter and intermediate nitrite. |
| source-9 | doi:10.1128/aem.02038-14; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, acetate comparison | supports | The authors report a greater growth yield in MED193 in the presence of thiosulfate and higher expression of soxB and soxY. |
| source-10 | doi:10.1128/mbio.01112-19; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison of carbon sources | supports | The authors report an unusual stable isotope signature and no canonical genes for known autotrophic fixation pathways. |
| source-11 | doi:10.1111/j.1574-6968.2006.00210.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cellular activity comparison | supports | Cells lacking SoxF retained partial thiosulfate oxidation. The authors report higher rates after complementation and evidence for sulfate as product. |

## Limits And Additional Notes

- The sulfur measurements in ENR_C4 represent an enrichment. They do not assign sulfate production to PSE-93 or to an individual recovered genome.
- Transcript changes and the increased growth yield in MED193 are consistent with an energetic contribution. They do not measure ATP or electron flow directly.
- SoxF contributed to sulfur oxidation in Paracoccus. The results do not establish an identical requirement in other taxa.
- The hydrogenase sequence is an unreviewed subunit reference. The study establishes a growth-phase association in RB2256.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T030805Z-sulfur-oxidation-and-acetate-assimilation
kind: record
repository: culturebotai/TraitMech
title: How sulfur oxidation can support growth on organic carbon
started_at: '2026-12-17T06:51:39Z'
finished_at: '2026-12-18T03:08:05Z'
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
summary: The graph traces electrons from reduced sulfur and distinguishes acetate
  carbon in biomass. A marine hydrogen oxidizer illustrates a second inorganic donor.
source:
  git_revision: 5878a3b4848ea69ccf44f733de6e724f9411f449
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
    sha256: 06707cfeeb5b6dacec1c61480ecc7a20cb77d5f3d57538c4c9d7af4396922a41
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
  - path: data/traits/physiology/chemolithoheterotrophic.yaml
    sha256: 1b9a0c89a1e0f1c09d069549881a52bc0b70cec18afd634cd5803228837bb346
    role: target
  - path: data/traits/physiology/lithoheterotrophic.yaml
    sha256: d5c40dd87b6d7b3ffbc527937ef278247b5fefe68c0d97f854a4bdaddc01ae8f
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
  - path: history/records/chemolithoheterotrophic/2026-08-31T114600Z-codex-1054b3.yaml
    sha256: 2fd11b74ccd95b036f98de18b46c2dee5b80c389154f875e9ec19ac826541b13
    role: context
  - path: history/records/chemolithoheterotrophic/2026-12-18T014355Z-codex-3c0417.yaml
    sha256: 84fe8805d8d0db9a2974a4adf49895b3e1d3d369f9d897a659c5c0377bc0505d
    role: context
  - path: history/records/lithoheterotrophic/2026-08-31T114604Z-codex-d65d9b.yaml
    sha256: 983fbf7410f69fca9c846989a3ecc1734cfeaead3cc06e26f9af176347b55d2d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4e052dd9b3b367d3d3040e6e2553bd30608ee25067d853f594538d4e5b137ba9
    role: context
  - path: pages/category/physiology.html
    sha256: f7f99a1c6a4a1df220a994dd3cf331a658cc4adb51002023d4cc3dacca7d0d75
    role: context
  - path: pages/data/traits.json
    sha256: dfb2248ab418e1d50e59b03dcc891bbe8641a8fdfccc0dd04b5b885f20cd9931
    role: context
  - path: pages/traits/physiology/chemolithoheterotrophic.html
    sha256: c8c5e208c9b4dfd23473db17417f3b1b3d793c0907c8600ded7e79a63eb282ae
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 5f25082064b739ae650ea0a7b8a6b5ad5488b596a2a3cb8bcbb39e4f14a6f0e3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 5d2fde486fb65b7d0b7f2fe4bb0b04ec753d042245bd01bd4c96ee22c967a356
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 7860fd0cb809bcdfec2d42d55ce0b1befa67f1dbcd832cb168269f44652f7d5e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b628c86db839358452a9160222194fd08db980e4ef2c490b7895b46a4e0c87c5
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 296c54970ea8554f51f51ce64d821cffb9653f568de28ab06b8c7e28d8cb28a7
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: aa1784c64608ef602a8f897927d3e0e959b8a81d85acacb5e3b04f9e8a0f6889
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
    sha256: b87e3046100945118a6647484afa685763f6481c6430555712ef4e27d01da2e1
    role: context
  - path: research/chemolithoheterotrophic-causal-research-2026-12-18.md
    sha256: 49aef76960eac08bfa3f83fb108260a62f8028d163ba63dc035ea66d563ad8cd
    role: context
  - path: research/chemolithoheterotrophic-causal-sources-2026-12-18.json
    sha256: 9d42d1cec172f6adfb3fba6287de4c15f12d06c5597e1ad930f8ae7f3b6c6c25
    role: context
  - path: research/traits/morphology/yellow_pigmented-deep-research-falcon.md
    sha256: ce0a535524c98ca69dde36cdd7df0f386cc4f6d3c1c09ee2317f5fd20cd39b1d
    role: context
  - path: research/traits/physiology/chemoautolithotrophic-deep-research-falcon.md
    sha256: e5cf21c5dc3a1df9af102f1c8e4e55dbfa9ac64eab0e88ee3c3007c85bb8a292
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
  - path: research/traits/physiology/oligotrophic-deep-research-falcon.md
    sha256: e6fa641f2fec5ce37472fe6d534987ce913991311d6b66526b822d806d9c07f0
    role: context
  - path: research/traits/physiology/organoheterotrophic-deep-research-falcon.md
    sha256: 1ac9a269b8803bc23eeea56057d9bb0fddd674f6568cbb2be38b648a8387da09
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
  - path: scripts/connect_final_physiology_graphs_183.py
    sha256: aa71499dffffdb32af6dd2de2c64b3f719a859bdd5fa1f705d3e22e2a60d8703
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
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
  path: data/traits/physiology/chemolithoheterotrophic.yaml
  target_id: METPO:1000638
  label: chemolithoheterotrophic
  ownership_note: Check whether sulfur oxidation supplies energy to cells using organic
    carbon. Distinguish nitrate reduction from oxygen respiration and community measurements
    from single strains.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000638
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The sulfur pathway need not have the same components in every organism.
      The graph distinguishes physiological comparisons from cell-free measurements
      and community observations.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000638
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000638
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000638
  command: uv run --offline python .temp/causal-20261210/inspect_lithoenergy_final_v1.py
    lithoenergy v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000638
  command: uv run --offline python .temp/causal-20261210/verify_lithoenergy_products_v1.py
    lithoenergy v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 11 retained files and 27 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1000638
  command: uv run --offline python .temp/causal-20261210/verify_lithoenergy_donors_sources_v1.py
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
  - METPO:1000638
  command: uv run --offline python .temp/causal-20261210/check_lithoenergy_candidates_v1.py
    lithoenergy check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q1J422.
  target_ids:
  - METPO:1000638
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/clhenergy-canary --out .temp/causal-20261210/clhenergy-canary-uniprot.tsv
    --accession Q1J422
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 27 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000638
  command: just verify-snippets --record .temp/causal-20261210/clhenergy-record-draft.yaml
    --out .temp/causal-20261210/clhenergy-live-snippets.tsv --delay 17
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 27 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000638
  command: just verify-snippets --record .temp/causal-20261210/clhenergy-record-draft.yaml
    --out .temp/causal-20261210/clhenergy-live-snippets-v2.tsv --delay 25
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 27 unresolved. The native article and Figure 4 identify the isolate comparisons.
    The indexed abstracts distinguish thiosulfate responses from the separate SoxF
    evidence. The live abstract service returned HTTP 503 across 3 attempts. The final
    check left 7 references unresolved. The retained sources provide the evidence
    for the excerpts.
  target_ids:
  - METPO:1000638
  command: just verify-snippets --record .temp/causal-20261210/clhenergy-record-draft.yaml
    --out .temp/causal-20261210/clhenergy-live-snippets-v3.tsv --delay 33
  exit_code: 2
  expected_exit_code: 0
- check_id: abstract-followup
  name: abstract-followup
  status: passed
  required: false
  summary: Europe PMC resolved all 7 references in this record on a later attempt.
    The abstracts contain 8 of its 27 passages. The other 19 passages were verified
    directly in the cited originals.
  target_ids:
  - METPO:1000638
  command: just verify-snippets --record data/traits/physiology/lithoheterotrophic.yaml
    --record data/traits/physiology/chemolithoheterotrophic.yaml --out .temp/causal-20261210/lithoenergy-abstract-recheck-v101.tsv
    --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41598-021-81412-3
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7835226.1/PMC7835226.1.xml
    — Growth comparison, Figure 3
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: supports
  summary: The paper distinguishes growth on glucose from growth on inorganic carbon
    in a modified strain of Mariprofundus ferrooxydans.
  snapshot_sha256: 4d99c517b1a76550036ec32bd11d773d50cb36c769491cd0fc194a15b7d92fa5
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41564-023-01322-0
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10305171.1/PMC10305171.1.xml
    — Results, isolate comparison
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: supports
  summary: RB2256 consumed hydrogen aerobically below the atmospheric mixing ratio.
    Two other isolates with hydrogenase genes showed little uptake.
  snapshot_sha256: 254d9a4a4433d08bcaeed142204ecf8305a75dbd59a43d9976943592e9232dec
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:10305171-41564-2023-1322-fig5-html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10305171.1/41564_2023_1322_Fig5_HTML.jpg
    — Panels a and b
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: context_only
  summary: The two harvests correspond to growth and a late stationary phase. The
    growing cells have more hucL transcripts per unit dry mass.
  snapshot_sha256: 60dbc5381d25d7a529e80520048f5c40a1c83b73289da3d6866dcfabeb25d5cf
- evidence_id: source-4
  kind: database
  reference: source:uniprot:q1j422-json
  locator: https://rest.uniprot.org/uniprotkb/Q1J422.json — Entry status, organism,
    gene and proteome
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: context_only
  summary: Q1J422, entry version 99, maps the ordered locus Sala_3198 to the plasmid
    component of UP000006578 in RB2256. The corresponding protein on CP000357 is ABF54901.1.
  snapshot_sha256: f72c0fe6ffec162447a6832f646c92d4d5f0732ac171896ba8e9493204946e16
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/aem.01344-19
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6881792/ — Abstract and genomic
    analysis
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: supports
  summary: The PSE-93 genome encodes a Sox system and sulfide-quinone reductase. Gene
    content suggests candidate activities.
  snapshot_sha256: b83f2948a5639d7b6d90c0cd9d0c38b60462b4921547ee04256df78536ae253f
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:6881792-aem-01344-19-f0004-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5622/6881792/4ade8767e71c/AEM.01344-19-f0004.jpg
    — Panels a to c
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: context_only
  summary: The red cell counts remain near the detection limit in the bicarbonate
    comparison. Cells increase in both acetate comparisons, with faster nitrate depletion
    in the presence of sulfide.
  snapshot_sha256: e17cdbbd52928c32a094ecfb3194efe218cbf0a52e94e0432eaf822ebb235118
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1038/s41467-025-56588-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11782648.1/PMC11782648.1.xml
    — Results and Figure 3
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: supports
  summary: Several reconstructed genomes were enriched in heavy DNA when organic carbon
    carried the label. Some carry genes for sulfide oxidation and nitrate reduction.
    The authors caution that genome recovery was incomplete.
  snapshot_sha256: 8a8cb61a353d4cbfbd6aeed248fdfdbc185d93f904f6077086b87cf09e2a755a
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:11782648-41467-2025-56588-fig4-html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11782648.1/41467_2025_56588_Fig4_HTML.jpg
    — Panel b
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: context_only
  summary: During the interval with sulfide, sulfide and nitrate fall while sulfate
    increases. The time course also shows consumption of organic matter and intermediate
    nitrite.
  snapshot_sha256: 1acf21beb99d27294125ca39f7f25cab4b3b5bd19215bb9d3ee86a1c4f315e16
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/aem.02038-14
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, acetate
    comparison
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: supports
  summary: The authors report a greater growth yield in MED193 in the presence of
    thiosulfate and higher expression of soxB and soxY.
  snapshot_sha256: 6341be66b8fcd268772913de31e4e2b15d3924377a096ae7424d474afff583c9
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1128/mbio.01112-19
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison
    of carbon sources
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: supports
  summary: The authors report an unusual stable isotope signature and no canonical
    genes for known autotrophic fixation pathways.
  snapshot_sha256: 11a46a9e92e7c0711058dbc20c0508c183b729623266f86f66051a0d47357c4b
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1111/j.1574-6968.2006.00210.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cellular
    activity comparison
  accessed_at: '2026-12-18T01:40:43.435316Z'
  support: supports
  summary: Cells lacking SoxF retained partial thiosulfate oxidation. The authors
    report higher rates after complementation and evidence for sulfate as product.
  snapshot_sha256: 9d84e996abb498034857a11eb48f5a33f0f8fcdb8880f0a82eadfacdba892322
assessments:
- assessment_id: criteria
  area: identity
  topic: Energy and carbon are different requirements
  outcome: supported
  summary: The iron study describes the two roles. The Kentron study combines isotopes
    with evidence of organic compound transport and the absence of known fixation
    pathways. The symbiont evidence is indirect, while PSE-93 provides an isotope
    incorporation measurement.
  target_ids:
  - METPO:1000638
  evidence_ids:
  - source-1
  - source-10
  - source-5
- assessment_id: isotope
  area: graph
  topic: What the marine isolate incorporated
  outcome: supported
  summary: The isolate incorporated labeled acetate into biomass. Nitrate reduction
    and acetate assimilation continued at lower rates without added sulfide. This
    supports a facultative contribution of the reduced inorganic substrate.
  target_ids:
  - METPO:1000638
  evidence_ids:
  - source-5
  - source-6
- assessment_id: product
  area: graph
  topic: Where sulfate formation was measured
  outcome: supported
  summary: In the enrichment ENR_C4 some of the added sulfide appeared as sulfate.
    Nitrate remained stable in the absence of organic matter and declined when organic
    matter became available. The measurements concern the enrichment as a whole.
  target_ids:
  - METPO:1000638
  evidence_ids:
  - source-7
  - source-8
- assessment_id: sox
  area: graph
  topic: Expression, yield and enzyme evidence
  outcome: supported
  summary: MED193 showed greater yield on acetate with thiosulfate and higher expression
    of soxB and soxY. In a separate organism the SoxF comparison showed partial recovery
    of sulfur oxidation after complementation. A reconstituted system did not show
    that effect.
  target_ids:
  - METPO:1000638
  evidence_ids:
  - source-9
  - source-11
- assessment_id: hydrogen
  area: grounding
  topic: The RB2256 reference and gas measurement
  outcome: supported
  summary: A locus in the figure caption ties the unreviewed sequence to the strain.
    The comparison between growing and stationary cells separates transcription from
    consumption of the gas. Neither observation establishes a specific quinone acceptor.
  target_ids:
  - METPO:1000638
  evidence_ids:
  - source-2
  - source-3
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 27 excerpt occurrences matched the retained sources. The manifest covers
    11 files, with 7 locally imported with publication pending, 4 awaiting receipt
    verification. Each record has its own event history and a linked source revision.
    The check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000638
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
findings: []
actions: []
links:
- research/chemolithoheterotrophic-causal-sources-2026-12-18.json
- research/chemolithoheterotrophic-causal-research-2026-12-18.md
- history/records/chemolithoheterotrophic/2026-12-18T014355Z-codex-3c0417.yaml
limitations:
- The sulfur measurements in ENR_C4 represent an enrichment. They do not assign sulfate
  production to PSE-93 or to an individual recovered genome.
- Transcript changes and the increased growth yield in MED193 are consistent with
  an energetic contribution. They do not measure ATP or electron flow directly.
- SoxF contributed to sulfur oxidation in Paracoccus. The results do not establish
  an identical requirement in other taxa.
- The hydrogenase sequence is an unreviewed subunit reference. The study establishes
  a growth-phase association in RB2256.
tags:
- microbiology
- microbial-physiology
- chemolithoheterotrophic
- primary-evidence
```
