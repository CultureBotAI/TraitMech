# Does growth toward an opening identify an oxygen response?

- Review: 20261228T085653Z-aerotropism-direction-and-citations
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T08:47:19Z
- Finished UTC: 2026-12-28T08:56:53Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A bend toward an opening establishes direction relative to the opening. Its direction relative to oxygen remains unknown. Robinson proposed different explanations for emergence and later bending. The papers and database references cited for other directional responses leave the oxygen mechanism open.

## Scope And Provenance

Check the directional claim and the evidence for a physical or molecular explanation in aerotropism.

Selection: This graphless class has a proposed oxygen gradient and a review citation shared across several directional responses.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c6c50a9fe8e9ceaaf99dad3712743de5e532d86c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000601 | data/traits/physiology/aerotropism.yaml | maintained | aerotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| record | passed | True | traitmech:000601 | The LinkML validator accepted the aerotropism record. |
| strict | passed | True | traitmech:000601 | The record passed closed-schema validation. |
| tests | passed | True | traitmech:000601 | All 179 tests passed across the trait writer, citations, physical mechanisms, protein examples and canonical examples. |
| graphs | passed | True | traitmech:000601 | The corpus audit reported nine known findings. All 462 existing graphs were connected. |
| coverage | passed | True | traitmech:000601 | The corpus audit classified 1,039 graphs with zero errors or unprotected gaps. Its denominator excludes this graphless record. |
| snippets | passed | True | traitmech:000601 | All 611 findings were on the existing baseline. This check cannot decide which claim a paper supports. |
| history | passed | True | traitmech:000601 | All 2,066 history links passed. |
| Repository checks | passed | True | traitmech:000601 | Quality checks passed with two existing warnings about ENIGMA licensing. |
| Primary evidence and citation links | passed | True | traitmech:000601 | The input hashes matched the 151 Git files. The XML citations resolved to distinct articles. Two searches over the same 7,436 local objects recovered references to the 2008 article but did not recover its full text. |

## Scientific And Domain Assessments

### Which direction is being measured?

identity: supported. Targets: traitmech:000601.

The opening is a geometric reference. Assigning positive or negative aerotropism requires knowing which direction has more oxygen. Even movement of the growing tip away from the opening could be consistent with a positive response.

### What does the paired comparison cover?

scope: supported. Targets: traitmech:000601.

The one-axis separation rule applies to neighbors outside the scored unit. Partners within a pair touch. Only end-to-end pairs enter Table 2. Counting the broader discussion as a second set of measurements for all three arrangements would overstate the evidence.

### Do the counts establish either proposed mechanism?

graph: unknown. Targets: traitmech:000601.

Choosing a site of wall formation and redirecting an existing tip are separate events. The paper does not track vesicle distribution, local wall extensibility or oxygen at the sites whose directions were scored. The proposed explanations cannot serve as causal edges.

### Does the review describe independent confirmation?

provenance: supported. Targets: traitmech:000601.

The oxygen clause points back to Aoki et al. The other two references in the group do not add independent oxygen observations in the materials checked. One was assessed from its bibliographic entry alone.

### Does the polarity citation establish oxygen sensing?

evidence: unknown. Targets: traitmech:000601.

The linked identifiers resolve the article identity. General growth and responses to other stimuli cannot support an oxygen-specific protein role. The missing article remains an open lead.

## Findings

### directional-cue: The directional cue remains unresolved

minor / open / confirmed; issue key: aerotropism-directional-cue.

Orientation relative to an opening leaves the oxygen profile unknown. The citation links identify relevant papers but give no direct demonstration of an oxygen-specific mechanism. The earlier severity is retained because the record already describes this uncertainty.

## Recommended Actions And Acceptance Checks

### check-primary

Reassess the missing primary sources when locally available. Keep the two developmental stages separate when evaluating proposed edges.

- Verify the direction of the oxygen gradient for the observation and distinguish the initial site of growth from a later bend.
- Require primary support for the proposed physical driver or the specific role of a verified protein in oxygen-directed growth. Check the actual assay in the 2008 paper before attributing its results to oxygen.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/aerotropism.yaml; Definition, four evidence entries and the open discussion on the directional cue | supports | Aerotropism requires a directional growth response to a spatial gradient in oxygen. The record leaves the mechanism open. |
| prior | reviews/structured/20261228T065235Z-geotrichum-joint-emergence/review.yaml; Assessment of the paired counts and finding aerotropism-directional-cue | context_only | The previous review distinguished starting positions from later changes of direction. Its comparison of counts could not identify the cue. |
| pairs | DOI:10.1111/j.1469-8137.1973.tb02113.x; Robinson, pp. 1352–1353, opening Results paragraphs, both table footnotes and Table 2 diagram | supports | The first table concerns single spores separated from others. The second concerns end-to-end pairs separated from other spores. In each case the minimum separation from outsiders is one long axis. The second table does not cover all the arrangements discussed in the text. |
| attribution | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1352, first Results paragraph, and p. 1356, bibliography under Robinson | context_only | The statement about three arrangements of paired spores cites Robinson (1973). The bibliography lists A new look at chemotropism in fungi as in press. The counts presented here concern only the end-to-end arrangement. The cited work was not read. |
| direction | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1355, Discussion, paragraph about the interpretation of Stadler’s findings | partial | Robinson considers a situation in which oxygen depletion near the opening could make growth away from it point toward more oxygen. He offers this as an explanation of other work. The paragraph supplies no local oxygen measurements. |
| models | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1355, final paragraph, continued on p. 1356 through the paragraph preceding References | partial | Robinson proposes that local wall synthesis might select a site of emergence in the spore. For later bending, he considers asymmetric delivery of wall material by vesicles at the tip. He also considers a direct effect of another substance. The paper presents these as possibilities. |
| group | DOI:10.1155/2012/517529; Brand review, PMC3216317, paragraph containing the aerotropism sentence and Figure 2(c)(iii), bibliography links B91, B94, B95 and B98 | context_only | The sentence covers two kinds of orientation. Reference 97 names the oxygen study by Aoki et al. Reference 98 concerns electric fields. Reference 94 is the 2007 study checked separately. The broader claim about polarity cites reference 42 in another sentence. |
| stimuli | DOI:10.1016/j.cub.2006.12.043; Brand et al. (2007), PMC1885950, Experimental Procedures headings and Results and Discussion | context_only | The two named directional assays concern electrical and contact cues. Neither establishes an oxygen response. This paper is reference 94 in the review. |
| identity | DOI:10.1111/cmi.12369; PMC4371639, bibliography entry b11, article identifiers and five body paragraphs linking to b11 | context_only | The citing paper links the 2008 article to DOI 10.1128/EC.00453-07, PMID 18281602 and PMC2292634. These identify one publication. Finding the reference inside a different article does not recover its experiments. |
| index | PMID:18281602; UniProt archive in research/thigmotropism-causal-sources-2026-12-15.json, results[2].uniProtKBCrossReferences at zero-based indices 32, 41 and 52 | context_only | Three GO annotations cite this article. They concern cellular response to electrical stimulus (GO:0071257), hyphal growth (GO:0030448) and thigmotropism (GO:0009652). Their selection leaves open which other responses the authors tested. |
| search | Local literature catalog and retained source files; Two searches of accessible text, PDF text layers, archive members, filenames and catalog metadata | unknown | The first search matched 16 objects. Among them were two versions of the same oxygen study and two papers with different suffixes under the 1988 DOI prefix. The second found the 2008 identifiers in a bibliography and a database annotation. Neither search recovered the missing primary reports. |

## Limits And Additional Notes

- Visual assessment was limited to the retained images of Robinson pp. 1352, 1353, 1355 and 1356. Earlier figure reviews were not repeated.
- A reference title, cross-reference or database tag cannot establish which outcomes the original authors excluded. The search was local and did not cover every catalog entry.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T085653Z-aerotropism-direction-and-citations
kind: record
repository: CultureBotAI/TraitMech
title: Does growth toward an opening identify an oxygen response?
started_at: '2026-12-28T08:47:19Z'
finished_at: '2026-12-28T08:56:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same curator reviewed the earlier counts and checked the
    new citation links and page images.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A bend toward an opening establishes direction relative to the opening. Its
  direction relative to oxygen remains unknown. Robinson proposed different explanations
  for emergence and later bending. The papers and database references cited for other
  directional responses leave the oxygen mechanism open.
scope:
  description: Check the directional claim and the evidence for a physical or molecular
    explanation in aerotropism.
  selection: This graphless class has a proposed oxygen gradient and a review citation
    shared across several directional responses.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000601
  exclusions:
  - target: Full primary texts for the 2008 polarity paper, Carlile and Tew (1988),
      Tayagui et al. (2023) and the separate Robinson citation
    reason: Unavailable in the local texts checked. Bibliography and database entries
      were used only to identify references.
source:
  git_revision: c6c50a9fe8e9ceaaf99dad3712743de5e532d86c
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 6131ee90fc7a7d242f7afcb77d57838bb256e852037bc9c6839c7612bc2e9481
    role: context
  - path: app/discussions/data.js
    sha256: c036be13110cac10ac34255610c2a7a0b97af3615e4a9bea499d7d9d7136e301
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
    sha256: bc145c59c72db8ccd11e0594624e19ea0eb09d1ec0d369bd0f1bdf35bb471ba3
    role: context
  - path: data/traits/physiology/aerotaxis.yaml
    sha256: 7e8f80f993d3c3d5d1e17d1b0c119c0f3bdfca9e193993dc3d42c25632003a30
    role: context
  - path: data/traits/physiology/aerotropism.yaml
    sha256: c0e6bbbd9bee685c4c5892c4842c3423142366252b9e322bd62c56f00225edeb
    role: target
  - path: data/traits/physiology/chemotropism.yaml
    sha256: d46e47b9ddf101e0270fc5d1262641bb22eec5c89b204a231c5d34740fb7db8a
    role: context
  - path: data/traits/physiology/galvanotropism.yaml
    sha256: f8d6b804cded8c327829c083b35eceb5b9a8e2c1b0c9ef254714faacf75eb09e
    role: context
  - path: data/traits/physiology/negative_autotropism.yaml
    sha256: 9dff0b3df22b542099448b0fdb2678c4e7a9f63239b308bf40f396ba3fea1240
    role: context
  - path: data/traits/physiology/rheotropism.yaml
    sha256: abc263acbcc6b8c4f93586781d30ff01404331f829702581494a50a02209a2d4
    role: context
  - path: data/traits/physiology/thigmotropism.yaml
    sha256: 1261439153ebe2926becb5fa3da6e7ee1d657d0952fdc8b49409226b69ec661e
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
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
  - path: history/records/aerotropism/2026-12-26T193039Z-codex-f78e81.yaml
    sha256: a15a2d95dc0cd74c8bf904d9908eb6f996c1cfb41e0242d3e1bce752ef07846f
    role: context
  - path: history/records/aerotropism/2026-12-27T205359Z-codex-15f405.yaml
    sha256: 3c640f981014669e8db07aa0ab629d7df05d4b973763fd0aec25927b690d9bf9
    role: context
  - path: history/records/aerotropism/2026-12-28T064556Z-codex-6ddb0b.yaml
    sha256: ea98f8e14276cbdf58b5bd080860e47041ae039960ad79ad67b4bd590d98bcec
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
    sha256: 47fadebf0edab0a679f2951eb115bcc44d180c35e46fb38b91798dc21a7987c2
    role: context
  - path: pages/category/ecology.html
    sha256: 9f64e9c86c3bdf2e50c00f4f6d44858d7067f7b16af9eb73d61ed64a4642e526
    role: context
  - path: pages/category/environment.html
    sha256: f413140e0c99d3bf13487101fe82da58245643cc0d73876b451521ebc60f36a4
    role: context
  - path: pages/category/genomics.html
    sha256: 81910c4bc1cb6b87e9ea9e5979aba4160ae33a1033299cb69fa005fd6c220b6d
    role: context
  - path: pages/category/metabolism.html
    sha256: d05be918c56461c1488d8132af9f21ebd9b8b1c0c11c5a816fc38a479b28c5ef
    role: context
  - path: pages/category/morphology.html
    sha256: a53d037ad4a55832f970d1e1764241921419ed6a3796e1d2a6f6f51741681b02
    role: context
  - path: pages/category/observation.html
    sha256: bf76fa26284e1924d5e1e5623d8b4e6bcedd7650ff529889b099e90f1dc4771f
    role: context
  - path: pages/category/other.html
    sha256: f7411319ec5b5caaacd1d5871c2d7cfd20436e7002dc2302c0f1e9680df444b9
    role: context
  - path: pages/category/physiology.html
    sha256: 146af1d13ef7f35d9886bfb5a1de339c4f28d072a5ec6f1c83c3421180796241
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1e9b8daae6fd85b42fd7031e305dd024fc028abfad34071a88b2f1bf6bcb1947
    role: context
  - path: pages/category/upper.html
    sha256: a3cfd7e58a5cb357c4e26f7336dc8378e94c4a1054d53e19d0fd8a57e9eb4d56
    role: context
  - path: pages/data/traits.json
    sha256: a6a17e9eef1390934595e2da0145d5878cbd32843675b0baa27c5f14cec42a3d
    role: context
  - path: pages/graph.html
    sha256: 52e7266da3192ae236f0fa50e8253e235b4db06f76d3ddc7ad4ac3621567c00f
    role: context
  - path: pages/index.html
    sha256: 8399ad37df0398aeb3923551c72cb7d3e8564814d1dd3f509a278efeaddcec09
    role: context
  - path: pages/map.html
    sha256: 5454b827a005eab00bdba4da14564aee380b67aa5deb85f81b15289f7f65e396
    role: context
  - path: pages/sequence-map.html
    sha256: c740a75f9d3dc4d2ac2e3469909f6eca40a58a77b148fd0e240666791d1940bd
    role: context
  - path: pages/traits/physiology/aerotropism.html
    sha256: c278a2112be6fb5d0fbad169ce7219d20f43f4878bd08966871a63fa322c05c0
    role: context
  - path: pages/umap.html
    sha256: 51fc19737fd73187d8a10d025611da7e0d13aa0cca63c09fc98ea5596a1bc012
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0ad193b16868872f717e71f04c7d69e2dd4673509b903372d51806187b367a7b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9a3fa640a575e49fd8f1c39ae9141fcfc59c4265bfda2c25f39eeb4a3fe7a7ea
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d8ad6daa98b4f078145db8e50bd6054fb6cb7da6afb5616f5b15ee526bb7f1ec
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/aerotropism-attribution-research-2026-12-26.md
    sha256: 18dcc113d14e4510b0fed3897e76f7ccf6c0cbc69de93c9753216606cdf7d0fd
    role: context
  - path: research/aerotropism-attribution-sources-2026-12-26.json
    sha256: 432e8b9b26ab65cc6f414bb51bf7e41ddb1603d033376d95b9d4bb56c1770206
    role: context
  - path: research/aerotropism-causal-research-2026-12-15.md
    sha256: e34a5588e0298842137895c229e6e24d3453ba599d6eb84f6e2c7e0773b95783
    role: context
  - path: research/aerotropism-causal-sources-2026-12-15.json
    sha256: d81232fbdf2cf251049533ae78ab7054c0ea1872e8b8766593a8c82e6a5dad98
    role: context
  - path: research/aerotropism-joint-research-2026-12-28.md
    sha256: a1f5768a3bd60158393521045c577310841714f1f51d03c2098d13430fc4b769
    role: context
  - path: research/aerotropism-joint-sources-2026-12-28.json
    sha256: c926eab45a43c81aebc8faf5b06797c6db12bc14bad82fd0b96d1fec82b5549d
    role: context
  - path: research/aerotropism-orientation-research-2026-12-26.md
    sha256: ef1b5b97dceacacf7fba5894808fcb4e9aa75034520b3101985eb8d979c9afdc
    role: context
  - path: research/aerotropism-orientation-sources-2026-12-26.json
    sha256: 6c0bf2b774fcf0a0d437108d3719b38282a2d7b5dc5efc3df146ea19ab3cbda7
    role: context
  - path: research/aerotropism-pairs-research-2026-12-27.md
    sha256: f3376e6f87776f6f5f66dcf48339f4acd8731631eb92d4aec0b7ac35cfcf7b85
    role: context
  - path: research/aerotropism-pairs-sources-2026-12-27.json
    sha256: a45ccd00e417ed7ada437fabe8e7c78d6dcc7fbbe18dbf7785503b6ef72e5b18
    role: context
  - path: research/ballistospore_discharge-causal-sources-2026-12-20.json
    sha256: 81b5c82a272fa803a8c15568f55328384ed477be8411b1f8257608b44df4af4c
    role: context
  - path: research/chemotropism-causal-sources-2026-12-14.json
    sha256: 6370d21ca7e9042e8fa7e664d548a02fe42a82cae30dd5a958ef474f1d261e8e
    role: context
  - path: research/galvanotropism-causal-research-2026-12-15.md
    sha256: 8713ee8cf2080192e40673f43f5f6b2b2bf72a09ca8c8d3aed1ad0aebc43449f
    role: context
  - path: research/galvanotropism-causal-sources-2026-12-15.json
    sha256: 41248f37f03ce4dd805a3f0c3fe9a6c3a1fd5234396e22cea7b586aa9ad27d26
    role: context
  - path: research/positive_autotropism-causal-sources-2026-12-15.json
    sha256: 03b3f8348c56da9d7e80bc5d9f08403a7f332f44c20d527ca22ccb9be542009b
    role: context
  - path: research/thigmotropism-causal-research-2026-12-15.md
    sha256: 23daadad4f0a210f4bfe5b6e30756b2e6582825eb130c9ec92dd6acb7629d311
    role: context
  - path: research/thigmotropism-causal-sources-2026-12-15.json
    sha256: 7c57dbfde3a9a8d8736c2c066e3a9fe84c5169cf01d72edfd80bb6fced6105bc
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.md
    sha256: 07b08a44d8ca4a42c0b452084ab01f7d037a34a34572676734764a66d85d5805
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.yaml
    sha256: 74d7711cf6d738aa06511c326b593f63203d1a72b4ea2c293b5313a1258bcfa7
    role: context
  - path: reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.md
    sha256: 22d4788ae9283731fd4d9953da5df363407722c227bd14c78c32036c0237138c
    role: context
  - path: reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.yaml
    sha256: 2b972542258a13f3309a57f366eca90cf9d313bb07d5bc25062688fa91310b76
    role: context
  - path: reviews/structured/20261226T193732Z-geotrichum-attribution/review.md
    sha256: d6b2aaf7c9779aed120f0486d12f3d3f3a39b257eaf9a39c49b7b390b2d74cbe
    role: context
  - path: reviews/structured/20261226T193732Z-geotrichum-attribution/review.yaml
    sha256: 52e6dd3e70a2841840375ec8a58b4a61bce9af4c1930ddfb162d66eed2a9ae09
    role: context
  - path: reviews/structured/20261227T210003Z-geotrichum-spore-pairs/review.md
    sha256: cd89f8ef94673ac6979f6b80b84ac26f02a70de0efaf486907601b5a58b1e870
    role: context
  - path: reviews/structured/20261227T210003Z-geotrichum-spore-pairs/review.yaml
    sha256: 50eff70dc7a3e61ca34e171bf7a73e07f77fec6233870b07c1165e7b080cebff
    role: context
  - path: reviews/structured/20261228T065235Z-geotrichum-joint-emergence/review.md
    sha256: d38b994ef1581f3c208ec2b861ff1b0d69a47d29a47df5245d5bef6cf37ba268
    role: context
  - path: reviews/structured/20261228T065235Z-geotrichum-joint-emergence/review.yaml
    sha256: 887e24c4fc7471010f23bff80faca807abf5cfce0f2370583ad3ebe07ac45a2d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_aerotropism_trait.py
    sha256: 65a3a7a7ca3c039c05b5d7653a5d13e3f066c79f7ef3e4e8d3a7d349aadde1b3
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_aerotropism_trait.py
    sha256: 9b2db771a3254cbc4bc9f4d14312ae55b12d2c00332d6f519029d89fbdb05436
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
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  target_id: traitmech:000601
  path: data/traits/physiology/aerotropism.yaml
  label: aerotropism
  ownership_note: Trace the primary references for oxygen-directed growth across the
    review, neighbouring tropism papers and archived material. Test independently
    whether a source distinguishes a physical oxygen gradient from a change in growth
    or emergence.
checks:
- check_id: record
  name: record
  status: passed
  required: true
  summary: The LinkML validator accepted the aerotropism record.
  target_ids:
  - traitmech:000601
  command: just validate data/traits/physiology/aerotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The record passed closed-schema validation.
  target_ids:
  - traitmech:000601
  command: just validate-strict data/traits/physiology/aerotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 179 tests passed across the trait writer, citations, physical mechanisms,
    protein examples and canonical examples.
  target_ids:
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py tests/test_add_aerotropism_trait.py
    tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py tests/test_audit_canonical_examples.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The corpus audit reported nine known findings. All 462 existing graphs
    were connected.
  target_ids:
  - traitmech:000601
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: coverage
  name: coverage
  status: passed
  required: true
  summary: The corpus audit classified 1,039 graphs with zero errors or unprotected
    gaps. Its denominator excludes this graphless record.
  target_ids:
  - traitmech:000601
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: snippets
  status: passed
  required: true
  summary: All 611 findings were on the existing baseline. This check cannot decide
    which claim a paper supports.
  target_ids:
  - traitmech:000601
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: history
  name: history
  status: passed
  required: true
  summary: All 2,066 history links passed.
  target_ids:
  - traitmech:000601
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Repository checks
  status: passed
  required: true
  summary: Quality checks passed with two existing warnings about ENIGMA licensing.
  target_ids:
  - traitmech:000601
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: citations
  name: Primary evidence and citation links
  status: passed
  required: true
  summary: The input hashes matched the 151 Git files. The XML citations resolved
    to distinct articles. Two searches over the same 7,436 local objects recovered
    references to the 2008 article but did not recover its full text.
  target_ids:
  - traitmech:000601
  command: Compare the JATS cross-references and database evidence identifiers with
    two local searches and the hashes of the four pages read visually
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/aerotropism.yaml
  locator: Definition, four evidence entries and the open discussion on the directional
    cue
  accessed_at: '2026-12-28T08:55:34Z'
  support: supports
  summary: Aerotropism requires a directional growth response to a spatial gradient
    in oxygen. The record leaves the mechanism open.
  snapshot_sha256: c0e6bbbd9bee685c4c5892c4842c3423142366252b9e322bd62c56f00225edeb
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261228T065235Z-geotrichum-joint-emergence/review.yaml
  locator: Assessment of the paired counts and finding aerotropism-directional-cue
  accessed_at: '2026-12-28T08:55:34Z'
  support: context_only
  summary: The previous review distinguished starting positions from later changes
    of direction. Its comparison of counts could not identify the cue.
  snapshot_sha256: 887e24c4fc7471010f23bff80faca807abf5cfce0f2370583ad3ebe07ac45a2d
- evidence_id: pairs
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Robinson, pp. 1352–1353, opening Results paragraphs, both table footnotes
    and Table 2 diagram
  accessed_at: '2026-12-28T08:55:34Z'
  support: supports
  summary: The first table concerns single spores separated from others. The second
    concerns end-to-end pairs separated from other spores. In each case the minimum
    separation from outsiders is one long axis. The second table does not cover all
    the arrangements discussed in the text.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: attribution
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1352, first Results paragraph, and p. 1356, bibliography under Robinson
  accessed_at: '2026-12-28T08:55:34Z'
  support: context_only
  summary: The statement about three arrangements of paired spores cites Robinson
    (1973). The bibliography lists A new look at chemotropism in fungi as in press.
    The counts presented here concern only the end-to-end arrangement. The cited work
    was not read.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: direction
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1355, Discussion, paragraph about the interpretation of Stadler’s
    findings
  accessed_at: '2026-12-28T08:55:34Z'
  support: partial
  summary: Robinson considers a situation in which oxygen depletion near the opening
    could make growth away from it point toward more oxygen. He offers this as an
    explanation of other work. The paragraph supplies no local oxygen measurements.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: models
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1355, final paragraph, continued on p. 1356 through the paragraph
    preceding References
  accessed_at: '2026-12-28T08:55:34Z'
  support: partial
  summary: Robinson proposes that local wall synthesis might select a site of emergence
    in the spore. For later bending, he considers asymmetric delivery of wall material
    by vesicles at the tip. He also considers a direct effect of another substance.
    The paper presents these as possibilities.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: group
  kind: record_content
  reference: DOI:10.1155/2012/517529
  locator: Brand review, PMC3216317, paragraph containing the aerotropism sentence
    and Figure 2(c)(iii), bibliography links B91, B94, B95 and B98
  accessed_at: '2026-12-28T08:55:34Z'
  support: context_only
  summary: The sentence covers two kinds of orientation. Reference 97 names the oxygen
    study by Aoki et al. Reference 98 concerns electric fields. Reference 94 is the
    2007 study checked separately. The broader claim about polarity cites reference
    42 in another sentence.
  snapshot_sha256: 4a9bc1f5e498eb628321aaf5b9ab06a985e4277090b12a52e4b77461fea04303
- evidence_id: stimuli
  kind: primary_source
  reference: DOI:10.1016/j.cub.2006.12.043
  locator: Brand et al. (2007), PMC1885950, Experimental Procedures headings and Results
    and Discussion
  accessed_at: '2026-12-28T08:55:34Z'
  support: context_only
  summary: The two named directional assays concern electrical and contact cues. Neither
    establishes an oxygen response. This paper is reference 94 in the review.
  snapshot_sha256: 43a6ad0ce755610f234abc1ac743d4d58906d34f47d572cd97b290ace645b2a9
- evidence_id: identity
  kind: record_content
  reference: DOI:10.1111/cmi.12369
  locator: PMC4371639, bibliography entry b11, article identifiers and five body paragraphs
    linking to b11
  accessed_at: '2026-12-28T08:55:34Z'
  support: context_only
  summary: The citing paper links the 2008 article to DOI 10.1128/EC.00453-07, PMID
    18281602 and PMC2292634. These identify one publication. Finding the reference
    inside a different article does not recover its experiments.
  snapshot_sha256: be70809657fd8146ed5b6935fb316d2f24a8e3f978f42c38e3ddba8b7354d713
- evidence_id: index
  kind: database
  reference: PMID:18281602
  locator: UniProt archive in research/thigmotropism-causal-sources-2026-12-15.json,
    results[2].uniProtKBCrossReferences at zero-based indices 32, 41 and 52
  accessed_at: '2026-12-28T08:55:34Z'
  support: context_only
  summary: Three GO annotations cite this article. They concern cellular response
    to electrical stimulus (GO:0071257), hyphal growth (GO:0030448) and thigmotropism
    (GO:0009652). Their selection leaves open which other responses the authors tested.
  snapshot_sha256: d9e7d837639e94a9f3304d95a7e15416315c036527a2d4d8e3332b5906f43c66
- evidence_id: search
  kind: search
  reference: Local literature catalog and retained source files
  locator: Two searches of accessible text, PDF text layers, archive members, filenames
    and catalog metadata
  accessed_at: '2026-12-28T08:55:34Z'
  support: unknown
  summary: The first search matched 16 objects. Among them were two versions of the
    same oxygen study and two papers with different suffixes under the 1988 DOI prefix.
    The second found the 2008 identifiers in a bibliography and a database annotation.
    Neither search recovered the missing primary reports.
  snapshot_sha256: e857a96eb7c89a5563232043544dfcaa804eca18ab9baf0a3d6d0cf28ff0a821
  search_scope: The same 7,436 readable source objects were searched twice, including
    hidden and ignored paths. Catalog snapshots covered 2,919 and 2,921 entries. Terms
    included variants of aerotropism, the 2008 title and DOI, the 1988 and 2023 identifiers,
    the linked PMID and PMCID and the in-press title. The first search found 942 unavailable
    or symlinked catalog objects. The searches excluded nontext content, files over
    256 MiB, archive members over 32 MiB and nesting beyond three levels. Scan images
    required separate inspection. No remote search.
assessments:
- assessment_id: outcome
  area: identity
  topic: Which direction is being measured?
  outcome: supported
  summary: The opening is a geometric reference. Assigning positive or negative aerotropism
    requires knowing which direction has more oxygen. Even movement of the growing
    tip away from the opening could be consistent with a positive response.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - record
  - direction
- assessment_id: pairs
  area: scope
  topic: What does the paired comparison cover?
  outcome: supported
  summary: The one-axis separation rule applies to neighbors outside the scored unit.
    Partners within a pair touch. Only end-to-end pairs enter Table 2. Counting the
    broader discussion as a second set of measurements for all three arrangements
    would overstate the evidence.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - pairs
  - attribution
  - prior
- assessment_id: branch
  area: graph
  topic: Do the counts establish either proposed mechanism?
  outcome: unknown
  summary: Choosing a site of wall formation and redirecting an existing tip are separate
    events. The paper does not track vesicle distribution, local wall extensibility
    or oxygen at the sites whose directions were scored. The proposed explanations
    cannot serve as causal edges.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - pairs
  - models
  - direction
- assessment_id: sources
  area: provenance
  topic: Does the review describe independent confirmation?
  outcome: supported
  summary: The oxygen clause points back to Aoki et al. The other two references in
    the group do not add independent oxygen observations in the materials checked.
    One was assessed from its bibliographic entry alone.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - group
  - stimuli
- assessment_id: protein
  area: evidence
  topic: Does the polarity citation establish oxygen sensing?
  outcome: unknown
  summary: The linked identifiers resolve the article identity. General growth and
    responses to other stimuli cannot support an oxygen-specific protein role. The
    missing article remains an open lead.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - group
  - identity
  - index
  - search
findings:
- finding_id: directional-cue
  issue_key: aerotropism-directional-cue
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The directional cue remains unresolved
  description: Orientation relative to an opening leaves the oxygen profile unknown.
    The citation links identify relevant papers but give no direct demonstration of
    an oxygen-specific mechanism. The earlier severity is retained because the record
    already describes this uncertainty.
  target_ids:
  - traitmech:000601
  field_paths:
  - causal_graphs
  - discussions#aerotropism-controls-and-native-mechanism
  evidence_ids:
  - record
  - direction
  - models
  - group
  - index
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
actions:
- action_id: check-primary
  description: Reassess the missing primary sources when locally available. Keep the
    two developmental stages separate when evaluating proposed edges.
  finding_ids:
  - directional-cue
  target_ids:
  - traitmech:000601
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the direction of the oxygen gradient for the observation and distinguish
    the initial site of growth from a later bend.
  - Require primary support for the proposed physical driver or the specific role
    of a verified protein in oxygen-directed growth. Check the actual assay in the
    2008 paper before attributing its results to oxygen.
links:
- reviews/structured/20261228T065235Z-geotrichum-joint-emergence/review.yaml
- research/aerotropism-joint-sources-2026-12-28.json
- research/aerotropism-causal-sources-2026-12-15.json
- research/galvanotropism-causal-sources-2026-12-15.json
- research/thigmotropism-causal-sources-2026-12-15.json
limitations:
- Visual assessment was limited to the retained images of Robinson pp. 1352, 1353,
  1355 and 1356. Earlier figure reviews were not repeated.
- A reference title, cross-reference or database tag cannot establish which outcomes
  the original authors excluded. The search was local and did not cover every catalog
  entry.
tags:
- microbiology
- aerotropism
```
