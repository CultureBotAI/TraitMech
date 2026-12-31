# Salt tolerance, salt requirement and the optimum for growth

- Review: 20261220T164344Z-growth-with-and-without-salt
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T06:03:14Z
- Finished UTC: 2026-12-20T16:43:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The reviews cover osmotic balance, differences between related populations and an archaeal classification. The strain descriptions allow a check of the names and distinguish growth observations from terminology.

## Scope And Provenance

Environmental growth measurements, microbial examples, ontology boundaries, physiological interpretation, evidence, history and rendered pages.

Selection: This review covers the definition and each edge of the current graph for this environmental preference.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed4833f0569174576584c87ab7eb4ce53e3e5c3f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000629 | data/traits/environment/halophily_preference.yaml | maintained | halophily preference |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000629 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000629 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000629 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000629 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000629 | The source check verified the ontology, 8 retained files and 12 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000629 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000629 | 8 verified in abstracts, 4 absent from abstracts. Eight excerpts matched the published abstracts. The four passages absent from the abstracts matched the complete articles. Two describe salt preference in fungi and two concern terminology and strain identity in the Halomonas paper. |

## Scientific And Domain Assessments

### Check what the two salt preference classes distinguish

identity: supported. Targets: METPO:1000629.

METPO distinguishes requiring high salinity from tolerating it without such a requirement. The review reports that related organisms can differ in both respects. The graph keeps those categories separate from a numerical salinity phenotype.

### Test whether a saline habitat establishes a requirement

graph: supported. Targets: METPO:1000629.

The fungal paper describes organisms in saline habitats that can grow without salt. In contrast, Halobacterium and many of its relatives need substantial salt for growth. Both observations concern particular groups.

### Resolve the identifiers of the named strains

grounding: supported. Targets: METPO:1000629.

The NCBI species labels match both examples. The study on 1H9T identifies it as DSM 2581. One paper calls it halophilic and the other uses two terms. The BW25113 comparison concerns the named strain and medium.

### Separate osmotic responses from the salt requirement

graph: supported. Targets: METPO:1000629.

The review covers multiple ways of balancing cellular and environmental conditions. The study of DSM 2581 links an organic solute to its growth at high salinity. The example cannot establish which strategy other organisms use.

### Check the basis of the archaeal classification

graph: supported. Targets: METPO:1000629.

The review refers to the sodium ion concentration at peak growth. It does not report this as a minimum. An optimum in sodium units cannot be treated as a measured NaCl limit for every organism.

### Source coverage and record history

provenance: supported. Targets: METPO:1000629.

The 12 passages used in this assessment matched the original sources. The manifest covers the pinned ontology and 8 external files. External file counts are 8 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/femsre/fuy009; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison across the three domains of life | supports | The authors describe low water activity in hypersaline habitats and several ways cells balance their internal and external environments. They distinguish organisms that accumulate inorganic salts from those using organic solutes, including Halomonas elongata. |
| source-2 | doi:10.1186/1746-1448-4-2; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison of halophiles and their relatives | supports | Salt can be a requirement for growth in some organisms. Related organisms can differ in their salt requirement and in the salinity they tolerate. |
| source-3 | doi:10.1111/j.1462-2920.2010.02336.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first sentence | supports | The paper identifies the type strain of H. elongata as halophilic and describes an organic solute contributing to its growth at high salinity. |
| source-4 | doi:10.1007/s00792-010-0347-y; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, definition of the archaeal group and scope of the comparison | supports | The authors use an optimum expressed in terms of sodium ion concentration to delimit a group of extreme halophiles. They compare temperature and pH optima across this group. |
| source-5 | doi:10.3390/genes10050381; https://pmc-oa-opendata.s3.amazonaws.com/PMC6563132.1/PMC6563132.1.xml — Introduction, opening paragraph and Discussion of the two strains, body paragraph 57 indexed from zero | supports | The authors describe fungi from saline habitats that grow best in the absence of salt and can still tolerate high salinity. The authors report an osmotic response in their halotolerant example. |
| source-6 | doi:10.3390/bioengineering10060643; https://pmc-oa-opendata.s3.amazonaws.com/PMC10294990.1/PMC10294990.1.xml — Abstract and body paragraphs 6 and 14, numbered from zero and Introduction, paragraphs 0 and 3 | supports | The authors identify 1H9T as DSM 2581 and describe this strain as moderately halophilic in the abstract and the body. The authors distinguish a salt requirement from tolerance, then also call the same strain halotolerant. |
| source-7 | source:ncbi:taxonomy-growth-preferences-six-species-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — NCBI Taxonomy, TaxId 562, 2746, ScientificName and Rank | context_only | NCBI Taxonomy identifies Escherichia coli (species, 562) and Halomonas elongata (species, 2746). |
| source-8 | doi:10.3389/fmicb.2021.705326; https://pmc-oa-opendata.s3.amazonaws.com/PMC8415458.1/PMC8415458.1.xml — Results, bacterial growth, Figure 2B and body paragraph 26 indexed from zero | context_only | The paper includes a growth comparison for the wild-type strain in the named medium. It supports retaining that particular comparison as an illustration of growth without supplemental salt. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000059, METPO:1000333, METPO:1000334, METPO:1000335, METPO:1000532, METPO:1000534, METPO:1000535, METPO:1000536, METPO:1000620, METPO:1000621, METPO:1000622, METPO:1000624, METPO:1000626, METPO:1000627, METPO:1000629 | supports | Each preference is a phenotype with narrower categories. A separate set of classes describes numerical optima, ranges and widths. Measured values can inform a classification. Their position in the ontology does not specify a mechanism or a universal cutoff. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0001492, PATO:0001655, PATO:0040045, PATO:0085001 | supports | Each preference is a phenotype with narrower categories. A separate set of classes describes numerical optima, ranges and widths. Measured values can inform a classification. Their position in the ontology does not specify a mechanism or a universal cutoff. |
| release-go | GO releases/2026-07-26; go.obo — GO:0006970, GO:0008283 | supports | The ontology distinguishes population proliferation from cellular responses to a change in the environment. The examples document how growth varies in a specified comparison. |

## Limits And Additional Notes

- The publication on H. elongata 1H9T uses both moderately halophilic and halotolerant. It confirms strain identity and the terminology in the example. These labels do not determine the lowest salt concentration at which growth is possible.
- The earlier bacterial comparator concerns a specified strain and medium. Growth without added salt leaves the actual sodium concentration open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T164344Z-growth-with-and-without-salt
kind: record
repository: culturebotai/TraitMech
title: Salt tolerance, salt requirement and the optimum for growth
started_at: '2026-12-18T06:03:14Z'
finished_at: '2026-12-20T16:43:44Z'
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
summary: The reviews cover osmotic balance, differences between related populations
  and an archaeal classification. The strain descriptions allow a check of the names
  and distinguish growth observations from terminology.
source:
  git_revision: ed4833f0569174576584c87ab7eb4ce53e3e5c3f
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
    sha256: 999a349a892aa69c2c0b11ce87f6ab60a0792cb89b209f455eaba57e8a9ec417
    role: context
  - path: app/dashboard/priority.json
    sha256: 83c51119bbfa9509b5974ef72850701fc789c7d8b5877dc21ddba8dbf0911a4f
    role: context
  - path: app/discussions/data.js
    sha256: 75efd8ad98bba31e801ae95a295c149a6ef40d08ec7b5d63ac7d1fe0af90c7d3
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/environment/growth_range_phenotype_with_numerical_limits.yaml
    sha256: ec6c64a86f0ac4a368063b0df4dcc0d7ea467da92ea7a54a08769f2330c02af8
    role: context
  - path: data/traits/environment/halophily_preference.yaml
    sha256: 3c478a6fc62a966b490ddb3ab315f1a70c64fd1e38cba2dd1e2d215c1c461f9e
    role: target
  - path: data/traits/environment/ph_growth_preference.yaml
    sha256: 11fd6056cb4f4a13f0d7bf5b105fde657e752da7dc2f35a637ca55e0ec944032
    role: context
  - path: data/traits/environment/ph_optimum_low.yaml
    sha256: f8cb8c40b3367ae1d3e1761e097350b71e97016b037e5167c1ec2ecab6cfab55
    role: context
  - path: data/traits/environment/ph_range_mid3.yaml
    sha256: 4a8cd3e1b0c3dd2f9e380fa653a70bd8693e64d2dbf963913851d2dd6cf5afdc
    role: context
  - path: data/traits/environment/temperature_preference.yaml
    sha256: ae6abc2bdac38debca4259825abcd7c787077417dfdd2ef156dc898b73b99c3d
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
  - path: history/records/halophily_preference/2026-10-03T171054Z-codex-1254fc.yaml
    sha256: 8b01c741bb95648a612f57850ed761e43fb60ea7596069261f91cf775bba8bb0
    role: context
  - path: history/records/halophily_preference/2026-10-03T173242Z-codex-7657e5.yaml
    sha256: 7e602d5044768b311bf04605738f8b3deae56c9d77557f488fe6c7efec08dc9b
    role: context
  - path: history/records/halophily_preference/2026-12-20T155042Z-codex-978e1a.yaml
    sha256: e3b18853d500d9ddbcb76820386652d03d2de36cb347c06254ef5c407fb4feda
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 63b28399e8c8462669eda3b4f91e314e7f0444e33c9e7046582fa53014f38d1c
    role: context
  - path: pages/category/physiology.html
    sha256: c66452fbcbebcddbf128933ec640a6f3188cd3736cfc6bd2cc80664257102fdf
    role: context
  - path: pages/data/traits.json
    sha256: c13d699bb504d61415950fb102de61c7322dc359f211903b9e053916b0752169
    role: context
  - path: pages/traits/environment/halophily_preference.html
    sha256: 0c6e298a3a5656deb09bb8df133ff8cc1a62ee75c4ff24b2049d7fd26d5cc7b6
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 6a8b5cdb9e05af22247f7a3dbd44300bbc2dada8c498e12b81c5d991e574c024
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2b82ad37d6606d663e4cd5a164c9e378f23673215eb7e58f359b250d106ba556
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5e42b7bc82450fbd41f6fbfe905c613c80315e9277b8d22bc1319d0897abe26d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 61ce5c13934e87f28cf4c4d1b27e32de035c22be31b3a77884873ae4e01dd84b
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a131e17bff8577c77baf23bd59429a581a14da0ca4866fa8848e3b1d7aa88a67
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: b6c9a8d8c78e03ce61a69e874ac7997e478576653cb02f983e89e7279815be7a
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 608a2145a94968afd4a8384bf67e651f225889113107896d4dca993f5e75ad56
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b9962e8d958c298c496a22f06a5badca7832ca1e6a745cc6c2b36365d35f7f75
    role: context
  - path: research/halophily_preference-causal-research-2026-12-20.md
    sha256: aaad8eff019b8ced87735a2c853081417a3802b47bb625a865108fea6d1e8fdd
    role: context
  - path: research/halophily_preference-causal-sources-2026-12-20.json
    sha256: 3d4fb61350c27eb513aaafbfef94f7f3112a69fa861a2276c03a75be7674cc9f
    role: context
  - path: research/traits/environment/acidophilic-deep-research-falcon.md
    sha256: 1c03c4b3d6fbd59a812c506d82ebd1ab260e4a7941c6c5dbba91b5f3944a475a
    role: context
  - path: research/traits/environment/acidotolerant-deep-research-falcon.md
    sha256: f83edcf4abd962ba42afdcdf1900bc7911a65f2b5b15ac7604bf1404ec038080
    role: context
  - path: research/traits/environment/alkalotolerant-deep-research-falcon.md
    sha256: dc3ae63d8aed9bdd567cc83487188b31b697167ab619b7a185eeb5593509b327
    role: context
  - path: research/traits/environment/alkaphilic-deep-research-falcon.md
    sha256: a0d748c9153accca56f4603846f603906cd5fc136e0de345f55157b777025f0f
    role: context
  - path: research/traits/environment/delta_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 597d06b40aad795251170d7b6e29c775c8e0c288cd32e155626e59950709f4e0
    role: context
  - path: research/traits/environment/euryhaline-deep-research-falcon.md
    sha256: 1dc40f51615ce21409d15e2cded8a87cf25cbe21ba528ac38275583b51273b06
    role: context
  - path: research/traits/environment/extreme_hyperthermophilic-deep-research-falcon.md
    sha256: f2329ea4ed1800b1d27535955cf19c6f5bbadc0ad5894460840201fddab2a0af
    role: context
  - path: research/traits/environment/extremely_halophilic-deep-research-falcon.md
    sha256: 945bd08b3b501de2b1b25e735ed16ed6f0dcab38b2e72c9b143a8b8ed648e709
    role: context
  - path: research/traits/environment/facultative_psychrophilic-deep-research-falcon.md
    sha256: f8cea20600be0f81b3547240716dea12d8e931800bc5a3965a7d7fd42f195b79
    role: context
  - path: research/traits/environment/facultatively_acidophilic-deep-research-falcon.md
    sha256: befabd655371153fb4506a76d90899d468d470644d0a44b9bd8f501f18e46719
    role: context
  - path: research/traits/environment/facultatively_alkaphilic-deep-research-falcon.md
    sha256: 9431f3d5ff996985b719c667a6923851d310b588245b7c1076d4e251c54e4468
    role: context
  - path: research/traits/environment/growth_range_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: d1dba3aaed1555c8c1e4d0f6249af33033cf750fc5abe2fb448e46ffdc42431e
    role: context
  - path: research/traits/environment/haloalkaliphilic-deep-research-falcon.md
    sha256: 8c6ca940e70a5cc8ac7eaf3cf4b4cd4325ad005b8c5fda25bdf5607fbcb0c174
    role: context
  - path: research/traits/environment/halophilic-deep-research-falcon.md
    sha256: bcd3590c5e26cf1212dea033bd39329176df9aac5cdeadebac10d8bb3a3d8495
    role: context
  - path: research/traits/environment/halophily_preference-deep-research-falcon.md
    sha256: 91b50dd3ee25112e982658beebd3c16f98ae85b77e76e144be0c62e7c91c9dbe
    role: context
  - path: research/traits/environment/halotolerant-deep-research-falcon.md
    sha256: 21918dcda47254d435804be36612295c0c6052677007c87b14853c07e18cc08f
    role: context
  - path: research/traits/environment/hyperthermophilic-deep-research-falcon.md
    sha256: 67c1af157531cb2532335a5f209fafc5cc8cdc750abe6496f399ab8157eade75
    role: context
  - path: research/traits/environment/mesophilic-deep-research-falcon.md
    sha256: 85c0d3e0045c2d7e7ccab6bcdd9cb24a626b42194fa98197d4650358991f01db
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
  - path: research/traits/environment/neutrophilic-deep-research-falcon.md
    sha256: 8cd4a516678792aa28c3f7092812a968962b8ebd521b594c18ed258055deea72
    role: context
  - path: research/traits/environment/non_halophilic-deep-research-falcon.md
    sha256: 515dbec3b058e39fd9ac811392d4d97989e30da65fca1274e2a9eff35a5d772e
    role: context
  - path: research/traits/environment/obligately_acidophilic-deep-research-falcon.md
    sha256: b3bdab20d6bce87d55b4d08850f5125f2d32127a3536cc41e937d132158394b8
    role: context
  - path: research/traits/environment/obligately_alkaphilic-deep-research-falcon.md
    sha256: 4c3ec1b2c17dd34816ccbc06a854a590bceee195817bc1aff0864c0da4ca5773
    role: context
  - path: research/traits/environment/obligately_piezophilic-deep-research-falcon.md
    sha256: 19afa1ac2602289b67121c5f5864bff39a631dc70c1f1ff219eadd5188fe5ca9
    role: context
  - path: research/traits/environment/optimum_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 005c383a4e77f45a4458b35783f276c83c51e36831e53c1ed075a80896d420f9
    role: context
  - path: research/traits/environment/ph_delta-deep-research-falcon.md
    sha256: 0fe1ac9cfc13a0d0d4e96a68367dc9066a84554eb8369b11349da29b836dc069
    role: context
  - path: research/traits/environment/ph_delta_high-deep-research-falcon.md
    sha256: 456653650b85e51c03f46c9bf8f45470f010d35745b5a2f5dbf54e0856b05e9b
    role: context
  - path: research/traits/environment/ph_delta_low-deep-research-falcon.md
    sha256: dcf1920a4c3c9d77ae345348ad321d0e00d6238feb9e630377cf84765c9c9d69
    role: context
  - path: research/traits/environment/ph_delta_mid1-deep-research-falcon.md
    sha256: bb57bc018563a36061b87067734760d2a3ae450afc4afa3fa8024750d0a213d7
    role: context
  - path: research/traits/environment/ph_delta_mid2-deep-research-falcon.md
    sha256: d70701ea00860695ea7b9cb166b211629d8a8644f91e0b6ffa15bbed2d99ca9c
    role: context
  - path: research/traits/environment/ph_delta_mid3-deep-research-falcon.md
    sha256: 201e9e982c715dda78219575b09ffb6171f6863fbece963186a5dc5887dc8d20
    role: context
  - path: research/traits/environment/ph_delta_very_low-deep-research-falcon.md
    sha256: a79d5e0b939e89852167ffff769b51b22942180ea448e84b226ba8639e9fac09
    role: context
  - path: research/traits/environment/ph_growth_preference-deep-research-falcon.md
    sha256: 5aebb2859d000bff184a51d7096da9ffbfd9719e595a0c07e919314ad4c44cda
    role: context
  - path: research/traits/environment/ph_optimum-deep-research-falcon.md
    sha256: 6b756e567fe79929db824f9301fa0e418d8cebd836842ac1a72a070d731a9bbd
    role: context
  - path: research/traits/environment/ph_optimum_high-deep-research-falcon.md
    sha256: b353291406e3a7a3f129d7e3cd57e6631340732330e0395117120ac6a11207fe
    role: context
  - path: research/traits/environment/ph_optimum_low-deep-research-falcon.md
    sha256: 1870665b1a0575646057b75ee273f57001b4f7e7900dd865b49f530c1d8e1e68
    role: context
  - path: research/traits/environment/ph_optimum_mid1-deep-research-falcon.md
    sha256: 03536cd2526a154ee64144724d160f542ac1c01a52585a3822c61b00320995c0
    role: context
  - path: research/traits/environment/ph_optimum_mid2-deep-research-falcon.md
    sha256: fd8bcade02db10fa4fe369f18863f876ac8c5bbc6559ff0d2d8ca29d00fca738
    role: context
  - path: research/traits/environment/ph_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 0a8c037495ad9253ad9778e004c19ff04b272a14cca3f9177be90e9a864d8751
    role: context
  - path: research/traits/environment/ph_range-deep-research-falcon.md
    sha256: 0d3610a41b925db710c92320b754237bed4f8c435f3b0608d3198c3fdd9e21dc
    role: context
  - path: research/traits/environment/ph_range_high-deep-research-falcon.md
    sha256: 3c959ba05254e48acb9a6e33a2d83b36ff95f40412e011f0cee54e884a32a300
    role: context
  - path: research/traits/environment/ph_range_low-deep-research-falcon.md
    sha256: a9d2d36a3b7e1cbe5d6cb6dab50577315df72fc835514366d60c0f087238ab13
    role: context
  - path: research/traits/environment/ph_range_mid1-deep-research-falcon.md
    sha256: 978754e17b653546b3af536197c0666eba071afc59740a2e4d70e2916b3eec46
    role: context
  - path: research/traits/environment/ph_range_mid2-deep-research-falcon.md
    sha256: 818762a6354e978793885d5abcbbe25c256d8f731ce98265cbdb64a217e1f98d
    role: context
  - path: research/traits/environment/ph_range_mid3-deep-research-falcon.md
    sha256: 45d2f57a5ea0fc61a4e0c10bc2b2ac87d106cb667bb60acf6bc0892214384ceb
    role: context
  - path: research/traits/environment/ph_range_very_low-deep-research-falcon.md
    sha256: 981832ed73b21ab21ae1ef461f9d32859eff64b92003f4b7022f9fbd249636a1
    role: context
  - path: research/traits/environment/psychrophilic-deep-research-falcon.md
    sha256: 5561249c368f27cb8eb7c15dc94519d64b5de6844324fb86faf0258e49bbbe96
    role: context
  - path: research/traits/environment/psychrotolerant-deep-research-falcon.md
    sha256: 86d68a88622ba59e17281caeb6f172e5d2721c64ef9293fe91e6b837611068cb
    role: context
  - path: research/traits/environment/salinity_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: fa9148f286bf731a9a98aade9dc523ee4809fe4a9bf77e23da129af7b1eabf9d
    role: context
  - path: research/traits/environment/slightly_halophilic-deep-research-falcon.md
    sha256: 469aebe312af23337b2388eb1b9cee1fdca31d87abf0a111edc7e01adf3664a6
    role: context
  - path: research/traits/environment/stenohaline-deep-research-falcon.md
    sha256: eda4a2f2874a4e1b2c6779db6fc388a4b53ea598aafd202595112558f7d96121
    role: context
  - path: research/traits/environment/temperature_delta_very_low-deep-research-falcon.md
    sha256: 2c7f570a226e7a445884d84889c9975d982d0008cada64bdf2bff4d785aa018a
    role: context
  - path: research/traits/environment/temperature_optimum-deep-research-falcon.md
    sha256: b72cf3545cb53caec432c81c4f8774cc7ec64d86df11384c7f30d0659a74c005
    role: context
  - path: research/traits/environment/temperature_optimum_mid1-deep-research-falcon.md
    sha256: c2f2110483e480e51bb8e32559d59470d6de1494262009273b5f36328b4cb388
    role: context
  - path: research/traits/environment/temperature_optimum_mid3-deep-research-falcon.md
    sha256: e71fc02016c3323cfc62c33cf6f615f99bf567ed40095b65eedd4269308808dd
    role: context
  - path: research/traits/environment/temperature_optimum_mid4-deep-research-falcon.md
    sha256: 279ba9abc7c2b28b72b0f24a3bd372b976121bc9e28087c5c1ea44dd3d1acdd4
    role: context
  - path: research/traits/environment/temperature_preference-deep-research-falcon.md
    sha256: 2d198f87d2ccb7759ae7b9e0653208d945187eb8bed6e6eb046e5d38ca4f8721
    role: context
  - path: research/traits/environment/temperature_range-deep-research-falcon.md
    sha256: 82e145177f54343b9e1daf1f92e20eb440e5324187c9c3ff40418a067f48a1a8
    role: context
  - path: research/traits/environment/temperature_range_high-deep-research-falcon.md
    sha256: 0d931c9ad0d465cacf6239af7f44d75d93e53c9a5d17a6869a67b5ee86913959
    role: context
  - path: research/traits/environment/temperature_range_mid3-deep-research-falcon.md
    sha256: 3f963b9266f18d49c219ddc5fca0dbfe9970c724d3c3cadb6c15dbc62202fcd3
    role: context
  - path: research/traits/environment/temperature_range_mid4-deep-research-falcon.md
    sha256: 5fe3ed7246a34df48519aa902807e9af7b0755a06141403d2cf89d92ebe21bd9
    role: context
  - path: research/traits/environment/thermophilic-deep-research-falcon.md
    sha256: 61e73e6d7d44e0d9d4752e19c864e5b0d1e8094777bbdfa208c08847ea1d3af2
    role: context
  - path: research/traits/environment/thermotolerant-deep-research-falcon.md
    sha256: 60eae98599f77d7c2fe3e59be521c724517c560391191ca16a6b21b9bd20dcb5
    role: context
  - path: research/traits/morphology/amphitrichous-deep-research-falcon.md
    sha256: 54c4d17d971438a0de780a05c66189abb2beb8d8e1ff7071ffa490beb0d12289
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
  - path: scripts/add_thermotaxis_trait.py
    sha256: 37ed0df3824199c227ed98f79d17dbbcce3aff5ea4aea3103444c9c13a6fcf5a
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 213fdf7ac7a462e1f6bf4ce1d1d8f9b9a0497bbf1bb8a715636606d3b3adf126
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
  - path: scripts/connect_nacl_optimum_graph_183.py
    sha256: f1608bd82c1323c7d2306268860502ae3483d40f093e055b9b70cd463a1ecf04
    role: context
  - path: scripts/connect_ph_delta_mid2_graph_183.py
    sha256: 21e16ff508b7448d6a60bf0729585a2fa1879ce9ac98562de4652689aec75d91
    role: context
  - path: scripts/connect_ph_delta_mid3_graph_183.py
    sha256: cf65890b2797032dcf9d2fa7b249a47cfe710501b3b2d8f610f323c6f27366e4
    role: context
  - path: scripts/connect_ph_delta_very_low_graph_183.py
    sha256: 5abcdea4fbf7793bc718406439e63203726284d2c2d3222b4bdd00d3de2b6390
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_disposition_typing.py
    sha256: ebafdd145fc0729d32f3b8a45f570d97a8e001838afadd698e2b246cb8950714
    role: context
  - path: scripts/migrate_metpo_2026_06_12.py
    sha256: 0f3945e7b8e6ddccdc9eaeed32737a2a1cf0832748af2b72a6a0195ba661188f
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_legacy_canonical_citations_1626.py
    sha256: 36b4338cc42b002eca7698ac4fb060aa31ff4a14112a9ba52e9e7295a8c186e2
    role: context
  - path: scripts/review_nacl_optimum_graph_183.py
    sha256: 6d0de1ccb1604fb87294432692cc051e3a8a1d52e082eaff6aa1f8d3cb621ffd
    role: context
  - path: scripts/review_ph_delta_mid2_graph_183.py
    sha256: a7fcd17ebe8668b31f47c78b655ba908ffd537c3422f9bb2fd1cf3a66145b6c6
    role: context
  - path: scripts/review_ph_delta_mid3_graph_183.py
    sha256: 47d0d2b09f3acce565d9779443d8a5ee6784989ae34c23c6f0875f74ad4a1532
    role: context
  - path: scripts/review_ph_delta_very_low_graph_183.py
    sha256: 3fb1c239de9fb1bf91a5a97696053c7d652a619dc824ce160dd1063b44aad499
    role: context
  - path: scripts/review_ph_phenotype_graph_183.py
    sha256: 651b46611c5e630e4db00f8d7525378ddb3a9f552c83e7f53387d14ab95dd2e2
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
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
  path: data/traits/environment/halophily_preference.yaml
  target_id: METPO:1000629
  label: halophily preference
  ownership_note: Separate salinity required for growth from salinity tolerated by
    a population. Contrast evidence from natural microbial groups without inferring
    a unique strategy from a growth label.
scope:
  description: Environmental growth measurements, microbial examples, ontology boundaries,
    physiological interpretation, evidence, history and rendered pages.
  selection: This review covers the definition and each edge of the current graph
    for this environmental preference.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000629
  exclusions:
  - target: Generalization beyond the populations studied
    reason: Salt tolerance alone does not identify a mechanism or imply a salt requirement.
      The sodium concentration used for the group of extreme halophiles in one review
      cannot be generalized to other populations.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000629
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000629
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000629
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_growthaxes_final_v1.py 522412de7a529aa6c351a78511d59165d9caf4e142779fbbf22f1e497cce807a
    growthaxes v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000629
  command: uv run --offline python .temp/causal-20261210/verify_growthaxes_products_v1.py
    growthaxes v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 8 retained files and 12 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000629
  command: uv run --offline python .temp/causal-20261210/verify_growthaxes_environment_sources_v1.py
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
  - METPO:1000629
  command: uv run --offline python .temp/causal-20261210/guard_prior_inputs_v1018.py
    check_growthaxes_candidates_v127.py growthaxes check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 8 verified in abstracts, 4 absent from abstracts. Eight excerpts matched
    the published abstracts. The four passages absent from the abstracts matched the
    complete articles. Two describe salt preference in fungi and two concern terminology
    and strain identity in the Halomonas paper.
  target_ids:
  - METPO:1000629
  command: just verify-snippets --record .temp/causal-20261210/axsalinity-record-draft-v2.yaml
    --out .temp/causal-20261210/axsalinity-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1093/femsre/fuy009
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison
    across the three domains of life
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: The authors describe low water activity in hypersaline habitats and several
    ways cells balance their internal and external environments. They distinguish
    organisms that accumulate inorganic salts from those using organic solutes, including
    Halomonas elongata.
  snapshot_sha256: 134fb6c1adf489db9a2520d1af05c83af59fcabd84721fe4a9c7837b3496ff07
- evidence_id: source-2
  kind: authority
  reference: doi:10.1186/1746-1448-4-2
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison
    of halophiles and their relatives
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: Salt can be a requirement for growth in some organisms. Related organisms
    can differ in their salt requirement and in the salinity they tolerate.
  snapshot_sha256: c272d829b778c734ca7753fe1480f2092abf50ecfaea41f7c69006bc9e6cde3b
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/j.1462-2920.2010.02336.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, first
    sentence
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: The paper identifies the type strain of H. elongata as halophilic and describes
    an organic solute contributing to its growth at high salinity.
  snapshot_sha256: 2a7b5c4fe560d7f81ae67f919295c7c281840f869fd10cfab9aaf31a3980d214
- evidence_id: source-4
  kind: authority
  reference: doi:10.1007/s00792-010-0347-y
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, definition
    of the archaeal group and scope of the comparison
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: The authors use an optimum expressed in terms of sodium ion concentration
    to delimit a group of extreme halophiles. They compare temperature and pH optima
    across this group.
  snapshot_sha256: e6c706e49d3cdddea91bb7dc24b3209a33c58e527fbb03e5b72a167904dd974c
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.3390/genes10050381
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6563132.1/PMC6563132.1.xml
    — Introduction, opening paragraph and Discussion of the two strains, body paragraph
    57 indexed from zero
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: The authors describe fungi from saline habitats that grow best in the absence
    of salt and can still tolerate high salinity. The authors report an osmotic response
    in their halotolerant example.
  snapshot_sha256: 6fb335164ddbca85f90da9e5521caa906e173abb0ee94b45dbdce8d5225b069f
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.3390/bioengineering10060643
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10294990.1/PMC10294990.1.xml
    — Abstract and body paragraphs 6 and 14, numbered from zero and Introduction,
    paragraphs 0 and 3
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: The authors identify 1H9T as DSM 2581 and describe this strain as moderately
    halophilic in the abstract and the body. The authors distinguish a salt requirement
    from tolerance, then also call the same strain halotolerant.
  snapshot_sha256: 622a60302d4a7707c634d9420921e4bd32dbc140146163f9f6c41144e2b988e7
- evidence_id: source-7
  kind: database
  reference: source:ncbi:taxonomy-growth-preferences-six-species-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — NCBI Taxonomy,
    TaxId 562, 2746, ScientificName and Rank
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: context_only
  summary: NCBI Taxonomy identifies Escherichia coli (species, 562) and Halomonas
    elongata (species, 2746).
  snapshot_sha256: 114986fd263cf42c7c616b3d24ac96d9c5a4bc7f3c887a6e3a5e9c697d75e804
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.3389/fmicb.2021.705326
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8415458.1/PMC8415458.1.xml
    — Results, bacterial growth, Figure 2B and body paragraph 26 indexed from zero
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: context_only
  summary: The paper includes a growth comparison for the wild-type strain in the
    named medium. It supports retaining that particular comparison as an illustration
    of growth without supplemental salt.
  snapshot_sha256: 4e11bda75578ea47a195091f04b044e1b6dc3acc2f30014e983f50889f17e2c7
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000059, METPO:1000333, METPO:1000334, METPO:1000335,
    METPO:1000532, METPO:1000534, METPO:1000535, METPO:1000536, METPO:1000620, METPO:1000621,
    METPO:1000622, METPO:1000624, METPO:1000626, METPO:1000627, METPO:1000629
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: Each preference is a phenotype with narrower categories. A separate set
    of classes describes numerical optima, ranges and widths. Measured values can
    inform a classification. Their position in the ontology does not specify a mechanism
    or a universal cutoff.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0001492, PATO:0001655, PATO:0040045, PATO:0085001
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: Each preference is a phenotype with narrower categories. A separate set
    of classes describes numerical optima, ranges and widths. Measured values can
    inform a classification. Their position in the ontology does not specify a mechanism
    or a universal cutoff.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0006970, GO:0008283
  accessed_at: '2026-12-20T15:49:15.034956Z'
  support: supports
  summary: The ontology distinguishes population proliferation from cellular responses
    to a change in the environment. The examples document how growth varies in a specified
    comparison.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: boundaries
  area: identity
  topic: Check what the two salt preference classes distinguish
  outcome: supported
  summary: METPO distinguishes requiring high salinity from tolerating it without
    such a requirement. The review reports that related organisms can differ in both
    respects. The graph keeps those categories separate from a numerical salinity
    phenotype.
  target_ids:
  - METPO:1000629
  evidence_ids:
  - release-metpo
  - release-pato
  - source-2
- assessment_id: comparison
  area: graph
  topic: Test whether a saline habitat establishes a requirement
  outcome: supported
  summary: The fungal paper describes organisms in saline habitats that can grow without
    salt. In contrast, Halobacterium and many of its relatives need substantial salt
    for growth. Both observations concern particular groups.
  target_ids:
  - METPO:1000629
  evidence_ids:
  - source-5
  - source-2
  - release-metpo
- assessment_id: identity
  area: grounding
  topic: Resolve the identifiers of the named strains
  outcome: supported
  summary: The NCBI species labels match both examples. The study on 1H9T identifies
    it as DSM 2581. One paper calls it halophilic and the other uses two terms. The
    BW25113 comparison concerns the named strain and medium.
  target_ids:
  - METPO:1000629
  evidence_ids:
  - source-7
  - source-3
  - source-6
  - source-8
  - release-metpo
- assessment_id: response
  area: graph
  topic: Separate osmotic responses from the salt requirement
  outcome: supported
  summary: The review covers multiple ways of balancing cellular and environmental
    conditions. The study of DSM 2581 links an organic solute to its growth at high
    salinity. The example cannot establish which strategy other organisms use.
  target_ids:
  - METPO:1000629
  evidence_ids:
  - release-go
  - source-1
  - source-3
  - release-metpo
- assessment_id: quantity
  area: graph
  topic: Check the basis of the archaeal classification
  outcome: supported
  summary: The review refers to the sodium ion concentration at peak growth. It does
    not report this as a minimum. An optimum in sodium units cannot be treated as
    a measured NaCl limit for every organism.
  target_ids:
  - METPO:1000629
  evidence_ids:
  - source-4
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: The 12 passages used in this assessment matched the original sources. The
    manifest covers the pinned ontology and 8 external files. External file counts
    are 8 awaiting receipt verification. Each record has its own event history and
    a linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - METPO:1000629
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - release-metpo
  - release-pato
  - release-go
findings: []
actions: []
links:
- research/halophily_preference-causal-sources-2026-12-20.json
- research/halophily_preference-causal-research-2026-12-20.md
- history/records/halophily_preference/2026-12-20T155042Z-codex-978e1a.yaml
limitations:
- The publication on H. elongata 1H9T uses both moderately halophilic and halotolerant.
  It confirms strain identity and the terminology in the example. These labels do
  not determine the lowest salt concentration at which growth is possible.
- The earlier bacterial comparator concerns a specified strain and medium. Growth
  without added salt leaves the actual sodium concentration open.
tags:
- microbiology
- microbial-physiology
- halophily_preference
- primary-evidence
```
