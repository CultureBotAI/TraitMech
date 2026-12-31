# When a fungal hypha forms a coil inside a plant cell

- Review: 20261217T061207Z-fungal-pelotons-entry-and-occupancy
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T22:10:02Z
- Finished UTC: 2026-12-17T06:12:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In orchids, fungal entry can precede coiling and the fraction of invaded seeds is distinct from the later number of cells with pelotons. In an ericoid association, fungal Sod1 contributes to colonization measured by coils.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9b38097835626dbb2f446c50ad58669364033455.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000666 | data/traits/morphology/fungal_peloton_formation.yaml | maintained | fungal peloton formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000666 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000666 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000666 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000666 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000666 | The source check verified 14 retained files and 13 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000666 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000666 | The live reference check passed for UniProtKB:A0A0C3DI71. |
| live-abstract-attempt-1 | failed | False | traitmech:000666 | 13 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000666 | 13 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000666 | 13 unresolved. The publisher articles, supplement, full text and indexed abstract support different parts of the graph. Two excerpts come from a retained text extraction of a repository paper. Its native PDF was unavailable. The live abstract service returned HTTP 503 across 3 attempts. The final check left 6 references unresolved. The independent source checks below provide the evidence for these excerpts. |

## Scientific And Domain Assessments

### Which fungal structures the authors call pelotons

identity: supported. Targets: traitmech:000666.

The orchid images show intact and older coils. The ericoid study also calls intracellular coils pelotons and scores them separately from hyphae alone. The comparison with arbuscules is morphological.

### How the study distinguished entry and coiling

graph: supported. Targets: traitmech:000666.

Supplemental Figure S1B measures seeds with fungal entry. Panel A concerns fungal growth area. Main Figure 1 measures occupied cells later. The paragraph that points to S1A for entry conflicts with the panel labels.

### What the ericoid mutant comparison measures

graph: supported. Targets: traitmech:000666.

The abstract reports reduced colonization. The scoring paragraph uses counts of coils and epidermal cells. A separate polyketide synthase comparison gave no significant effect and does not support a further edge.

### How the strain protein was identified

grounding: supported. Targets: traitmech:000666.

The strain Zn sequence A0A0C3DI71 agrees at all 154 residues with the source translation ACA63445.1 and B2CBG7. Only the strain entry in this pair carries the verified proteome link.

### Source coverage and record history

provenance: supported. Targets: traitmech:000666.

All 13 excerpt occurrences matched the retained sources. The manifest covers 14 files, with 5 locally imported with publication pending, 9 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/nph.14279; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scope of the work | context_only | The authors identify ammonium transporters and propose a model of nitrogen exchange during orchid mycorrhiza. |
| source-2 | doi:10.1111/nph.14279; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fnph.14279 — Figure 5a–c, p. 373 | supports | The sections show intracellular coils of Tulasnella calospora in the Serapias vomeracea protocorm. The authors distinguish younger coils filling a cell from condensed and collapsing coils. |
| source-3 | doi:10.1111/1365-2745.70188; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2F1365-2745.70188 — Table 1, continued, p. 3681, CCI row | supports | The study calls ericoid coils pelotons. It scores intersections with intracellular coils separately from the presence of hyphae. |
| source-4 | doi:10.1111/nph.19338; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fnph.19338 — Figure 1 and right column, p. 1409 | supports | Pelotons are tightly coiled fungal hyphae in orchid cells. The section distinguishes the colonized basal region from the apical region. |
| source-5 | doi:10.1093/plphys/kiad517; https://pmc-oa-opendata.s3.amazonaws.com/PMC10756758.1/PMC10756758.1.xml — Symbiosis comparisons | supports | The study identifies Tulasnella sp. HR1-1 and Bletilla striata. The hormone comparison separated entry from subsequent peloton formation and reported no significant effect on mycelial growth in the control. |
| source-6 | doi:10.1093/plphys/kiad517; https://pmc-oa-opendata.s3.amazonaws.com/PMC10756758.1/PMC10756758.1.pdf — Figure 1A–C, p. 549 | context_only | The authors counted symbiotic cells per protocorm after two weeks. The GA treatment reduced this number and also reduced germination. The figure distinguishes occupied cells from the site of fungal entry. |
| source-7 | DOI:10.1093/plphys/kiad517; https://pmc-oa-opendata.s3.amazonaws.com/PMC10756758.1/kiad517_supplementary_data.zip — Supplemental Figure S1A, PDF page 1 | context_only | Panel A measures fungal growth area. The control and GA groups share a significance letter. |
| source-8 | doi:10.1094/mpmi-22-11-1412; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, outcome of SOD1 loss | supports | The mutant formed fewer conidia and had lower mycorrhization of bilberry roots. |
| source-9 | DOI:10.1094/MPMI-22-11-1412; https://iris.cnr.it/retrieve/3ada6db1-8122-4d23-8ff4-f1f8c1e658c2/Abba_%20et%20al_MPMI_2009.pdf — Results, p. 1415, lines 197–199 | supports | The difference in colonization for SOD1-null fungi was significant at both time points. |
| source-10 | source:uniprot:Oidiodendron-maius-SOD1-OmSOD1-json; https://rest.uniprot.org/uniprotkb/search — Search results and EMBL cross-references | context_only | One of seven results points to the published accession EU386164. B2CBG7 matches all 154 residues of the deposited translation. |
| source-11 | source:uniprot:B2CBG7-json; https://rest.uniprot.org/uniprotkb/B2CBG7.json — Sequence and EMBL fields | context_only | The complete protein matches the translation of EU386164, accession ACA63445.1. |
| source-12 | source:ncbi:EU386164-gb; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Source, gene and CDS features | context_only | The record names strain Zn and Sod1. The translation ACA63445.1 is identical to UniProtKB B2CBG7. |
| source-13 | doi:10.3389/fpls.2026.1924430; https://pmc-oa-opendata.s3.amazonaws.com/PMC13623903.1/PMC13623903.1.xml — Results, paragraph referring to Supplementary Figure 4 | supports | The authors did not find a significant difference in root colonization between the wild type and any of three OmPKS197601 mutants. The apparent trend for one mutant did not reach significance. |
| source-14 | source:uniprot:A0A0C3DI71-json; https://rest.uniprot.org/uniprotkb/A0A0C3DI71.json — Sequence and organism | context_only | The 154 residues of the strain Zn proteome entry agree exactly with both ACA63445.1 from EU386164.1 and B2CBG7. The proteome entry carries the locus OIDMADRAFT_18612. |

## Limits And Additional Notes

- A nonsignificant difference in early entry is not evidence of equivalence. The hormone treatment also affected germination.
- The ericoid experiment concerns a different association. Changes in conidiation leave open a contribution from overall fungal fitness.
- The repository copy of the dismutase paper was available through a text extraction. The microscopic scoring terms were legible. The formula was ambiguous and the figures could not be checked visually.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T061207Z-fungal-pelotons-entry-and-occupancy
kind: record
repository: culturebotai/TraitMech
title: When a fungal hypha forms a coil inside a plant cell
started_at: '2026-12-16T22:10:02Z'
finished_at: '2026-12-17T06:12:07Z'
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
summary: In orchids, fungal entry can precede coiling and the fraction of invaded
  seeds is distinct from the later number of cells with pelotons. In an ericoid association,
  fungal Sod1 contributes to colonization measured by coils.
source:
  git_revision: 9b38097835626dbb2f446c50ad58669364033455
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
    sha256: 84e73bdec339579d02f42446fdcc0c1b667530b196576567af7a36ac2dff23f8
    role: context
  - path: app/dashboard/priority.json
    sha256: 6dbb0f403012b7b6cb4851eebf4ca5e204d0d1681b38bc0e2738fba162f94750
    role: context
  - path: app/discussions/data.js
    sha256: 0a60357cf457212c00f69da4e82d52622c18b0ad3af0fe2d9bd5cda891151dcb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/cellulolysis.yaml
    sha256: 55c30b7b633fae1b67a24e8045c60ee44c2c963bcd8b8e49d230b1306236a671
    role: context
  - path: data/traits/morphology/fungal_internal_mycorrhizal_vesicle_formation.yaml
    sha256: 59a79492d77b66c6afa12d376bdc5501e78ae16e89cd99f0daef9d8638addc54
    role: context
  - path: data/traits/morphology/fungal_peloton_formation.yaml
    sha256: d8e284aa2ef14f6117f7363b96a5478ffe7570591719d5fbe73b219687fc81b1
    role: target
  - path: data/traits/other/rhizoid_colony.yaml
    sha256: e1610002faf41335d34914d00ecdc127d48c0d68c0915804890352776eee1644
    role: context
  - path: data/traits/physiology/bioluminescence.yaml
    sha256: 936cb8429469d66798b26d3a9867b48fcb6dab793734b8bd015e53d01b314862
    role: context
  - path: data/traits/physiology/oxidase_activity.yaml
    sha256: feafad171e89a9ae22d862232c934fa1ea03443717f760e50e3174662ab5ca12
    role: context
  - path: data/traits/physiology/urease_activity.yaml
    sha256: 16998b754fb3bb6a62d1eefa735214c24ac636dedcf2823476b72b95f492eefa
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
  - path: history/records/fungal_internal_mycorrhizal_vesicle_formation/2026-10-07T231455Z-codex-a36f36.yaml
    sha256: cce57499480dd9790cbd44d543c3fc4dc51d9e6a1859286d87a78fa63431b7af
    role: context
  - path: history/records/fungal_peloton_formation/2026-10-07T154401Z-codex-7975cf.yaml
    sha256: 5e49a26dafc49d06ee9f95b3f31935dd27d563959841e3482d1d146c6431d80a
    role: context
  - path: history/records/fungal_peloton_formation/2026-12-17T050831Z-codex-154fc2.yaml
    sha256: b79f6ed59f62371b4027ba4d21075d6e7c28aa11815f304ba0f8d6d9b83c44c9
    role: context
  - path: history/records/oxidase_activity/2026-08-31T104604Z-codex-b42a98.yaml
    sha256: ede186f78ed030bdf5364a17ba1d59133e9dadfe3da17f99c70f859cfeb2955f
    role: context
  - path: history/records/rhizoid_colony/2026-09-11T124801Z-codex-6fa972.yaml
    sha256: e729c6f13e4fb5cfed534e6b47f393f2c0b9fde219a62cc267594bbefff2fe05
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: d7d3056028ae91ae28e650818fb71caf48587d91720127b9903d0072517852ca
    role: context
  - path: pages/category/physiology.html
    sha256: 7c1a2684acd4e38aca59d09b966d4d71fa9806f2eb6ad6e729a4e5619c26dac3
    role: context
  - path: pages/data/traits.json
    sha256: c13209d95e1a03b016f77425c90ac063823d2d199a3895a938731bd51641a18e
    role: context
  - path: pages/traits/morphology/fungal_peloton_formation.html
    sha256: 16a87827c30f223c71894a0ca33940cb42d549b9ee1829b9b49a2dc64e92367c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 804dab7ec9ffdc413b1c83c7ac0559530ab4236a1316555e41274e710985f291
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8e14a20c16025db892ecaede08c900ee52d3118867f04f3b9c2481513822d0d4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4886a099f06b84ffbefa20a8b106fcac2148675da57b1842512ba1fd1a41f943
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3ee73f144b62087e122689a4d3f5baf2b48abce383211f2bd773cb8e63d8d158
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1219c4d12c2dc1ba3b1cfac4de8b524e338ed39a8f9cb8061b9780cb0c24bc02
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 44b94f4b024c76632e003cdab2a7b9937585c302577f999358e6e16cf6d4f2f7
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
    sha256: 2bf38a05b2a617b06ddb4b506e40227a38cd540d3311299a337992d6a48b1f19
    role: context
  - path: research/acid_phosphatase_activity-causal-sources-2026-12-12.json
    sha256: 5fd95bf71d587e98884319e55e69487fe04ef8e715f57eae25d2cc6430ed95df
    role: context
  - path: research/aerobic-causal-sources-2026-12-12.json
    sha256: 700a2750e6a2be31cd994f9d7327e441a45008259e2dd66d0b4e4dabf9b1855f
    role: context
  - path: research/alkaline_phosphatase_activity-causal-sources-2026-12-13.json
    sha256: 441117d8f1a401ec1b9c54aac6544e44e5701cc32ae641652c0db60fe0faed46
    role: context
  - path: research/beta_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: d81e94283f19b56bdb88adfdc512289e96ce26402095d50a1ce815a5c15216eb
    role: context
  - path: research/chemotropism-causal-sources-2026-12-14.json
    sha256: 6370d21ca7e9042e8fa7e664d548a02fe42a82cae30dd5a958ef474f1d261e8e
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
    sha256: ed50cd5c8d89ebe66286015fc36b4f11e96e662bb9014b0bf22c94e6aa015e7b
    role: context
  - path: research/fungal_peloton_formation-causal-research-2026-12-17.md
    sha256: c253d8d05bfeb4d6e75f2270c759ceefdcb2f24fbc893681cb1910a01925a237
    role: context
  - path: research/fungal_peloton_formation-causal-sources-2026-12-17.json
    sha256: 646d9b3e4ebb9aa584d4228f34b8eccfee342761d35490b54f85bcc8eabdf9ae
    role: context
  - path: research/gravitropism-causal-sources-2026-12-16.json
    sha256: 1e37391c5db10a15b0c0de0765c6bb3abdce3d142bf0422c041f2f2da706ccee
    role: context
  - path: research/iodate-causal-sources-2026-12-11.json
    sha256: 2e68d166faf7048a6976107a8b73eb7f69880290b144cefb7c0ff6d604fa5800
    role: context
  - path: research/iron-oxidation-causal-sources-2026-12-11.json
    sha256: 8f27f9270f12fe548c65529b673194fd001357ec60c614a597bf071259fa45d1
    role: context
  - path: research/leucine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: b309afe0524a1245304b2ccb27a69d08e29c27415d97bd9842e9133186c1c84a
    role: context
  - path: research/manganese-oxidation-causal-research-2026-12-11.md
    sha256: d902479253d129407e2a51240a8e6923eabe649df3e1a407cfc6c8f368e87196
    role: context
  - path: research/metabolism-causal-sources-2026-12-12.json
    sha256: ea343eb1acd0a92cc76677dabc6620cc4d8992bae52d8c9dd2d5a730ee483c82
    role: context
  - path: research/oxphos-causal-sources-2026-12-12.json
    sha256: 74f727546e7e07e6dc6e4c5ab89207739cf5eb3eee229939d1d90091a1930ee4
    role: context
  - path: research/respiration-causal-sources-2026-12-12.json
    sha256: ef1ea67fd2e881b26ce045060509c396bdb750c0a2791845baf1149846e0438c
    role: context
  - path: research/traits/ecology/animal_pathogen-deep-research-falcon.md
    sha256: fafcaa4b0e0df39997876ace93df196db8b9a5ead69d923d377ad827f299b340
    role: context
  - path: research/traits/ecology/pathogenic_to_host-deep-research-falcon.md
    sha256: 1ed6a9dfdfdab722d0fb1a21da184cbbb32191332120aea4651fed3d27096a6a
    role: context
  - path: research/traits/environment/aerotolerant-deep-research-falcon.md
    sha256: 6d95564ab53550b2e9fa6173be208f68ed0f085d4432d5a569931d12695d8a35
    role: context
  - path: research/traits/environment/alkaphilic-deep-research-falcon.md
    sha256: a0d748c9153accca56f4603846f603906cd5fc136e0de345f55157b777025f0f
    role: context
  - path: research/traits/environment/copper_tolerant-deep-research-falcon.md
    sha256: a13f3a85b8bf51a8148e9b13f033409c2e837800c9d47ab1ac0faaf746960d4d
    role: context
  - path: research/traits/environment/facultatively_alkaphilic-deep-research-falcon.md
    sha256: 9431f3d5ff996985b719c667a6923851d310b588245b7c1076d4e251c54e4468
    role: context
  - path: research/traits/environment/halotolerant-deep-research-falcon.md
    sha256: 21918dcda47254d435804be36612295c0c6052677007c87b14853c07e18cc08f
    role: context
  - path: research/traits/environment/oxygen_preference-deep-research-falcon.md
    sha256: 7652f996d6e0d4e3df5588844ec6858738265684d5ac3024a95b820d595c524a
    role: context
  - path: research/traits/environment/ph_delta-deep-research-falcon.md
    sha256: 0fe1ac9cfc13a0d0d4e96a68367dc9066a84554eb8369b11349da29b836dc069
    role: context
  - path: research/traits/environment/ph_delta_high-deep-research-falcon.md
    sha256: 456653650b85e51c03f46c9bf8f45470f010d35745b5a2f5dbf54e0856b05e9b
    role: context
  - path: research/traits/environment/ph_growth_preference-deep-research-falcon.md
    sha256: 5aebb2859d000bff184a51d7096da9ffbfd9719e595a0c07e919314ad4c44cda
    role: context
  - path: research/traits/environment/ph_range-deep-research-falcon.md
    sha256: 0d3610a41b925db710c92320b754237bed4f8c435f3b0608d3198c3fdd9e21dc
    role: context
  - path: research/traits/environment/ph_range_low-deep-research-falcon.md
    sha256: a9d2d36a3b7e1cbe5d6cb6dab50577315df72fc835514366d60c0f087238ab13
    role: context
  - path: research/traits/metabolism/aerobic_respiration-deep-research-falcon.md
    sha256: e2e3062f2c310e5f438c01eea2cdc0b4e34326ab0e47e00a8f50d38e28c4b8ef
    role: context
  - path: research/traits/metabolism/biopolymer_degradation-deep-research-falcon.md
    sha256: 1176a9ec1d56849c655e4c14ae3d159bdca9b1f013aefea20f976bfa474a005c
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-codex.md
    sha256: aaceaf88c5a6e4be31e0c67ef0d06bc0adfb4718cd394d11974c9afc6505fd1f
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-falcon.md
    sha256: 3a0efac818030dfc8d47176be71fbcb393cc257da4f6cdd9ad5cdba28dfd534a
    role: context
  - path: research/traits/metabolism/electron_transfer-deep-research-falcon.md
    sha256: 796bd8d89fcdf7933dccf1d1beeb55c811e39ebaaedd2282629413f3ed159aa4
    role: context
  - path: research/traits/metabolism/lignin_degradation-deep-research-falcon.md
    sha256: 6175a1f3fd53b8a262307c38d1c7d2464756de7def9f76a8fcbd1c180375437f
    role: context
  - path: research/traits/metabolism/nitrogen_fixation-deep-research-falcon.md
    sha256: e6c9f9990f039ef2a98ad249cb34467c3b6fbd81f8f2e4b0c339e75331346e52
    role: context
  - path: research/traits/metabolism/respiration-deep-research-falcon.md
    sha256: d7e48eecdfc2ed624424f1218c566f1c74921789aa13cf540372678d7ddcf57f
    role: context
  - path: research/traits/morphology/pigmentation-deep-research-falcon.md
    sha256: 6cf45098ce80fa55247394aa7cc236b8178cb8f7a83877648507b817426945cf
    role: context
  - path: research/traits/physiology/bioluminescence-deep-research-falcon.md
    sha256: fdb87b4bafc7c54fb47e7c77d44cd7c46ff5217d8f47eb34e60ac59c9c7c36d9
    role: context
  - path: research/traits/physiology/catalase_activity-deep-research-falcon.md
    sha256: fa1f4637a3058972cadc7d6450a6721fef0f9afe184e99f5694feac96516f3ed
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/dormancy-deep-research-falcon.md
    sha256: 9ceda2bc5429e20d987cd362bd194047f54c964327a01a0ce25ef2bb0b232f45
    role: context
  - path: research/traits/physiology/oxidase_activity-deep-research-falcon.md
    sha256: abde5ccb0056197c952d77c72069d4aaea4bc9aae1aa1f9e6b219be8e9fc103b
    role: context
  - path: research/traits/physiology/quorum_sensing-deep-research-falcon.md
    sha256: e1afb3afacf2785c6b7b1f21c8fee1a63a048d33e6931cbd717d73909f56239c
    role: context
  - path: research/traits/physiology/urease_activity-deep-research-falcon.md
    sha256: b8086c28e2142144e4caf87dedf036396f470ddf8555ec8bb32d0c8ab53c3c93
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T161000Z-cycle2-stage5-remediated-records-review/review.yaml
    sha256: 82013a9eaa4b6c8ca7c8a3c87e1dff18d3069939291a8e1ead35398471d16e48
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261024T025000Z-cycle3-stage5-remediated-records-review/review.yaml
    sha256: e5a486426c0e12e65be815867ce7eb2a06e6f5604967b5124d0ea5ba1e33df1c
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
  - path: reviews/structured/20261104T111500Z-cycle9-stage5-remediated-records-review/review.yaml
    sha256: cc58671a23dca008db287b36cc5f4253bc25d48319c06e79d520d6f0ebfc8135
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261216T031247Z-colony-shape-evidence-boundaries/review.yaml
    sha256: 3a1d3ec739eda3f577f02ef8828fd3f00c3e007794784fa9b29a25ded762b3a0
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
targets:
- kind: maintained
  path: data/traits/morphology/fungal_peloton_formation.yaml
  target_id: traitmech:000666
  label: fungal peloton formation
  ownership_note: Check fungal hyphal coiling inside plant cells and distinguish evidence
    on the formation of coils from subsequent transfer of nutrients.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000666
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: These comparisons do not identify a fungal controller of hyphal bending,
      establish a common signal in orchids and ericoid roots or make nutrient movement
      a definition of coiling.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000666
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000666
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000666
  command: uv run --offline python .temp/causal-20261210/inspect_activities_final_v1.py
    activities v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000666
  command: uv run --offline python .temp/causal-20261210/verify_activities_products_v1.py
    activities v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 14 retained files and 13 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000666
  command: uv run --offline python .temp/causal-20261210/verify_activities_coils_sources_v1.py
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
  - traitmech:000666
  command: uv run --offline python .temp/causal-20261210/check_activities_candidates_v1.py
    activities check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A0C3DI71.
  target_ids:
  - traitmech:000666
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/pelcoil-canary-v2 --out .temp/causal-20261210/pelcoil-canary-uniprot-v2.tsv
    --accession A0A0C3DI71
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 13 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000666
  command: just verify-snippets --record .temp/causal-20261210/pelcoil-record-draft-v2.yaml
    --out .temp/causal-20261210/pelcoil-live-snippets.tsv --delay 275
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 13 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000666
  command: just verify-snippets --record .temp/causal-20261210/pelcoil-record-draft-v2.yaml
    --out .temp/causal-20261210/pelcoil-live-snippets-v2.tsv --delay 404
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 13 unresolved. The publisher articles, supplement, full text and indexed
    abstract support different parts of the graph. Two excerpts come from a retained
    text extraction of a repository paper. Its native PDF was unavailable. The live
    abstract service returned HTTP 503 across 3 attempts. The final check left 6 references
    unresolved. The independent source checks below provide the evidence for these
    excerpts.
  target_ids:
  - traitmech:000666
  command: just verify-snippets --record .temp/causal-20261210/pelcoil-record-draft-v2.yaml
    --out .temp/causal-20261210/pelcoil-live-snippets-v3.tsv --delay 533
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/nph.14279
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scope of the
    work
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: context_only
  summary: The authors identify ammonium transporters and propose a model of nitrogen
    exchange during orchid mycorrhiza.
  snapshot_sha256: 93262eabadf1b799158e775cb22792e0a61d7600a906146f41cc8228b2f0c51a
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/nph.14279
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fnph.14279
    — Figure 5a–c, p. 373
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: supports
  summary: The sections show intracellular coils of Tulasnella calospora in the Serapias
    vomeracea protocorm. The authors distinguish younger coils filling a cell from
    condensed and collapsing coils.
  snapshot_sha256: 9af10f3dfb4cb9e7acfd41b73839bbe2564dbab9480932d18eda7edebe26f319
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/1365-2745.70188
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2F1365-2745.70188
    — Table 1, continued, p. 3681, CCI row
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: supports
  summary: The study calls ericoid coils pelotons. It scores intersections with intracellular
    coils separately from the presence of hyphae.
  snapshot_sha256: 4f30a0c1041488225fb28902558a6ca8194a47ed2521f699c42d8d93cd5d6c77
- evidence_id: source-4
  kind: authority
  reference: doi:10.1111/nph.19338
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fnph.19338
    — Figure 1 and right column, p. 1409
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: supports
  summary: Pelotons are tightly coiled fungal hyphae in orchid cells. The section
    distinguishes the colonized basal region from the apical region.
  snapshot_sha256: 73226e1459660781e62d5dbdfbbd218f78ae251599d95a821a0826b809aad5fb
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1093/plphys/kiad517
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10756758.1/PMC10756758.1.xml
    — Symbiosis comparisons
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: supports
  summary: The study identifies Tulasnella sp. HR1-1 and Bletilla striata. The hormone
    comparison separated entry from subsequent peloton formation and reported no significant
    effect on mycelial growth in the control.
  snapshot_sha256: 00796dba8aab3e05592b715ba872bb50e86a518928c135f3c3df82f7ad4ac213
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1093/plphys/kiad517
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10756758.1/PMC10756758.1.pdf
    — Figure 1A–C, p. 549
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: context_only
  summary: The authors counted symbiotic cells per protocorm after two weeks. The
    GA treatment reduced this number and also reduced germination. The figure distinguishes
    occupied cells from the site of fungal entry.
  snapshot_sha256: 0c22d701359dc25e53700c2b03bbb59c9d531548287accc0040eeb44b0a02759
- evidence_id: source-7
  kind: primary_source
  reference: DOI:10.1093/plphys/kiad517
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10756758.1/kiad517_supplementary_data.zip
    — Supplemental Figure S1A, PDF page 1
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: context_only
  summary: Panel A measures fungal growth area. The control and GA groups share a
    significance letter.
  snapshot_sha256: c146895dd819be41e3c9c1207ab1195b93554e345879dede72d0d2fd30950385
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1094/mpmi-22-11-1412
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, outcome
    of SOD1 loss
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: supports
  summary: The mutant formed fewer conidia and had lower mycorrhization of bilberry
    roots.
  snapshot_sha256: 1db8e0e10219ffe4d628ed6c4a2c0202203e09bf87f2a46195169c743e81c04a
- evidence_id: source-9
  kind: primary_source
  reference: DOI:10.1094/MPMI-22-11-1412
  locator: https://iris.cnr.it/retrieve/3ada6db1-8122-4d23-8ff4-f1f8c1e658c2/Abba_%20et%20al_MPMI_2009.pdf
    — Results, p. 1415, lines 197–199
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: supports
  summary: The difference in colonization for SOD1-null fungi was significant at both
    time points.
  snapshot_sha256: 0f9745fde6dc3d69d5ae04dfee2b1a3a6da1ac681b704e92131e27f2ecdea723
- evidence_id: source-10
  kind: database
  reference: source:uniprot:Oidiodendron-maius-SOD1-OmSOD1-json
  locator: https://rest.uniprot.org/uniprotkb/search — Search results and EMBL cross-references
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: context_only
  summary: One of seven results points to the published accession EU386164. B2CBG7
    matches all 154 residues of the deposited translation.
  snapshot_sha256: c0d3be095075794ed5bc9cf28d8c2476f79273d0ca0be625c4c03f7b439706f8
- evidence_id: source-11
  kind: database
  reference: source:uniprot:B2CBG7-json
  locator: https://rest.uniprot.org/uniprotkb/B2CBG7.json — Sequence and EMBL fields
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: context_only
  summary: The complete protein matches the translation of EU386164, accession ACA63445.1.
  snapshot_sha256: 5b1171329400788fa80f675c0d667c0f7c84ac67f9d013f4b91074128d93fb65
- evidence_id: source-12
  kind: database
  reference: source:ncbi:EU386164-gb
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Source, gene
    and CDS features
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: context_only
  summary: The record names strain Zn and Sod1. The translation ACA63445.1 is identical
    to UniProtKB B2CBG7.
  snapshot_sha256: 55644ba70f7e0757a95ae5cffc989d2e0348e18e78b6e48d3afe9ae52d9f2de9
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.3389/fpls.2026.1924430
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13623903.1/PMC13623903.1.xml
    — Results, paragraph referring to Supplementary Figure 4
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: supports
  summary: The authors did not find a significant difference in root colonization
    between the wild type and any of three OmPKS197601 mutants. The apparent trend
    for one mutant did not reach significance.
  snapshot_sha256: 3475f1af1067d8361e1994ea979c5b0fe9bbc654c885ba35a82b322ec236fd96
- evidence_id: source-14
  kind: database
  reference: source:uniprot:A0A0C3DI71-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0C3DI71.json — Sequence and organism
  accessed_at: '2026-12-17T04:55:40.943398Z'
  support: context_only
  summary: The 154 residues of the strain Zn proteome entry agree exactly with both
    ACA63445.1 from EU386164.1 and B2CBG7. The proteome entry carries the locus OIDMADRAFT_18612.
  snapshot_sha256: ea889efa55c80b1c27c6bea7f35b277d1e6a51ece815a285cfe468e1bbe7da3c
assessments:
- assessment_id: meaning
  area: identity
  topic: Which fungal structures the authors call pelotons
  outcome: supported
  summary: The orchid images show intact and older coils. The ericoid study also calls
    intracellular coils pelotons and scores them separately from hyphae alone. The
    comparison with arbuscules is morphological.
  target_ids:
  - traitmech:000666
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: entry
  area: graph
  topic: How the study distinguished entry and coiling
  outcome: supported
  summary: Supplemental Figure S1B measures seeds with fungal entry. Panel A concerns
    fungal growth area. Main Figure 1 measures occupied cells later. The paragraph
    that points to S1A for entry conflicts with the panel labels.
  target_ids:
  - traitmech:000666
  evidence_ids:
  - source-5
  - source-6
  - source-7
- assessment_id: colonization
  area: graph
  topic: What the ericoid mutant comparison measures
  outcome: supported
  summary: The abstract reports reduced colonization. The scoring paragraph uses counts
    of coils and epidermal cells. A separate polyketide synthase comparison gave no
    significant effect and does not support a further edge.
  target_ids:
  - traitmech:000666
  evidence_ids:
  - source-8
  - source-9
  - source-13
- assessment_id: sequence
  area: grounding
  topic: How the strain protein was identified
  outcome: supported
  summary: The strain Zn sequence A0A0C3DI71 agrees at all 154 residues with the source
    translation ACA63445.1 and B2CBG7. Only the strain entry in this pair carries
    the verified proteome link.
  target_ids:
  - traitmech:000666
  evidence_ids:
  - source-10
  - source-11
  - source-12
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 13 excerpt occurrences matched the retained sources. The manifest covers
    14 files, with 5 locally imported with publication pending, 9 awaiting receipt
    verification. Each record has its own event history and a linked source revision.
    The check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000666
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
findings: []
actions: []
links:
- research/fungal_peloton_formation-causal-sources-2026-12-17.json
- research/fungal_peloton_formation-causal-research-2026-12-17.md
- history/records/fungal_peloton_formation/2026-12-17T050831Z-codex-154fc2.yaml
limitations:
- A nonsignificant difference in early entry is not evidence of equivalence. The hormone
  treatment also affected germination.
- The ericoid experiment concerns a different association. Changes in conidiation
  leave open a contribution from overall fungal fitness.
- The repository copy of the dismutase paper was available through a text extraction.
  The microscopic scoring terms were legible. The formula was ambiguous and the figures
  could not be checked visually.
tags:
- microbiology
- microbial-physiology
- fungal_peloton_formation
- primary-evidence
```
