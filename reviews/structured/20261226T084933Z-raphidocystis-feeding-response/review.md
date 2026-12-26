# Which pond isolate shortened its axopodia during feeding?

- Review: 20261226T084933Z-raphidocystis-feeding-response
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T08:40:49Z
- Finished UTC: 2026-12-26T08:49:33Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The original description establishes a natural example of rapid axopodial contraction in Raphidocystis contractilis. Tubulin labeling differs after shortening, but the source of force remains open.

## Scope And Provenance

Check the original feeding observation and assess whether evidence for a force generator supports a graph.

Selection: The 1995 abstract reports the field origin, the behavior and the original name of the organism together.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 93778fe97f4980bf63d1d2e070970ba2294f3d62.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000682 | data/traits/physiology/rapid_axopodial_contraction.yaml | maintained | rapid axopodial contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000682 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000682 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000682 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000682 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000682 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000682 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000682 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000682 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000682 | All 282 focused tests passed, including axopodial contraction, canonical examples and physical evidence checks. |
| history recheck | passed | True | traitmech:000682 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000682 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000682 | The structural canonical example audit passed with ontology lookups disabled. The species name was checked separately against the archived taxonomy record. |
| candidate | passed | True | traitmech:000682 | All three excerpts matched the archived abstracts. The species passed the local example check with the name in the archived UniProt Taxonomy record. No live taxonomy lookup was made. |
| product comparison | passed | True | traitmech:000682 | The generated page has the example, all three evidence items and the updated question. The priority score decreased from 58 to 28 after the example was added. The graph reports were unchanged. |
| qc | passed | True | traitmech:000682 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000682 | The 94 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What shortened during feeding?

identity: supported. Targets: traitmech:000682.

The original species description reports rapid contraction of the axopodia during food uptake. The study assigns the observation to the organism isolated from a pond in Hiroshima. A later study illustrates the shortening of multiple projections. The cellular contraction parent remains appropriate.

### How does the original name correspond to the current species?

grounding: supported. Targets: traitmech:000682.

The 1995 description names the heliozoan Raphidiophrys contractilis. UniProt Taxonomy 2792838 lists that synonym and gives its authors and publication year. The wild example is limited to the reported pond isolate. A species identifier does not establish that the later work used the same culture.

### Can the two speeds be pooled?

scope: supported. Targets: traitmech:000682.

The original feeding response was about 1 mm/s. The stimulation study reports a speed above 3 mm/s. The studies differ in their stimulus, and the abstracts do not supply comparable time courses. The speeds stay with their respective observations.

### What is visible in the primary figures?

evidence: supported. Targets: traitmech:000682.

Figure 1 shows the change in projection length. Figure 6 shows uneven tubulin labeling along extended projections. Figure 7 shows signal close to the cell surface after contraction, with some branched ends. The sequence in Figure 8 is a model. The images do not time breaks in individual microtubules.

### What generates the force?

graph: concern. Targets: traitmech:000682.

The calcium requirement was measured under stimulation. In Actinophrys sol, contractile tubules changed shape during feeding. In Echinosphaerium, rapid contraction generated much more force than slow withdrawal after microtubule disruption. None of these comparisons directly identifies a force generator in the pond isolate.

## Findings

### shortening-force: The source of force for rapid shortening remains unresolved

major / open / confirmed; issue key: axopodial-contraction-source-of-force.

The observed redistribution of tubulin and the calcium requirement do not identify the force that shortens an axopodium. The proposed breaks in the supporting bundle have not been timed against shortening in this material.

## Recommended Actions And Acceptance Checks

### check-local-driver

Check whether evidence from the same identified organism links a local change to rapid shortening of the full projection.

- Distinguish changes in the supporting shaft from active shortening and from subsequent regrowth.
- Verify the source organism, protein identity and functional role for any molecular assignment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| kin95cross | doi:10.1111/j.1550-7408.1995.tb01581.x; https://api.crossref.org/works/10.1111/j.1550-7408.1995.tb01581.x — Kinoshita et al. (1995), original species description, Crossref abstract, first and final sentences. | supports | An isolate from a brackish pond in Shukkeien Garden in Hiroshima contracted its axopodia during food uptake at about 1 mm/s. The authors named it Raphidiophrys contractilis. The abstract does not give a collection accession. |
| tax2792838 | source:uniprot:taxonomy-2792838-json; https://rest.uniprot.org/taxonomy/2792838.json — UniProt Taxonomy 2792838, current species name, synonym and original name with author citation. | supports | The taxonomy entry links Raphidiophrys contractilis Kinoshita, Suzaki, Shigenaka and Sugiyama, 1995 to Raphidocystis contractilis. A species synonym does not identify the stock in a later study. |
| khanmed | doi:10.2108/zsj.20.1367; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14624035&amp;retmode=xml — Khan et al., PubMed abstract, PMID 14624035. | supports | The authors report rapid contraction following stimulation, a requirement for extracellular calcium under those conditions and slower subsequent regrowth. They measured a different response context from feeding in the original isolate. |
| tubpdf | doi:10.4467/16890027ap.20.001.12157; https://ousar.lib.okayama-u.ac.jp/files/public/6/61446/20210311095453968833/fulltext.pdf — Ikeda et al., page 4, Figure 1, pages 8–9, Figures 6 and 7, and page 10, Figure 8. | supports | The authors distinguish extended projections from the shorter projections after stimulation. The distribution of tubulin differs between the two states. The proposed series of breaks in Figure 8 is a model. The images do not follow the timing of each break or identify a force generator. |
| actinophrys | doi:10.1111/j.1550-7408.2001.tb00187.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11596916%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Kinoshita et al. (2001), Europe PMC abstract, PMID 11596916. | context_only | In Actinophrys sol the authors describe shortening and granulation of contractile tubules during food uptake. This observation concerns another species. |
| force23195 | doi:10.1016/s0932-4739(11)80007-6; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23195343%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Europe PMC abstract, force comparison in Echinosphaerium. | context_only | The inferred force during rapid shortening was about two orders of magnitude larger than that during slow retraction after microtubule disruption. This challenges a tension-only explanation in that organism. |

## Limits And Additional Notes

- The species example covers the pond isolate in the 1995 description. Only the abstract was available here. The species identifier does not establish the identity of later experimental cultures.
- The feeding observation and the response to other stimuli have different contexts. The reported speeds cannot define a universal threshold.
- The check included article text and the images on pages 4, 8, 9 and 10 of the tubulin study. The earlier papers and the two comparisons were read as abstracts. The material does not identify a driver for shortening of the whole projection in the named pond isolate.
- Three archived local receipts recorded pending publication. Registration of the other three objects remains unverified. All checks used local material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T084933Z-raphidocystis-feeding-response
kind: record
repository: CultureBotAI/TraitMech
title: Which pond isolate shortened its axopodia during feeding?
started_at: '2026-12-26T08:40:49Z'
finished_at: '2026-12-26T08:49:33Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original species abstract, the taxonomic
    synonym, the later figures and the rendered example.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The original description establishes a natural example of rapid axopodial
  contraction in Raphidocystis contractilis. Tubulin labeling differs after shortening,
  but the source of force remains open.
scope:
  description: Check the original feeding observation and assess whether evidence
    for a force generator supports a graph.
  selection: The 1995 abstract reports the field origin, the behavior and the original
    name of the organism together.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000682
  exclusions:
  - target: Longitudinal culture history
    reason: The later articles were not used to identify the original stock.
  - target: Full comparative kinetics
    reason: The abstracts do not provide frame-level measurements across all assays.
source:
  git_revision: 93778fe97f4980bf63d1d2e070970ba2294f3d62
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
  - path: app/dashboard/priority.html
    sha256: e07ea7ee9058a998ecea3e2c05cf3a2b5f006c4603f2624cf79f45afafddb889
    role: context
  - path: app/dashboard/priority.json
    sha256: 5168400b0344ed1fbad76055c49d3e8600feb77cb1f395ab6f336d7d7f5ea7af
    role: context
  - path: app/discussions/data.js
    sha256: ce0c37740a2f7f7fef2f542948abf49ae6d41c4f321963ec7a8f2cff8b6dee48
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
    sha256: edf1ad9fcbc6c84ce29ea1ee83272284dd85cf24520fdb4c2424cc35762fd299
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 49abbd030d1b8ed737d44ebddd7adf97ab37a3392b3a5a564edd1277b3656f2e
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 82b63dc1101752572c5277bea52abf624f4e3436db6067c891d979508ea073f2
    role: target
  - path: data/traits/physiology/stalk_contraction.yaml
    sha256: abdb5e4362d1a3b26c0fd27d1afe8bb7547635cf7d985b24f22958f7a74944e2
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
  - path: history/records/rapid_axopodial_contraction/2026-10-08T145708Z-codex-2f9679.yaml
    sha256: 3888a98801b3ad44dc19ef29445f8d433af27a82fcf16d1e7470f19d131c031d
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-14T223943Z-codex-966313.yaml
    sha256: 410b41709cf405543a4acd60c075e0c4e5ad9c51546474f50bead509a6de01f6
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T084148Z-codex-71a579.yaml
    sha256: 5fd83215a683cf769b05bef93d9030ede0a212c9c247b8d693bb0ca34c043038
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
    sha256: c9f2d7664e429ebb55f60013a08c3be27a5efbbf67339654c081134cb63130fa
    role: context
  - path: pages/category/ecology.html
    sha256: 9cc8c9d26392cf984de69823e4e142dbd5a2a40e773e51a2a0a046c7f26a4967
    role: context
  - path: pages/category/environment.html
    sha256: 432b546214d3e17f1ac23141bb2f135836a7c4983a5cc324c684d7f4babbfd90
    role: context
  - path: pages/category/genomics.html
    sha256: 375e218f9701ff6ed8dc9ee05788b27a16e8be53aa53d03cff16af2921132265
    role: context
  - path: pages/category/metabolism.html
    sha256: ecbfe4180564b7bc46b74ebb7eba55f674cd51869e3784f91b3f8b09b2def421
    role: context
  - path: pages/category/morphology.html
    sha256: ec69f211b1fcc633396517e5a45e8c99a57a8265c4d192f03dadf0f5507884ef
    role: context
  - path: pages/category/observation.html
    sha256: 7f15b41f7871a0017fea0c7c6cea4dca6699610a60348963bd9846bcbc24a0b7
    role: context
  - path: pages/category/other.html
    sha256: 73bef75ce7fcb95b6547cfa53e0e38d2d0c3b2b8dc15cb1717257bceee67220b
    role: context
  - path: pages/category/physiology.html
    sha256: a7c54a21084b3c913d70fac6d4b1537452d1ee42b44da0e28f80afa351b38567
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 855683c4dfaa9f6a47b714c76344e57cc010f1cb9e81afc6b86068bece719df8
    role: context
  - path: pages/category/upper.html
    sha256: f62e49e957b219514705a42e3fa4d9e8d918052f5f47347d517201af2a72a5f7
    role: context
  - path: pages/data/traits.json
    sha256: 7bcb2ab81b307de4dbe6704aa13d72fdce98890c99fffaa11c907482f380d1ff
    role: context
  - path: pages/graph.html
    sha256: 5d75dfb358f5adbd57c03e8fa6a8b274560407b83334a4ec741148b3948ef63b
    role: context
  - path: pages/index.html
    sha256: 0ac7198a40b83216c1113c5a59439ec50a0dcc0cd828aeb66fd20d22edb9027b
    role: context
  - path: pages/map.html
    sha256: ca49bf0308398809d564c28c1d521594718fb38e04fcaec165ef796b11cb7e9c
    role: context
  - path: pages/sequence-map.html
    sha256: f4d397b00ace931390de322af3f6c2465d8a76ed7f1c8343736d56e795f239b4
    role: context
  - path: pages/traits/physiology/rapid_axopodial_contraction.html
    sha256: 9f8c4edafc8c49eed7085c8db0f96123f80d5166dc59e32a0b0936ce21172c59
    role: context
  - path: pages/umap.html
    sha256: d5d7c2af80ae90fdffb4200ea0cb59f7607039fcad850f8397ceb449e3b14a88
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 970c527f3bc3b98d4e1425f093a3e1a54da05cba9ebdf60bbb0df3ea4b30d990
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cdfaa62211da33eccc87eef0fdea4d35785014f4cd01bff6e748be09c7e04794
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c3d7c9a454d06ae52c8663a37acfa04e16c463737bc21c23f8ca8aa10bb2de12
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c5835fbdf1d42cc1b561cceab6bb680288bb2fa263e2e44e2b46a5962fea9249
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/rapid_axopodial_contraction-example-research-2026-12-26.md
    sha256: 8711b96b184f1788154ead406f31ec3b12bc6c69cfdff3642e4f1b00ba270165
    role: context
  - path: research/rapid_axopodial_contraction-example-sources-2026-12-26.json
    sha256: 40ad4f51f32d8a445bc1019d23ed349df2c419623bd62cb54da45f690b0c60a3
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
    sha256: 1492eba197d53f7b857ff473e9a4cfdcab596c9d11aced9cd7d901a0daafcc78
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7b81947e1f2be2ea20d31021b18407d961b986fd75a07c2438f0a5cc412e0992
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
    sha256: b4d4b7614389e269de003435ca97c35056900c1fef1705a69e9550b6a8ff905d
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.md
    sha256: 680852a11b0ae80d5c9df89cb22b22ad5d5384f39429e49a23cb3d72dbee4fdd
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_axopodial_contraction_trait.py
    sha256: 2daf4026bfbe3bda9c5bf42a27c235eac1bd720e81ee93548a3e3d15b935ba64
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
  - path: tests/test_add_axopodial_contraction_trait.py
    sha256: a5fabdbd5b528f183a9cd3c2532e6f9c70d75937f1baeb0899bdaa9c797b29ae
    role: context
  - path: tests/test_add_cellular_contraction_trait.py
    sha256: c1033b542bd17f14ce7663a2af2de674613b7778798c3c9d3699df241e6e949c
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/rapid_axopodial_contraction.yaml
  target_id: traitmech:000682
  label: rapid axopodial contraction
  ownership_note: Distinguish microtubule support, observed disassembly, the calcium
    requirement and rapid shortening within one centrohelid lineage.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000682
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
  - traitmech:000682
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
  - traitmech:000682
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 282 focused tests passed, including axopodial contraction, canonical
    examples and physical evidence checks.
  target_ids:
  - traitmech:000682
  command: uv run --offline pytest -q --tb=short tests/test_add_axopodial_contraction_trait.py
    tests/test_add_cellular_contraction_trait.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000682
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000682
  command: just validate-strict data/traits/physiology/rapid_axopodial_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The species name was checked separately against the archived taxonomy record.
  target_ids:
  - traitmech:000682
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All three excerpts matched the archived abstracts. The species passed the
    local example check with the name in the archived UniProt Taxonomy record. No
    live taxonomy lookup was made.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-m5-v1644/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The generated page has the example, all three evidence items and the updated
    question. The priority score decreased from 58 to 28 after the example was added.
    The graph reports were unchanged.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-m5-v1644/verify_products.py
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
  - traitmech:000682
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 94 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-m5-v1644/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: kin95cross
  kind: primary_source
  reference: doi:10.1111/j.1550-7408.1995.tb01581.x
  locator: https://api.crossref.org/works/10.1111/j.1550-7408.1995.tb01581.x — Kinoshita
    et al. (1995), original species description, Crossref abstract, first and final
    sentences.
  accessed_at: '2026-12-26T08:41:55Z'
  support: supports
  summary: An isolate from a brackish pond in Shukkeien Garden in Hiroshima contracted
    its axopodia during food uptake at about 1 mm/s. The authors named it Raphidiophrys
    contractilis. The abstract does not give a collection accession.
  snapshot_sha256: ddc6fbce17e907a44f54dadfe1cceef402c0ec83c9469ee9c0c066b4dd114d23
- evidence_id: tax2792838
  kind: database
  reference: source:uniprot:taxonomy-2792838-json
  locator: https://rest.uniprot.org/taxonomy/2792838.json — UniProt Taxonomy 2792838,
    current species name, synonym and original name with author citation.
  accessed_at: '2026-12-26T08:41:55Z'
  support: supports
  summary: The taxonomy entry links Raphidiophrys contractilis Kinoshita, Suzaki,
    Shigenaka and Sugiyama, 1995 to Raphidocystis contractilis. A species synonym
    does not identify the stock in a later study.
  snapshot_sha256: 4cffba825c0a9cf3d44d0def3932f8ddcf9bbdbb677dfc9af2f0a3930780bdd8
- evidence_id: khanmed
  kind: primary_source
  reference: doi:10.2108/zsj.20.1367
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14624035&retmode=xml
    — Khan et al., PubMed abstract, PMID 14624035.
  accessed_at: '2026-12-26T08:41:55Z'
  support: supports
  summary: The authors report rapid contraction following stimulation, a requirement
    for extracellular calcium under those conditions and slower subsequent regrowth.
    They measured a different response context from feeding in the original isolate.
  snapshot_sha256: f593a184330271a335cdf4c8de934254f80be97dfaa692959a6901024c7509da
- evidence_id: tubpdf
  kind: primary_source
  reference: doi:10.4467/16890027ap.20.001.12157
  locator: https://ousar.lib.okayama-u.ac.jp/files/public/6/61446/20210311095453968833/fulltext.pdf
    — Ikeda et al., page 4, Figure 1, pages 8–9, Figures 6 and 7, and page 10, Figure
    8.
  accessed_at: '2026-12-26T08:41:55Z'
  support: supports
  summary: The authors distinguish extended projections from the shorter projections
    after stimulation. The distribution of tubulin differs between the two states.
    The proposed series of breaks in Figure 8 is a model. The images do not follow
    the timing of each break or identify a force generator.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: actinophrys
  kind: primary_source
  reference: doi:10.1111/j.1550-7408.2001.tb00187.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11596916%20AND%20SRC%3AMED&resultType=core&format=json
    — Kinoshita et al. (2001), Europe PMC abstract, PMID 11596916.
  accessed_at: '2026-12-26T08:41:55Z'
  support: context_only
  summary: In Actinophrys sol the authors describe shortening and granulation of contractile
    tubules during food uptake. This observation concerns another species.
  snapshot_sha256: f76628e1b5a3498347a0f8bab43ba969db9fbf2f154ed36d970484f8008d045c
- evidence_id: force23195
  kind: primary_source
  reference: doi:10.1016/s0932-4739(11)80007-6
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23195343%20AND%20SRC%3AMED&resultType=core&format=json
    — Europe PMC abstract, force comparison in Echinosphaerium.
  accessed_at: '2026-12-26T08:41:55Z'
  support: context_only
  summary: The inferred force during rapid shortening was about two orders of magnitude
    larger than that during slow retraction after microtubule disruption. This challenges
    a tension-only explanation in that organism.
  snapshot_sha256: 5a2311c8135b3facf1d9f22fe453caf464b1e4e26ffb7be23e494e12b931b876
assessments:
- assessment_id: identity
  area: identity
  topic: What shortened during feeding?
  outcome: supported
  summary: The original species description reports rapid contraction of the axopodia
    during food uptake. The study assigns the observation to the organism isolated
    from a pond in Hiroshima. A later study illustrates the shortening of multiple
    projections. The cellular contraction parent remains appropriate.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - kin95cross
  - tubpdf
- assessment_id: example
  area: grounding
  topic: How does the original name correspond to the current species?
  outcome: supported
  summary: The 1995 description names the heliozoan Raphidiophrys contractilis. UniProt
    Taxonomy 2792838 lists that synonym and gives its authors and publication year.
    The wild example is limited to the reported pond isolate. A species identifier
    does not establish that the later work used the same culture.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - kin95cross
  - tax2792838
  - khanmed
- assessment_id: speed
  area: scope
  topic: Can the two speeds be pooled?
  outcome: supported
  summary: The original feeding response was about 1 mm/s. The stimulation study reports
    a speed above 3 mm/s. The studies differ in their stimulus, and the abstracts
    do not supply comparable time courses. The speeds stay with their respective observations.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - kin95cross
  - khanmed
- assessment_id: structure
  area: evidence
  topic: What is visible in the primary figures?
  outcome: supported
  summary: Figure 1 shows the change in projection length. Figure 6 shows uneven tubulin
    labeling along extended projections. Figure 7 shows signal close to the cell surface
    after contraction, with some branched ends. The sequence in Figure 8 is a model.
    The images do not time breaks in individual microtubules.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - tubpdf
- assessment_id: driver
  area: graph
  topic: What generates the force?
  outcome: concern
  summary: The calcium requirement was measured under stimulation. In Actinophrys
    sol, contractile tubules changed shape during feeding. In Echinosphaerium, rapid
    contraction generated much more force than slow withdrawal after microtubule disruption.
    None of these comparisons directly identifies a force generator in the pond isolate.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - khanmed
  - actinophrys
  - force23195
  - tubpdf
findings:
- finding_id: shortening-force
  issue_key: axopodial-contraction-source-of-force
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The source of force for rapid shortening remains unresolved
  description: The observed redistribution of tubulin and the calcium requirement
    do not identify the force that shortens an axopodium. The proposed breaks in the
    supporting bundle have not been timed against shortening in this material.
  target_ids:
  - traitmech:000682
  field_paths:
  - causal_graphs
  - discussions#axopodial-contraction-provenance-and-mechanism
  evidence_ids:
  - tubpdf
  - khanmed
  - force23195
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rapid_axopodial_contraction.yaml
    role: authoritative trait record
actions:
- action_id: check-local-driver
  description: Check whether evidence from the same identified organism links a local
    change to rapid shortening of the full projection.
  finding_ids:
  - shortening-force
  target_ids:
  - traitmech:000682
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rapid_axopodial_contraction.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish changes in the supporting shaft from active shortening and from subsequent
    regrowth.
  - Verify the source organism, protein identity and functional role for any molecular
    assignment.
links:
- research/rapid_axopodial_contraction-example-sources-2026-12-26.json
- research/rapid_axopodial_contraction-example-research-2026-12-26.md
- history/records/rapid_axopodial_contraction/2026-12-26T084148Z-codex-71a579.yaml
- research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
- research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
- research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.md
- research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.md
limitations:
- The species example covers the pond isolate in the 1995 description. Only the abstract
  was available here. The species identifier does not establish the identity of later
  experimental cultures.
- The feeding observation and the response to other stimuli have different contexts.
  The reported speeds cannot define a universal threshold.
- The check included article text and the images on pages 4, 8, 9 and 10 of the tubulin
  study. The earlier papers and the two comparisons were read as abstracts. The material
  does not identify a driver for shortening of the whole projection in the named pond
  isolate.
- Three archived local receipts recorded pending publication. Registration of the
  other three objects remains unverified. All checks used local material.
tags:
- microbiology
- heliozoa
- axopodia
```
