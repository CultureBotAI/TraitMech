# Partner recognition and fertility in Neurospora crassa

- Review: 20261216T154938Z-heterothallism-compatible-partner
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T08:24:42Z
- Finished UTC: 2026-12-16T15:49:38Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Opposite mating types contribute complementary functions. Recognition brings partners together, fusion permits nuclear movement and genetic tests distinguish attraction from fertile development. The role of each receptor depends on the mating type of the receptive cell.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd074d2b7e3c5682c80885c476a163331c3d006d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000610 | data/traits/physiology/heterothallism.yaml | maintained | heterothallism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000610 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000610 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000610 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000610 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000610 | The paired check verified 30 native files, one web extraction and 27 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000610 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000610 | The live reference check passed for UniProtKB:Q7RWV5, UniProtKB:Q1K6I3. |
| live-abstract-attempt-1 | passed | False | traitmech:000610 | 12 verified in abstracts, 4 absent from abstracts. Four excerpts absent from indexed abstracts matched the original full texts. |

## Scientific And Domain Assessments

### Dependence on another individual

identity: supported. Targets: traitmech:000610.

A heterothallic individual requires a separate compatible partner. Self-sterile strains can produce progeny in a cross. Separate nuclei within one self-fertile individual alone do not meet that definition.

### Reciprocal receptor requirements

graph: supported. Targets: traitmech:000610.

The PRE-1 defect affects receptive mat A structures and the PRE-2 defect affects receptive mat a structures. The complementary male pheromone comparisons support recognition in the reciprocal directions. These are distinct tests, with no requirement for both receptors to act together in one cell.

### Contact, fusion and nuclear movement

graph: supported. Targets: traitmech:000610.

Wild-type partners show coiling. Separate labeled crosses show donor nuclei entering the trichogyne. In Figure 6, nucleus 4 completes the journey while other nuclei stop short. The authors could follow multiple nuclei throughout the route in two recordings. The mechanism limiting later entry remains uncertain.

### Limits of the imaging endpoint

evidence: supported. Targets: traitmech:000610.

Attraction can occur between engineered partners without mature sexual progeny. Nuclear delivery and sexual completion have separate sources of support. The imaging alone cannot establish ascospore production in the imaged strains.

### OR74A receptors and species example

grounding: supported. Targets: traitmech:000610.

Q7RWV5 and Q1K6I3 correspond to different loci in the OR74A reference proteome. The gene identifiers and receptor families distinguish the two. The species-level example combines compatible crosses and genetic phenotypes. Neither reference sequence authenticates all strains in these studies.

### Source coverage and record history

provenance: supported. Targets: traitmech:000610.

All 16 excerpts matched native sources. The manifest covers 15 files, with 12 awaiting receipt verification, 3 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pgen.1006981; https://pmc-oa-opendata.s3.amazonaws.com/PMC5608430.1/PMC5608430.1.pdf — Figure 3, page 7 and sections sec005, sec013, sec014 and sec021 | supports | The schematic retains DR1 in T10. Its caption and Results identify DR2 as the replaced repeat. Two Discussion passages and the Methods name DR1. The blot compares two Cs23 locus forms with a different T10 pattern. This supports a repeat-region perturbation while leaving a repeat-specific assertion unsafe. |
| source-2 | doi:10.1128/Spectrum.00335-21; https://pmc-oa-opendata.s3.amazonaws.com/PMC8509652.1/PMC8509652.1.pdf — Figures 1 and 2 | supports | The first sequence shows growth toward a conidium. Figure 2A shows two incoming nuclei marked in red moving through the receiving filament with its green nuclei. The labels distinguish the parents. |
| source-3 | doi:10.1128/Spectrum.00335-21; https://pmc-oa-opendata.s3.amazonaws.com/PMC8509652.1/PMC8509652.1.xml — Results, trichogyne growth and Figures 1–2 | supports | The authors observed both reciprocal mating-type combinations and report similar behavior. The trichogynes grew toward the conidia and coiled around them. Nuclei entering the trichogyne could be distinguished from the resident population. |
| source-4 | doi:10.1111/j.1365-2958.2004.04096.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, wild-type organization | supports | The authors describe a heterothallic fungus in which specialized female hyphae grow toward a partner of the opposite mating type. |
| source-5 | doi:10.1534/genetics.111.136358; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, PRE-2 comparison | supports | The study reports loss of directional response and failure to form mature perithecia or ascospores in receptor-deficient mat a females paired with mat A males. |
| source-6 | doi:10.1038/nature07528; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, definition and progeny | context_only | The cited case connects the partner requirement to reproductive outcomes in the studied population. This supports the meaning of heterothallism. |
| source-7 | source:uniprot:Q7RWV5-json; https://rest.uniprot.org/uniprotkb/Q7RWV5.json — Gene and sequence | context_only | The 724-residue pre-1 product NCU00138 corresponds to EAA26955.2 and XP_956191.2. Its declared checksum is reproducible. The entry is unreviewed at version 85 and sequence version 2. |
| source-8 | source:ncbi:gene-3872329-summary-json; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene 3872329 | context_only | In taxon 367110, pre-1 and NCU00138 name the same chromosome III locus. The UniProtKB Q7RWV5 entry links back to this gene. |
| source-9 | source:uniprot:Q1K6I3-json; https://rest.uniprot.org/uniprotkb/Q1K6I3.json — Gene and sequence | context_only | The 566-residue pre-2 product NCU05758 corresponds to EAA30497.1 and XP_959733.1. Its declared checksum is reproducible. The entry is unreviewed at version 55 and sequence version 1. |
| source-10 | source:ncbi:gene-3875871-summary-json; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene 3875871 | context_only | In taxon 367110, pre-2 and NCU05758 name the same chromosome VII locus. The UniProtKB Q1K6I3 entry links back to this gene. |
| source-11 | source:uniprot:UP000001805-NCU05758-pre2-pheromone-json; https://rest.uniprot.org/uniprotkb/search — Q1K6I3 | context_only | The pre-2 record is NCU05758, GeneID 3875871, XP_959733.1, 566 residues, entry version 55 and sequence version 1. |
| source-12 | doi:10.1128/EC.5.3.544-554.2006; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, single and double mutants | supports | Each of the two single deletions interfered with male attraction and progeny formation in the relevant mating type. The other combination retained fertility. The double mutant showed defects in both. |
| source-13 | source:hypha:proteome-UP000001805; https://rest.uniprot.org/proteomes/UP000001805.json — Live proteome support | context_only | UP000001805 is a reference proteome for taxon367110. V5IN79 explicitly links this proteome and its Chromosome6/Linkage GroupII component. The native component cross-reference CM002237 agrees with the protein entry. Assembly GCA_000182925.2 and BioSample SAMN02953583 are provenance links, not new sequence comparisons. |
| source-14 | source:hypha:NCBITaxon367110; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Experimental lineage | context_only | Taxon 367110 is Neurospora crassa OR74A, strain rank under species 5141. Equivalent names include 74-OR23-1V A, 74-OR23-1VA, FGSC2489, FGSC9013 and N150. FGSC2489 is the primary study wild-type A strain. |
| source-15 | doi:10.1371/journal.pgen.1006981; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5608430/fullTextXML — Results sec003-sec005, Figures2/3 captions and Methods sec021 | supports | Native MAT sequencing, Southern hybridization and the DR-replacement perturbation support a direct-repeat-dependent change in MAT organization. Results and Figure3 call the deleted repeat DR2. Discussion sec013/sec014 and Methods sec021 call it DR1. This is an unresolved source inconsistency. Use the figure-supported DR2 identity with the conflict explicit. T10 has a stable combined MAT region and is self-sterile. |

## Limits And Additional Notes

- The receptor experiments address reciprocal female roles. They do not require both receptors in each cell. The primary genetic findings used here are limited to the indexed scientific abstracts.
- The live recordings distinguish attraction and nuclear arrival. Precise timing of membrane fusion and a proposed block to further nuclear entry remain unresolved. Two recordings tracked multiple nuclei along the complete route.
- The wild-type contact image, the fluorescent crosses and the genetic experiments involve different material. The species example makes no claim about completion of the cycle by a particular stock, a natural collection site or a particular experimental sequence.
- The two unreviewed OR74A reference entries have protein existence inferred from homology. The phenotype evidence comes from separate functional comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T154938Z-heterothallism-compatible-partner
kind: record
repository: culturebotai/TraitMech
title: Partner recognition and fertility in Neurospora crassa
started_at: '2026-12-16T08:24:42Z'
finished_at: '2026-12-16T15:49:38Z'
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
summary: Opposite mating types contribute complementary functions. Recognition brings
  partners together, fusion permits nuclear movement and genetic tests distinguish
  attraction from fertile development. The role of each receptor depends on the mating
  type of the receptive cell.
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
    role: context
  - path: data/traits/physiology/cytogamy.yaml
    sha256: 7c33aa1d1275b70865370ae3e79d30b182e8477eacbd4bb16ea540510d2a6514
    role: context
  - path: data/traits/physiology/heterothallism.yaml
    sha256: b9037b8fdbb778659e1a7cdaf333cfd6de6043149ad13f46ec4644f06df7dc8e
    role: target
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
  - path: history/records/heterothallism/2026-12-16T145440Z-codex-99ac7d.yaml
    sha256: b303e224bdaeaa43f03b3af01f65518a2a966dd73c60a92c74b6d8c06069fe8a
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
  - path: pages/traits/physiology/heterothallism.html
    sha256: 7efb4b130b3388f297b63a64167c6837558405c91cd336768ff2a0bb6f3e5d2d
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
  - path: research/galvanotropism-causal-sources-2026-12-15.json
    sha256: 41248f37f03ce4dd805a3f0c3fe9a6c3a1fd5234396e22cea7b586aa9ad27d26
    role: context
  - path: research/heterothallism-causal-research-2026-12-16.md
    sha256: 7d44e777a78adfdb80b1ac986cd671c74728d5b19c1e95249061bfeb95ddf4c9
    role: context
  - path: research/heterothallism-causal-sources-2026-12-16.json
    sha256: 8931e29ee77548dee0a38d604c807f0baa3727ab294fe8b97f2f1d038655855e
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
  path: data/traits/physiology/heterothallism.yaml
  target_id: traitmech:000610
  label: heterothallism
  ownership_note: Check the distinction between attraction and completed sexual reproduction
    between compatible partners.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000610
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Authentication of every experimental allele, precise membrane fusion timing
      and the mechanism restricting further entry remain open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000610
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000610
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000610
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
  - traitmech:000610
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
  - traitmech:000610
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
  - traitmech:000610
  command: uv run --offline python .temp/causal-20261210/check_reproduction_candidates_v1.py
    reproduction check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q7RWV5, UniProtKB:Q1K6I3.
  target_ids:
  - traitmech:000610
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/htrth-canary --out .temp/causal-20261210/htrth-canary-uniprot.tsv
    --accession Q7RWV5,Q1K6I3
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 12 verified in abstracts, 4 absent from abstracts. Four excerpts absent
    from indexed abstracts matched the original full texts.
  target_ids:
  - traitmech:000610
  command: just verify-snippets --record .temp/causal-20261210/htrth-record-draft-v2.yaml
    --out .temp/causal-20261210/htrth-live-snippets.tsv --delay 10
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006981
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5608430.1/PMC5608430.1.pdf
    — Figure 3, page 7 and sections sec005, sec013, sec014 and sec021
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The schematic retains DR1 in T10. Its caption and Results identify DR2
    as the replaced repeat. Two Discussion passages and the Methods name DR1. The
    blot compares two Cs23 locus forms with a different T10 pattern. This supports
    a repeat-region perturbation while leaving a repeat-specific assertion unsafe.
  snapshot_sha256: 1cf67fa127f156260f049eca16b3c2f5d7d7fe5158af98d76f91c667e3faf2d2
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/Spectrum.00335-21
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8509652.1/PMC8509652.1.pdf
    — Figures 1 and 2
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The first sequence shows growth toward a conidium. Figure 2A shows two
    incoming nuclei marked in red moving through the receiving filament with its green
    nuclei. The labels distinguish the parents.
  snapshot_sha256: 65d898f148f9a8c3e6a4f25185376a827ef05c0fd14e9a8f7a0e70539f3cd160
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/Spectrum.00335-21
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8509652.1/PMC8509652.1.xml
    — Results, trichogyne growth and Figures 1–2
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The authors observed both reciprocal mating-type combinations and report
    similar behavior. The trichogynes grew toward the conidia and coiled around them.
    Nuclei entering the trichogyne could be distinguished from the resident population.
  snapshot_sha256: d268e2eec28361a3abd6acc4c670c3030a36162d679865af0d7c4a8338e74784
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2004.04096.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, wild-type
    organization
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The authors describe a heterothallic fungus in which specialized female
    hyphae grow toward a partner of the opposite mating type.
  snapshot_sha256: c70d9f28fd198de595d7910a790c658b53a9af4c186b1926e8f9e6008eb9c5e6
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1534/genetics.111.136358
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, PRE-2
    comparison
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: The study reports loss of directional response and failure to form mature
    perithecia or ascospores in receptor-deficient mat a females paired with mat A
    males.
  snapshot_sha256: 289a09ee82a6cdb7d11542443178c881c888cc8fb7b47f7a9617f7486549a840
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1038/nature07528
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, definition
    and progeny
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The cited case connects the partner requirement to reproductive outcomes
    in the studied population. This supports the meaning of heterothallism.
  snapshot_sha256: b4be6b5704e34ebcadc2cc75eae1fa7c8bc64aaee3e83dfd48a71c3be1ee7221
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q7RWV5-json
  locator: https://rest.uniprot.org/uniprotkb/Q7RWV5.json — Gene and sequence
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The 724-residue pre-1 product NCU00138 corresponds to EAA26955.2 and XP_956191.2.
    Its declared checksum is reproducible. The entry is unreviewed at version 85 and
    sequence version 2.
  snapshot_sha256: d7066ac315a37eb202785ca37f01bd1cc891a3fb0f5ae53ee95d70e8d2e339d9
- evidence_id: source-8
  kind: database
  reference: source:ncbi:gene-3872329-summary-json
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene 3872329
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: In taxon 367110, pre-1 and NCU00138 name the same chromosome III locus.
    The UniProtKB Q7RWV5 entry links back to this gene.
  snapshot_sha256: dbd267f041ffd062814fefec263d72786c371d46925a26a8e1860bd758fadcbc
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Q1K6I3-json
  locator: https://rest.uniprot.org/uniprotkb/Q1K6I3.json — Gene and sequence
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The 566-residue pre-2 product NCU05758 corresponds to EAA30497.1 and XP_959733.1.
    Its declared checksum is reproducible. The entry is unreviewed at version 55 and
    sequence version 1.
  snapshot_sha256: b9b138633e2024e1ca4148c6db7c45a56549d21aae553294175883534d722aae
- evidence_id: source-10
  kind: database
  reference: source:ncbi:gene-3875871-summary-json
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene 3875871
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: In taxon 367110, pre-2 and NCU05758 name the same chromosome VII locus.
    The UniProtKB Q1K6I3 entry links back to this gene.
  snapshot_sha256: 6bd1913e0ea1427352d07b040b18eff08129dc3683d917d707fbf63a6d412cf1
- evidence_id: source-11
  kind: database
  reference: source:uniprot:UP000001805-NCU05758-pre2-pheromone-json
  locator: https://rest.uniprot.org/uniprotkb/search — Q1K6I3
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: The pre-2 record is NCU05758, GeneID 3875871, XP_959733.1, 566 residues,
    entry version 55 and sequence version 1.
  snapshot_sha256: b47f15ffd437bdd9989feaf29abea791f8e792d718e6a204e6348286a62f6e47
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/EC.5.3.544-554.2006
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, single
    and double mutants
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: Each of the two single deletions interfered with male attraction and progeny
    formation in the relevant mating type. The other combination retained fertility.
    The double mutant showed defects in both.
  snapshot_sha256: 14744a3d1be15b42ed85e70b358fd43209a7fc560e4883b0a863a52865e4e7f3
- evidence_id: source-13
  kind: database
  reference: source:hypha:proteome-UP000001805
  locator: https://rest.uniprot.org/proteomes/UP000001805.json — Live proteome support
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: UP000001805 is a reference proteome for taxon367110. V5IN79 explicitly
    links this proteome and its Chromosome6/Linkage GroupII component. The native
    component cross-reference CM002237 agrees with the protein entry. Assembly GCA_000182925.2
    and BioSample SAMN02953583 are provenance links, not new sequence comparisons.
  snapshot_sha256: c1509b93e1f6f03617d446f42a6e8461b16a1793e3fc1e3fb81a1616efed4fe1
- evidence_id: source-14
  kind: database
  reference: source:hypha:NCBITaxon367110
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Experimental
    lineage
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: context_only
  summary: Taxon 367110 is Neurospora crassa OR74A, strain rank under species 5141.
    Equivalent names include 74-OR23-1V A, 74-OR23-1VA, FGSC2489, FGSC9013 and N150.
    FGSC2489 is the primary study wild-type A strain.
  snapshot_sha256: a67f70b26ea54e25be7b9fdf59e820d242b8fec085ca6cf2779156fe528c3559
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006981
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5608430/fullTextXML
    — Results sec003-sec005, Figures2/3 captions and Methods sec021
  accessed_at: '2026-12-16T14:51:36.671015Z'
  support: supports
  summary: Native MAT sequencing, Southern hybridization and the DR-replacement perturbation
    support a direct-repeat-dependent change in MAT organization. Results and Figure3
    call the deleted repeat DR2. Discussion sec013/sec014 and Methods sec021 call
    it DR1. This is an unresolved source inconsistency. Use the figure-supported DR2
    identity with the conflict explicit. T10 has a stable combined MAT region and
    is self-sterile.
  snapshot_sha256: abbcbfdc689d25c052c6e0c8d0628c99ad51a75f366ef65775a500ef3d17cab6
assessments:
- assessment_id: definition
  area: identity
  topic: Dependence on another individual
  outcome: supported
  summary: A heterothallic individual requires a separate compatible partner. Self-sterile
    strains can produce progeny in a cross. Separate nuclei within one self-fertile
    individual alone do not meet that definition.
  target_ids:
  - traitmech:000610
  evidence_ids:
  - source-6
  - source-15
  - source-1
  - source-5
- assessment_id: recognition
  area: graph
  topic: Reciprocal receptor requirements
  outcome: supported
  summary: The PRE-1 defect affects receptive mat A structures and the PRE-2 defect
    affects receptive mat a structures. The complementary male pheromone comparisons
    support recognition in the reciprocal directions. These are distinct tests, with
    no requirement for both receptors to act together in one cell.
  target_ids:
  - traitmech:000610
  evidence_ids:
  - source-4
  - source-12
  - source-5
- assessment_id: delivery
  area: graph
  topic: Contact, fusion and nuclear movement
  outcome: supported
  summary: Wild-type partners show coiling. Separate labeled crosses show donor nuclei
    entering the trichogyne. In Figure 6, nucleus 4 completes the journey while other
    nuclei stop short. The authors could follow multiple nuclei throughout the route
    in two recordings. The mechanism limiting later entry remains uncertain.
  target_ids:
  - traitmech:000610
  evidence_ids:
  - source-3
  - source-2
- assessment_id: completion
  area: evidence
  topic: Limits of the imaging endpoint
  outcome: supported
  summary: Attraction can occur between engineered partners without mature sexual
    progeny. Nuclear delivery and sexual completion have separate sources of support.
    The imaging alone cannot establish ascospore production in the imaged strains.
  target_ids:
  - traitmech:000610
  evidence_ids:
  - source-3
  - source-12
  - source-5
- assessment_id: reference
  area: grounding
  topic: OR74A receptors and species example
  outcome: supported
  summary: Q7RWV5 and Q1K6I3 correspond to different loci in the OR74A reference proteome.
    The gene identifiers and receptor families distinguish the two. The species-level
    example combines compatible crosses and genetic phenotypes. Neither reference
    sequence authenticates all strains in these studies.
  target_ids:
  - traitmech:000610
  evidence_ids:
  - source-11
  - source-7
  - source-9
  - source-8
  - source-10
  - source-14
  - source-13
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 16 excerpts matched native sources. The manifest covers 15 files, with
    12 awaiting receipt verification, 3 locally imported with publication pending.
    Each record has its own event history and a linked source revision. The check
    compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000610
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
- research/heterothallism-causal-sources-2026-12-16.json
- research/heterothallism-causal-research-2026-12-16.md
- history/records/heterothallism/2026-12-16T145440Z-codex-99ac7d.yaml
limitations:
- The receptor experiments address reciprocal female roles. They do not require both
  receptors in each cell. The primary genetic findings used here are limited to the
  indexed scientific abstracts.
- The live recordings distinguish attraction and nuclear arrival. Precise timing of
  membrane fusion and a proposed block to further nuclear entry remain unresolved.
  Two recordings tracked multiple nuclei along the complete route.
- The wild-type contact image, the fluorescent crosses and the genetic experiments
  involve different material. The species example makes no claim about completion
  of the cycle by a particular stock, a natural collection site or a particular experimental
  sequence.
- The two unreviewed OR74A reference entries have protein existence inferred from
  homology. The phenotype evidence comes from separate functional comparisons.
tags:
- microbiology
- fungal-genetics
- heterothallism
- primary-evidence
```
