# What do yeast pedigrees and mixed algal populations reveal about switching?

- Review: 20261226T154053Z-lineage-switching-and-population-composition
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T15:33:35Z
- Finished UTC: 2026-12-26T15:40:53Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast pedigrees support transitions in both directions. Their molecular cause remains open. Two green algal forms reappeared after transfer, but the resulting proportions do not establish cue independence. A second strain illustrates a distinct red stage after stress.

## Scope And Provenance

Review the evidence behind the open mechanism question in one record, covering two earlier findings.

Selection: The yeast and algal reviews left related questions about the interpretation of state frequencies. The article methods distinguish inferred transitions, growth comparisons and later stress responses.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ce714668047f658acaf1e646d7efadac6fa51a6d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000708 | data/traits/physiology/diversifying_bet_hedging.yaml | maintained | diversifying bet hedging |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000708 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000708 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000708 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000708 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000708 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000708 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000708 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000708 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000708 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000708 | The dashboard reflects the new curation timestamp and 948 records with graphs. |
| focused tests | passed | True | traitmech:000708 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000708 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000708 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000708 | The structural canonical example audit passed with live resolution disabled. This record has no canonical example. |
| discussion and provenance tests | passed | True | traitmech:000708 | All 45 additional tests passed for discussion anchors and data, curation events and offline snippet verification. |
| candidate | passed | True | traitmech:000708 | Seven excerpts matched the article text and the PDF legend. The record passed the guarded round trip and the checks for graphs, predicates, examples, evidence and discussion anchors. |
| source check | passed | True | traitmech:000708 | Checked the relevant passages of four articles, the identity of the TSL1 entry and Figure 2 of the independent algal study. The existing bacterial example was outside this check. |
| product comparison | passed | True | traitmech:000708 | Checked the rendered notes, discussion and citations, as well as the two unchanged citations and unchanged graph priority. |
| qc | passed | True | traitmech:000708 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000708 | The 106 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the trait require?

identity: supported. Targets: traitmech:000708.

A clonal lineage reversibly changes state independently of the prevailing environment, and the states differ in performance across environments. Optimization of the mixture is a separate claim.

### What was inferred in the yeast families?

evidence: supported. Targets: traitmech:000708.

The authors reconstructed earlier states from the responses of related cells to glucose withdrawal. They counted a minimum set of transitions. The ratio in bulk cultures requires a steady state assumption. Growth of each microcolony was estimated from area.

### Can a protective protein stand in for the switch?

graph: concern. Targets: traitmech:000708.

P38427 identifies yeast Tsl1. Levy et al. support a contribution to survival after acute heat stress. Li et al. distinguish the frequency of slower growth from variation in Tsl1 abundance. These endpoints leave the cause of switching between the states inferred by Bagamery et al. unresolved.

### Do the fractions measure interconversion?

evidence: supported. Targets: traitmech:000708.

Figure 5b gives the mixture on day ten in fresh medium. The growth comparison used medium from older cultures. A change in relative growth can affect the proportions even at a fixed rate of switching. The diagram in Figure 5c cannot resolve individual cell histories.

### Can a red cell count as a non-mobile green cell?

scope: supported. Targets: traitmech:000708.

The G1002 micrographs show the green vegetative and red stress stages. In FACHB-712 the pertinent comparison is between two green forms. The separate study does not supply the missing lineage observations.

### What remains open in the algal study?

graph: concern. Targets: traitmech:000708.

The return of mixed populations after transfer does not identify a cue-independent process driving reversible changes in a single lineage. The red stage is downstream of exposure to stress.

## Findings

### switch: A cause of the transitions inferred from yeast pedigrees remains open

major / open / confirmed; issue key: yeast-lineage-state-transition.

The glucose study supports reversible changes before withdrawal. The transporter signal classifies the later response. The heat survival and growth studies address different outcomes and leave the cause of the earlier switches unresolved.

### algal-switch: The algal population fractions leave the role of transfer unresolved

major / open / confirmed; issue key: diversifying-bet-hedging-haematococcus-switching-evidence.

The return of mixed populations in fresh medium does not show which individual cells switched independently of cues. The separate images of red aplanospores concern another strain and a later stress response.

## Recommended Actions And Acceptance Checks

### test-interpretation

Assess evidence that a molecular process changes the probability of switching within the yeast lineage whose state changes were inferred.

- Separate the inferred birth state from the measured response after glucose withdrawal.
- Distinguish a transition from a change in survival or growth. Verify causal function, protein identity and organism in the same system.

### separate-trajectory-from-composition

Assess evidence for reversible changes between the two green phenotypes in a single algal lineage independently of transfer.

- Separate both green forms from red aplanospores and resolve the collection strain and its taxon.
- Distinguish the role of transfer and subsequent growth from changes of state. Verify a direct causal role in the same lineage before assigning any protein.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| lineage | doi:10.1016/j.cub.2020.08.092; https://pmc-oa-opendata.s3.amazonaws.com/PMC7726042.1/PMC7726042.1.xml — Results on switching and microcolony growth, Figure 5G description, discussion of switching, and Methods on classification and pedigrees. | supports | Bagamery et al. estimated rates in both directions from pedigrees by minimizing the number of transitions consistent with the later responses. The separate bulk estimate uses a steady state assumption. A growth cost was inferred from the area occupied by families of cells. |
| levy | doi:10.1371/journal.pbio.1001325; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3348152/fullTextXML — Abstract, Box 1 and Results on acute heat survival, Figure 3D description. | supports | The operational definition requires reversible interconversion independent of the prevailing environment. Evidence for a contribution of Tsl1 to heat survival does not identify the cause of that interconversion. |
| li | doi:10.1371/journal.pgen.1007744; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6241136/fullTextXML — Discussion following Figure 10 on the relation between growth rate, Tsl1 and tolerance. | supports | The contribution of Msn4 to the frequency of slow growth can be distinguished from variation in Tsl1. Cell frequencies do not specify transition probabilities. |
| tsl | source:uniprot:p38427-json; https://rest.uniprot.org/uniprotkb/P38427.json — Reviewed UniProtKB entry, accession, gene name and organism. | supports | P38427 is a reference TSL1 entry for taxon 559292. Its identity alone supplies no evidence of a transition in the lineages observed by Bagamery et al. |
| tang | doi:10.1038/s41467-024-46297-6; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10920660/fullTextXML — Abstract, green stage in Figures 1 and 5, Results on growth comparisons and renewed diversification, and Methods on culture identity and growth. | supports | The growth comparison used medium from day ten. The two starting populations in Figure 5 were followed in fresh medium. Both gave mixtures. Neither endpoint reconstructs the individual histories that produced the mixture. |
| phase | doi:10.3390/pr14081230; https://mdpi-res.com/d_attachment/processes/processes-14-01230/article_deploy/processes-14-01230.pdf — Page 1, title and DOI. Page 4, section 2.1 and Figure 2, panels a and b and legend. | supports | Rudnicki et al. distinguish green vegetative cells from red aplanospores after stress in G1002. The panels do not track individual cells or compare two green subpopulations. |

## Limits And Additional Notes

- The four XML articles were checked at the specified passages. Figure references in those articles refer to prose or captions. The separate PDF comparison includes visual inspection of Figure 2. No supplementary files or raw data were newly assessed.
- The earlier bacterial example was retained without a new source check. Marker identity, strain taxonomy, measured advantages in separate settings and evolutionary optimization are distinct questions. No equivalent mechanism across systems is established.
- Only the phase comparison returned an exact local catalog entry. Historical registration states describe the acquisition receipts, with no inference about current publication. No external retrieval, registration or synchronization was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T154053Z-lineage-switching-and-population-composition
kind: record
repository: CultureBotAI/TraitMech
title: What do yeast pedigrees and mixed algal populations reveal about switching?
started_at: '2026-12-26T15:33:35Z'
finished_at: '2026-12-26T15:40:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the measurements with the proposed transitions
    and checked the article passages and the independent micrographs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Yeast pedigrees support transitions in both directions. Their molecular cause
  remains open. Two green algal forms reappeared after transfer, but the resulting
  proportions do not establish cue independence. A second strain illustrates a distinct
  red stage after stress.
scope:
  description: Review the evidence behind the open mechanism question in one record,
    covering two earlier findings.
  selection: The yeast and algal reviews left related questions about the interpretation
    of state frequencies. The article methods distinguish inferred transitions, growth
    comparisons and later stress responses.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000708
  exclusions:
  - target: Bacterial example and evolutionary optimization
    reason: The historical citation remains unchanged. The present comparison concerns
      yeast families and green algal populations.
  - target: Independent taxon resolution, raw data and supplements
    reason: Only the archived article passages, reference entry and the indicated
      PDF figure were checked. No new canonical example is proposed.
source:
  git_revision: ce714668047f658acaf1e646d7efadac6fa51a6d
  state: git_commit
  inputs:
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
    sha256: 78ad681428067c72d4ff2632404d96aae3235edfc25c22eb19aa2d1dbba38afb
    role: context
  - path: app/discussions/data.js
    sha256: 75da1a08512a51b82edca95f8f305b61d20fa3695010309b16d637bfed061b74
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
    sha256: 000457d7c3fd986221a3512f93aefede08427dd5f26e78408e9f64467f213888
    role: context
  - path: data/traits/physiology/diversifying_bet_hedging.yaml
    sha256: 31acce02db6828d075bae82ab0e85c610930f82380cba755034e10bf5fb73736
    role: target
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
  - path: history/records/diversifying_bet_hedging/2026-10-12T064244Z-codex-3115b4.yaml
    sha256: 9e01e88045a03cca375e9b289b6ec41683ba3c69eb60f8148e7610658ef610c3
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T070727Z-codex-919cc1.yaml
    sha256: 34a227177e9b78a6bf2ec6d4f5b8976f3e32679f7902caec47fb9b58be2ae16b
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T081113Z-codex-d6790f.yaml
    sha256: a9f70a34a8b280a8b3f435fc7614bffc6043e11e735c3bbcfdebdee4909972fd
    role: context
  - path: history/records/diversifying_bet_hedging/2026-12-26T153520Z-codex-062106.yaml
    sha256: 85bbe3f3507cea7e35dbaca835f3cb0fb56d3fad672fa25eec5814869ce383e4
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
    sha256: d0f2b6ce2d239e463668cf160fda995dcabfdc0b4caa01683968e2994a1547cc
    role: context
  - path: pages/category/ecology.html
    sha256: c10d6e28cd343101423b1972be914248621302d0be9b03b8329e12981d8df33d
    role: context
  - path: pages/category/environment.html
    sha256: 7d4ef7a471d63d99cb3c66e949531c7abd7d613e24395e889243a00885e658fb
    role: context
  - path: pages/category/genomics.html
    sha256: 8396783663173b24a3752bae67ddf363d31785aa91ea1386ef266596449ee305
    role: context
  - path: pages/category/metabolism.html
    sha256: 1fb380d545d3fbaab436b4b8e84ec4287859932e13a1e5ce638fcb494fde0e6e
    role: context
  - path: pages/category/morphology.html
    sha256: ae23807fa31292e3f217419e583e230da7ca1d488422bb33fb9c65a655ae1b04
    role: context
  - path: pages/category/observation.html
    sha256: d87df5c7235acde1bd53c3def829a5608697874583faa28f03aaae3f6ee1430f
    role: context
  - path: pages/category/other.html
    sha256: 3f9a73f4c5cb73d10e7e58409684421d1494de5068e8bc8695a98f187041c85d
    role: context
  - path: pages/category/physiology.html
    sha256: 0f4da6c5439bff5998a1975c09f075bea05d63c518f6f3126e93335ebae557fe
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2405e65fc8fecffa0545fd07524ba887b4a744d31b7cf83cd54b50ec13e39ae4
    role: context
  - path: pages/category/upper.html
    sha256: 1a4605ddd21bb98e767c2302f1ee05f7cd3e098789f726781dddd0ef7eca9e9a
    role: context
  - path: pages/data/traits.json
    sha256: a6346425301f865b975ac26bc61c4c4410a5f12b7af14403bbc97392fd10c553
    role: context
  - path: pages/graph.html
    sha256: 614e9a194040f5229fc153532982e67c8a48f8773026bcbad1db1e3c07642131
    role: context
  - path: pages/index.html
    sha256: 7399c7f08c4af372f30e113c2713209556ae3cba1ee8eae16de0c969fb41dfb4
    role: context
  - path: pages/map.html
    sha256: 953398c79094d43eb74c1633bbebcb41deff7859dc1ceef1fe8c972e383f00a3
    role: context
  - path: pages/sequence-map.html
    sha256: 20e65eb43eeb696b13bb3b46e2b778cf2c2594809eb1de43a201b8687ac17d2d
    role: context
  - path: pages/traits/physiology/diversifying_bet_hedging.html
    sha256: 31f19e97d1da2902eab98500a2509a56c906467611b4b3c89906ab7c8ad87228
    role: context
  - path: pages/umap.html
    sha256: f5e5a0ecc111dc2c493efd532a6717cee8eb343775b09aeea514686fc428fba4
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3a3f73ac2a15a7d7bc9b2ff41a60af0514b0fb39a2676507009ad1fb83e4c9e4
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b4daba818d829dc5e86f9f3281bfa13afeccdb7a2c812a1d55124d326c90b3e9
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/cue_triggered_environmental_anticipation-causal-sources-2026-12-16.json
    sha256: f1f4a8d29cbb343a0531a21b41964b5101071f9fa5938a398a8517d8144514f7
    role: context
  - path: research/diversifying_bet_hedging-lineage-research-2026-12-26.md
    sha256: 30fc4e2a886ac0f67baff7afece3094be36cb8a39face31a5736fbbb9c3298d6
    role: context
  - path: research/diversifying_bet_hedging-lineage-sources-2026-12-26.json
    sha256: 5f7931e48983ec38edc7be5c688622c7245a61779237397b5a57ba629e55f6ff
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.json
    sha256: 8301e262fb50ae56314cfc5dfa2bdd7590e29003a89e2c416168c38ad431e628
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.md
    sha256: 294fc9d73a74e00eb3ab376d8132f09cffd47ebd04fa93ded2917ca3fff67bc6
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.json
    sha256: fb5b6a103f556c48d3f241a78a2bcea75daaa5f33398e8db78830ee9c9c62f6b
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.md
    sha256: b71a529f6c8ff2ce82eac88aaf4fc66210bee1d78e4b67ab2c1132d9cfc85b8c
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.json
    sha256: 4b46c9d823dc3238b6d0c7fb0fe5039675f8533e471db102729a9d1a66b4678b
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.md
    sha256: b61228e63f19e739e58b2c784185335933682a9207e5de09dac909ebd9c88d64
    role: context
  - path: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.md
    sha256: a25c9553dc037cfe18d892c5e04e0555e014234251261d4757d7ef5982cd27f9
    role: context
  - path: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
    sha256: d33582408fb3e7ee184a2e0299d942df3d080889f1e116546e98697b4268069b
    role: context
  - path: reviews/structured/20261226T092634Z-yeast-lineage-states/review.md
    sha256: a9fc1a908864b5f9527672df97779f4f06fd31f737ae3de94231956160aeb838
    role: context
  - path: reviews/structured/20261226T092634Z-yeast-lineage-states/review.yaml
    sha256: e440974c96c27e09d185752e5a864d48c84831771927dcd831f32a567534cba9
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diversifying_bet_hedging_trait.py
    sha256: 0ae53bbd87b82b91329a9e3aa7c8905b7fd0ff33f38bce9967022317aa09e38b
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
  - path: scripts/correct_bet_hedging_independence.py
    sha256: ab85551b9b8862e16dec0be4664ab2459a93e3592ce446787b925eb2679c7daf
    role: context
  - path: scripts/qualify_bet_hedging_scope.py
    sha256: 7ea82b791934c2a950eafc0782750bbf298a16364c034229d24c75cc768c06d0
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
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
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
  path: data/traits/physiology/diversifying_bet_hedging.yaml
  target_id: traitmech:000708
  label: diversifying bet hedging
  ownership_note: Authorized microbial graph research. Require reversible pre-existing
    state interconversion and performance trade-offs; distinguish capsule switching,
    artificial selection and modeled fitness.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000708
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000708
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 948 records with
    graphs.
  target_ids:
  - traitmech:000708
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000708
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000708
  command: just validate-strict data/traits/physiology/diversifying_bet_hedging.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    This record has no canonical example.
  target_ids:
  - traitmech:000708
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events and offline snippet verification.
  target_ids:
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Seven excerpts matched the article text and the PDF legend. The record
    passed the guarded round trip and the checks for graphs, predicates, examples,
    evidence and discussion anchors.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/lineage-composition-m5-v1686/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the relevant passages of four articles, the identity of the TSL1
    entry and Figure 2 of the independent algal study. The existing bacterial example
    was outside this check.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/lineage-composition-m5-v1686/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered notes, discussion and citations, as well as the two
    unchanged citations and unchanged graph priority.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/lineage-composition-m5-v1686/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000708
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 106 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/lineage-composition-m5-v1686/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: lineage
  kind: primary_source
  reference: doi:10.1016/j.cub.2020.08.092
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7726042.1/PMC7726042.1.xml
    — Results on switching and microcolony growth, Figure 5G description, discussion
    of switching, and Methods on classification and pedigrees.
  accessed_at: '2026-12-26T15:35:18Z'
  support: supports
  summary: Bagamery et al. estimated rates in both directions from pedigrees by minimizing
    the number of transitions consistent with the later responses. The separate bulk
    estimate uses a steady state assumption. A growth cost was inferred from the area
    occupied by families of cells.
  snapshot_sha256: a1d3ce6fc3d3340ad530129365451cfb69f75e4b0d6a1dde323df617f664c82d
- evidence_id: levy
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001325
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3348152/fullTextXML
    — Abstract, Box 1 and Results on acute heat survival, Figure 3D description.
  accessed_at: '2026-12-26T15:35:18Z'
  support: supports
  summary: The operational definition requires reversible interconversion independent
    of the prevailing environment. Evidence for a contribution of Tsl1 to heat survival
    does not identify the cause of that interconversion.
  snapshot_sha256: e26ebff8d5acf8fb8990aed8becce6c95b7487b62e2cc85a8e8095b9e7e792af
- evidence_id: li
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1007744
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6241136/fullTextXML
    — Discussion following Figure 10 on the relation between growth rate, Tsl1 and
    tolerance.
  accessed_at: '2026-12-26T15:35:18Z'
  support: supports
  summary: The contribution of Msn4 to the frequency of slow growth can be distinguished
    from variation in Tsl1. Cell frequencies do not specify transition probabilities.
  snapshot_sha256: baa4dc67d46607addb19c577fd6b32c4f679644855c70df222edb78755503ba5
- evidence_id: tsl
  kind: database
  reference: source:uniprot:p38427-json
  locator: https://rest.uniprot.org/uniprotkb/P38427.json — Reviewed UniProtKB entry,
    accession, gene name and organism.
  accessed_at: '2026-12-26T15:35:18Z'
  support: supports
  summary: P38427 is a reference TSL1 entry for taxon 559292. Its identity alone supplies
    no evidence of a transition in the lineages observed by Bagamery et al.
  snapshot_sha256: 779a10c03cf192804c1090625c1c6e133773c57f548e1793238f27f76a671996
- evidence_id: tang
  kind: primary_source
  reference: doi:10.1038/s41467-024-46297-6
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10920660/fullTextXML
    — Abstract, green stage in Figures 1 and 5, Results on growth comparisons and
    renewed diversification, and Methods on culture identity and growth.
  accessed_at: '2026-12-26T15:35:18Z'
  support: supports
  summary: The growth comparison used medium from day ten. The two starting populations
    in Figure 5 were followed in fresh medium. Both gave mixtures. Neither endpoint
    reconstructs the individual histories that produced the mixture.
  snapshot_sha256: d292fb2bebaa9335ff5589b2ac5301ae40049abc637350c12edd1b953b1e9bbd
- evidence_id: phase
  kind: primary_source
  reference: doi:10.3390/pr14081230
  locator: https://mdpi-res.com/d_attachment/processes/processes-14-01230/article_deploy/processes-14-01230.pdf
    — Page 1, title and DOI. Page 4, section 2.1 and Figure 2, panels a and b and
    legend.
  accessed_at: '2026-12-26T15:35:18Z'
  support: supports
  summary: Rudnicki et al. distinguish green vegetative cells from red aplanospores
    after stress in G1002. The panels do not track individual cells or compare two
    green subpopulations.
  snapshot_sha256: deb26f735f83751baecc66e2a5e817543f8a66d5eb7dd3722497f81758826558
assessments:
- assessment_id: lineage
  area: identity
  topic: What does the trait require?
  outcome: supported
  summary: A clonal lineage reversibly changes state independently of the prevailing
    environment, and the states differ in performance across environments. Optimization
    of the mixture is a separate claim.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - levy
  - lineage
- assessment_id: pedigree
  area: evidence
  topic: What was inferred in the yeast families?
  outcome: supported
  summary: The authors reconstructed earlier states from the responses of related
    cells to glucose withdrawal. They counted a minimum set of transitions. The ratio
    in bulk cultures requires a steady state assumption. Growth of each microcolony
    was estimated from area.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - lineage
- assessment_id: protection
  area: graph
  topic: Can a protective protein stand in for the switch?
  outcome: concern
  summary: P38427 identifies yeast Tsl1. Levy et al. support a contribution to survival
    after acute heat stress. Li et al. distinguish the frequency of slower growth
    from variation in Tsl1 abundance. These endpoints leave the cause of switching
    between the states inferred by Bagamery et al. unresolved.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - tsl
  - levy
  - li
  - lineage
- assessment_id: population
  area: evidence
  topic: Do the fractions measure interconversion?
  outcome: supported
  summary: Figure 5b gives the mixture on day ten in fresh medium. The growth comparison
    used medium from older cultures. A change in relative growth can affect the proportions
    even at a fixed rate of switching. The diagram in Figure 5c cannot resolve individual
    cell histories.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - tang
- assessment_id: stage
  area: scope
  topic: Can a red cell count as a non-mobile green cell?
  outcome: supported
  summary: The G1002 micrographs show the green vegetative and red stress stages.
    In FACHB-712 the pertinent comparison is between two green forms. The separate
    study does not supply the missing lineage observations.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - phase
  - tang
- assessment_id: driver
  area: graph
  topic: What remains open in the algal study?
  outcome: concern
  summary: The return of mixed populations after transfer does not identify a cue-independent
    process driving reversible changes in a single lineage. The red stage is downstream
    of exposure to stress.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - tang
  - phase
findings:
- finding_id: switch
  issue_key: yeast-lineage-state-transition
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: A cause of the transitions inferred from yeast pedigrees remains open
  description: The glucose study supports reversible changes before withdrawal. The
    transporter signal classifies the later response. The heat survival and growth
    studies address different outcomes and leave the cause of the earlier switches
    unresolved.
  target_ids:
  - traitmech:000708
  field_paths:
  - causal_graphs
  - canonical_examples
  - discussions#bet-hedging-evidence-and-mechanism-limits
  evidence_ids:
  - lineage
  - levy
  - li
  - tsl
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
- finding_id: algal-switch
  issue_key: diversifying-bet-hedging-haematococcus-switching-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The algal population fractions leave the role of transfer unresolved
  description: The return of mixed populations in fresh medium does not show which
    individual cells switched independently of cues. The separate images of red aplanospores
    concern another strain and a later stress response.
  target_ids:
  - traitmech:000708
  field_paths:
  - causal_graphs
  - discussions#bet-hedging-evidence-and-mechanism-limits
  evidence_ids:
  - tang
  - phase
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
actions:
- action_id: test-interpretation
  description: Assess evidence that a molecular process changes the probability of
    switching within the yeast lineage whose state changes were inferred.
  finding_ids:
  - switch
  target_ids:
  - traitmech:000708
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
  acceptance_checks:
  - Separate the inferred birth state from the measured response after glucose withdrawal.
  - Distinguish a transition from a change in survival or growth. Verify causal function,
    protein identity and organism in the same system.
- action_id: separate-trajectory-from-composition
  description: Assess evidence for reversible changes between the two green phenotypes
    in a single algal lineage independently of transfer.
  finding_ids:
  - algal-switch
  target_ids:
  - traitmech:000708
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
  acceptance_checks:
  - Separate both green forms from red aplanospores and resolve the collection strain
    and its taxon.
  - Distinguish the role of transfer and subsequent growth from changes of state.
    Verify a direct causal role in the same lineage before assigning any protein.
links:
- research/diversifying_bet_hedging-lineage-sources-2026-12-26.json
- research/diversifying_bet_hedging-lineage-research-2026-12-26.md
- history/records/diversifying_bet_hedging/2026-12-26T153520Z-codex-062106.yaml
- reviews/structured/20261226T092634Z-yeast-lineage-states/review.yaml
- reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
- research/diversifying_bet_hedging-mechanism-followup-2026-12-16.json
- research/diversifying_bet_hedging-mechanism-followup-2026-12-19.json
limitations:
- The four XML articles were checked at the specified passages. Figure references
  in those articles refer to prose or captions. The separate PDF comparison includes
  visual inspection of Figure 2. No supplementary files or raw data were newly assessed.
- The earlier bacterial example was retained without a new source check. Marker identity,
  strain taxonomy, measured advantages in separate settings and evolutionary optimization
  are distinct questions. No equivalent mechanism across systems is established.
- Only the phase comparison returned an exact local catalog entry. Historical registration
  states describe the acquisition receipts, with no inference about current publication.
  No external retrieval, registration or synchronization was performed.
tags:
- microbiology
- physiology
- yeast
- algae
```
