# Catalase T and the conditional peroxide response of budding yeast

- Review: 20261228T023008Z-yeast-catalase-t-and-peroxide-response
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T02:19:47Z
- Finished UTC: 2026-12-28T02:30:08Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast comparison links catalase T activity to peroxide defense in one of two media. The corrected reaction excerpt matches the NCBI domain description. The experimental strain and the reason for the difference in activity remain unresolved.

## Scope And Provenance

Check the attribution of the reaction excerpt, the yeast example, the five new edges and the conditions on the interpretation.

Selection: The earlier record attributed a catalase passage to a review abstract. Archived sources allow a direct check and distinguish catalase chemistry from the cellular response.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75e5626f8a2901711d474ec92c4747fb5b6350d5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000079 | data/traits/physiology/oxidative_stress_response.yaml | maintained | oxidative stress response |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000079 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000079 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000079 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000079 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000079 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000079 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000079 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000079 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000079 | The incremental audit reported zero findings across 657 uses. Comparing all three uses of P06115 with entry 216 separately found one earlier reference to entry 215. All three have sequence version 3. |
| ground nodes | passed | True | traitmech:000079 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000079 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000079 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000079 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000079 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000079 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000079 | The discussion index gained two open questions about the activity comparison and gene name. |
| validate history | passed | True | traitmech:000079 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000079 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000079 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000079 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000079 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000079 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000079 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000079 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000079 | All 989 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000079 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000079 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000079 | All 11 excerpts matched six passages. The old wording matched the domain description. The abstract of the review contains a different statement about regulation. |
| rendered | passed | True | traitmech:000079 | The generated page contains twelve nodes, ten edges, three organism examples and two protein examples. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | traitmech:000079 | All 989 examples resolved. The 88 existing label differences elsewhere are unchanged. The new example uses the species label for budding yeast. The S288c protein example has a separate taxon. |
| qc | passed | True | traitmech:000079 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000079 | All 130 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000079 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000079 | Only the oxidative stress response row changed, moving from DEEPEN_CAUSAL_GRAPH to CURATE_ROOT. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### What does this record describe?

identity: supported. Targets: traitmech:000079.

A cellular defense against oxidants can include peroxide removal. A positive enzyme test by itself would leave the cellular response untested. The new example includes both enzyme activity and cell viability.

### Which source contains the earlier wording?

evidence: supported. Targets: traitmech:000079.

The NCBI domain description contains the exact reaction passage. The archived review abstract discusses regulation in its final sentence. The comparison does not address the full text of that review.

### What changed in the yeast comparison?

graph: supported. Targets: traitmech:000079.

The first edge records an increase in activity attributable to Ctt1 in the nutrient-rich medium. The abstract reports suppression in buffer. It does not resolve the contribution of enzyme abundance to that change.

### Which protein carries the activity?

grounding: supported. Targets: traitmech:000079.

The second edge assigns the activity to catalase T. The sequence paper and the reviewed entry agree on CTT1 and the product length. The sequence citation does not supply independent replication of the activity comparison.

### Which steps connect the reaction to the defense?

graph: supported. Targets: traitmech:000079.

Edges 3 and 4 connect catalase activity to peroxide breakdown and the response to peroxide. The net equation supplies chemical context. The yeast comparison supports a protective contribution without measuring intracellular turnover.

### Is the protective effect unconditional?

graph: supported. Targets: traitmech:000079.

The last edge describes one example of oxidative stress defense. The yeast groups differed in sensitivity in the nutrient-rich medium and showed comparable sensitivity in buffer. Neither observation establishes the relative contributions of all cellular defenses.

### Do the two archived entry versions indicate a change of protein sequence?

provenance: supported. Targets: traitmech:000079.

A comparison to the December snapshot detected entry version 215 in the earlier activity record. The dated records agree on sequence version 3. The incremental audit preserved the older clean row and checked the new row against entry 216.

### Which yeast strain and spelling were used in the experiment?

grounding: concern. Targets: traitmech:000079.

The abstract uses both CCT1 and ctt1. The sequence evidence resolves the structural gene name. It cannot identify the experimental strain or determine where the spelling discrepancy arose. The organism example therefore remains at species level.

### Are the two mechanisms kept separate?

evidence: supported. Targets: traitmech:000079.

The earlier bacterial graph matches the parent revision. Its edge sources were outside this check. The page shows the conditional yeast response in its own graph.

## Findings

### strain: The peroxide comparison does not identify the experimental strain in the checked abstract

minor / open / confirmed; issue key: oxidative-response-yeast-strain-and-activity.

The abstract supports the species and compares both catalases. It leaves the strain, protein abundance in each group and the cause of the medium dependence unresolved. The reference entry alone cannot resolve those gaps.

## Recommended Actions And Acceptance Checks

### resolve-stock-and-readouts

Check the original article for strain designations, the gene spelling and the relationship between measurements of activity, abundance and viability.

- Require a direct stock identification before attaching the S288c reference strain to the phenotype.
- Keep the abundance estimate separate unless the source reports it for the same comparisons.
- Verify the earlier bacterial graph separately against its own sources.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/oxidative_stress_response.yaml; Evidence, examples, two graphs and questions | supports | The record keeps the five bacterial edges and adds five edges describing the conditional contribution of yeast catalase T. |
| previous | reviews/structured/20261226T065156Z-catalase-reaction-and-cofactor/review.yaml; Catalase chemistry and yeast comparison | supports | The earlier enzyme review identified the NCBI domain description as the source of the reaction wording. This record addresses the cellular response to an oxidant. |
| background | research/traits/physiology/oxidative_stress_response-deep-research-falcon.md; Provider report on oxidative stress | supports | The earlier report supplies leads about antioxidant defenses. No new quotation was copied from its summary. |
| comparison | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24563848&amp;retmode=xml; PubMed abstract, PMID 24563848, activity and viability comparisons | supports | The observed contribution of catalase T to peroxide defense varies with medium. The abstract compares the two single mutants with the parent and distinguishes activity from earlier protein abundance observations. |
| sequence | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=3536508&amp;retmode=xml; PubMed abstract, PMID 3536508, gene product | supports | Hartig and Ruis identify the structural gene CTT1 and deduce a protein of 562 amino acids. |
| forms | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=795666&amp;retmode=xml; PubMed abstract, PMID 795666, biosynthesis of yeast catalases | supports | The authors distinguish catalase A and catalase T during oxygen adaptation. Their synthesis comparison does not measure peroxide sensitivity. |
| chemistry | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=19653683&amp;retmode=xml; PubMed abstract, PMID 19653683, opening equation | supports | The reaction consumes two hydrogen peroxide molecules and yields two water molecules and one molecule of oxygen. The study models catalases from other organisms. |
| domain | https://www.ncbi.nlm.nih.gov/Structure/cdd/smart01060; NCBI Conserved Domain Database, smart01060, catalase description | supports | The complete earlier excerpt occurs in the archived description. This is a general statement about catalase chemistry. |
| entry | https://rest.uniprot.org/uniprotkb/P06115.json; UniProtKB P06115, entry 216, sequence 3 | supports | The S288c protein entry lists CTT1 and YGR088W, cites the sequence paper and annotates a net reaction by a sequence rule. The activity annotation has a direct assay code. The process annotations use inference from ancestry. |
| family | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018028/; InterPro IPR018028 | supports | This family spans monofunctional heme catalases. It cannot distinguish the specific yeast protein. |
| regulation | research/oxidative_stress_response-ctt1-sources-2026-12-28.json; Comparison of the archived review abstract, PMID 14745498, with smart01060 | supports | The earlier wording is absent from the checked review abstract. The new excerpt concerns the variety of mechanisms regulating catalase expression. |
| review-abstract | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14745498&amp;retmode=xml; PubMed record for Chelikani et al., abstract, final sentence | supports | The abstract discusses control of microbial catalase expression and variation in regulatory mechanisms. |
| versions | data/traits/physiology/catalase_activity.yaml; Cited yeast protein example and retrieval date | supports | The October example in the catalase activity record gives P06115 entry 215 and sequence 3. The December protein snapshot has entry 216 and sequence 3. |
| go | Gene Ontology; GO:0004096, GO:0042744 and GO:0042542 | supports | The graph distinguishes enzyme activity, peroxide breakdown and the biological response to peroxide. |
| render | pages/traits/physiology/oxidative_stress_response.html; Rendered graph data, source text and discussions | supports | The page includes the five new edges, the separate reference sequence, the corrected source attribution and two unresolved questions. |

## Limits And Additional Notes

- The literature evidence comes from abstracts. The yeast strain, statistical details, article figures and the spelling in the published text remain unchecked.
- The protein entry identifies a reference sequence. Its catalytic equation uses a rule and the process annotations use inference from ancestry. These are distinct from the yeast activity measurements.
- The comparison did not establish a mechanism for the medium dependence.
- The existing bacterial graph is unchanged. Its sources were outside the yeast assessment.
- The author reviewed the local evidence. The conditional yeast comparison adds no direct evidence for the bacterial branch. The local product validator skipped 122 entries. The two optional priority failures reproduce on the preceding revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T023008Z-yeast-catalase-t-and-peroxide-response
kind: record
repository: CultureBotAI/TraitMech
title: Catalase T and the conditional peroxide response of budding yeast
started_at: '2026-12-28T02:19:47Z'
finished_at: '2026-12-28T02:30:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source abstracts, the domain entry,
    the protein record and the generated graph evidence against the local change.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The yeast comparison links catalase T activity to peroxide defense in one
  of two media. The corrected reaction excerpt matches the NCBI domain description.
  The experimental strain and the reason for the difference in activity remain unresolved.
scope:
  description: Check the attribution of the reaction excerpt, the yeast example, the
    five new edges and the conditions on the interpretation.
  selection: The earlier record attributed a catalase passage to a review abstract.
    Archived sources allow a direct check and distinguish catalase chemistry from
    the cellular response.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000079
  exclusions:
  - target: Bacterial graph and strain-level yeast conclusions
    reason: The bacterial evidence was preserved. The available yeast abstract gives
      no strain designation.
source:
  git_revision: 75e5626f8a2901711d474ec92c4747fb5b6350d5
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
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
  - path: README.md
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: 91808b71057070b6ad715f2654ab0b4076e5a5b5b87eb0f4fab22f3be47992af
    role: context
  - path: app/dashboard/priority.json
    sha256: 5c297d2766d073e7147ac0fa326b2abecaa4f9d6aa667c016ce960697955bef8
    role: context
  - path: app/discussions/data.js
    sha256: 363b7058df5766026817194a9d90ecc1fa692be48b43961c8192eab293df7f13
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: dashboard/index.html
    sha256: 38d91baf07539b650a7cdfd7a5fc0c5a5b81abb7a4ee5a84f51046dad1eca88e
    role: context
  - path: data/traits/other/catalase_negative.yaml
    sha256: f212950be7fc8d46fc446211685ebeea68d2c08033fc8d3c36cd0f48f814f08f
    role: context
  - path: data/traits/other/catalase_test.yaml
    sha256: 02e962b7d2cf855b704f97a47650032980411de72f1669fb3a450c1e192e42b6
    role: context
  - path: data/traits/physiology/acquired_stress_resistance_memory.yaml
    sha256: 5ac3f991ba1236e02246e9d6971b645a1fc23707b9840fecfa98d81508ba6062
    role: context
  - path: data/traits/physiology/catalase_activity.yaml
    sha256: 8068ad3a503dce98468f8135767201d5a5ec1b0a07c4c5abb3e972c14340ca08
    role: context
  - path: data/traits/physiology/oxidative_stress_response.yaml
    sha256: 4c7827f8635013f9b326ce875e4d3ea27de6365f78bd482adbf185eb83258909
    role: target
  - path: data/traits/physiology/stress_response.yaml
    sha256: 97999a257a451a01ecf25399c4795112ee99117aab6310abb023ededaf4bb419
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/oxidative_stress_response/2026-09-04T064000Z-codex-dcb23b.yaml
    sha256: 16c312454060c316af7213b4aab048c319488bf2990f2f7ff5f5a0ca3a9bf98a
    role: context
  - path: history/records/oxidative_stress_response/2026-12-28T022206Z-codex-62b546.yaml
    sha256: 80497ecfe5668d379462d474fcdd9fea8c2b5ccfc8733fbf1b93b01c8af4916a
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 5aceacec5dcceb272df6de6e0f5f0deaea7ab914dcf52f1ed0ebd21445831593
    role: context
  - path: pages/category/ecology.html
    sha256: 141c6866beb7712527ce29db97050b9aa9953376063c66aac68674dceac16322
    role: context
  - path: pages/category/environment.html
    sha256: 460c9075b65be72467d9124796b7f029c374ca026af4d6600d068297bfbf8006
    role: context
  - path: pages/category/genomics.html
    sha256: df1e88a02eb69442a0f73ba082915500036a758352dbee735ea94e234cbec398
    role: context
  - path: pages/category/metabolism.html
    sha256: e7129c12bc3610a9c1f2bafb3db9e2c5fa0cf2004dcb7b995c96e45b183f335b
    role: context
  - path: pages/category/morphology.html
    sha256: adf68c95342d6c9735de48fd9c45d4182cefb8adb25ec43f24fb9a36587a78f4
    role: context
  - path: pages/category/observation.html
    sha256: 5ad8993e45fe8d04c0ad275ce9ca898ef463e848ba4c8d2b546a374582b86969
    role: context
  - path: pages/category/other.html
    sha256: bbd630cb84841411c0769e7061781d6269ee0618429b787f54de3edf8f63ff58
    role: context
  - path: pages/category/physiology.html
    sha256: e8552dfe0e3e146a0219db30c0bc1ccca8ea97c71dcb521ea80f9a3d4c8d9360
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 9459fc97c6b1e4dd3f73374c63eed8a467678fafae2e31f47f08e4d931a03736
    role: context
  - path: pages/category/upper.html
    sha256: 11186667efd0b7855bb8728468cae971c5ef86ae2f26f93d0b7939e0297dc797
    role: context
  - path: pages/data/traits.json
    sha256: 18cd67dab848910578305d728e08c1b16f18990bc6c0153fea2457604bfdef76
    role: context
  - path: pages/graph.html
    sha256: 188b5b914e893024d4a5d18b72cfab8a3b7c7a81422e202cc7a37cb3408c43ea
    role: context
  - path: pages/index.html
    sha256: c5ff0b1e9cbbaf8d28bf700a312a112849ac84b8d13c0e4a584389037456cb16
    role: context
  - path: pages/map.html
    sha256: f3b6325705d3f3a08aec99d9cccb1532bc45ac0f30a4c6bcf5f311479a7edab5
    role: context
  - path: pages/sequence-map.html
    sha256: 7b720cb4551affb77dc1ceefd30a95d7cf43878b1f1c2cfca8ac13e1d65ea537
    role: context
  - path: pages/traits/physiology/catalase_activity.html
    sha256: 5a193d8fd4a1c8e040273259c2fdaacbc258a18924fd549dce9f796193051b7d
    role: context
  - path: pages/traits/physiology/oxidative_stress_response.html
    sha256: 81033bf803748ea70c8a752a6a7ebfe38e25a035abc01ad94696e9039f0d1349
    role: context
  - path: pages/umap.html
    sha256: 0e75458bc0ca7a7c708dbc6e063f0ecf7473ddc3586da443993d8ecd167b4a83
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8bbe8688bb396fcb86935eb22ae6b6db9e7ad5691b01828e5a01e465af95087b
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0bf54124c64f34c193e2fab9302f82adfd38377b5b07d2e18bd607ff4b0f75ab
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: bb9a9c99888466aaf4a31ce8014ba59f19e3a192a33a610766e2608083760cd6
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f089fdcf60a2c7e8550e80069a55664f549e6d38b6d441e257a2bc497c58052d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c04498001b4822510305d123dc57008c7980e4ca32d938b3d3634e56592d0cfd
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/acquired_stress_resistance_memory-causal-research-2026-12-13.md
    sha256: 2b6fa4b2ecf127eefdff4a5863c69b134cdf42a31fbe46e853d76e4f854ff4a1
    role: context
  - path: research/acquired_stress_resistance_memory-causal-sources-2026-12-13.json
    sha256: 253db112736cadf063d712d200aa22999e0c4696d4015d1cd3056d5d9a4ba55b
    role: context
  - path: research/catalase_activity-causal-research-2026-12-20.md
    sha256: d249c41990f4c3eb9a646e2401f1feddbf797e6621f68e987713574e9f7f8216
    role: context
  - path: research/catalase_activity-causal-sources-2026-12-20.json
    sha256: 440da1c8e7869def23706831a26097e66306bbe88defe1b3fdb036690381870f
    role: context
  - path: research/oxidative_stress_response-ctt1-research-2026-12-28.md
    sha256: a58940ec2bb04ac9ef342ebdf9e6bef837baaec1196c1654f2cf4cd55b54c9d7
    role: context
  - path: research/oxidative_stress_response-ctt1-sources-2026-12-28.json
    sha256: 8cd970d8f25110fef7aeb93da50ff8c7cd607a6bdd38ad1b043c50e07defec9b
    role: context
  - path: research/stress_response-yeast-research-2026-12-28.md
    sha256: 72b281399df6f23b178193276aac2995373cde45ae083cc5f43b7eb98103ccfd
    role: context
  - path: research/stress_response-yeast-sources-2026-12-28.json
    sha256: f1f3c95124dcdefda414af5ae35f38747bc3eec743003a202860d6a994e1640b
    role: context
  - path: research/traits/physiology/oxidative_stress_response-deep-research-falcon.md
    sha256: db2484fede3c7fb2440df1b5e2d64a2f628814b3e1c9462d7c4711fcff6b9886
    role: context
  - path: reviews/structured/20261213T211520Z-stress-resistance-memory-ctt1-persistence/review.md
    sha256: a1d2d7d4318efbdcba42b97a0f72633934ccb6a007f300518752eb69fca90a69
    role: context
  - path: reviews/structured/20261213T211520Z-stress-resistance-memory-ctt1-persistence/review.yaml
    sha256: 697eca06c0e5668a4114e65bd5b8c4b798b100bd19a5a8f652c83689bc9144b6
    role: context
  - path: reviews/structured/20261226T065156Z-catalase-reaction-and-cofactor/review.md
    sha256: 74fec4b99e942124745f1a26339c1edc1695cfa7fc216b3c89800314670f43f3
    role: context
  - path: reviews/structured/20261226T065156Z-catalase-reaction-and-cofactor/review.yaml
    sha256: f12d18212eadfa2a56666c93e265993c842b0e0b7e5925c315eafd95bab31600
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
    role: context
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  target_id: traitmech:000079
  path: data/traits/physiology/oxidative_stress_response.yaml
  label: oxidative stress response
  ownership_note: Check the attribution of the catalase statement and the evidence
    connecting yeast Ctt1 activity to a cellular response to peroxide. Keep enzyme
    function distinct from the phenotype.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reported zero findings across 657 uses. Comparing
    all three uses of P06115 with entry 216 separately found one earlier reference
    to entry 215. All three have sequence version 3.
  target_ids:
  - traitmech:000079
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about the activity comparison
    and gene name.
  target_ids:
  - traitmech:000079
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000079
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000079
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000079
  command: just validate data/traits/physiology/oxidative_stress_response.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000079
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000079
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000079
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000079
  command: just validate-strict data/traits/physiology/oxidative_stress_response.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 989 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000079
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000079
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed graph, coverage, predicate, discussion and excerpt
    checks. Validation rejected the deletion of a subject, predicate or evidence reference
    and the use of an invalid scope.
  target_ids:
  - traitmech:000079
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 11 excerpts matched six passages. The old wording matched the domain
    description. The abstract of the review contains a different statement about regulation.
  target_ids:
  - traitmech:000079
  command: Reparse the five abstracts and the NCBI domain description and check the
    sequence entry
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains twelve nodes, ten edges, three organism examples
    and two protein examples. The check covered the HTML, embedded graph data and
    evidence text. It did not exercise browser interactions.
  target_ids:
  - traitmech:000079
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 989 examples resolved. The 88 existing label differences elsewhere
    are unchanged. The new example uses the species label for budding yeast. The S288c
    protein example has a separate taxon.
  target_ids:
  - traitmech:000079
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000079
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 130 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000079
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000079
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the oxidative stress response row changed, moving from DEEPEN_CAUSAL_GRAPH
    to CURATE_ROOT. Both revisions yield the same 20 pH and salinity recommendations
    and both fail the same assertions.
  target_ids:
  - traitmech:000079
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/oxidative_stress_response.yaml
  locator: Evidence, examples, two graphs and questions
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The record keeps the five bacterial edges and adds five edges describing
    the conditional contribution of yeast catalase T.
  snapshot_sha256: 4c7827f8635013f9b326ce875e4d3ea27de6365f78bd482adbf185eb83258909
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261226T065156Z-catalase-reaction-and-cofactor/review.yaml
  locator: Catalase chemistry and yeast comparison
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The earlier enzyme review identified the NCBI domain description as the
    source of the reaction wording. This record addresses the cellular response to
    an oxidant.
  snapshot_sha256: f12d18212eadfa2a56666c93e265993c842b0e0b7e5925c315eafd95bab31600
- evidence_id: background
  kind: record_content
  reference: research/traits/physiology/oxidative_stress_response-deep-research-falcon.md
  locator: Provider report on oxidative stress
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The earlier report supplies leads about antioxidant defenses. No new quotation
    was copied from its summary.
  snapshot_sha256: db2484fede3c7fb2440df1b5e2d64a2f628814b3e1c9462d7c4711fcff6b9886
- evidence_id: comparison
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24563848&retmode=xml
  locator: PubMed abstract, PMID 24563848, activity and viability comparisons
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The observed contribution of catalase T to peroxide defense varies with
    medium. The abstract compares the two single mutants with the parent and distinguishes
    activity from earlier protein abundance observations.
  snapshot_sha256: ff908ec241e7b374e0510ddf4619d1f77addfbf169be12002647dd73807cca18
- evidence_id: sequence
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3536508&retmode=xml
  locator: PubMed abstract, PMID 3536508, gene product
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: Hartig and Ruis identify the structural gene CTT1 and deduce a protein
    of 562 amino acids.
  snapshot_sha256: a38c3e37da9f31bf7dc1de2bcf4c0e4c68e1238180ac4039aed68f5ff49f22be
- evidence_id: forms
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=795666&retmode=xml
  locator: PubMed abstract, PMID 795666, biosynthesis of yeast catalases
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The authors distinguish catalase A and catalase T during oxygen adaptation.
    Their synthesis comparison does not measure peroxide sensitivity.
  snapshot_sha256: 147b8b0ca9480be81e702252d9d76293aa7aaf293caf6c87ae19825f508a439d
- evidence_id: chemistry
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19653683&retmode=xml
  locator: PubMed abstract, PMID 19653683, opening equation
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The reaction consumes two hydrogen peroxide molecules and yields two water
    molecules and one molecule of oxygen. The study models catalases from other organisms.
  snapshot_sha256: f06a64af5379a28fb1abb36f7da2963cbc864ca9c1c3e5b87953552af5b2de75
- evidence_id: domain
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/Structure/cdd/smart01060
  locator: NCBI Conserved Domain Database, smart01060, catalase description
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The complete earlier excerpt occurs in the archived description. This is
    a general statement about catalase chemistry.
  snapshot_sha256: 4b03d888c27983c1a73d425d6df2e8f637f9be060a852f302a5b718ecc52f7a6
- evidence_id: entry
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P06115.json
  locator: UniProtKB P06115, entry 216, sequence 3
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The S288c protein entry lists CTT1 and YGR088W, cites the sequence paper
    and annotates a net reaction by a sequence rule. The activity annotation has a
    direct assay code. The process annotations use inference from ancestry.
  snapshot_sha256: 910b5e6ba61e22dca0d3d0302bb62d65668d2214d7478891502f5c5d0ff7000c
- evidence_id: family
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018028/
  locator: InterPro IPR018028
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: This family spans monofunctional heme catalases. It cannot distinguish
    the specific yeast protein.
  snapshot_sha256: cadcbdc06f02ca70cb38240df907e2b138d9c8ac9c4002cb20b0423b22a615ec
- evidence_id: regulation
  kind: record_content
  reference: research/oxidative_stress_response-ctt1-sources-2026-12-28.json
  locator: Comparison of the archived review abstract, PMID 14745498, with smart01060
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The earlier wording is absent from the checked review abstract. The new
    excerpt concerns the variety of mechanisms regulating catalase expression.
  snapshot_sha256: 8cd970d8f25110fef7aeb93da50ff8c7cd607a6bdd38ad1b043c50e07defec9b
- evidence_id: review-abstract
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14745498&retmode=xml
  locator: PubMed record for Chelikani et al., abstract, final sentence
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The abstract discusses control of microbial catalase expression and variation
    in regulatory mechanisms.
  snapshot_sha256: 26e15db24bc3b8d37dad3f2eab8c73deca7430bf91a2692b28a38bd53ae0d5c1
- evidence_id: versions
  kind: record_content
  reference: data/traits/physiology/catalase_activity.yaml
  locator: Cited yeast protein example and retrieval date
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The October example in the catalase activity record gives P06115 entry
    215 and sequence 3. The December protein snapshot has entry 216 and sequence 3.
  snapshot_sha256: 8068ad3a503dce98468f8135767201d5a5ec1b0a07c4c5abb3e972c14340ca08
- evidence_id: go
  kind: database
  reference: Gene Ontology
  locator: GO:0004096, GO:0042744 and GO:0042542
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The graph distinguishes enzyme activity, peroxide breakdown and the biological
    response to peroxide.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: render
  kind: record_content
  reference: pages/traits/physiology/oxidative_stress_response.html
  locator: Rendered graph data, source text and discussions
  accessed_at: '2026-12-28T02:30:08Z'
  support: supports
  summary: The page includes the five new edges, the separate reference sequence,
    the corrected source attribution and two unresolved questions.
  snapshot_sha256: 81033bf803748ea70c8a752a6a7ebfe38e25a035abc01ad94696e9039f0d1349
assessments:
- assessment_id: identity
  area: identity
  topic: What does this record describe?
  outcome: supported
  summary: A cellular defense against oxidants can include peroxide removal. A positive
    enzyme test by itself would leave the cellular response untested. The new example
    includes both enzyme activity and cell viability.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - record
  - comparison
  - previous
- assessment_id: attribution
  area: evidence
  topic: Which source contains the earlier wording?
  outcome: supported
  summary: The NCBI domain description contains the exact reaction passage. The archived
    review abstract discusses regulation in its final sentence. The comparison does
    not address the full text of that review.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - domain
  - regulation
  - review-abstract
- assessment_id: induction
  area: graph
  topic: What changed in the yeast comparison?
  outcome: supported
  summary: The first edge records an increase in activity attributable to Ctt1 in
    the nutrient-rich medium. The abstract reports suppression in buffer. It does
    not resolve the contribution of enzyme abundance to that change.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - record
  - comparison
  - forms
- assessment_id: gene
  area: grounding
  topic: Which protein carries the activity?
  outcome: supported
  summary: The second edge assigns the activity to catalase T. The sequence paper
    and the reviewed entry agree on CTT1 and the product length. The sequence citation
    does not supply independent replication of the activity comparison.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - sequence
  - entry
  - family
  - comparison
- assessment_id: mechanism
  area: graph
  topic: Which steps connect the reaction to the defense?
  outcome: supported
  summary: Edges 3 and 4 connect catalase activity to peroxide breakdown and the response
    to peroxide. The net equation supplies chemical context. The yeast comparison
    supports a protective contribution without measuring intracellular turnover.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - chemistry
  - entry
  - comparison
  - go
- assessment_id: scope
  area: graph
  topic: Is the protective effect unconditional?
  outcome: supported
  summary: The last edge describes one example of oxidative stress defense. The yeast
    groups differed in sensitivity in the nutrient-rich medium and showed comparable
    sensitivity in buffer. Neither observation establishes the relative contributions
    of all cellular defenses.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - comparison
  - record
- assessment_id: provenance
  area: provenance
  topic: Do the two archived entry versions indicate a change of protein sequence?
  outcome: supported
  summary: A comparison to the December snapshot detected entry version 215 in the
    earlier activity record. The dated records agree on sequence version 3. The incremental
    audit preserved the older clean row and checked the new row against entry 216.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - versions
  - entry
  - record
- assessment_id: strain
  area: grounding
  topic: Which yeast strain and spelling were used in the experiment?
  outcome: concern
  summary: The abstract uses both CCT1 and ctt1. The sequence evidence resolves the
    structural gene name. It cannot identify the experimental strain or determine
    where the spelling discrepancy arose. The organism example therefore remains at
    species level.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - comparison
  - sequence
  - entry
- assessment_id: display
  area: evidence
  topic: Are the two mechanisms kept separate?
  outcome: supported
  summary: The earlier bacterial graph matches the parent revision. Its edge sources
    were outside this check. The page shows the conditional yeast response in its
    own graph.
  target_ids:
  - traitmech:000079
  evidence_ids:
  - record
  - render
  - background
findings:
- finding_id: strain
  issue_key: oxidative-response-yeast-strain-and-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The peroxide comparison does not identify the experimental strain in the
    checked abstract
  description: The abstract supports the species and compares both catalases. It leaves
    the strain, protein abundance in each group and the cause of the medium dependence
    unresolved. The reference entry alone cannot resolve those gaps.
  target_ids:
  - traitmech:000079
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#catalase-t-gene-name-and-strain
  evidence_ids:
  - record
  - comparison
  - sequence
  - entry
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/oxidative_stress_response.yaml
    role: authoritative trait record
actions:
- action_id: resolve-stock-and-readouts
  description: Check the original article for strain designations, the gene spelling
    and the relationship between measurements of activity, abundance and viability.
  finding_ids:
  - strain
  target_ids:
  - traitmech:000079
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/oxidative_stress_response.yaml
    role: authoritative trait record
  acceptance_checks:
  - Require a direct stock identification before attaching the S288c reference strain
    to the phenotype.
  - Keep the abundance estimate separate unless the source reports it for the same
    comparisons.
  - Verify the earlier bacterial graph separately against its own sources.
links:
- research/oxidative_stress_response-ctt1-sources-2026-12-28.json
- research/oxidative_stress_response-ctt1-research-2026-12-28.md
- history/records/oxidative_stress_response/2026-12-28T022206Z-codex-62b546.yaml
- data/traits/physiology/catalase_activity.yaml
- research/catalase_activity-causal-sources-2026-12-20.json
- research/traits/physiology/oxidative_stress_response-deep-research-falcon.md
- reviews/structured/20261226T065156Z-catalase-reaction-and-cofactor/review.yaml
- research/catalase_activity-causal-research-2026-12-20.md
- research/acquired_stress_resistance_memory-causal-sources-2026-12-13.json
limitations:
- The literature evidence comes from abstracts. The yeast strain, statistical details,
  article figures and the spelling in the published text remain unchecked.
- The protein entry identifies a reference sequence. Its catalytic equation uses a
  rule and the process annotations use inference from ancestry. These are distinct
  from the yeast activity measurements.
- The comparison did not establish a mechanism for the medium dependence.
- The existing bacterial graph is unchanged. Its sources were outside the yeast assessment.
- The author reviewed the local evidence. The conditional yeast comparison adds no
  direct evidence for the bacterial branch. The local product validator skipped 122
  entries. The two optional priority failures reproduce on the preceding revision.
tags:
- microbiology
- yeast
- catalase
- oxidative-stress
```
