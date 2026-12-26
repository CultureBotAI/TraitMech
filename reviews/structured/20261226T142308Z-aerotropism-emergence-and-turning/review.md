# What does the count of germ tube emergence sites measure?

- Review: 20261226T142308Z-aerotropism-emergence-and-turning
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T14:16:44Z
- Finished UTC: 2026-12-26T14:23:08Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Only the farther member of a radial pair varies in the emergence counts across rows. The paper describes later turning separately and gives no turning frequency. The proposed explanation remains open.

## Scope And Provenance

Review what the single-spore and paired-spore tables establish about the two phases of directional growth.

Selection: The previous review distinguishes emergence and turning. The tables permit a separate check of the two members in each radial pair.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 18bd6c48f6f242c9ddaf0630de28dfc9aac4c75d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000601 | data/traits/physiology/aerotropism.yaml | maintained | aerotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000601 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000601 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000601 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000601 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000601 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000601 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000601 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000601 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000601 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000601 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000601 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000601 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000601 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000601 | The structural canonical example audit passed with live resolution disabled. The record makes no canonical assignment. |
| discussion and provenance tests | passed | True | traitmech:000601 | All 45 additional tests passed for discussion anchors and data, curation events and offline snippet verification. |
| candidate | passed | True | traitmech:000601 | Eight evidence occurrences matched four archived sources. The PDF excerpts were checked on the original page images. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000601 | Compared the original page images with the archived table reading and checked the totals for each orientation, member and row. Checked the reported change of direction separately from the emergence counts. |
| product comparison | passed | True | traitmech:000601 | Checked the retained absence of a canonical assignment, the excerpts, the distinction between table counts and turning and the discussion entries in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000601 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000601 | The 100 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the study count?

identity: supported. Targets: traitmech:000601.

The author distinguishes the initial emergence site from a later change of direction. The single-spore columns in Table 1 count emergence sites by orientation. Each row accounts for 100 observations per orientation.

### Which member varies in radial pairs?

evidence: supported. Targets: traitmech:000601.

In Table 2 the nearer member has the same count in every row. The farther member varies between emergence at its outer end and at the corners next to the other spore. Each row accounts for 50 observations of each member. The near and far entries belong to pairs.

### Do the other sources supply the missing denominator?

scope: supported. Targets: traitmech:000601.

The other studies address elongation in another species, the terminology of directional growth or a root comparison. None reports a count of turns among the spores in the Robinson tables.

### Can the oxygen profile in Figure 3 be used as a measured cause?

graph: concern. Targets: traitmech:000601.

Figure 3 explicitly presents a hypothesis. The counts distinguish sites of initial emergence. They cannot establish the proposed asymmetry in the tip or a mechanism for later turning. The species identifier remains unverified.

## Findings

### oxygen-direction-molecular-gap: A native oxygen-directed growth mechanism remains unresolved

major / open / confirmed; issue key: aerotropism-oxygen-direction-molecular-gap.

The reported tendency to turn and the separate counts of emergence sites support the distinction between two observations. Neither establishes the causal step in reorientation. The profile in Figure 3 is hypothetical and an independent taxonomic identifier for the Geotrichum material was not verified.

## Recommended Actions And Acceptance Checks

### resolve-oxygen-directed-mechanism

Review primary evidence that connects a spatial oxygen difference with directional growth and distinguishes the cause of turning from the initial emergence site.

- Keep the two members of a radial pair separate. Require actual observations of later turning for any estimate of its frequency.
- Verify a canonical example against a taxonomic authority and its source. Keep observations of growth separate from locomotion and bulk growth rate.
- Check the causal step against primary evidence. The Figure 3 drawing alone cannot establish a physical driver. Any assignment of a molecular role also requires direct functional support and an eligible protein example.
- Keep the unresolved literature leads and the earlier scope limits in the linked review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| robinson1973pdf | doi:10.1111/j.1469-8137.1973.tb02113.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1469-8137.1973.tb02113.x — Printed pages 1352–1354, including both tables, the sentence across the page break and the Figure 3 caption. | supports | The near and far members of the radial pairs have separate counts. The distribution for the nearer member stays constant. The account of later turning comes from the prose. Figure 3 presents a hypothesis. |
| aoki1998pdf | doi:10.1007/bf02464003; https://link.springer.com/content/pdf/10.1007/BF02464003.pdf — Printed page 231, opening sentence of the abstract. | supports | The authors report directional elongation in another fungus. This excerpt gives no estimate of the proportion of tubes that turned in the Robinson study. |
| brand2012xml | doi:10.1155/2012/517529; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3216317/fullTextXML — Review paragraph on directional growth in response to different stimuli. | supports | The authors use aerotropism for the response to oxygen. The review supplies terminology and is not an independent experiment. |
| damm2003abs | source:europepmc:MED19719598:core-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19719598%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 — Europe PMC record for PMID 19719598, abstract. | supports | The authors distinguish a weaker response to air-filled tubes from the response to living roots. The abstract alone cannot isolate the effect of oxygen. |
| taxonomy | Local taxonomic authority check; Local catalog metadata and worktree text | unknown | This search did not verify a taxon identifier for the Geotrichum material. |

## Limits And Additional Notes

- The 1973 table values were read visually and checked by row sums. The tables describe sites of emergence. No turning rate, independent replicate count or new significance test was inferred.
- The two original PDF passages were checked against the printed pages. This review used the first page only for Aoki and colleagues, one review passage for Brand and the indexed abstract for the root comparison. Earlier inspections retain their stated scope.
- The local search did not resolve a taxonomic identifier for the Geotrichum material. No canonical species, causal graph or molecular assignment was added.
- The four archived objects had pending registration receipts. The local catalog returned no matches for their identifiers. There was no new acquisition, publication or external query.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T142308Z-aerotropism-emergence-and-turning
kind: record
repository: CultureBotAI/TraitMech
title: What does the count of germ tube emergence sites measure?
started_at: '2026-12-26T14:16:44Z'
finished_at: '2026-12-26T14:23:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original column diagrams and row counts,
    checked the totals and compared them with the separate account of turning across
    a page break.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Only the farther member of a radial pair varies in the emergence counts across
  rows. The paper describes later turning separately and gives no turning frequency.
  The proposed explanation remains open.
scope:
  description: Review what the single-spore and paired-spore tables establish about
    the two phases of directional growth.
  selection: The previous review distinguishes emergence and turning. The tables permit
    a separate check of the two members in each radial pair.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000601
  exclusions:
  - target: Other study endpoints and full figure sets
    reason: The visual check covered Robinson pages 1352–1354 and the excerpt on Aoki
      page 231. No new analysis of the other figures was undertaken.
source:
  git_revision: 18bd6c48f6f242c9ddaf0630de28dfc9aac4c75d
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
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/discussions/data.js
    sha256: 01fd95b846ff27ebf607094ad66cd33a9bbdf06e7bc0064d8654781d2ebf36a1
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
    sha256: 557db4e0acc51a58acff1e5764c15923e46a29e32472f4e885c2f27eda348161
    role: context
  - path: data/traits/physiology/aerotropism.yaml
    sha256: 0f21ad25032bd21dd91a303662cb78f66bcfff287e88293f9961daa44925856d
    role: target
  - path: data/traits/physiology/chemotropism.yaml
    sha256: d46e47b9ddf101e0270fc5d1262641bb22eec5c89b204a231c5d34740fb7db8a
    role: context
  - path: data/traits/physiology/rheotropism.yaml
    sha256: af7dc5cf1d8ca0e5435f3f415e2a8acd7e5d27ad297e405c2b5ba855bf8da6df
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
  - path: history/records/aerotropism/2026-10-04T173758Z-codex-bc6cda.yaml
    sha256: 3dbda15462f784120e88ead2a0fabffda629f4a827743504dafe96b5056fe0c7
    role: context
  - path: history/records/aerotropism/2026-10-04T174444Z-codex-d4063c.yaml
    sha256: 2b729d7f431fb418a8cf0727f3e91765e50fb2a86836f9324e2ac81ad72abbb4
    role: context
  - path: history/records/aerotropism/2026-10-04T180339Z-codex-a40156.yaml
    sha256: ded432253fd8cccb4043116ca88771615aedc42058a7fb3965b5851590e5a3a4
    role: context
  - path: history/records/aerotropism/2026-10-04T183005Z-codex-a94090.yaml
    sha256: 59581f05633612f1e85574796596626b0a94d36984d7e38319712288192fcb51
    role: context
  - path: history/records/aerotropism/2026-12-15T014434Z-codex-53d4d7.yaml
    sha256: 93f7fabf530f6533dc57845dc50e9b75d090bdcdccde3dab80b8f4a339312b45
    role: context
  - path: history/records/aerotropism/2026-12-26T141734Z-codex-e05772.yaml
    sha256: a93b1e6df0b046b7446e15196de463487a5039c1a35cad29e5b12d8f1aa7cc4d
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
    sha256: 2bd8903f9175f46371b4d5697f64414b864bfa101cc8b564516b534b5f4fd057
    role: context
  - path: pages/category/ecology.html
    sha256: 0421e93212cbc1959a4706eb1edfb9453218bab7d7135931b5f64d222a71e29e
    role: context
  - path: pages/category/environment.html
    sha256: edf31101807f400edfb1198ceb777861beb278ba99bd4bd07805b2d680bc7cc1
    role: context
  - path: pages/category/genomics.html
    sha256: a7feb2a38ff1d86561a7b724c44737172f2366f948b4c0ac47e94db3dfb93c05
    role: context
  - path: pages/category/metabolism.html
    sha256: b0cd20d3299b44609fd2a4b6ef8e07e23d36402e41247990291b8628fb24e946
    role: context
  - path: pages/category/morphology.html
    sha256: 0f0e01045bdc7ecda4f57bec4f50a9260265bbe546d4f2d36510da7485609532
    role: context
  - path: pages/category/observation.html
    sha256: b0867b6f6a5d7dfadd47aed1893a835a23a0284e8f0957fbf9016a81349e0d72
    role: context
  - path: pages/category/other.html
    sha256: b090a3ba12fb208779749a5815e2c579557c7decd1570ace6980c27484dcf51c
    role: context
  - path: pages/category/physiology.html
    sha256: 3ec633c67d31ea47692fa3921600e39e1105a80146d45c0479dc58c1f2aae6fe
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b245e2c18352c0ecbbadfb99830a5ca3940b2df8c99745391cda973eb722929f
    role: context
  - path: pages/category/upper.html
    sha256: c0b56c9e4a4cbf035c9ea065d6595833e3999c22f619ee2a08819fb6b03e9a5c
    role: context
  - path: pages/data/traits.json
    sha256: 2772fbc76330e8d06c3446e5cfc79fd6861276d7faf1d4cfd1b95b61ad5d6b50
    role: context
  - path: pages/graph.html
    sha256: ce2c4a2868a012f20df337b51f3f45d18d3b681759293ad53b40a013bbd66ad5
    role: context
  - path: pages/index.html
    sha256: 0f4e8804a2a3d02019e6d21821a077adb93e4348203924711b271c1863d6490f
    role: context
  - path: pages/map.html
    sha256: 654ee14f9ca60cfc112e75396da3a01c8b716a1d2c1d97e574d05ac6258d5a27
    role: context
  - path: pages/sequence-map.html
    sha256: 54623648f4d26b27f47d0aef969aaf1b2550096eaa2b7ae38e8dc2444335a821
    role: context
  - path: pages/traits/physiology/aerotropism.html
    sha256: 72363dace421279caa03120ca40dc4a66a18f0139521606605074b480f8253e2
    role: context
  - path: pages/umap.html
    sha256: 4b0772ea75290e940748611e1bb2e01ca2d0244de1f9695d36c602663f43a1c3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 724910be32858114b4edcededee79c28e538e293e6943945c4d7cc1ff839f960
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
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
  - path: research/aerotropism-causal-research-2026-12-15.md
    sha256: e34a5588e0298842137895c229e6e24d3453ba599d6eb84f6e2c7e0773b95783
    role: context
  - path: research/aerotropism-causal-sources-2026-12-15.json
    sha256: d81232fbdf2cf251049533ae78ab7054c0ea1872e8b8766593a8c82e6a5dad98
    role: context
  - path: research/aerotropism-orientation-research-2026-12-26.md
    sha256: ef1b5b97dceacacf7fba5894808fcb4e9aa75034520b3101985eb8d979c9afdc
    role: context
  - path: research/aerotropism-orientation-sources-2026-12-26.json
    sha256: 6c0bf2b774fcf0a0d437108d3719b38282a2d7b5dc5efc3df146ea19ab3cbda7
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.md
    sha256: 07b08a44d8ca4a42c0b452084ab01f7d037a34a34572676734764a66d85d5805
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.yaml
    sha256: 74d7711cf6d738aa06511c326b593f63203d1a72b4ea2c293b5313a1258bcfa7
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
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
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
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
  path: data/traits/physiology/aerotropism.yaml
  target_id: traitmech:000601
  label: aerotropism
  ownership_note: Authorized microbial graph research; preserve oxygen-gradient-directed
    growth scope.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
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
  - traitmech:000601
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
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
  - traitmech:000601
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000601
  command: just validate-strict data/traits/physiology/aerotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The record makes no canonical assignment.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Eight evidence occurrences matched four archived sources. The PDF excerpts
    were checked on the original page images. The guarded round trip, graph, predicate,
    example, snippet and discussion checks passed.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-orientation-m5-v1678/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the original page images with the archived table reading and checked
    the totals for each orientation, member and row. Checked the reported change of
    direction separately from the emergence counts.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-orientation-m5-v1678/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the retained absence of a canonical assignment, the excerpts, the
    distinction between table counts and turning and the discussion entries in the
    rendered page, the unchanged graph coverage, and the retained priority to build
    the missing graph.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-orientation-m5-v1678/verify_products.py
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
  - traitmech:000601
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 100 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-orientation-m5-v1678/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: robinson1973pdf
  kind: primary_source
  reference: doi:10.1111/j.1469-8137.1973.tb02113.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1469-8137.1973.tb02113.x
    — Printed pages 1352–1354, including both tables, the sentence across the page
    break and the Figure 3 caption.
  accessed_at: '2026-12-26T14:16:45Z'
  support: supports
  summary: The near and far members of the radial pairs have separate counts. The
    distribution for the nearer member stays constant. The account of later turning
    comes from the prose. Figure 3 presents a hypothesis.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: aoki1998pdf
  kind: primary_source
  reference: doi:10.1007/bf02464003
  locator: https://link.springer.com/content/pdf/10.1007/BF02464003.pdf — Printed
    page 231, opening sentence of the abstract.
  accessed_at: '2026-12-26T14:16:45Z'
  support: supports
  summary: The authors report directional elongation in another fungus. This excerpt
    gives no estimate of the proportion of tubes that turned in the Robinson study.
  snapshot_sha256: 99840d4ccf077ad7d788c0c6bdbc0327297ab9a7537ba6b5e80e018ae6219b89
- evidence_id: brand2012xml
  kind: prior_review
  reference: doi:10.1155/2012/517529
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3216317/fullTextXML
    — Review paragraph on directional growth in response to different stimuli.
  accessed_at: '2026-12-26T14:16:45Z'
  support: supports
  summary: The authors use aerotropism for the response to oxygen. The review supplies
    terminology and is not an independent experiment.
  snapshot_sha256: 4a9bc1f5e498eb628321aaf5b9ab06a985e4277090b12a52e4b77461fea04303
- evidence_id: damm2003abs
  kind: primary_source
  reference: source:europepmc:MED19719598:core-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19719598%20AND%20SRC%3AMED&format=json&resultType=core&pageSize=1
    — Europe PMC record for PMID 19719598, abstract.
  accessed_at: '2026-12-26T14:16:45Z'
  support: supports
  summary: The authors distinguish a weaker response to air-filled tubes from the
    response to living roots. The abstract alone cannot isolate the effect of oxygen.
  snapshot_sha256: da9793d8974627e067a2ff8c9d3b00642a1d2bac0000ddaa2947417edc3ac044
- evidence_id: taxonomy
  kind: search
  reference: Local taxonomic authority check
  locator: Local catalog metadata and worktree text
  accessed_at: '2026-12-26T14:16:20Z'
  support: unknown
  summary: This search did not verify a taxon identifier for the Geotrichum material.
  snapshot_sha256: b02d824252747e238898aac702eb1fdd6c9cd6cab653bb8f1d42a0f41c641c8c
  search_scope: Searched 1,982 local catalog entries for combinations of Geotrichum
    or Galactomyces with candidum, candidus or geotrichum and taxonomy dump names.
    Searched worktree text including hidden and ignored paths for the names within
    150 characters of a taxonomic identifier marker on the same line. No remote resolution,
    binary scan or broader synonym search.
assessments:
- assessment_id: growth
  area: identity
  topic: What does the study count?
  outcome: supported
  summary: The author distinguishes the initial emergence site from a later change
    of direction. The single-spore columns in Table 1 count emergence sites by orientation.
    Each row accounts for 100 observations per orientation.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - robinson1973pdf
- assessment_id: pairs
  area: evidence
  topic: Which member varies in radial pairs?
  outcome: supported
  summary: In Table 2 the nearer member has the same count in every row. The farther
    member varies between emergence at its outer end and at the corners next to the
    other spore. Each row accounts for 50 observations of each member. The near and
    far entries belong to pairs.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - robinson1973pdf
- assessment_id: comparison
  area: scope
  topic: Do the other sources supply the missing denominator?
  outcome: supported
  summary: The other studies address elongation in another species, the terminology
    of directional growth or a root comparison. None reports a count of turns among
    the spores in the Robinson tables.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - aoki1998pdf
  - brand2012xml
  - damm2003abs
- assessment_id: mechanism
  area: graph
  topic: Can the oxygen profile in Figure 3 be used as a measured cause?
  outcome: concern
  summary: Figure 3 explicitly presents a hypothesis. The counts distinguish sites
    of initial emergence. They cannot establish the proposed asymmetry in the tip
    or a mechanism for later turning. The species identifier remains unverified.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - robinson1973pdf
  - taxonomy
findings:
- finding_id: oxygen-direction-molecular-gap
  issue_key: aerotropism-oxygen-direction-molecular-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: A native oxygen-directed growth mechanism remains unresolved
  description: The reported tendency to turn and the separate counts of emergence
    sites support the distinction between two observations. Neither establishes the
    causal step in reorientation. The profile in Figure 3 is hypothetical and an independent
    taxonomic identifier for the Geotrichum material was not verified.
  target_ids:
  - traitmech:000601
  field_paths:
  - causal_graphs
  - discussions#aerotropism-controls-and-native-mechanism
  evidence_ids:
  - robinson1973pdf
  - aoki1998pdf
  - brand2012xml
  - damm2003abs
  - taxonomy
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
actions:
- action_id: resolve-oxygen-directed-mechanism
  description: Review primary evidence that connects a spatial oxygen difference with
    directional growth and distinguishes the cause of turning from the initial emergence
    site.
  finding_ids:
  - oxygen-direction-molecular-gap
  target_ids:
  - traitmech:000601
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
  acceptance_checks:
  - Keep the two members of a radial pair separate. Require actual observations of
    later turning for any estimate of its frequency.
  - Verify a canonical example against a taxonomic authority and its source. Keep
    observations of growth separate from locomotion and bulk growth rate.
  - Check the causal step against primary evidence. The Figure 3 drawing alone cannot
    establish a physical driver. Any assignment of a molecular role also requires
    direct functional support and an eligible protein example.
  - Keep the unresolved literature leads and the earlier scope limits in the linked
    review.
links:
- research/aerotropism-orientation-sources-2026-12-26.json
- research/aerotropism-orientation-research-2026-12-26.md
- history/records/aerotropism/2026-12-26T141734Z-codex-e05772.yaml
- reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.yaml
- research/aerotropism-causal-sources-2026-12-15.json
- research/aerotropism-causal-research-2026-12-15.md
limitations:
- The 1973 table values were read visually and checked by row sums. The tables describe
  sites of emergence. No turning rate, independent replicate count or new significance
  test was inferred.
- The two original PDF passages were checked against the printed pages. This review
  used the first page only for Aoki and colleagues, one review passage for Brand and
  the indexed abstract for the root comparison. Earlier inspections retain their stated
  scope.
- The local search did not resolve a taxonomic identifier for the Geotrichum material.
  No canonical species, causal graph or molecular assignment was added.
- The four archived objects had pending registration receipts. The local catalog returned
  no matches for their identifiers. There was no new acquisition, publication or external
  query.
tags:
- microbiology
- fungi
- tropism
```
