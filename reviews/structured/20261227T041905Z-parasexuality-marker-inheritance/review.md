# Can marker inheritance distinguish parasexuality from meiosis?

- Review: 20261227T041905Z-parasexuality-marker-inheritance
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T04:09:15.255371Z
- Finished UTC: 2026-12-27T04:19:05Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Progeny can inherit markers from both parents in more than one type of reproductive cycle. The primary studies favor meiosis in their respective fungi. The review of parasexuality in Candida cites a study already on the record. A molecular explanation of chromosome loss remains open.

## Scope And Provenance

Assess which observations distinguish fungal parasexuality from meiotic reproduction.

Selection: The parasexuality record lacks a causal graph. Two local studies considered a parasexual interpretation, and a review described a cycle cited on the record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 465bed5e654c38a209621a437ac8f54095aa55bd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000607 | data/traits/physiology/parasexuality.yaml | maintained | parasexuality |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000607 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000607 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000607 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000607 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000607 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000607 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000607 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000607 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000607 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000607 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000607 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000607 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000607 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000607 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000607 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000607 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000607 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000607 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000607 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000607 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000607 | All 350 focused tests passed, including the parasexuality tests, UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000607 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000607 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000607 | The structural canonical example audit passed with live resolution disabled. The record has no canonical examples. |
| discussion and provenance tests | passed | True | traitmech:000607 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000607 | The candidate passed the guarded round trip, anchor and excerpt checks. Only one new discussion was added before recording curation history. |
| source check | passed | True | traitmech:000607 | Matched four excerpts in the original XML. Checked Figure 4B against its caption and recalculated germination percentages and the Pearson test from the displayed counts. |
| product comparison | passed | True | traitmech:000607 | The trait page contains the new passages and their explanations. The new open question has four evidence entries in the discussion index. Graph, protein and priority reports are unchanged. |
| qc | passed | True | traitmech:000607 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000607 | The 61 recorded inputs matched their Git blobs. |
| Corpus priority tests | failed | False | traitmech:000607 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000607 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The priority tables are identical. The target still needs a causal graph. |

## Scientific And Domain Assessments

### What distinguishes this phenotype from reassortment alone?

identity: supported. Targets: traitmech:000607.

The combination of nuclear fusion and a return to lower ploidy through chromosome loss defines the capability. Inheritance of markers from both parents leaves the route of reduction open.

### Does the review describe an independent cycle?

provenance: supported. Targets: traitmech:000607.

The 2015 account refers to the 2003 report. The link clarifies attribution without adding another experiment.

### Do the marker data establish chromosome loss?

evidence: supported. Targets: traitmech:000607.

The unlinked pair tests assortment. The linked pair supports exchange in four selected progeny. The second observation concerns a within-strain cross in C. depauperatus. Neither identifies a loss of chromosome copies.

### Which counts underlie the viability test?

quantity: supported. Targets: traitmech:000607.

The 9 and 37 spores that failed to germinate complete the two-by-two table. The resulting chi-square statistic of 13.056 with one degree of freedom reproduces the caption. Basidium production has its own comparison.

### Can a Spo11 phenotype anchor chromosome loss here?

grounding: supported. Targets: traitmech:000607.

The Phaffia experiment measured basidia and germinating spores. It cannot identify a native driver of chromosome loss in the Candida cycle. The current evidence does not justify transferring that role or a species example.

### Is there a supported path from a native protein to parasexual chromosome loss?

graph: concern. Targets: traitmech:000607.

The original Candida experiments still need primary checks of stock provenance, molecular identity and the separate effects on recombination and chromosome loss. The two experimental comparisons concern other species.

## Findings

### loss: The molecular basis of parasexual chromosome loss remains unresolved

major / open / confirmed; issue key: parasexuality-mode-of-ploidy-reduction.

The secondary account identifies the cycle but cannot independently establish a causal protein. Neither marker inheritance nor spore viability in the two comparison studies measures loss of chromosome copies after nuclear fusion.

## Recommended Actions And Acceptance Checks

### review-chromosome-loss

Check the original evidence for each step from fusion to chromosome loss and the attribution to a native molecular participant in one fungal lineage.

- Distinguish chromosome copy loss from recombination, marker loss and viability in the primary data.
- Require an identity and provenance check for each protein example and evidence for each proposed causal edge.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/parasexuality.yaml; Definition, three Candida studies and the discussion of ploidy reduction | supports | The definition requires chromosome loss after nuclear fusion. The existing evidence notes distinguish marker loss from ploidy reduction and distinguish both from renewed mating. |
| summary | DOI:10.5598/imafungus.2015.06.01.13; Wilson et al., discussion of unisexual reproduction and parasexuality | partial | The authors trace the unstable tetraploid and the return to near diploidy to Bennett and Johnson (2003), a study the record already cites. |
| assortment | DOI:10.7554/eLife.79114; Results on chromosome 3, paragraph preceding Figure 8 | context_only | CAN1 and FUR1 occur on different chromosomes. The authors distinguish their assortment from exchange within a chromosome. |
| exchange | DOI:10.7554/eLife.79114; Results for Figure 8C and its caption, and Discussion | context_only | Four of ten selected progeny carried just one of the two chromosome 3 variants. The cross involved SEC747 and SEC631, both derived from CBS7841. The authors favor meiosis in light of several lines of evidence. |
| assays | DOI:10.1371/journal.pgen.1006110; Results for Figure 4, Methods on spore recovery, Discussion | context_only | Basidium counts and viability of recovered spores are separate outcomes. Only the viability comparison reached statistical significance. The authors favor a meiotic interpretation. |
| counts | DOI:10.1371/journal.pgen.1006110; Page 11, Figure 4B | context_only | Of 41 wild-type spores, 32 germinated. Of 64 spores from the deletion strain, 27 germinated. Recalculation gives 78.0% and 42.2% and an uncorrected Pearson p of 0.000302. |
| inventory | research/parasexuality-markers-sources-2026-12-27.json; Sources, checked excerpts, count table and limitations | supports | Four files document three publications. The PDF and XML of David-Palma et al. report one experiment. The primary Candida studies remain outside the fresh inspection. |

## Limits And Additional Notes

- The 2015 review summarizes the 2003 study. The three original Candida studies cited on the record were not available for fresh primary inspection in this search.
- The two experimental comparisons favor meiosis. Neither supplies positive evidence for a chromosome-loss mechanism. Figure 8 was checked in text and caption only.
- The local search included hidden and ignored material. Missing catalog objects, unreadable PDFs, image-only passages and file size and format exclusions limit recall. No OCR or remote retrieval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T041905Z-parasexuality-marker-inheritance
kind: record
repository: CultureBotAI/TraitMech
title: Can marker inheritance distinguish parasexuality from meiosis?
started_at: '2026-12-27T04:09:15.255371Z'
finished_at: '2026-12-27T04:19:05Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same curator checked the cited passages, original count
    table and regenerated record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Progeny can inherit markers from both parents in more than one type of reproductive
  cycle. The primary studies favor meiosis in their respective fungi. The review of
  parasexuality in Candida cites a study already on the record. A molecular explanation
  of chromosome loss remains open.
scope:
  description: Assess which observations distinguish fungal parasexuality from meiotic
    reproduction.
  selection: The parasexuality record lacks a causal graph. Two local studies considered
    a parasexual interpretation, and a review described a cycle cited on the record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000607
  exclusions:
  - target: Original Candida experiments
    reason: The local search did not supply the primary papers for fresh inspection.
  - target: Quantitative crossover map
    reason: Only two markers on chromosome 3 were compared in the selected progeny.
source:
  git_revision: 465bed5e654c38a209621a437ac8f54095aa55bd
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
  - path: app/discussions/data.js
    sha256: 3f1f65e2af4fe5ba0e16d4325cac871c09ebedb8b9b7d69983f020442d2e2057
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 4a70d62f02b8f88e19cb7ff44aa7a078c5ea8088a5466b768d63753deac33300
    role: context
  - path: data/traits/physiology/parasexuality.yaml
    sha256: 4a52c72a6eae95ac75f7afab2c880dbbde66ede4d369096c8a639a0ec2410363
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/parasexuality/2026-12-27T041317Z-codex-5caabc.yaml
    sha256: a6f14be34fede7a1ddec10d14c720e2336d566c22eae922e4173517c0da5531a
    role: context
  - path: pages/browse.html
    sha256: ef5357a5caa6bbb218aa348d9676a1b05e0255e587bd6243b37e405bb1f8480d
    role: context
  - path: pages/category/ecology.html
    sha256: f3c0177359183078acb7f5f6866c49a793b6ea5398633fc942937fefd1289af0
    role: context
  - path: pages/category/environment.html
    sha256: 011cfc4b5f3d4c32e2e04ce6e92d83e26cd54bdde33df98fd2ccffe8926b1594
    role: context
  - path: pages/category/genomics.html
    sha256: 7825b9657f5157120b01a31cdac6fc1a751259117c218ec940278f69015318f2
    role: context
  - path: pages/category/metabolism.html
    sha256: a914f2b3da7b1eebcf35542713c3f837a61b968db91d6fa3175d1c8902a8c835
    role: context
  - path: pages/category/morphology.html
    sha256: e12fd17e078b475fc37b30fb09ded4f1ca9777f0d260b7cb5eef4b68e5fa3826
    role: context
  - path: pages/category/observation.html
    sha256: f8fd12617355f3808b706c522a05e651ae5d6f766ddbc8c54ddd26f5f3aa4ffe
    role: context
  - path: pages/category/other.html
    sha256: 460f5c2d0a95bd71b9ea92ad75e234ceb479a21808243f53af222d7743621ab8
    role: context
  - path: pages/category/physiology.html
    sha256: 42547f8f747471de7757ccc11fbc0480a0603a71bf9029dbc2819aa91818c430
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3f0fab9e6a29f683859703f8d03bdaad19e61db53fe639a27d554c623cc920b8
    role: context
  - path: pages/category/upper.html
    sha256: 5dd2f171dcabede0526dc2921d4f4f5e74cd50bd021fd70efe66a854d2063d76
    role: context
  - path: pages/data/traits.json
    sha256: 8962d211b781d840f2ddf41cc9214c9470c80d339aa2ee2bdf6c39b34dacb6e8
    role: context
  - path: pages/graph.html
    sha256: c98bbbb8fb5b588ef47d0462bccfd822b8901c3619f8b78e3e95db565780c7fa
    role: context
  - path: pages/index.html
    sha256: dfd7b63a5c910ad2067630766c0e9b4ef21b2ec0d3dd3b943e5976681bf8039a
    role: context
  - path: pages/map.html
    sha256: 78f5b8be216471020f44089557e755cc27a4fec1ffebaf3f2402b0c25d430333
    role: context
  - path: pages/sequence-map.html
    sha256: b088d67fcd1e11518963c3ca4008386277d5e1dbbd0151febecd4e3527b88b54
    role: context
  - path: pages/traits/physiology/parasexuality.html
    sha256: 1da1cc8ab4e6d477d9f060beb6ab78053e8413f38d6786b7ffb10588cabbefcd
    role: context
  - path: pages/umap.html
    sha256: 6057f5a153268dc5e037d74426870cf02caab7b0562ea328fc9035dedb554080
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5c7ffca6881e5c0c2fcc24fc21c78e22de122226666e1c14bfc69f6f614e35b8
    role: context
  - path: research/parasexuality-markers-research-2026-12-27.md
    sha256: 09f8b49e135a9ad890debad6b4ed190edfef77b32f0476822b26fc757ac1033d
    role: context
  - path: research/parasexuality-markers-sources-2026-12-27.json
    sha256: 7e477bbe9938658fa0c126946942f3f7b927967a7a3b7af77e62ce12bfff904d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: tests/test_add_parasexuality_trait.py
    sha256: 022f1dd6f97842db42ac7be96c5b03f6e5f702d5a20b42297454d0a433777cb5
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  target_id: traitmech:000607
  path: data/traits/physiology/parasexuality.yaml
  label: parasexuality
  ownership_note: Check the evidence for nonmeiotic reassortment in fungi using only
    archived sources.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained audit reused the existing protein records. This edit introduces
    no protein claim.
  target_ids:
  - traitmech:000607
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000607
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
  - traitmech:000607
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
  - traitmech:000607
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000607
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 350 focused tests passed, including the parasexuality tests, UniProt
    grounding, graph connectivity, predicate domains, evidence, protein examples,
    strict validation, guarded writes, proposal citations and rendered pages.
  target_ids:
  - traitmech:000607
  command: uv run --offline pytest -q --tb=short tests/test_add_parasexuality_trait.py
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
  - traitmech:000607
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000607
  command: just validate-strict data/traits/physiology/parasexuality.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The record has no canonical examples.
  target_ids:
  - traitmech:000607
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000607
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the guarded round trip, anchor and excerpt checks.
    Only one new discussion was added before recording curation history.
  target_ids:
  - traitmech:000607
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched four excerpts in the original XML. Checked Figure 4B against its
    caption and recalculated germination percentages and the Pearson test from the
    displayed counts.
  target_ids:
  - traitmech:000607
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The trait page contains the new passages and their explanations. The new
    open question has four evidence entries in the discussion index. Graph, protein
    and priority reports are unchanged.
  target_ids:
  - traitmech:000607
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000607
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 61 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000607
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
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
  - traitmech:000607
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. The priority tables are identical. The target still needs
    a causal graph.
  target_ids:
  - traitmech:000607
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/parasexuality.yaml
  locator: Definition, three Candida studies and the discussion of ploidy reduction
  accessed_at: '2026-12-27T04:19:05Z'
  support: supports
  summary: The definition requires chromosome loss after nuclear fusion. The existing
    evidence notes distinguish marker loss from ploidy reduction and distinguish both
    from renewed mating.
  snapshot_sha256: 4a52c72a6eae95ac75f7afab2c880dbbde66ede4d369096c8a639a0ec2410363
- evidence_id: summary
  kind: prior_review
  reference: DOI:10.5598/imafungus.2015.06.01.13
  locator: Wilson et al., discussion of unisexual reproduction and parasexuality
  accessed_at: '2026-12-27T04:19:05Z'
  support: partial
  summary: The authors trace the unstable tetraploid and the return to near diploidy
    to Bennett and Johnson (2003), a study the record already cites.
  snapshot_sha256: d5fe6f50195584a1f15ab1c7344f58bcd149eaf5ce7aabb5c88118fdf6d13f8f
- evidence_id: assortment
  kind: primary_source
  reference: DOI:10.7554/eLife.79114
  locator: Results on chromosome 3, paragraph preceding Figure 8
  accessed_at: '2026-12-27T04:19:05Z'
  support: context_only
  summary: CAN1 and FUR1 occur on different chromosomes. The authors distinguish their
    assortment from exchange within a chromosome.
  snapshot_sha256: 90bc23357be7a103c3e5f9eaa34a4bf4839e5a7e64e146aa73b9c4191773149b
- evidence_id: exchange
  kind: primary_source
  reference: DOI:10.7554/eLife.79114
  locator: Results for Figure 8C and its caption, and Discussion
  accessed_at: '2026-12-27T04:19:05Z'
  support: context_only
  summary: Four of ten selected progeny carried just one of the two chromosome 3 variants.
    The cross involved SEC747 and SEC631, both derived from CBS7841. The authors favor
    meiosis in light of several lines of evidence.
  snapshot_sha256: 90bc23357be7a103c3e5f9eaa34a4bf4839e5a7e64e146aa73b9c4191773149b
- evidence_id: assays
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1006110
  locator: Results for Figure 4, Methods on spore recovery, Discussion
  accessed_at: '2026-12-27T04:19:05Z'
  support: context_only
  summary: Basidium counts and viability of recovered spores are separate outcomes.
    Only the viability comparison reached statistical significance. The authors favor
    a meiotic interpretation.
  snapshot_sha256: b60434518b69f9a3c5b89f27c69c449adedeb8ee18f65df69efc957dbbf035ae
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1006110
  locator: Page 11, Figure 4B
  accessed_at: '2026-12-27T04:19:05Z'
  support: context_only
  summary: Of 41 wild-type spores, 32 germinated. Of 64 spores from the deletion strain,
    27 germinated. Recalculation gives 78.0% and 42.2% and an uncorrected Pearson
    p of 0.000302.
  snapshot_sha256: 22e67d090f4596fac13b5f8a0d00bf64c32ae75a2edb339eac487b5ec2ae8f41
- evidence_id: inventory
  kind: record_content
  reference: research/parasexuality-markers-sources-2026-12-27.json
  locator: Sources, checked excerpts, count table and limitations
  accessed_at: '2026-12-27T04:19:05Z'
  support: supports
  summary: Four files document three publications. The PDF and XML of David-Palma
    et al. report one experiment. The primary Candida studies remain outside the fresh
    inspection.
  snapshot_sha256: 7e477bbe9938658fa0c126946942f3f7b927967a7a3b7af77e62ce12bfff904d
assessments:
- assessment_id: definition
  area: identity
  topic: What distinguishes this phenotype from reassortment alone?
  outcome: supported
  summary: The combination of nuclear fusion and a return to lower ploidy through
    chromosome loss defines the capability. Inheritance of markers from both parents
    leaves the route of reduction open.
  target_ids:
  - traitmech:000607
  evidence_ids:
  - record
  - summary
  - assortment
- assessment_id: dependence
  area: provenance
  topic: Does the review describe an independent cycle?
  outcome: supported
  summary: The 2015 account refers to the 2003 report. The link clarifies attribution
    without adding another experiment.
  target_ids:
  - traitmech:000607
  evidence_ids:
  - record
  - summary
  - inventory
- assessment_id: segregation
  area: evidence
  topic: Do the marker data establish chromosome loss?
  outcome: supported
  summary: The unlinked pair tests assortment. The linked pair supports exchange in
    four selected progeny. The second observation concerns a within-strain cross in
    C. depauperatus. Neither identifies a loss of chromosome copies.
  target_ids:
  - traitmech:000607
  evidence_ids:
  - assortment
  - exchange
- assessment_id: denominators
  area: quantity
  topic: Which counts underlie the viability test?
  outcome: supported
  summary: The 9 and 37 spores that failed to germinate complete the two-by-two table.
    The resulting chi-square statistic of 13.056 with one degree of freedom reproduces
    the caption. Basidium production has its own comparison.
  target_ids:
  - traitmech:000607
  evidence_ids:
  - assays
  - counts
  - inventory
- assessment_id: protein
  area: grounding
  topic: Can a Spo11 phenotype anchor chromosome loss here?
  outcome: supported
  summary: The Phaffia experiment measured basidia and germinating spores. It cannot
    identify a native driver of chromosome loss in the Candida cycle. The current
    evidence does not justify transferring that role or a species example.
  target_ids:
  - traitmech:000607
  evidence_ids:
  - record
  - assays
  - counts
- assessment_id: causality
  area: graph
  topic: Is there a supported path from a native protein to parasexual chromosome
    loss?
  outcome: concern
  summary: The original Candida experiments still need primary checks of stock provenance,
    molecular identity and the separate effects on recombination and chromosome loss.
    The two experimental comparisons concern other species.
  target_ids:
  - traitmech:000607
  evidence_ids:
  - record
  - summary
  - assortment
  - exchange
  - assays
  - inventory
findings:
- finding_id: loss
  issue_key: parasexuality-mode-of-ploidy-reduction
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The molecular basis of parasexual chromosome loss remains unresolved
  description: The secondary account identifies the cycle but cannot independently
    establish a causal protein. Neither marker inheritance nor spore viability in
    the two comparison studies measures loss of chromosome copies after nuclear fusion.
  target_ids:
  - traitmech:000607
  field_paths:
  - causal_graphs
  - discussions#parasexuality-mode-of-ploidy-reduction
  evidence_ids:
  - record
  - summary
  - exchange
  - counts
  - inventory
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/parasexuality.yaml
    role: authoritative trait record
actions:
- action_id: review-chromosome-loss
  description: Check the original evidence for each step from fusion to chromosome
    loss and the attribution to a native molecular participant in one fungal lineage.
  finding_ids:
  - loss
  target_ids:
  - traitmech:000607
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/parasexuality.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish chromosome copy loss from recombination, marker loss and viability
    in the primary data.
  - Require an identity and provenance check for each protein example and evidence
    for each proposed causal edge.
links:
- research/parasexuality-markers-sources-2026-12-27.json
- research/parasexuality-markers-research-2026-12-27.md
- history/records/parasexuality/2026-12-27T041317Z-codex-5caabc.yaml
limitations:
- The 2015 review summarizes the 2003 study. The three original Candida studies cited
  on the record were not available for fresh primary inspection in this search.
- The two experimental comparisons favor meiosis. Neither supplies positive evidence
  for a chromosome-loss mechanism. Figure 8 was checked in text and caption only.
- The local search included hidden and ignored material. Missing catalog objects,
  unreadable PDFs, image-only passages and file size and format exclusions limit recall.
  No OCR or remote retrieval.
tags:
- microbiology
- parasexuality
- fungi
```
