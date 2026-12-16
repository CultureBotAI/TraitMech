# Spore formation and sibling mating in budding yeast

- Review: 20261216T154942Z-automixis-sibling-mating
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T09:12:52Z
- Finished UTC: 2026-12-16T15:49:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A plaque component contributes to spore formation. Microscopy of a separate population identifies compatible siblings mating after germination. Diploidy can therefore be restored within a single meiotic lineage. Fusion is one route within the definition.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd074d2b7e3c5682c80885c476a163331c3d006d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000625 | data/traits/physiology/automixis.yaml | maintained | automixis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000625 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000625 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000625 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000625 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000625 | The paired check verified 30 native files, one web extraction and 27 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000625 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000625 | The live reference check passed for UniProtKB:Q08550. |
| live-abstract-attempt-1 | passed | False | traitmech:000625 | 1 unresolved, 8 absent from abstracts, 2 verified in abstracts. Eight excerpts absent from abstracts matched the original articles. Europe PMC did not resolve Mogie (1986) despite a zero exit code. The existing definition was checked against a saved text extraction from the publisher abstract. |

## Scientific And Domain Assessments

### Origin within one meiotic lineage

identity: supported. Targets: traitmech:000625.

The older definition covers restoration of ploidy in several ways. The independent Saccharomycodes study uses the term for sibling mating and identifies a diploid and its haploid derivatives. The graph represents the fusion route in Saccharomyces.

### Compartment formation and spore number

graph: supported. Targets: traitmech:000625.

Mpc54p contributes to membrane assembly. Some plaque proteins can reach spindle poles in its absence. Varying the dosage of three components together changed spore yield, leaving open how much each contributed.

### Germination and the identity of mating partners

graph: supported. Targets: traitmech:000625.

Time-lapse images of YJM1418 show siblings forming pairs, including a case of delayed mating after budding. A separate tetrad illustrates budding. Colony markers support nonsister mating in an independent population without proving that each pair shared an ascus.

### What the reporter measures

evidence: supported. Targets: traitmech:000625.

Figure 4H compares reporter signal with the percentage of spores budding upon germination. The plotted endpoint matches Figure 2D. The association does not establish why a particular spore chooses a partner.

### Reference sequence and experimental backgrounds

grounding: supported. Targets: traitmech:000625.

The reviewed reference protein Q08550 is Mpc54p from S288c, distinct from Mpc70p and Spo74p. Table I resolves the SK-1 background in the dosage and marker work. The mating images come from other strains.

### Source coverage and record history

provenance: supported. Targets: traitmech:000625.

Ten excerpts matched original articles or indexed abstracts. The existing definition matched a publisher abstract extraction. The manifest covers 16 files, with 10 awaiting receipt verification, 6 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/emboj/19.14.3657; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, localization and requirement | supports | Mpc54p and Mpc70p are associated with the meiosis II outer plaque. Each is required for normal formation of the prospore membrane even when meiotic divisions can proceed. |
| source-2 | doi:10.1091/mbc.E18-08-0528; https://pmc-oa-opendata.s3.amazonaws.com/PMC6340204.1/PMC6340204.1.pdf — Figure 2B, C and E | supports | The YJM1418 frames show the four members of a tetrad forming pairs. The YJM1338 example shows buds. In a second YJM1418 tetrad the colored asterisks track an early germinator through budding and eventual sibling mating. |
| source-3 | doi:10.1091/mbc.E18-08-0528; https://pmc-oa-opendata.s3.amazonaws.com/PMC6340204.1/PMC6340204.1.xml — Results, Figure 2B–E | supports | The authors followed tetrads after germination. They report mating of sibling spores in YJM1418, budding in the illustrated YJM1338 tetrad and an instance of sibling mating after an earlier bud. They scored more than 36 spores per strain. |
| source-4 | source:web:mogie-1986-automixis-abstract-json; https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1095-8312.1986.tb01761.x — Publisher scientific abstract, fourth sentence | context_only | The criterion concerns descent from one meiotically dividing cell. The author includes multiple routes and distinguishes cases with and without nuclear fusion. |
| source-5 | source:uniprot:Q08550-json; https://rest.uniprot.org/uniprotkb/Q08550.json — Record and identifiers | context_only | MPC54 corresponds to YOR177C, SGD S000005703, Gene 854349 and RefSeq NP_014820.1. The reviewed entry is version 157 with sequence version 1. The 464-residue sequence agrees with the gene query and its MD5 checksum. |
| source-6 | source:ncbi:gene-854349-summary-json; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene 854349 | context_only | MPC54 and YOR177C designate the chromosome XV locus for Mpc54p in taxon 559292. UniProtKB Q08550 links to this record. |
| source-7 | source:uniprot:559292-MPC54-SPO74-SPO21-json; https://rest.uniprot.org/uniprotkb/search — SPO21 and SPO74 | context_only | SPO21 encodes Q12411, also called Mpc70p. SPO74 encodes P45819. They are distinct from Mpc54p. |
| source-8 | source:ncbi:taxonomy-36035-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Taxon 36035 | context_only | The species belongs to Saccharomycodaceae. It is distinct from Saccharomyces cerevisiae used for the plaque, membrane and mating studies. |
| source-9 | doi:10.1186/s13059-021-02521-w; https://pmc-oa-opendata.s3.amazonaws.com/PMC8567612.1/PMC8567612.1.pdf — Figure 1C | supports | Pairs of spores of opposite mating types are shown returning to diploidy through intratetrad mating. The brightfield images refer to NBRC 1722 and its diploid progenitor NBRC 1721. The diagram also distinguishes the haploid route. |
| source-10 | doi:10.1186/s13059-021-02521-w; https://pmc-oa-opendata.s3.amazonaws.com/PMC8567612.1/PMC8567612.1.xml — Background and Figure 1C | supports | The paper describes mating between products of one meiosis as an automictic route. Its life cycle illustration includes NBRC 1722 and its diploid progenitor NBRC 1721. It does not measure how often such unions occur. |
| source-11 | source:pmc:PMC8567612-13059_2021_2521_MOESM1_ESM-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC8567612.1/13059_2021_2521_MOESM1_ESM.pdf — Page 1, parental strains | context_only | NBRC 1721 is the diploid isolate Sc-9750. NBRC 1722 and NBRC 1723 are its haploid descendants with opposite mating types. The engineered diploid with two SPO11 deletions is Sdl-539. |
| source-12 | doi:10.1083/jcb.200507168; https://pmc-oa-opendata.s3.amazonaws.com/PMC2171547.1/PMC2171547.1.pdf — Figures 1–2 and page 638 | supports | YCT730 carries a fluorescent Mpc54p reporter. Figure 2A increases the dosage of MPC54, MPC70 and SPO74 together. The response variable weights asci by spore number. It measures sporulation efficiency. |
| source-13 | doi:10.1083/jcb.200507168; https://pmc-oa-opendata.s3.amazonaws.com/PMC2171547.1/PMC2171547.1.xml — Figures 1 and 2 | supports | Mpc54p-GFP labels meiotic plaques. The authors vary dosage of genes for three structural components together and report changes in spore yield. These joint comparisons cannot isolate the effect of one subunit. |
| source-14 | source:uniprot:UP000002311-json; https://rest.uniprot.org/proteomes/UP000002311.json — Reference proteome and genome assembly | context_only | The S288c assembly GCA_000146045.2 and P38862 use NCBITaxon 559292 and proteome UP000002311. The parent species is Saccharomyces cerevisiae, NCBITaxon 4932. |
| source-15 | source:uniprot:taxonomy-559292-json; https://rest.uniprot.org/taxonomy/559292 — Authority and resolution | context_only | Active strain-level authority 559292 names S. cerevisiae S288c and lists BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory lineage identifier does not identify the exact genomic FLAG, inducible AGY714 derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate or lineage-wide phenotype is implied. |
| source-16 | doi:10.1128/ec.2.3.431-445.2003; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, comparison of plaque proteins | context_only | The authors report reciprocal dependence of Spo74p and Mpc70p for recruitment and loss of membrane formation when Spo74p is absent. |

## Limits And Additional Notes

- The Mpc54p comparison concerns membrane formation. The joint dosage experiment changes three plaque components. Neither study establishes a molecular cause of partner choice.
- The wild isolate derivatives imaged after germination differ from the strains in the sporulation and marker experiments. The S288c sequence is a reviewed reference for Mpc54p.
- The marker assay concerns a population and cannot assign each partner to its ascus. The authors report different durations in the Results and the mating assay methods.
- The original Mogie abstract was inaccessible as a native file. Its old definition excerpt agrees with a web extraction. The independent Saccharomycodes pedigree and recombination study does not establish the frequency of sibling mating or a universal genetic outcome.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T154942Z-automixis-sibling-mating
kind: record
repository: culturebotai/TraitMech
title: Spore formation and sibling mating in budding yeast
started_at: '2026-12-16T09:12:52Z'
finished_at: '2026-12-16T15:49:42Z'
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
summary: A plaque component contributes to spore formation. Microscopy of a separate
  population identifies compatible siblings mating after germination. Diploidy can
  therefore be restored within a single meiotic lineage. Fusion is one route within
  the definition.
source:
  git_revision: cd074d2b7e3c5682c80885c476a163331c3d006d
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
    sha256: 2b90c03c16c9bf2043734bfccea5e2f997eb59121659969a48715a485a97e44e
    role: context
  - path: app/dashboard/priority.json
    sha256: 62de8b478e4b1bb8fe69cab2d96614e88e8bcbfcb65e2fa771d5e28d55837af1
    role: context
  - path: app/discussions/data.js
    sha256: bdd4a2b7c748f9bbafb0976ad5ccf8d07cc22f133765e6d41a22fabb6a7fbc7e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/anisogamy.yaml
    sha256: 87500455584bd16e93c9e654d676e76277868c6bbebcce5785c883d8691a99a0
    role: context
  - path: data/traits/physiology/autogamy.yaml
    sha256: df86937dc8bf18f8f107ff1faaac17e227ce672583c72773baedf61fd41a1208
    role: context
  - path: data/traits/physiology/automixis.yaml
    sha256: d8addd2cb1293c1d00761b9b5e6b7f38e4d5ed2c106e28f4e945e678a58f3079
    role: target
  - path: data/traits/physiology/cytogamy.yaml
    sha256: 7c33aa1d1275b70865370ae3e79d30b182e8477eacbd4bb16ea540510d2a6514
    role: context
  - path: data/traits/physiology/heterothallism.yaml
    sha256: b9037b8fdbb778659e1a7cdaf333cfd6de6043149ad13f46ec4644f06df7dc8e
    role: context
  - path: data/traits/physiology/isogamy.yaml
    sha256: 3456ffc8ee259aa30d3406d2770845be4f3137f1b9f5eebee92f74db3b60d968
    role: context
  - path: data/traits/physiology/oogamy.yaml
    sha256: 631cad57e6980c9a414aa69ab0aca3008d55615433710e7ec8fcf639138194e5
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
  - path: history/records/anisogamy/2026-10-05T125635Z-codex-9fccb1.yaml
    sha256: c7fd4d340749176bcffa5cf4015a1db2789fe4d48e6bcd770fc75bf2bd2730bd
    role: context
  - path: history/records/anisogamy/2026-10-05T132012Z-codex-a6b92e.yaml
    sha256: b7a8f6d4f3aff03d5ada82404e36ee69535b820e3e1dee8f86a714807e2b0930
    role: context
  - path: history/records/anisogamy/2026-10-05T141605Z-codex-9dccf9.yaml
    sha256: 63d1841d3870e9fc93b6d09ef5adc3ccc3306a7e56a6f6711477ea65f8e14742
    role: context
  - path: history/records/autogamy/2026-10-05T151935Z-codex-0c4e3d.yaml
    sha256: 5d3f1b66b7af7a0042147a2be97f048802c66e2bbc1956326d3619b71b499d6a
    role: context
  - path: history/records/autogamy/2026-10-05T161647Z-codex-0a479d.yaml
    sha256: 6327c30a35d373142622b37d9a2147f4e16c62241696497bf387515292e874ea
    role: context
  - path: history/records/autogamy/2026-10-05T171617Z-codex-f0e552.yaml
    sha256: ab31d05ab58c2f565962142f2fad21df4fd29431a3c3f170f25ee53d2a5de382
    role: context
  - path: history/records/autogamy/2026-10-05T171931Z-codex-6fd05f.yaml
    sha256: fc7b37d3997745de9393bb80e358262dc9abde0e3460632453bf99c6d765021a
    role: context
  - path: history/records/autogamy/2026-10-05T182229Z-codex-828a43.yaml
    sha256: 95747ef26eff98045d3b9353e3d9441d95d2198a8d6145507a380d86f54d20d8
    role: context
  - path: history/records/automixis/2026-10-05T182225Z-codex-0c73f0.yaml
    sha256: 0d40a5436abc81b799ee199de2637f91b7c446dffb19b125b747045de9a8c02b
    role: context
  - path: history/records/automixis/2026-12-16T145444Z-codex-2dae85.yaml
    sha256: 8a323896ba9f3f06caa2839bf1f8dd2f90b47f3bef466e5334b594cffad1d24c
    role: context
  - path: history/records/cytogamy/2026-10-05T161646Z-codex-52aa0c.yaml
    sha256: f5f3be19a933f6bcd6c0699a22854636cd33fdead2a832a5509a1de7bac4e8dd
    role: context
  - path: history/records/cytogamy/2026-10-05T162100Z-codex-ce8b1e.yaml
    sha256: 99a4c86c6ccab0b4f35e72a4dda854ab82a7edd27a348354ea0d67b35d950b02
    role: context
  - path: history/records/cytogamy/2026-10-05T182232Z-codex-44352d.yaml
    sha256: b215dd0e051c7342ba32da1f3eeb5b3d09123922765f9f1ad557cf46f4a982de
    role: context
  - path: history/records/heterothallism/2026-10-05T021135Z-codex-15cdd6.yaml
    sha256: b9128591c540e12a09a31a01830d56896d9aa53782cf3a1d770b29fd44744961
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 2ca1fa22fa45ebbbcaca507c69509023e457c46c85dd5c31712f9d8af657b2be
    role: context
  - path: pages/category/physiology.html
    sha256: a6f3adaef01b568e1033e3fea33159cbf0f69593848426049922704ef708f63b
    role: context
  - path: pages/data/traits.json
    sha256: 77758e3bd5683c3e78006875d59a73f186533a61ff87153070ad2357afbe172f
    role: context
  - path: pages/traits/physiology/automixis.html
    sha256: 20cc3f851d35c572ac12fbf6b7f9ba7c2625a39d8660e122dfe4b23e6a1dad60
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b303ebbe73ede2c400646416f8d62f5f552babfd4031f254ff4803b778d74484
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0dfcac8336a8ed61ee98a31ce11da0f6264e12176ce0a0804adc077508316d20
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 73f45abb366da05724ae6e75e2ffff74cd6d7a0c2e69c90e44ab42ac33e8f015
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2b6a638b9fcf3fd3c2d1221efe2da5b702ba279b087506cad7b8f260ffb2ac8f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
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
    sha256: 7497d217db735f6bcac6aaa62f0881fc32dfc92e229a25ddf957fe8941893b7d
    role: context
  - path: research/automixis-causal-research-2026-12-16.md
    sha256: 9cf8262d4c7e283ce6683f7fe9c1c099cbeac34ebcdb08c8ed8a5cd5b1649e83
    role: context
  - path: research/automixis-causal-sources-2026-12-16.json
    sha256: 6a21ad81181e0ac3c2b8e673701954323ea10abb9625dfc53161e427727443a1
    role: context
  - path: research/galvanotropism-causal-sources-2026-12-15.json
    sha256: 41248f37f03ce4dd805a3f0c3fe9a6c3a1fd5234396e22cea7b586aa9ad27d26
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/pseudobipolar_mating_system-causal-sources-2026-12-15.json
    sha256: af752b3a8352ac4ae8a4a7c54105a05e42a6a1d4088865afc5c2f34a24029f95
    role: context
  - path: research/thigmotropism-causal-sources-2026-12-15.json
    sha256: 7c57dbfde3a9a8d8736c2c066e3a9fe84c5169cf01d72edfd80bb6fced6105bc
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
  - path: scripts/add_anisogamy_trait.py
    sha256: 32a5b060d78847f2121b68dd07bc075b0543f39e721688593fc629afb309d192
    role: context
  - path: scripts/add_autogamy_trait.py
    sha256: 60f47b470ebf81e7974a383741565254bb6dbbec80dc08f5042d1008eb9604a5
    role: context
  - path: scripts/add_automixis_trait.py
    sha256: 72cc2408bcf655a5bef12f0e2cdec7392a2d9b92e2ed1db1ac8615707eea8b41
    role: context
  - path: scripts/add_cytogamy_trait.py
    sha256: 11f7be9bcdef251a549db16b237420b26502e48b9fab22c73a745b5b9ca18fe4
    role: context
  - path: scripts/add_heterothallism_trait.py
    sha256: 38f78895989e5fba9af23499b0ea406c2ef20ba29030c60d3d95a3aec22dcfbe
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
  - path: scripts/qualify_anisogamy_scope.py
    sha256: d893409e18f6ef98b9ea6c73216f1e5fc073653415a3ff0105e34b8af3208f7e
    role: context
  - path: scripts/qualify_autogamy_nuclear_origin.py
    sha256: 2c5608e2e7eb2a986e260aca07e4821eaf58f1d501947b4737371a9ccf93ae05
    role: context
  - path: scripts/qualify_cytogamy_scope.py
    sha256: 037d10d187fdc398408e62b4a14e16ca0b8d616f3742750169f62fd888db9151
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
  path: data/traits/physiology/automixis.yaml
  target_id: traitmech:000625
  label: automixis
  ownership_note: Check a single-meiosis route to diploidy while distinguishing intratetrad
    mating from other forms of selfing.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000625
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Molecular determinants of partner choice, outcomes in the original natural
      populations and mechanisms that restore ploidy without fusion are outside this
      graph.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000625
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000625
  command: uv run --offline python .temp/causal-20261210/inspect_reproduction_final_v1.py
    reproduction v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000625
  command: uv run --offline python .temp/causal-20261210/verify_reproduction_products_v1.py
    reproduction v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 30 native files, one web extraction and 27 excerpt
    occurrences across the two records.
  target_ids:
  - traitmech:000625
  command: uv run --offline python .temp/causal-20261210/verify_reproduction_partners_sources_v1.py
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
  - traitmech:000625
  command: uv run --offline python .temp/causal-20261210/check_reproduction_candidates_v1.py
    reproduction check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q08550.
  target_ids:
  - traitmech:000625
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/automix-canary --out .temp/causal-20261210/automix-canary-uniprot.tsv
    --accession Q08550
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 1 unresolved, 8 absent from abstracts, 2 verified in abstracts. Eight excerpts
    absent from abstracts matched the original articles. Europe PMC did not resolve
    Mogie (1986) despite a zero exit code. The existing definition was checked against
    a saved text extraction from the publisher abstract.
  target_ids:
  - traitmech:000625
  command: just verify-snippets --record .temp/causal-20261210/automix-record-draft.yaml
    --out .temp/causal-20261210/automix-live-snippets.tsv --delay 10
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1093/emboj/19.14.3657
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, localization
    and requirement
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: Mpc54p and Mpc70p are associated with the meiosis II outer plaque. Each
    is required for normal formation of the prospore membrane even when meiotic divisions
    can proceed.
  snapshot_sha256: b294116839cdf43cc2377d81a2f0715908345a3d75dbe9541742c7e2e005b73c
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1091/mbc.E18-08-0528
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6340204.1/PMC6340204.1.pdf
    — Figure 2B, C and E
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The YJM1418 frames show the four members of a tetrad forming pairs. The
    YJM1338 example shows buds. In a second YJM1418 tetrad the colored asterisks track
    an early germinator through budding and eventual sibling mating.
  snapshot_sha256: 443d3da05a72e5bbee75b22c32a2c618f89e1bd351a79265975781319855195b
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1091/mbc.E18-08-0528
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6340204.1/PMC6340204.1.xml
    — Results, Figure 2B–E
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The authors followed tetrads after germination. They report mating of sibling
    spores in YJM1418, budding in the illustrated YJM1338 tetrad and an instance of
    sibling mating after an earlier bud. They scored more than 36 spores per strain.
  snapshot_sha256: 6745dfcd5d6baaf19abf63517941d6c37e021479a991de5c89f5156e39fec745
- evidence_id: source-4
  kind: authority
  reference: source:web:mogie-1986-automixis-abstract-json
  locator: https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1095-8312.1986.tb01761.x
    — Publisher scientific abstract, fourth sentence
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The criterion concerns descent from one meiotically dividing cell. The
    author includes multiple routes and distinguishes cases with and without nuclear
    fusion.
  snapshot_sha256: 1a792f641c29847c4275497a82aca618a89d563cb794e0d3d70ea730352d358f
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q08550-json
  locator: https://rest.uniprot.org/uniprotkb/Q08550.json — Record and identifiers
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: MPC54 corresponds to YOR177C, SGD S000005703, Gene 854349 and RefSeq NP_014820.1.
    The reviewed entry is version 157 with sequence version 1. The 464-residue sequence
    agrees with the gene query and its MD5 checksum.
  snapshot_sha256: aaa4539891f6b3004f95bf18b2c86a4485e15175faa807245fc80ba7d8e4696c
- evidence_id: source-6
  kind: database
  reference: source:ncbi:gene-854349-summary-json
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene 854349
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: MPC54 and YOR177C designate the chromosome XV locus for Mpc54p in taxon
    559292. UniProtKB Q08550 links to this record.
  snapshot_sha256: d624ab686db0ac50d602dbf3fc3a4d0becc5be91e981d974a2304e65597d9e4c
- evidence_id: source-7
  kind: database
  reference: source:uniprot:559292-MPC54-SPO74-SPO21-json
  locator: https://rest.uniprot.org/uniprotkb/search — SPO21 and SPO74
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: SPO21 encodes Q12411, also called Mpc70p. SPO74 encodes P45819. They are
    distinct from Mpc54p.
  snapshot_sha256: 537cae32b61336c3e69b97cecfb8e84c9177ebc37c5d74d5ab49f93e58c8c555
- evidence_id: source-8
  kind: database
  reference: source:ncbi:taxonomy-36035-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Taxon 36035
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The species belongs to Saccharomycodaceae. It is distinct from Saccharomyces
    cerevisiae used for the plaque, membrane and mating studies.
  snapshot_sha256: 1c339809abb903b92ffd9208a45ed02a939f066675fcd380244ba165f17bbbf7
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1186/s13059-021-02521-w
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8567612.1/PMC8567612.1.pdf
    — Figure 1C
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: Pairs of spores of opposite mating types are shown returning to diploidy
    through intratetrad mating. The brightfield images refer to NBRC 1722 and its
    diploid progenitor NBRC 1721. The diagram also distinguishes the haploid route.
  snapshot_sha256: f23899ba497453f093e2547c667161e603d201889742435ca505176c86acaff3
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1186/s13059-021-02521-w
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8567612.1/PMC8567612.1.xml
    — Background and Figure 1C
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The paper describes mating between products of one meiosis as an automictic
    route. Its life cycle illustration includes NBRC 1722 and its diploid progenitor
    NBRC 1721. It does not measure how often such unions occur.
  snapshot_sha256: 577dc82d95f0a92a7089835112234aa39d47af71f2e96ad2ced26250b7ba05d8
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:PMC8567612-13059_2021_2521_MOESM1_ESM-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8567612.1/13059_2021_2521_MOESM1_ESM.pdf
    — Page 1, parental strains
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: NBRC 1721 is the diploid isolate Sc-9750. NBRC 1722 and NBRC 1723 are its
    haploid descendants with opposite mating types. The engineered diploid with two
    SPO11 deletions is Sdl-539.
  snapshot_sha256: c0b25b3e4a7608dd82702b9843ba09a3ece6c3cb5c20d406f4305b6889d6e081
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1083/jcb.200507168
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2171547.1/PMC2171547.1.pdf
    — Figures 1–2 and page 638
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: YCT730 carries a fluorescent Mpc54p reporter. Figure 2A increases the dosage
    of MPC54, MPC70 and SPO74 together. The response variable weights asci by spore
    number. It measures sporulation efficiency.
  snapshot_sha256: 83210aa88f9d70c2df93dc631a62eb26bdf1cd204544ca9541bb5f53e6d488b7
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1083/jcb.200507168
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2171547.1/PMC2171547.1.xml
    — Figures 1 and 2
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: Mpc54p-GFP labels meiotic plaques. The authors vary dosage of genes for
    three structural components together and report changes in spore yield. These
    joint comparisons cannot isolate the effect of one subunit.
  snapshot_sha256: ff8a63f911932c25ecf76fab6f7880c8440ce5a437e16ab6ca747d4f3fba9834
- evidence_id: source-14
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: https://rest.uniprot.org/proteomes/UP000002311.json — Reference proteome
    and genome assembly
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The S288c assembly GCA_000146045.2 and P38862 use NCBITaxon 559292 and
    proteome UP000002311. The parent species is Saccharomyces cerevisiae, NCBITaxon
    4932.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: source-15
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: https://rest.uniprot.org/taxonomy/559292 — Authority and resolution
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: Active strain-level authority 559292 names S. cerevisiae S288c and lists
    BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory
    lineage identifier does not identify the exact genomic FLAG, inducible AGY714
    derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate
    or lineage-wide phenotype is implied.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1128/ec.2.3.431-445.2003
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, comparison
    of plaque proteins
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The authors report reciprocal dependence of Spo74p and Mpc70p for recruitment
    and loss of membrane formation when Spo74p is absent.
  snapshot_sha256: 0ec409b76280ba5e02663912a3e49c233ebce4dc73cccea607442e58d06f00aa
assessments:
- assessment_id: definition
  area: identity
  topic: Origin within one meiotic lineage
  outcome: supported
  summary: The older definition covers restoration of ploidy in several ways. The
    independent Saccharomycodes study uses the term for sibling mating and identifies
    a diploid and its haploid derivatives. The graph represents the fusion route in
    Saccharomyces.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - source-4
  - source-10
  - source-9
  - source-11
  - source-8
- assessment_id: plaque
  area: graph
  topic: Compartment formation and spore number
  outcome: supported
  summary: Mpc54p contributes to membrane assembly. Some plaque proteins can reach
    spindle poles in its absence. Varying the dosage of three components together
    changed spore yield, leaving open how much each contributed.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - source-1
  - source-16
  - source-13
  - source-12
- assessment_id: mating
  area: graph
  topic: Germination and the identity of mating partners
  outcome: supported
  summary: Time-lapse images of YJM1418 show siblings forming pairs, including a case
    of delayed mating after budding. A separate tetrad illustrates budding. Colony
    markers support nonsister mating in an independent population without proving
    that each pair shared an ascus.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - source-3
  - source-2
  - source-13
  - source-12
- assessment_id: endpoint
  area: evidence
  topic: What the reporter measures
  outcome: supported
  summary: Figure 4H compares reporter signal with the percentage of spores budding
    upon germination. The plotted endpoint matches Figure 2D. The association does
    not establish why a particular spore chooses a partner.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - source-2
  - source-3
- assessment_id: reference
  area: grounding
  topic: Reference sequence and experimental backgrounds
  outcome: supported
  summary: The reviewed reference protein Q08550 is Mpc54p from S288c, distinct from
    Mpc70p and Spo74p. Table I resolves the SK-1 background in the dosage and marker
    work. The mating images come from other strains.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - source-7
  - source-5
  - source-6
  - source-15
  - source-14
  - source-12
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Ten excerpts matched original articles or indexed abstracts. The existing
    definition matched a publisher abstract extraction. The manifest covers 16 files,
    with 10 awaiting receipt verification, 6 locally imported with publication pending.
    Each record has its own event history and a linked source revision. The check
    compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000625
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
findings: []
actions: []
links:
- research/automixis-causal-sources-2026-12-16.json
- research/automixis-causal-research-2026-12-16.md
- history/records/automixis/2026-12-16T145444Z-codex-2dae85.yaml
limitations:
- The Mpc54p comparison concerns membrane formation. The joint dosage experiment changes
  three plaque components. Neither study establishes a molecular cause of partner
  choice.
- The wild isolate derivatives imaged after germination differ from the strains in
  the sporulation and marker experiments. The S288c sequence is a reviewed reference
  for Mpc54p.
- The marker assay concerns a population and cannot assign each partner to its ascus.
  The authors report different durations in the Results and the mating assay methods.
- The original Mogie abstract was inaccessible as a native file. Its old definition
  excerpt agrees with a web extraction. The independent Saccharomycodes pedigree and
  recombination study does not establish the frequency of sibling mating or a universal
  genetic outcome.
tags:
- microbiology
- fungal-genetics
- automixis
- primary-evidence
```
