# What gives an ovococcus its rounded, elongated outline

- Review: 20261218T083614Z-ovoid-cell-growth-and-septum-position
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T09:47:43Z
- Finished UTC: 2026-12-18T08:36:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

This record compares wall growth in a pneumococcal model with an independent analysis of shape and septum placement in Lactococcus lactis.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 06669a90155ff7e28e0bee16796274a8c04b83ad.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000677 | data/traits/morphology/ovoid_shaped.yaml | maintained | ovoid shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000677 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000677 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000677 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000677 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000677 | The source check verified 12 retained files and 28 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000677 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000677 | The live reference check passed for UniProtKB:P0A3M6. |
| live-abstract-attempt-1 | failed | False | METPO:1000677 | 22 verified in abstracts, 3 unresolved, 3 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000677 | 23 verified in abstracts, 2 unresolved, 3 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | passed | False | METPO:1000677 | 25 verified in abstracts, 3 absent from abstracts. The text and Figures 7 and 8 establish the comparison of length, width and septum position. Indexed abstracts independently address synthesis in pneumococci. |

## Scientific And Domain Assessments

### The scope of the ovoid designation

identity: supported. Targets: METPO:1000677.

Both species are described as ovoid. Growth along one axis gives a rounded outline with a longer dimension. The authors do not measure the difference in width between opposite poles.

### Which cell contains the protein example

grounding: supported. Targets: METPO:1000677.

The R6 example maps to the reviewed transpeptidase. The peripheral synthase contains two proteins. Separate observations in Lactococcus concern its own PBP2b.

### Separating placement from speed

graph: supported. Targets: METPO:1000677.

MapZ helps position FtsZ. Filament movement organizes the distribution of synthesis. The speed of septal synthesis in the pneumococcal study is independent of the speed of FtsZ movement.

### Where expansion occurs

graph: supported. Targets: METPO:1000677.

Cleavage and wall insertion overlap. DivIVA helps coordinate these processes, which expose and extend the lateral surface.

### Independent observations of shape and septum position

graph: supported. Targets: METPO:1000677.

Panel B of Figure 7 shows a shift toward smaller length-to-width ratios and the shift back toward wild type in the complementation comparison. The authors report nearly spherical cells with well-positioned septa in the comparison shown in Figure 8.

### Source coverage and record history

provenance: supported. Targets: METPO:1000677.

All 28 excerpt occurrences matched the retained sources. The manifest covers 12 files, with 11 awaiting receipt verification, 1 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:p0a3m6-json; https://rest.uniprot.org/uniprotkb/P0A3M6.json — Protein identity | context_only | Entry 112, sequence 1, links penA and the synonym pbp2b to strain R6, taxon 171101. The protein belongs to the PBP2B family. |
| source-2 | doi:10.1128/jb.00184-13; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, morphology and interpretation | supports | The authors report compression along the long axis of the cells and connect PBP2b with peripheral wall growth. The alternative shape was distinct from the comparison with a septal protein. |
| source-3 | doi:10.1111/j.1365-2958.2010.07483.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, explanation of geometry | supports | Peripheral wall growth supplies an additional longitudinal component to growth of ovococci. |
| source-4 | doi:10.1038/nature13966; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, order and position | supports | Equatorial MapZ rings appear before FtsZ at the reported sites. The authors connect MapZ with FtsZ placement and describe a direct interaction. |
| source-5 | doi:10.1073/pnas.1816018116; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, early division | supports | Nascent rings of FtsZ and accessory proteins move together with MapZ rings. |
| source-6 | doi:10.1073/pnas.2401831121; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, mobility of the elongation machinery | supports | The peripheral synthase and MreC move around the midcell region with similar measured speeds and durations. Their motion elsewhere on the cell surface differs. |
| source-7 | doi:10.1111/mmi.14659; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, labeling and protein location | supports | Microscopy distinguished an inner band of septal synthesis from an outer band of peripheral synthesis. PBP2b remained at the outer band, with PBP2x and FtsZ primarily at the inner one. |
| source-8 | doi:10.1016/j.cub.2021.04.041; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, microscopy and geometry | supports | The labeled regions of septal and peripheral synthesis initially overlapped in a ring. Later, the authors distinguished two concentric regions and observed elongation after septation. |
| source-9 | doi:10.1128/mbio.01311-24; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cell wall model | supports | The authors distinguish splitting of the cross-wall, which forms lateral wall, from addition of peripheral material that expands it. |
| source-10 | doi:10.1371/journal.pone.0198014; https://pmc-oa-opendata.s3.amazonaws.com/PMC5965867.1/PMC5965867.1.xml — Results accompanying Figure 7 | supports | The reported ratio of length to width was lower in rounder cells than in wild type. Most cells in the complementation comparison recovered their original shape and septum position. |
| source-11 | DOI:10.1371/journal.pone.0198014; https://pmc-oa-opendata.s3.amazonaws.com/PMC5965867.1/pone.0198014.g007.jpg — Panel A | context_only | Wild-type cells appear longer along one axis than the rounder pbp2b cells. |
| source-12 | DOI:10.1371/journal.pone.0198014; https://pmc-oa-opendata.s3.amazonaws.com/PMC5965867.1/pone.0198014.g008.jpg — Panel A | context_only | The middle group has an intermediate mean length-to-width ratio, below the wild type and above the pbp2b comparison. |

## Limits And Additional Notes

- The Lactococcus study measures the length and width of a cell. These values cannot establish whether one end is broader than the other.
- FtsZ organizes septal synthesis in the pneumococcal study. The rate conclusion concerns that system.
- The two images accompany the same publication. They are visual checks on the text and provide no additional independent replicate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T083614Z-ovoid-cell-growth-and-septum-position
kind: record
repository: culturebotai/TraitMech
title: What gives an ovococcus its rounded, elongated outline
started_at: '2026-12-17T09:47:43Z'
finished_at: '2026-12-18T08:36:14Z'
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
summary: This record compares wall growth in a pneumococcal model with an independent
  analysis of shape and septum placement in Lactococcus lactis.
source:
  git_revision: 06669a90155ff7e28e0bee16796274a8c04b83ad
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
    sha256: a68df53b066a569e5815274f4f43670cc58c89d0d91611946f889667a93256e8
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
  - path: data/traits/morphology/ellipsoidal.yaml
    sha256: 29aa2573cc24292918d6f48a4fa92c3b1e01a2b31bbbd297c710dd1129b86b55
    role: context
  - path: data/traits/morphology/oval_shaped.yaml
    sha256: 0028b1baee23bcf2f61fbf3cb34dc672629ef600ff2cded0e5f97e77ea22a9ad
    role: context
  - path: data/traits/morphology/ovoid_shaped.yaml
    sha256: 4191623458f9457511e816d3433c0b618f09134bdd17db8633aeafa0bf2063dc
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
  - path: history/records/ellipsoidal/2026-08-31T061626Z-codex-27113c.yaml
    sha256: 8875cc99e6abf6d3293d11bfd57e564e380255ebe6d092ee17007b61f96bd2f1
    role: context
  - path: history/records/ovoid_shaped/2026-12-18T073553Z-codex-73b1a3.yaml
    sha256: 24670152e99d9a9dce765157cc657491a7fd38234919086804e8a26d75cb6637
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: bd73f9125deb48a4e0c2e169f7eb1e96c7d78568e512329dcd466c53dd3bf64d
    role: context
  - path: pages/category/morphology.html
    sha256: d6f038f0e54f8ead4b1c85053123363b1586f136fe42f307b75d7f7383365bca
    role: context
  - path: pages/data/traits.json
    sha256: 9261dc0cd35d70c3d29c7b0567763442bc19d54cac0199f24d6ee960b580aa48
    role: context
  - path: pages/traits/morphology/ovoid_shaped.html
    sha256: 2043895ef9b9e1fef5f9d1e60cf35948e369d00d68e7a590a562601da1ad3cb1
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 513e9c0cf739abde50cda573fc7028489039d7621522823086641f0c6670b4a3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d9a7711d0082af6c76266e5e4ad346debaed9a7d26c955a8c78a3c58d8c59387
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5a95acc75e813e02a35bf97f3d65d2fc6c8b8b2d97be267043eec54f9c7e4785
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 95286d22ce1cb94ff2533f39d2bc7b2c59ae059b4d90a3ca270fc53e12761f07
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6341c09d8aaa3c7b44e032220dbb71ff5785a892b50cc524567d967766d50fab
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 1e887eae3a801a00ca3d69095cdc9f7bf3e50978653e26ec0c0fa41431d4c45b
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
    sha256: f26f15015ac8ed9bdade0c2a1701c0cee1dcca09f433cf4c34466ec3a40548d8
    role: context
  - path: research/lactate-causal-sources-2026-12-11.json
    sha256: eda359c738a661ea7c1f7d8a0385103fca816a621e67c8de1ff9093e7c2088e9
    role: context
  - path: research/ovoid_shaped-causal-research-2026-12-18.md
    sha256: 48ae779b940ef7939fe2d504b5b8bd6a0788ae7f3064ba8b07341b430c419ef3
    role: context
  - path: research/ovoid_shaped-causal-sources-2026-12-18.json
    sha256: b5cfc448938e87a3bb9d39005d8aad02647e7f7879345f859bd6fa900e765a8c
    role: context
  - path: research/traits/ecology/biosafety_level_1-deep-research-falcon.md
    sha256: 4431ce4d9ec374c4179a375a20e5789f63c1a71f65d24e0d0ef7864c83df6ce2
    role: context
  - path: research/traits/ecology/biosafety_level_2-deep-research-falcon.md
    sha256: b68643daa39620839fd6b1e3f3e9dc309ddad671f9a922bda264c40c13401b87
    role: context
  - path: research/traits/environment/nacl_delta_low-deep-research-falcon.md
    sha256: 8c74224a6e672b640e52cce6990de3806348184b09407c4604aed6b11976b188
    role: context
  - path: research/traits/environment/nacl_optimum_low-deep-research-falcon.md
    sha256: 8d10987347c5c4de961e46a75270be81aa782bee5b0f83488798aaa837ada656
    role: context
  - path: research/traits/environment/ph_delta_low-deep-research-falcon.md
    sha256: dcf1920a4c3c9d77ae345348ad321d0e00d6238feb9e630377cf84765c9c9d69
    role: context
  - path: research/traits/environment/ph_growth_preference-deep-research-falcon.md
    sha256: 5aebb2859d000bff184a51d7096da9ffbfd9719e595a0c07e919314ad4c44cda
    role: context
  - path: research/traits/environment/ph_range_mid1-deep-research-falcon.md
    sha256: 978754e17b653546b3af536197c0666eba071afc59740a2e4d70e2916b3eec46
    role: context
  - path: research/traits/environment/ph_range_mid2-deep-research-falcon.md
    sha256: 818762a6354e978793885d5abcbbe25c256d8f731ce98265cbdb64a217e1f98d
    role: context
  - path: research/traits/environment/stenohaline-deep-research-falcon.md
    sha256: eda4a2f2874a4e1b2c6779db6fc388a4b53ea598aafd202595112558f7d96121
    role: context
  - path: research/traits/environment/temperature_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 5b87a257a707581ddbffa00c15de2bd3741ddf592a7a5dd4d45cea7f1acf038e
    role: context
  - path: research/traits/environment/temperature_range-deep-research-falcon.md
    sha256: 82e145177f54343b9e1daf1f92e20eb440e5324187c9c3ff40418a067f48a1a8
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-deep-research-falcon.md
    sha256: 6d81b4c007d634a2e920a3e4de6ce87c3ae18dbb528f935377695fecc24a46c9
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: ab87b8d6c4d8c94bf423a88c293e41be0aa140cfcbb47d2e29dec966425f7b59
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/oval_shaped-deep-research-falcon.md
    sha256: ffb972217026f5365998de9f5482507c304bbb185d372a53637872a01f516014
    role: context
  - path: research/traits/morphology/ovoid_shaped-deep-research-falcon.md
    sha256: 9fb1748635b8afc51fbffd26e3df09431de71a7784fdd84fafbf62e44213df5b
    role: context
  - path: research/traits/morphology/sphere_shaped-deep-research-falcon.md
    sha256: eecbf85c308c10fa6b7a6126f1e7bbce11b26599cf95a447f6075430a6c009dc
    role: context
  - path: research/traits/morphology/spore_shaped-deep-research-falcon.md
    sha256: 86eb00d4c6011bc30d54e9ced9d75013d2d27fdb049bdea8b5ae621bab696f36
    role: context
  - path: research/traits/morphology/streptococcus_arrangement-deep-research-falcon.md
    sha256: 0be8f40f51ee6c200b28c5998634afd46b4d0003826aba9982f621ea2edea5c2
    role: context
  - path: research/traits/physiology/natural_competence-deep-research-falcon.md
    sha256: bc2ff739155f9a06fcc40af52563a8e315cb9e759b64ad42eb2d6dfd6663dcf3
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
  - path: scripts/connect_morphology_graphs_183.py
    sha256: b60e8b3215115aae20beb4d99e18e17d84d71b3d8e1afa0f3cce7b3092c7abac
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
  path: data/traits/morphology/ovoid_shaped.yaml
  target_id: METPO:1000677
  label: ovoid shaped
  ownership_note: Check the role of peripheral growth in the ovoid outline of Lactococcus
    and whether measurements distinguish the two poles.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000677
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The data do not justify assigning the R6 protein accession to the lactococcal
      cells or inferring the position of a septum from cell shape alone.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000677
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000677
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000677
  command: uv run --offline python .temp/causal-20261210/inspect_ovococci_final_v1.py
    ovococci v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000677
  command: uv run --offline python .temp/causal-20261210/verify_ovococci_products_v1.py
    ovococci v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 12 retained files and 28 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1000677
  command: uv run --offline python .temp/causal-20261210/verify_ovococci_wall_sources_v1.py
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
  - METPO:1000677
  command: uv run --offline python .temp/causal-20261210/check_ovococci_candidates_v1.py
    ovococci check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P0A3M6.
  target_ids:
  - METPO:1000677
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/ovoeq-canary-v5 --out .temp/causal-20261210/ovoeq-canary-uniprot-v5.tsv
    --accession P0A3M6
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 22 verified in abstracts, 3 unresolved, 3 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1000677
  command: just verify-snippets --record .temp/causal-20261210/ovoeq-record-draft-v5.yaml
    --out .temp/causal-20261210/ovoeq5-live-snippets.tsv --delay 7
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 23 verified in abstracts, 2 unresolved, 3 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1000677
  command: just verify-snippets --record .temp/causal-20261210/ovoeq-record-draft-v5.yaml
    --out .temp/causal-20261210/ovoeq5-live-snippets-v2.tsv --delay 17
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: passed
  required: false
  summary: 25 verified in abstracts, 3 absent from abstracts. The text and Figures
    7 and 8 establish the comparison of length, width and septum position. Indexed
    abstracts independently address synthesis in pneumococci.
  target_ids:
  - METPO:1000677
  command: just verify-snippets --record .temp/causal-20261210/ovoeq-record-draft-v5.yaml
    --out .temp/causal-20261210/ovoeq5-live-snippets-v3.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:p0a3m6-json
  locator: https://rest.uniprot.org/uniprotkb/P0A3M6.json — Protein identity
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: context_only
  summary: Entry 112, sequence 1, links penA and the synonym pbp2b to strain R6, taxon
    171101. The protein belongs to the PBP2B family.
  snapshot_sha256: b3a939f15b6f83457ca80377ac57b3409545ccd9ec792e9b3fedecf100e36936
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.00184-13
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, morphology
    and interpretation
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: The authors report compression along the long axis of the cells and connect
    PBP2b with peripheral wall growth. The alternative shape was distinct from the
    comparison with a septal protein.
  snapshot_sha256: 2436d242438028be52965a7653fb2908a125b510e8ebd9ff834288bd0f31b3e1
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2010.07483.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, explanation
    of geometry
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: Peripheral wall growth supplies an additional longitudinal component to
    growth of ovococci.
  snapshot_sha256: 5f867f26c387b40943aefdae495fa0c30cbade8458be5d1a4469f7e819142b9f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/nature13966
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, order
    and position
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: Equatorial MapZ rings appear before FtsZ at the reported sites. The authors
    connect MapZ with FtsZ placement and describe a direct interaction.
  snapshot_sha256: 318b5492bbc937ec106cc3420093290d1d6185db90e70eaecca9a987011c819f
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1073/pnas.1816018116
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, early
    division
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: Nascent rings of FtsZ and accessory proteins move together with MapZ rings.
  snapshot_sha256: 3cec14ce0c63ccef7ff7e6eb45c9c396ffa4aecaa20eca81a35bc4769ace0d04
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1073/pnas.2401831121
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, mobility
    of the elongation machinery
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: The peripheral synthase and MreC move around the midcell region with similar
    measured speeds and durations. Their motion elsewhere on the cell surface differs.
  snapshot_sha256: 1f77b53d54ed7ee12acddc4fa2aaec562873385f4e61f9f3bec1872f6efae436
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1111/mmi.14659
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, labeling
    and protein location
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: Microscopy distinguished an inner band of septal synthesis from an outer
    band of peripheral synthesis. PBP2b remained at the outer band, with PBP2x and
    FtsZ primarily at the inner one.
  snapshot_sha256: e11e7b0b664bd6ef52ce49e85f5f9d9f362d08405f71247a0f9aed44d68acd4e
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1016/j.cub.2021.04.041
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, microscopy
    and geometry
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: The labeled regions of septal and peripheral synthesis initially overlapped
    in a ring. Later, the authors distinguished two concentric regions and observed
    elongation after septation.
  snapshot_sha256: a7b5e7e7b75c95a4d324a35b3ff73296d4f31df131197bfa464d959f22022d29
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/mbio.01311-24
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cell
    wall model
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: The authors distinguish splitting of the cross-wall, which forms lateral
    wall, from addition of peripheral material that expands it.
  snapshot_sha256: 8ef21997cc40b681b3f0d6fad09e8436403883a809039a9da761a6254b1337ff
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1371/journal.pone.0198014
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5965867.1/PMC5965867.1.xml
    — Results accompanying Figure 7
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: supports
  summary: The reported ratio of length to width was lower in rounder cells than in
    wild type. Most cells in the complementation comparison recovered their original
    shape and septum position.
  snapshot_sha256: d0019c8fbbbbcbadbd57dde5c1410f9e7187582037dc3326521f60adf10a1145
- evidence_id: source-11
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0198014
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5965867.1/pone.0198014.g007.jpg
    — Panel A
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: context_only
  summary: Wild-type cells appear longer along one axis than the rounder pbp2b cells.
  snapshot_sha256: 554507b3d7de310778261ce51b10f9fa3e771704351fd19f32f6b89de6df5b59
- evidence_id: source-12
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0198014
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5965867.1/pone.0198014.g008.jpg
    — Panel A
  accessed_at: '2026-12-18T07:31:57.941923Z'
  support: context_only
  summary: The middle group has an intermediate mean length-to-width ratio, below
    the wild type and above the pbp2b comparison.
  snapshot_sha256: 6a1011f5ef62993524fb00b018ec4481458d9b1c0d48ead48dda913ef05b5a46
assessments:
- assessment_id: definition
  area: identity
  topic: The scope of the ovoid designation
  outcome: supported
  summary: Both species are described as ovoid. Growth along one axis gives a rounded
    outline with a longer dimension. The authors do not measure the difference in
    width between opposite poles.
  target_ids:
  - METPO:1000677
  evidence_ids:
  - source-10
  - source-8
  - source-3
- assessment_id: transpeptidase
  area: grounding
  topic: Which cell contains the protein example
  outcome: supported
  summary: The R6 example maps to the reviewed transpeptidase. The peripheral synthase
    contains two proteins. Separate observations in Lactococcus concern its own PBP2b.
  target_ids:
  - METPO:1000677
  evidence_ids:
  - source-1
  - source-2
  - source-6
  - source-10
- assessment_id: rate
  area: graph
  topic: Separating placement from speed
  outcome: supported
  summary: MapZ helps position FtsZ. Filament movement organizes the distribution
    of synthesis. The speed of septal synthesis in the pneumococcal study is independent
    of the speed of FtsZ movement.
  target_ids:
  - METPO:1000677
  evidence_ids:
  - source-4
  - source-5
  - source-7
- assessment_id: lateral
  area: graph
  topic: Where expansion occurs
  outcome: supported
  summary: Cleavage and wall insertion overlap. DivIVA helps coordinate these processes,
    which expose and extend the lateral surface.
  target_ids:
  - METPO:1000677
  evidence_ids:
  - source-9
  - source-8
  - source-6
  - source-3
- assessment_id: proportions
  area: graph
  topic: Independent observations of shape and septum position
  outcome: supported
  summary: Panel B of Figure 7 shows a shift toward smaller length-to-width ratios
    and the shift back toward wild type in the complementation comparison. The authors
    report nearly spherical cells with well-positioned septa in the comparison shown
    in Figure 8.
  target_ids:
  - METPO:1000677
  evidence_ids:
  - source-10
  - source-11
  - source-12
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 28 excerpt occurrences matched the retained sources. The manifest covers
    12 files, with 11 awaiting receipt verification, 1 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000677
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
- research/ovoid_shaped-causal-sources-2026-12-18.json
- research/ovoid_shaped-causal-research-2026-12-18.md
- history/records/ovoid_shaped/2026-12-18T073553Z-codex-73b1a3.yaml
limitations:
- The Lactococcus study measures the length and width of a cell. These values cannot
  establish whether one end is broader than the other.
- FtsZ organizes septal synthesis in the pneumococcal study. The rate conclusion concerns
  that system.
- The two images accompany the same publication. They are visual checks on the text
  and provide no additional independent replicate.
tags:
- microbiology
- microbial-morphology
- ovoid_shaped
- primary-evidence
```
