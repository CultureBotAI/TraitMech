# Wide NaCl growth intervals in two fungi

- Review: 20261219T080207Z-wide-nacl-growth-intervals-in-wallemia-and-aspergillus
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T02:02:17Z
- Finished UTC: 2026-12-19T08:02:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two reports provide independent lower bounds on the width of NaCl growth. Both exceed eight percentage points. The graph also records a measured solute response in one of the fungi.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base eaea85ec051691e31580e1d8f2c72cdbc11d9ceb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000482 | data/traits/environment/nacl_delta_high.yaml | maintained | NaCl delta high |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000482 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000482 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000482 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000482 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000482 | The source check verified the ontology, 7 retained files and 9 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000482 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000482 | 2 unresolved, 5 verified in abstracts, 2 absent from abstracts. The five excerpts on Wallemia match the indexed abstract. The Aspergillus observation and later database definition occur in the full articles. The index could not resolve the original classification paper. Both excerpts were checked in its archived PDF. |

## Scientific And Domain Assessments

### Identify the source of the NaCl interval

identity: supported. Targets: METPO:1000482.

The taxonomic records confirm the two fungal species. The Aspergillus microscopy paper identifies EXF-12860. The Wallemia comparison here uses the species name from the abstract.

### Check whether a lower bound is enough for this class

graph: supported. Targets: METPO:1000482.

Wallemia grew slowly at 10% NaCl and grew best at 15 to 20%. Confirmed growth at 10 and 20% already establishes a ten-point span. The class is open above eight, so estimating the mass concentration of saturated brine is unnecessary.

### Check the units and class boundaries

graph: supported. Targets: METPO:1000482.

Table 1 of the 2021 BactoTraits paper distinguishes NaCl range, optimum and width. A strain receives one width class. The 2026 release uses different thresholds. The class here follows the pinned METPO release.

### Check the independent fungal example

evidence: supported. Targets: METPO:1000482.

The microscopy study compares growth at 1 and 5.13 molar NaCl. The difference multiplied by the molar mass of sodium chloride is about 241 grams per litre, or 24.1 percentage points by mass per volume. The later study compared two exposures and measured a growth curve at the lower concentration.

### Separate the measured response from the classification

graph: supported. Targets: METPO:1000482.

The authors measured increased glycerol accumulation with salinity in Wallemia. This observation does not by itself explain the endpoints of the growth interval or the width in other fungi.

### Source coverage and record history

provenance: supported. Targets: METPO:1000482.

All 9 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 7 external files. External file counts are 6 locally imported with publication pending, 1 verified in the local catalog without a publication receipt. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/aem.02702-13; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24162565&amp;retmode=xml — Abstract, salinity range, growth rate and solute accumulation | supports | Wallemia ichthyophaga grew at 10 percent NaCl and had an optimum at 15 to 20 percent by mass per volume. Even the difference between 10 and 20 gives a lower bound of ten percentage points. Glycerol accumulation increased with salinity. |
| source-2 | source:ncbi:taxonomy-sodium-chloride-breadth-six-species-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=575322,1182451,718002,1520782,245174,75750&amp;retmode=xml — Taxon 75750, 245174, ScientificName and Rank | context_only | NCBI Taxonomy lists Aspergillus sydowii at species rank under taxon ID 75750. This confirms the name and rank of the canonical example. NCBI Taxonomy lists Wallemia ichthyophaga at species rank under taxon ID 245174. This confirms the name and rank of the canonical example. |
| source-3 | doi:10.1016/j.ecolind.2021.108047; https://hal.science/hal-03359287v1/document — Table 1, printed page 4, rows for NaCl range and delta | supports | The table distinguishes the concentrations that support growth from the width calculated from the range. A strain receives one width class. The thresholds are 1, 3 and 8 percent. |
| source-4 | doi:10.1038/s41597-026-06652-2; https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml — Table 1, halophily_delta | supports | The later release uses the minimum and maximum to determine the extent. Its thresholds of 1, 5 and 9 percent differ from the earlier release. |
| source-5 | doi:10.3390/jof6040316; https://pmc-oa-opendata.s3.amazonaws.com/PMC7711451.1/PMC7711451.1.xml — Results on morphology, Figure 2A and 2B, body paragraphs 15 and 16 | supports | The authors compare hyphae of Aspergillus sydowii EXF-12860 grown at both 1.0 and 5.13 molar NaCl. The observed concentrations differ by 4.13 moles per litre. The cells at high salinity had a distinct morphology. |
| source-6 | doi:10.3389/fmicb.2022.840408; https://pmc-oa-opendata.s3.amazonaws.com/PMC9108488.1/PMC9108488.1.xml — Introduction and experimental design, paragraphs 0 to 3 | context_only | The paper compares Aspergillus sydowii EXF-12860 at 1 and 5.13 molar NaCl. It cites earlier evidence for growth at saturation. The supplementary dry weight growth curve is for 1 molar NaCl. |
| source-7 | source:pubchem:CID-5234-molecular-weight-and-formula-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5234/property/MolecularFormula,MolecularWeight/JSON — PropertyTable, CID 5234, MolecularFormula and MolecularWeight | context_only | The NaCl record gives a molar mass of 58.44 grams per mole. A difference of 4.13 moles per litre is therefore about 241 grams per litre, or 24.1 grams per 100 millilitres. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000334, METPO:1000335, METPO:1000482 | supports | METPO places NaCl delta high under METPO:1000335 and gives the related synonym Nad_&gt;8. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0085001, PATO:0001492 | supports | PATO distinguishes salinity from growth rate. These sources describe growth in relation to the concentration of a specific solute, sodium chloride. |
| release-go | GO releases/2026-07-26; go.obo — GO:0006814, GO:0006821, GO:0006970, GO:0008283, GO:0009651, GO:0071472 | supports | The terms distinguish chloride transport, stress responses and proliferation. The studies identify which responses were measured. |
| release-chebi | ChEBI 254; chebi.obo — CHEBI:17750, CHEBI:17754, CHEBI:17996, CHEBI:26710, CHEBI:27592, CHEBI:29101 | supports | The chemical entries distinguish sodium chloride, sodium ion, chloride and the individual compatible solutes. |

## Limits And Additional Notes

- The Wallemia abstract describes saturation without a numerical endpoint.
- The minimum span uses a concentration within the optimum as evidence of growth.
- Changes in the amount of glycerol do not explain both limits of growth.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T080207Z-wide-nacl-growth-intervals-in-wallemia-and-aspergillus
kind: record
repository: culturebotai/TraitMech
title: Wide NaCl growth intervals in two fungi
started_at: '2026-12-18T02:02:17Z'
finished_at: '2026-12-19T08:02:07Z'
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
summary: The two reports provide independent lower bounds on the width of NaCl growth.
  Both exceed eight percentage points. The graph also records a measured solute response
  in one of the fungi.
source:
  git_revision: eaea85ec051691e31580e1d8f2c72cdbc11d9ceb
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
    sha256: e708e93fda28b2e6e0a1bd5da04746708670762bf2a94968f1de2d8ac6519cc9
    role: context
  - path: app/dashboard/priority.json
    sha256: 1b17531aa5a6665498347fa2e408851dc23cb34911aad7b8905cae50ada8a62c
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/environment/nacl_delta_high.yaml
    sha256: 530c6c9c382ea8d074721fdfd739274c791daa92fa59617dd03abd1b0f13b031
    role: target
  - path: data/traits/environment/nacl_delta_low.yaml
    sha256: e8d2845729d570ec62cac74315f293713e91310f74084eefc884b4f9f3f65676
    role: context
  - path: data/traits/environment/nacl_delta_mid1.yaml
    sha256: f2956a1477854354d39cebf8487760743b6114eb92f3c0bb251c9da755e512f0
    role: context
  - path: data/traits/environment/nacl_delta_mid2.yaml
    sha256: 05be687a40e833ac4a768e1e3cb06afb2fcc2bedfcfb25dbaff07f77719b3aaf
    role: context
  - path: data/traits/environment/nacl_optimum_high.yaml
    sha256: d20eb7e58c76f2d9d8fc67c729c4083d3f82c47e7f8e8bba7938d34aa193169f
    role: context
  - path: data/traits/environment/nacl_optimum_low.yaml
    sha256: a9b900654e82cbcc49f3f87c6f85ed252e5ddeb80a2333f6ac0d63986b9fd953
    role: context
  - path: data/traits/environment/nacl_optimum_mid1.yaml
    sha256: 351f71a9be00599ed8998085f37da10d8c9785c6276b4dfa27f16957f339342f
    role: context
  - path: data/traits/environment/nacl_optimum_mid2.yaml
    sha256: 071267a12b81e8752f383e28d023a9073117aabde23d054db56f9473aa3b73bb
    role: context
  - path: data/traits/environment/nacl_range_high.yaml
    sha256: 8dc42d6314212311705c0bca3c6152e7a176b8c24ea48e3893e19f7abb8894b2
    role: context
  - path: data/traits/environment/nacl_range_low.yaml
    sha256: ec6f2ab0efcc80547dad422463d8f229485571796ae2d7fdc1361a51c9ece111
    role: context
  - path: data/traits/environment/nacl_range_mid1.yaml
    sha256: d9845bbf4c4b984950961ce34566a08fe8951e071ca52adaa5f87c396f5080fb
    role: context
  - path: data/traits/environment/nacl_range_mid2.yaml
    sha256: 09a43199359b24571bc235ac407aed8fdbc08a011c1302494ca0cae6faf0a7e7
    role: context
  - path: data/traits/environment/temperature_range.yaml
    sha256: 823008025f15000d1ca8d85a632b8f5aa6ab535e272f42dfc3707af669d919a1
    role: context
  - path: data/traits/environment/temperature_range_mid1.yaml
    sha256: 36c07b5f17e8a08e1915b45da766d27d994bc44a9faf839581135ef1fdc70744
    role: context
  - path: data/traits/environment/temperature_range_mid2.yaml
    sha256: e5778d9d7d7244d5e50580786af083cdadada1a95ff576e4dffe5f06c00783ae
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
  - path: history/records/nacl_delta_high/2026-08-26T104405Z-codex-cab03f4.yaml
    sha256: a1df0f2ddb83be0f817dc58b24bdfa20424ca6475fffedee0dbaf7df930a98cb
    role: context
  - path: history/records/nacl_delta_high/2026-12-19T065538Z-codex-be155b.yaml
    sha256: b9ba44b42f82a5e2deafef69bbe5715ead3baffec014683f3919ae2532cae42b
    role: context
  - path: history/records/nacl_delta_mid2/2026-09-04T074000Z-codex-0fe1eb.yaml
    sha256: 42a76487ab3e8affb09f3f4ede908071c5eb6d7c8f72f9829a7b595ade60d09c
    role: context
  - path: history/records/nacl_range_low/2026-09-04T080000Z-codex-6bb1d6.yaml
    sha256: c6df582d788b6933d481dbc23eeaec57be8e2239d3d56ba33b837723a0468c2d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 499a6cd9eeee77b0307a3f61bd0b79e7785f7a989937660a0793c52aa52bcc63
    role: context
  - path: pages/category/physiology.html
    sha256: bd1a5179a78071b14488d5cb6a039d489be2281f5a9fe7115383c0562082cb59
    role: context
  - path: pages/data/traits.json
    sha256: f6c574b3d5a1877c63a8899467580a8629d3f47f3f740310dec76a4666da9ee6
    role: context
  - path: pages/traits/environment/nacl_delta_high.html
    sha256: c08fc51b5d3a451b00ced2231cae0cb7dfd5e0f812009020e48fc5237c21d6d5
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3a63b24c868aba55bcc51ffe4ddad1ad6ae51343b4c178b451d69ab96064dad4
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: edd50ddba12bf9acef613510a49521722c680e221798ae0f0c9fc623ff4dfe37
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5cff3eb5d5f234ad4a971515a3a5cb293f1dc85af74a05c44a655f2329522b5f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e34d58294e99d8c2d21a4c4a370f42eea2eee36509d48e4d9632e278ef77ab27
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 5d10ab376de2d2311bdf282ff75e6f6cc18d96b95fcd8306a3490eda08dcd116
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/aom-causal-sources-2026-12-11.json
    sha256: 670734133c9e016d0598fdb0751c05a99b61767fed128844b2205e0c2e66563d
    role: context
  - path: research/nacl_delta_high-causal-research-2026-12-19.md
    sha256: 67c5c92f20cdbdab77f5971b721ded2448111394f3cda2b874178e03172fdf26
    role: context
  - path: research/nacl_delta_high-causal-sources-2026-12-19.json
    sha256: f21cd7e1e461d22dbd5681696514950447506cc31255be2dd8610af5033bf9a7
    role: context
  - path: research/traits/environment/delta_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 597d06b40aad795251170d7b6e29c775c8e0c288cd32e155626e59950709f4e0
    role: context
  - path: research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md
    sha256: 5f63089c9e11d9d531591d00f4fef65502bd987d5c681e703e24a489e6af115d
    role: context
  - path: research/traits/environment/facultatively_aerobic-deep-research-falcon.md
    sha256: 47b1718ab68925a26210ba01a3016f36b15ae6fa60d6f818d635bc14b532387a
    role: context
  - path: research/traits/environment/growth_range_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: d1dba3aaed1555c8c1e4d0f6249af33033cf750fc5abe2fb448e46ffdc42431e
    role: context
  - path: research/traits/environment/halophily_preference-deep-research-falcon.md
    sha256: 91b50dd3ee25112e982658beebd3c16f98ae85b77e76e144be0c62e7c91c9dbe
    role: context
  - path: research/traits/environment/halotolerant-deep-research-falcon.md
    sha256: 21918dcda47254d435804be36612295c0c6052677007c87b14853c07e18cc08f
    role: context
  - path: research/traits/environment/moderately_halophilic-deep-research-falcon.md
    sha256: e5ba1fa8e8cb2eb1e903270df206145f8ae5ed823b53ec887023366aa9fd75cc
    role: context
  - path: research/traits/environment/nacl_delta-deep-research-falcon.md
    sha256: d9eac78ee213a4dc9648fbcbf8fb49730701eabdddbff5baf4459e1a7e89cfda
    role: context
  - path: research/traits/environment/nacl_delta_high-deep-research-falcon.md
    sha256: 922351015fae09db7e052a99dfc2064e052b6fe3b300f33f665a9a127979615e
    role: context
  - path: research/traits/environment/nacl_delta_low-deep-research-falcon.md
    sha256: 8c74224a6e672b640e52cce6990de3806348184b09407c4604aed6b11976b188
    role: context
  - path: research/traits/environment/nacl_delta_mid1-deep-research-falcon.md
    sha256: a0c1b93c98005e47b7863507369bd3c7291ec071c8bf2ae0cdf823bcd4efb074
    role: context
  - path: research/traits/environment/nacl_delta_mid2-deep-research-falcon.md
    sha256: e4213247ddf3af96d73777a61ab868cff6a97b1209758abdabb09a2667516ba7
    role: context
  - path: research/traits/environment/nacl_optimum-deep-research-falcon.md
    sha256: 462f802f016d199e1aa3fc4c90d99230763d717469dbb7f6a0434b5ddfbaf402
    role: context
  - path: research/traits/environment/nacl_optimum_high-deep-research-falcon.md
    sha256: c506eb6e22ff013ffb9d28c348a4114036c82d2ff42c77839aca6243988df382
    role: context
  - path: research/traits/environment/nacl_optimum_low-deep-research-falcon.md
    sha256: 8d10987347c5c4de961e46a75270be81aa782bee5b0f83488798aaa837ada656
    role: context
  - path: research/traits/environment/nacl_optimum_mid1-deep-research-falcon.md
    sha256: e0a53ff16d0acae0367be85eb3cce5f302f7cbaa65b5af84e06ae3558d664694
    role: context
  - path: research/traits/environment/nacl_optimum_mid2-deep-research-falcon.md
    sha256: 509d6484046dd01c1e03d13fe70e7526a4c15bc6ef51ffa5d0a51aea4c937a5e
    role: context
  - path: research/traits/environment/nacl_range-deep-research-falcon.md
    sha256: a83cfd16581a491916c91c0422bc3b092710937f854c4f2a40ced54c6d100a63
    role: context
  - path: research/traits/environment/nacl_range_high-deep-research-falcon.md
    sha256: d469976f7453ecb35950f0ab3cfc68fca1a19040bf2cc4f71de97aa123cb3031
    role: context
  - path: research/traits/environment/nacl_range_low-deep-research-falcon.md
    sha256: 910a002785e114ca591170caf3be0ffc069802a1aea49d153b5fc6aee6830567
    role: context
  - path: research/traits/environment/nacl_range_mid1-deep-research-falcon.md
    sha256: 53d0382afe4de327e01275a9603c03de7b76378c3086181097c9c91f9416c541
    role: context
  - path: research/traits/environment/nacl_range_mid2-deep-research-falcon.md
    sha256: f751738adf94c1740d81361ed4b9bc3926a4925ff9f557c6b97610204078876a
    role: context
  - path: research/traits/environment/optimum_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 005c383a4e77f45a4458b35783f276c83c51e36831e53c1ed075a80896d420f9
    role: context
  - path: research/traits/environment/piezotolerant-deep-research-falcon.md
    sha256: 51ccdfe0b44c4d0337f66f0260a500314de63b6871eb2b9f4e78434841013d46
    role: context
  - path: research/traits/environment/pressure_optimum-deep-research-falcon.md
    sha256: 4c121014ca66405fd3064c948b6be8e78960bec3b098ee232908b490addc8695
    role: context
  - path: research/traits/environment/pressure_range-deep-research-falcon.md
    sha256: 576cf6186ce796fee7d0b91187549b77f133c3de12d9fa13f449066e936fef9a
    role: context
  - path: research/traits/environment/salinity_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: fa9148f286bf731a9a98aade9dc523ee4809fe4a9bf77e23da129af7b1eabf9d
    role: context
  - path: research/traits/environment/slightly_halophilic-deep-research-falcon.md
    sha256: 469aebe312af23337b2388eb1b9cee1fdca31d87abf0a111edc7e01adf3664a6
    role: context
  - path: research/traits/environment/xerophilic-deep-research-falcon.md
    sha256: c1640b4ec0c5e59b76be2b674d9b85c899ed27fa2fb275422e6b49ac622baa50
    role: context
  - path: research/traits/metabolism/anaerobic_oxidation_of_methane-deep-research-falcon.md
    sha256: 58a3d349410fcb97257da915047e98e7d545266d72b08cec566c3a83b241d5db
    role: context
  - path: research/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium-deep-research-falcon.md
    sha256: 7c393531bf799b1840aaf7d14879008f9e5ce9c9467853245c831f7aa8cf1f2f
    role: context
  - path: research/traits/morphology/square_shaped-deep-research-falcon.md
    sha256: bcc9e3dc33c7d0a7ebdfed9d5ad44f1f5170bbe0734dc04a29467f93a0f9beef
    role: context
  - path: research/traits/morphology/triangular_shaped-deep-research-falcon.md
    sha256: dd9e0ef761ae22fb562e5fcfbd58f3e386c6d722ef98be4a40eaf0939f8787a6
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
  - path: scripts/add_kongming_system_trait.py
    sha256: 865cb7dc3f9d6bdba0c8d52853560672f9f3cc69ca4f7c99889429c29fe485ea
    role: context
  - path: scripts/add_nad_dependent_alcohol_dehydrogenase_activity_trait.py
    sha256: bd0ba1f492aac7da13a7966ef48628efce80b0d70b90c2ff7bb8bff3927716a4
    role: context
  - path: scripts/add_thoeris_system_trait.py
    sha256: 83973a7122d22d85b8b8dd0563553a54119ed063e54ed784f89f7dedc1d02296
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/connect_nacl_optimum_graph_183.py
    sha256: f1608bd82c1323c7d2306268860502ae3483d40f093e055b9b70cd463a1ecf04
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
  - path: scripts/migrate_disposition_typing.py
    sha256: ebafdd145fc0729d32f3b8a45f570d97a8e001838afadd698e2b246cb8950714
    role: context
  - path: scripts/migrate_pathway_vs_process.py
    sha256: f236de7183048732e9001b7fac4367affff58d8b7a7d5c63286e6b058a4b38c2
    role: context
  - path: scripts/move_nacl_optimum_exemplar.py
    sha256: 6fb557492a86daebc54de6315a7f6b8b20780cace9bdd47cddafc69ec6a2cbe6
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_legacy_canonical_citations_1626.py
    sha256: 36b4338cc42b002eca7698ac4fb060aa31ff4a14112a9ba52e9e7295a8c186e2
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_nacl_delta_graph_183.py
    sha256: 91b85da640baff48e0d317c206aaa24c1216b3725d9c9814c6fb9d4d975e192c
    role: context
  - path: scripts/review_nacl_delta_mid2_graph_183.py
    sha256: 7d628bb0265a6f689dbeb47509be8c6528c0c64e6b3d59d84e5a8a0b9cb5e1a5
    role: context
  - path: scripts/review_nacl_optimum_graph_183.py
    sha256: 6d0de1ccb1604fb87294432692cc051e3a8a1d52e082eaff6aa1f8d3cb621ffd
    role: context
  - path: scripts/review_nacl_range_low_graph_183.py
    sha256: d7e6669f6d2aa295487a34cba7fe14666a979404614bdbdd3be529194649accf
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
  path: data/traits/environment/nacl_delta_high.yaml
  target_id: METPO:1000482
  label: NaCl delta high
  ownership_note: Check the lowest and highest NaCl concentrations with direct evidence
    of growth in the Wallemia study. Use the observed span as a lower bound without
    estimating the concentration of saturated brine.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000482
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The study on Wallemia does not establish that glycerol alone causes a
      wide growth interval. The later molecular comparison of Aspergillus does not
      measure a growth curve at both concentrations.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000482
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000482
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000482
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_salinitybands_final_v1.py d4ff48713620b93803c4b8d35b4f7b46e4675558d38225e350e27acb004a8c35
    salinitybands v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000482
  command: uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify salinitybands v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 7 retained files and 9 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000482
  command: uv run --offline python .temp/causal-20261210/verify_salinitybands_breadths_sources_v1.py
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
  - METPO:1000482
  command: uv run --offline python .temp/causal-20261210/check_salinitybands_candidates_v1.py
    salinitybands check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 unresolved, 5 verified in abstracts, 2 absent from abstracts. The five
    excerpts on Wallemia match the indexed abstract. The Aspergillus observation and
    later database definition occur in the full articles. The index could not resolve
    the original classification paper. Both excerpts were checked in its archived
    PDF.
  target_ids:
  - METPO:1000482
  command: just verify-snippets --record .temp/causal-20261210/ndwide-record-draft-v2.yaml
    --out .temp/causal-20261210/ndwide-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/aem.02702-13
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24162565&retmode=xml
    — Abstract, salinity range, growth rate and solute accumulation
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: Wallemia ichthyophaga grew at 10 percent NaCl and had an optimum at 15
    to 20 percent by mass per volume. Even the difference between 10 and 20 gives
    a lower bound of ten percentage points. Glycerol accumulation increased with salinity.
  snapshot_sha256: 27fe9c185fa694f995265dd047de00670b4ef0784616edb1eadd32fae879cc46
- evidence_id: source-2
  kind: database
  reference: source:ncbi:taxonomy-sodium-chloride-breadth-six-species-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=575322,1182451,718002,1520782,245174,75750&retmode=xml
    — Taxon 75750, 245174, ScientificName and Rank
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: context_only
  summary: NCBI Taxonomy lists Aspergillus sydowii at species rank under taxon ID
    75750. This confirms the name and rank of the canonical example. NCBI Taxonomy
    lists Wallemia ichthyophaga at species rank under taxon ID 245174. This confirms
    the name and rank of the canonical example.
  snapshot_sha256: ff3802019e0e2390daddaaa74529c14298b68ee52c2178b820d6ad74fa3b9051
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/j.ecolind.2021.108047
  locator: https://hal.science/hal-03359287v1/document — Table 1, printed page 4,
    rows for NaCl range and delta
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: The table distinguishes the concentrations that support growth from the
    width calculated from the range. A strain receives one width class. The thresholds
    are 1, 3 and 8 percent.
  snapshot_sha256: f4fc456e100e4fb8c0ced952ae838e4243c3ed27e4ad75aadbe4b46231524707
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/s41597-026-06652-2
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml
    — Table 1, halophily_delta
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: The later release uses the minimum and maximum to determine the extent.
    Its thresholds of 1, 5 and 9 percent differ from the earlier release.
  snapshot_sha256: 04ba060a5a4b672c8c6af821c65d007ca72cd6bfad52933a1e5925f007e0f3ca
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.3390/jof6040316
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7711451.1/PMC7711451.1.xml
    — Results on morphology, Figure 2A and 2B, body paragraphs 15 and 16
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: The authors compare hyphae of Aspergillus sydowii EXF-12860 grown at both
    1.0 and 5.13 molar NaCl. The observed concentrations differ by 4.13 moles per
    litre. The cells at high salinity had a distinct morphology.
  snapshot_sha256: 2c161a249521cf907b90cd695d81bbd2254ef0f0d2abb215c0df62eae9a1bb3f
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.840408
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9108488.1/PMC9108488.1.xml
    — Introduction and experimental design, paragraphs 0 to 3
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: context_only
  summary: The paper compares Aspergillus sydowii EXF-12860 at 1 and 5.13 molar NaCl.
    It cites earlier evidence for growth at saturation. The supplementary dry weight
    growth curve is for 1 molar NaCl.
  snapshot_sha256: 0ef034cdfc4eec37b7774a193f43d5ce330baf64ab0251e7b46f10d2f48980f1
- evidence_id: source-7
  kind: database
  reference: source:pubchem:CID-5234-molecular-weight-and-formula-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5234/property/MolecularFormula,MolecularWeight/JSON
    — PropertyTable, CID 5234, MolecularFormula and MolecularWeight
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: context_only
  summary: The NaCl record gives a molar mass of 58.44 grams per mole. A difference
    of 4.13 moles per litre is therefore about 241 grams per litre, or 24.1 grams
    per 100 millilitres.
  snapshot_sha256: 73963b44f55009ee799b3943da13d39eceb7d15bbfe77db99cbd542fb1198096
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000334, METPO:1000335, METPO:1000482
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: METPO places NaCl delta high under METPO:1000335 and gives the related
    synonym Nad_>8.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0085001, PATO:0001492
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: PATO distinguishes salinity from growth rate. These sources describe growth
    in relation to the concentration of a specific solute, sodium chloride.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0006814, GO:0006821, GO:0006970, GO:0008283, GO:0009651, GO:0071472
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: The terms distinguish chloride transport, stress responses and proliferation.
    The studies identify which responses were measured.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: release-chebi
  kind: authority
  reference: ChEBI 254
  locator: chebi.obo — CHEBI:17750, CHEBI:17754, CHEBI:17996, CHEBI:26710, CHEBI:27592,
    CHEBI:29101
  accessed_at: '2026-12-19T06:48:39.943922Z'
  support: supports
  summary: The chemical entries distinguish sodium chloride, sodium ion, chloride
    and the individual compatible solutes.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
assessments:
- assessment_id: organism
  area: identity
  topic: Identify the source of the NaCl interval
  outcome: supported
  summary: The taxonomic records confirm the two fungal species. The Aspergillus microscopy
    paper identifies EXF-12860. The Wallemia comparison here uses the species name
    from the abstract.
  target_ids:
  - METPO:1000482
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-6
  - release-metpo
- assessment_id: width
  area: graph
  topic: Check whether a lower bound is enough for this class
  outcome: supported
  summary: Wallemia grew slowly at 10% NaCl and grew best at 15 to 20%. Confirmed
    growth at 10 and 20% already establishes a ten-point span. The class is open above
    eight, so estimating the mass concentration of saturated brine is unnecessary.
  target_ids:
  - METPO:1000482
  evidence_ids:
  - source-1
  - release-metpo
  - release-chebi
- assessment_id: classification
  area: graph
  topic: Check the units and class boundaries
  outcome: supported
  summary: Table 1 of the 2021 BactoTraits paper distinguishes NaCl range, optimum
    and width. A strain receives one width class. The 2026 release uses different
    thresholds. The class here follows the pinned METPO release.
  target_ids:
  - METPO:1000482
  evidence_ids:
  - source-3
  - source-4
  - release-metpo
- assessment_id: conversion
  area: evidence
  topic: Check the independent fungal example
  outcome: supported
  summary: The microscopy study compares growth at 1 and 5.13 molar NaCl. The difference
    multiplied by the molar mass of sodium chloride is about 241 grams per litre,
    or 24.1 percentage points by mass per volume. The later study compared two exposures
    and measured a growth curve at the lower concentration.
  target_ids:
  - METPO:1000482
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - release-chebi
- assessment_id: response
  area: graph
  topic: Separate the measured response from the classification
  outcome: supported
  summary: The authors measured increased glycerol accumulation with salinity in Wallemia.
    This observation does not by itself explain the endpoints of the growth interval
    or the width in other fungi.
  target_ids:
  - METPO:1000482
  evidence_ids:
  - source-1
  - release-go
  - release-chebi
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 9 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 7 external files. External file counts are 6 locally imported
    with publication pending, 1 verified in the local catalog without a publication
    receipt. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000482
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - release-metpo
  - release-pato
  - release-go
  - release-chebi
findings: []
actions: []
links:
- research/nacl_delta_high-causal-sources-2026-12-19.json
- research/nacl_delta_high-causal-research-2026-12-19.md
- history/records/nacl_delta_high/2026-12-19T065538Z-codex-be155b.yaml
limitations:
- The Wallemia abstract describes saturation without a numerical endpoint.
- The minimum span uses a concentration within the optimum as evidence of growth.
- Changes in the amount of glycerol do not explain both limits of growth.
tags:
- microbiology
- microbial-physiology
- nacl_delta_high
- primary-evidence
```
