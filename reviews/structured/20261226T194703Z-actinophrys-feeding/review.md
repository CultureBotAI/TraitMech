# What contracts during feeding in Actinophrys sol?

- Review: 20261226T194703Z-actinophrys-feeding
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T19:38:51Z
- Finished UTC: 2026-12-26T19:47:03Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The feeding observation supports Actinophrys sol as an example. An isolated fraction contracts, but unrelated proteins can accompany it. The force measurement in Echinosphaerium leaves the driver in Actinophrys unresolved.

## Scope And Provenance

Check the taxonomic identity and interpretation of the feeding observation and the evidence for the source of force in Actinophrys sol.

Selection: A local taxonomy snapshot permits independent verification of the organism in the feeding report and a comparison with the isolated fraction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 22ec488ef436276aaa3787580a6d24740fb2b15d.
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
| audit uniprot | passed | True | traitmech:000682 | The incremental audit reused the checked inventory. The reviewed record introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000682 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000682 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000682 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000682 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000682 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000682 | All 363 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations, rendered pages and the axopodial contraction writer. |
| history recheck | passed | True | traitmech:000682 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000682 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000682 | The structural canonical example audit passed with live resolution disabled. Both examples were checked separately against the local taxonomy snapshot. |
| discussion and provenance tests | passed | True | traitmech:000682 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000682 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The definition, hierarchy and supporting quotations are unchanged. |
| source check | passed | True | traitmech:000682 | Verified the four article identities, matched three abstract passages and checked the species and genus against the local taxonomy. |
| product comparison | passed | True | traitmech:000682 | The page and discussion index agree with the YAML. Only the example count changed in the priority row. The graph audit remains unchanged. |
| qc | passed | True | traitmech:000682 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000682 | The 114 recorded inputs matched their Git blobs. |
| species labels | passed | True | traitmech:000682 | All 945 examples resolved. The 91 label differences were identical in the two versions. Neither example for this record has a label difference. |
| Two corpus priority assertions | failed | False | traitmech:000682 | Two assertions in tests/test_trait_priority.py at lines 96 and 148 expect zero recommendations to combine records. Both fail on the parent and edited corpora. The remaining tests in this file were outside this comparison. |
| priority baseline | passed | True | traitmech:000682 | Rebuilt the priority data and the rendered table for both revisions. Both had the same 20 pH and salinity recommendations. Only the example count changed in the target row. |

## Scientific And Domain Assessments

### Which observation belongs to this record?

identity: supported. Targets: traitmech:000682.

Rapid shortening of the axopodium during food uptake fits the definition. A change in a subcellular structure or a stalk alone would not establish it.

### What does the species name establish?

evidence: supported. Targets: traitmech:000682.

The name in the 2001 article matches the species in the ontology. Its abstract gives neither a strain designation nor the speed of the feeding response.

### What contracted in the second study?

scope: supported. Targets: traitmech:000682.

The authors measured an isolated fraction. Its behavior makes it relevant to the tubule hypothesis, but its composition cannot assign the force to a particular protein.

### Can the measured forces be assigned to Actinophrys sol?

evidence: supported. Targets: traitmech:000682.

The needle study names Echinosphaerium. The mention of an individual species in the later comparison does not resolve the original material.

### Do the tubules cause shortening of the projection?

graph: unknown. Targets: traitmech:000682.

The observed changes accompany feeding. The extract contracts, and the tubules can regain their shape after cold exposure. The evidence leaves the contribution of these structures to the force in the intact projection open.

## Findings

### force-source: The force that shortens the intact axopodium remains unresolved

major / open / confirmed; issue key: axopodial-contraction-source-of-force.

The source of force in a feeding Actinophrys cell cannot be inferred from a parallel change in tubule shape, the contraction of a mixed fraction or force measurements in another genus.

## Recommended Actions And Acceptance Checks

### review-force

Review direct evidence linking a source of force to movement of the intact projection in a single named organism.

- Distinguish shortening of the projection from local granulation, changes in an extract and contraction of the stalk.
- Require evidence for each causal link in the selected species. A molecular claim also needs a verified protein example.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/rapid_axopodial_contraction.yaml; Definition, examples and open discussions | supports | The record concerns rapid shortening of a projection during feeding or stimulation. It now documents two species and separates the observations for each. |
| parent | data/traits/physiology/cellular_contraction.yaml; Definition of cell body or cytoplasmic projection contraction | supports | The parent permits contraction of the body or a projection. This child specifically concerns axopodia. |
| previous | reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml; Finding on the origin of force | context_only | The earlier review distinguishes the onset of axopodial shortening from changes in the length of the stalk. It leaves the source of force open. |
| manifest | research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json; Entry for the isolated fraction | supports | The earlier inventory identifies the PubMed XML for the study of the precipitate in Actinophrys sol. Its bytes match the retained source. |
| feeding | DOI:10.1111/j.1550-7408.2001.tb00187.x; Abstract, PMID 11596916, opening two sentences | supports | Kinoshita et al. identify Actinophrys sol and describe the tubules shortening when the axopodia contract during feeding. The species example is restricted to this observation. |
| recovery | DOI:10.1111/j.1550-7408.2001.tb00187.x; Abstract, PMID 11596916, recovery from cold | supports | The authors saw the granular material regain an elongated appearance. This concerns recovery under a separate condition. It does not give a time course for feeding. |
| fraction | DOI:10.1002/cm.20106; Abstract, PMID 16362955, reversible contraction | supports | Arikawa et al. describe an isolated precipitate from the same species that repeatedly contracted and relaxed with changes in calcium availability. The endpoint is movement of that material outside the cell. |
| composition | DOI:10.1002/cm.20106; Abstract, PMID 16362955, composition and added proteins | supports | The fraction contained many proteins and retained an added protein. Co-occurrence in the precipitate does not establish which component supplies force. |
| force | DOI:10.1016/S0932-4739(11)80007-6; Abstract, PMID 23195343, comparison of contraction with slow retraction | context_only | The authors estimate much greater force during rapid shortening in Echinosphaerium. The abstract gives the genus. It cannot supply a species assignment for this study or a force measurement in Actinophrys. |
| comparison | doi:10.4467/16890027ap.20.001.12157; Page 2, opening comparison of actinophryids and centrohelids | context_only | The introduction mentions earlier studies on two actinophryids. The article examines Raphidocystis contractilis. It provides no basis for assigning the Echinosphaerium force observations to a particular species. |
| taxonomy | http://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:238771 and NCBITaxon:238770 | supports | Actinophrys sol is the species label. Its parent is the genus Actinophrys. The record and the taxonomic entry agree without a change of name. The species label cannot identify the isolate. |
| search | Local source inventory and archived literature; Species names, axopodia, tubules and publication identifiers | unknown | The records located here distinguish the feeding response, the isolated material and the separate force study. The reviewed sources leave the mechanical coupling in a living cell unresolved. |

## Limits And Additional Notes

- The abstract describing feeding in Actinophrys sol does not identify an isolate or report the contraction speed.
- The isolated precipitate contains many proteins. Its contraction does not identify the force generator in the living cell.
- The force study names Echinosphaerium at genus level in its abstract. The species in other reports cannot be assigned to that preparation.
- Three primary reports were available as abstracts. The comparison in Ikeda et al. is introductory context. Local text coverage is incomplete.
- Two existing priority assertions about combining records still fail on both versions. All 91 differences in example labels are unchanged and outside this record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T194703Z-actinophrys-feeding
kind: record
repository: CultureBotAI/TraitMech
title: What contracts during feeding in Actinophrys sol?
started_at: '2026-12-26T19:38:51Z'
finished_at: '2026-12-26T19:47:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the species name, the three original abstracts,
    the later comparison, and the record and generated outputs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The feeding observation supports Actinophrys sol as an example. An isolated
  fraction contracts, but unrelated proteins can accompany it. The force measurement
  in Echinosphaerium leaves the driver in Actinophrys unresolved.
scope:
  description: Check the taxonomic identity and interpretation of the feeding observation
    and the evidence for the source of force in Actinophrys sol.
  selection: A local taxonomy snapshot permits independent verification of the organism
    in the feeding report and a comparison with the isolated fraction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000682
  exclusions:
  - target: Strain identity and absolute speed for the Actinophrys feeding response
    reason: The primary abstract does not specify either. The later summary is insufficient
      for those assignments.
  - target: A common mechanism across heliozoans
    reason: The earlier comparisons address distinct species, responses and structures.
source:
  git_revision: 22ec488ef436276aaa3787580a6d24740fb2b15d
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: a4dad101f9b2e05ac01c573fb291dae8e6dd4a90f8c780b08a958bb6256186e4
    role: context
  - path: app/dashboard/priority.json
    sha256: 1236bda868f1ef14f13b1a0d5918d7d9b4098f971d9a4063bb2acddd10669910
    role: context
  - path: app/discussions/data.js
    sha256: db33a1a4020606b633cc89670685596dbb65c979ef83244c4e02fed5520d9824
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
    sha256: 39dbab70204d5085c1f278295880b9baebf6fe3027d87621d22ca68eb767e246
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 5cd6d3ea4a4cd13b9b3896d549bb1229960602c780087d56c60a073103310902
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
  - path: history/records/rapid_axopodial_contraction/2026-12-26T104109Z-codex-0a46c7.yaml
    sha256: 3bed6a9877f00875f0aede249396406c2ba22e1aa1db7ac5789c3c89d33b8a30
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T194131Z-codex-c9b959.yaml
    sha256: d6fd0829344e0abfa278ebac8673612f11335ef20baafc21b1e8b4c443e9dfc2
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
    sha256: 46cef64c0637b53c4021e194020d4c1207541666284187be95fe34afe3b981c6
    role: context
  - path: pages/category/ecology.html
    sha256: 8d1ffb1f84f44f90d7285c0d170792bbf483f395903a261ccdae28e136796ec0
    role: context
  - path: pages/category/environment.html
    sha256: 58379347b31c2e5b2e310db8eb384f56726f2b05d304f2d08973e6d18d3182ee
    role: context
  - path: pages/category/genomics.html
    sha256: 7c8dbecba8414b20caac1e88542fa2babd91d595ac1bce6cac4c8fd582e55ddd
    role: context
  - path: pages/category/metabolism.html
    sha256: c36775c8d05ff77fa9e883e048976d388b55678fe8add4b05eb4b818e7664d7d
    role: context
  - path: pages/category/morphology.html
    sha256: 0aedc45e3bdf584787e49ca2dfc488f562822fe3758cf3c7983373974134c3c8
    role: context
  - path: pages/category/observation.html
    sha256: ae105eb90aae2480c0df199182299491437568f46fb0f56ce13c10c457dc6e78
    role: context
  - path: pages/category/other.html
    sha256: 8526ba27369c5ea44df440629e6e7cc9468fc94896e7a7b6f4edee00cf7c568b
    role: context
  - path: pages/category/physiology.html
    sha256: a3fc4a0fb31b6aa82a4058e399f1dd1ef71d244e223fb34155288a3619a4a58e
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 782c4ba5c15899dd1f9ffa60d5b487853782d83729d8baec285a8787d990d57a
    role: context
  - path: pages/category/upper.html
    sha256: 399a57e099888748959988ee25f5f4d43ee1bad5eccff3853d7aa34fddca65d7
    role: context
  - path: pages/data/traits.json
    sha256: 479bb6cd3a2cc9cbc91d33f2b39f1ac6534068536add1da5052c2ab0c71743c0
    role: context
  - path: pages/graph.html
    sha256: 47c4e60c1cd77cedf110ffd87a531f55f4647d29e9bd30a13e6121d5e3078613
    role: context
  - path: pages/index.html
    sha256: 706f97fb6a044d617575171c49df333c578b9c29724bd5cb33ac902c576911ec
    role: context
  - path: pages/map.html
    sha256: f5aadb782fa288c4835bc7d9f5fc3a90390b60592320d41f5ae4cdb5627dd21b
    role: context
  - path: pages/sequence-map.html
    sha256: ddd93ece10c8a1b4c15320236ba5f4b9bf85b0fe71586ca6a13fd04ae52e003a
    role: context
  - path: pages/traits/physiology/rapid_axopodial_contraction.html
    sha256: 8ad6c8df774aa99ce559191e58a2bfae948e5009b122dd16b63e1b58f508e48b
    role: context
  - path: pages/umap.html
    sha256: 376873adcd4618125b0923b522cb054333b6edd0d96db8aaa9fc9d3e46b41f5c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 03e11e35a37433f317a245daf577195322e4039fff766c5ca39c222d68088028
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1a6de13f57a214c362ace0b4343fd634aaf369cad5e1480a24ced3c96c0d156a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-15.md
    sha256: ae55dcf3877cd6d23eed8474de7183455844379e69406a7c0e5eabcea1b76704
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-15.json
    sha256: af8059975937e9ef53d826f593ab9877dc58fd74d1714f5bfdf8d8b453d6c892
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-26.json
    sha256: 6e4dd24fad515fb6d6a2ae04f706097f1353928665c104125bdfae3fa7641a1b
    role: context
  - path: research/rapid_axopodial_contraction-example-research-2026-12-26.md
    sha256: 8711b96b184f1788154ead406f31ec3b12bc6c69cfdff3642e4f1b00ba270165
    role: context
  - path: research/rapid_axopodial_contraction-example-sources-2026-12-26.json
    sha256: 40ad4f51f32d8a445bc1019d23ed349df2c419623bd62cb54da45f690b0c60a3
    role: context
  - path: research/rapid_axopodial_contraction-force-research-2026-12-26.md
    sha256: 02f25d998f6d2f8b338c9ca26b886e38668c1d0bfdf6293f74564ae9168464e2
    role: context
  - path: research/rapid_axopodial_contraction-force-sources-2026-12-26.json
    sha256: 089254031137007762dd0ac286303441880d0227cee077e33acf0c5bb71ae6cc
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
  - path: research/rapid_axopodial_contraction-timing-research-2026-12-26.md
    sha256: 2f9f32abd9c69967e85dd1095451e906fe398b53de63c0c9a5ee8d4fb5247d17
    role: context
  - path: research/rapid_axopodial_contraction-timing-sources-2026-12-26.json
    sha256: f899f6222111d04500593b37ba9c64d18f64086426f7370088d51cdc719a0d4f
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.md
    sha256: 6af6e8099054f81b6424e64745b61917c27fa2bb392cf4e713b17f8bf72e744d
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.yaml
    sha256: d3a232325ea2e5742ff0abae92fe0e57b60b60b1551e893e921e67fc81f7db21
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.md
    sha256: 08086bb8b5daa2f513a9ea051106d5578d3628fc963dfa5d47b2e30df19e9398
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml
    sha256: 219c4edbc8ba51cdd3d0a94eae16576d352b156b6295161f8cb53c5424e6d8c7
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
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
  path: data/traits/physiology/rapid_axopodial_contraction.yaml
  target_id: traitmech:000682
  label: rapid axopodial contraction
  ownership_note: Check the organism names used in the force and contractile tubule
    reports. Determine what the measurements show about the driver of rapid shortening
    in each taxon.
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
  summary: The incremental audit reused the checked inventory. The reviewed record
    introduces no protein or accession.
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
    an adapter. The correspondence policies, targets and exceptions were unchanged.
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
  summary: The dashboard reflects the new curation timestamp and 963 records with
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
  summary: All 363 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations, rendered pages and the axopodial contraction writer.
  target_ids:
  - traitmech:000682
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_axopodial_contraction_trait.py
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
  summary: The structural canonical example audit passed with live resolution disabled.
    Both examples were checked separately against the local taxonomy snapshot.
  target_ids:
  - traitmech:000682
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
  - traitmech:000682
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The definition,
    hierarchy and supporting quotations are unchanged.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-force-m5-v1709/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the four article identities, matched three abstract passages and
    checked the species and genus against the local taxonomy.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-force-m5-v1709/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page and discussion index agree with the YAML. Only the example count
    changed in the priority row. The graph audit remains unchanged.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-force-m5-v1709/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000682
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 114 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-force-m5-v1709/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: species-labels
  name: species labels
  status: passed
  required: true
  summary: All 945 examples resolved. The 91 label differences were identical in the
    two versions. Neither example for this record has a label difference.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-force-m5-v1709/resolve.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two corpus priority assertions
  status: failed
  required: false
  summary: Two assertions in tests/test_trait_priority.py at lines 96 and 148 expect
    zero recommendations to combine records. Both fail on the parent and edited corpora.
    The remaining tests in this file were outside this comparison.
  target_ids:
  - traitmech:000682
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the priority data and the rendered table for both revisions. Both
    had the same 20 pH and salinity recommendations. Only the example count changed
    in the target row.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-force-m5-v1709/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/rapid_axopodial_contraction.yaml
  locator: Definition, examples and open discussions
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: The record concerns rapid shortening of a projection during feeding or
    stimulation. It now documents two species and separates the observations for each.
  snapshot_sha256: 5cd6d3ea4a4cd13b9b3896d549bb1229960602c780087d56c60a073103310902
- evidence_id: parent
  kind: record_content
  reference: data/traits/physiology/cellular_contraction.yaml
  locator: Definition of cell body or cytoplasmic projection contraction
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: The parent permits contraction of the body or a projection. This child
    specifically concerns axopodia.
  snapshot_sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
- evidence_id: previous
  kind: record_content
  reference: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml
  locator: Finding on the origin of force
  accessed_at: '2026-12-26T19:47:03Z'
  support: context_only
  summary: The earlier review distinguishes the onset of axopodial shortening from
    changes in the length of the stalk. It leaves the source of force open.
  snapshot_sha256: 219c4edbc8ba51cdd3d0a94eae16576d352b156b6295161f8cb53c5424e6d8c7
- evidence_id: manifest
  kind: record_content
  reference: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
  locator: Entry for the isolated fraction
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: The earlier inventory identifies the PubMed XML for the study of the precipitate
    in Actinophrys sol. Its bytes match the retained source.
  snapshot_sha256: b4d4b7614389e269de003435ca97c35056900c1fef1705a69e9550b6a8ff905d
- evidence_id: feeding
  kind: primary_source
  reference: DOI:10.1111/j.1550-7408.2001.tb00187.x
  locator: Abstract, PMID 11596916, opening two sentences
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: Kinoshita et al. identify Actinophrys sol and describe the tubules shortening
    when the axopodia contract during feeding. The species example is restricted to
    this observation.
  snapshot_sha256: f76628e1b5a3498347a0f8bab43ba969db9fbf2f154ed36d970484f8008d045c
- evidence_id: recovery
  kind: primary_source
  reference: DOI:10.1111/j.1550-7408.2001.tb00187.x
  locator: Abstract, PMID 11596916, recovery from cold
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: The authors saw the granular material regain an elongated appearance. This
    concerns recovery under a separate condition. It does not give a time course for
    feeding.
  snapshot_sha256: f76628e1b5a3498347a0f8bab43ba969db9fbf2f154ed36d970484f8008d045c
- evidence_id: fraction
  kind: primary_source
  reference: DOI:10.1002/cm.20106
  locator: Abstract, PMID 16362955, reversible contraction
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: Arikawa et al. describe an isolated precipitate from the same species that
    repeatedly contracted and relaxed with changes in calcium availability. The endpoint
    is movement of that material outside the cell.
  snapshot_sha256: 16daec234e773a015db15b96f1e01308da6472f7b167d2a3c12ffb9ad532b938
- evidence_id: composition
  kind: primary_source
  reference: DOI:10.1002/cm.20106
  locator: Abstract, PMID 16362955, composition and added proteins
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: The fraction contained many proteins and retained an added protein. Co-occurrence
    in the precipitate does not establish which component supplies force.
  snapshot_sha256: 16daec234e773a015db15b96f1e01308da6472f7b167d2a3c12ffb9ad532b938
- evidence_id: force
  kind: primary_source
  reference: DOI:10.1016/S0932-4739(11)80007-6
  locator: Abstract, PMID 23195343, comparison of contraction with slow retraction
  accessed_at: '2026-12-26T19:47:03Z'
  support: context_only
  summary: The authors estimate much greater force during rapid shortening in Echinosphaerium.
    The abstract gives the genus. It cannot supply a species assignment for this study
    or a force measurement in Actinophrys.
  snapshot_sha256: 5a2311c8135b3facf1d9f22fe453caf464b1e4e26ffb7be23e494e12b931b876
- evidence_id: comparison
  kind: primary_source
  reference: doi:10.4467/16890027ap.20.001.12157
  locator: Page 2, opening comparison of actinophryids and centrohelids
  accessed_at: '2026-12-26T19:47:03Z'
  support: context_only
  summary: The introduction mentions earlier studies on two actinophryids. The article
    examines Raphidocystis contractilis. It provides no basis for assigning the Echinosphaerium
    force observations to a particular species.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: taxonomy
  kind: database
  reference: http://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:238771 and NCBITaxon:238770
  accessed_at: '2026-12-26T19:47:03Z'
  support: supports
  summary: Actinophrys sol is the species label. Its parent is the genus Actinophrys.
    The record and the taxonomic entry agree without a change of name. The species
    label cannot identify the isolate.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: search
  kind: search
  reference: Local source inventory and archived literature
  locator: Species names, axopodia, tubules and publication identifiers
  accessed_at: '2026-12-26T19:47:03Z'
  support: unknown
  summary: The records located here distinguish the feeding response, the isolated
    material and the separate force study. The reviewed sources leave the mechanical
    coupling in a living cell unresolved.
  snapshot_sha256: ca94a165fe6bb63bd4a786c247b276915304b1274baf079eb370dc5ef237fcf9
  search_scope: Searched 4,966 worktree text extractions with hidden and ignored files
    included, and 1,486 additional local catalog objects. The search covered species
    names, publication identifiers and contraction terminology. Short text layers,
    missing local objects, large files, binary formats and scans limit coverage.
assessments:
- assessment_id: identity
  area: identity
  topic: Which observation belongs to this record?
  outcome: supported
  summary: Rapid shortening of the axopodium during food uptake fits the definition.
    A change in a subcellular structure or a stalk alone would not establish it.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - record
  - parent
  - feeding
  - previous
- assessment_id: organism
  area: evidence
  topic: What does the species name establish?
  outcome: supported
  summary: The name in the 2001 article matches the species in the ontology. Its abstract
    gives neither a strain designation nor the speed of the feeding response.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - taxonomy
  - feeding
- assessment_id: scale
  area: scope
  topic: What contracted in the second study?
  outcome: supported
  summary: The authors measured an isolated fraction. Its behavior makes it relevant
    to the tubule hypothesis, but its composition cannot assign the force to a particular
    protein.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - manifest
  - fraction
  - composition
- assessment_id: species
  area: evidence
  topic: Can the measured forces be assigned to Actinophrys sol?
  outcome: supported
  summary: The needle study names Echinosphaerium. The mention of an individual species
    in the later comparison does not resolve the original material.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - force
  - comparison
  - taxonomy
- assessment_id: mechanism
  area: graph
  topic: Do the tubules cause shortening of the projection?
  outcome: unknown
  summary: The observed changes accompany feeding. The extract contracts, and the
    tubules can regain their shape after cold exposure. The evidence leaves the contribution
    of these structures to the force in the intact projection open.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - feeding
  - recovery
  - fraction
  - composition
  - search
findings:
- finding_id: force-source
  issue_key: axopodial-contraction-source-of-force
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The force that shortens the intact axopodium remains unresolved
  description: The source of force in a feeding Actinophrys cell cannot be inferred
    from a parallel change in tubule shape, the contraction of a mixed fraction or
    force measurements in another genus.
  target_ids:
  - traitmech:000682
  field_paths:
  - causal_graphs
  - discussions#axopodial-contraction-actinophrys-force
  evidence_ids:
  - feeding
  - recovery
  - fraction
  - composition
  - force
  - comparison
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rapid_axopodial_contraction.yaml
    role: authoritative trait record
actions:
- action_id: review-force
  description: Review direct evidence linking a source of force to movement of the
    intact projection in a single named organism.
  finding_ids:
  - force-source
  target_ids:
  - traitmech:000682
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rapid_axopodial_contraction.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish shortening of the projection from local granulation, changes in an
    extract and contraction of the stalk.
  - Require evidence for each causal link in the selected species. A molecular claim
    also needs a verified protein example.
links:
- research/rapid_axopodial_contraction-force-sources-2026-12-26.json
- research/rapid_axopodial_contraction-force-research-2026-12-26.md
- history/records/rapid_axopodial_contraction/2026-12-26T194131Z-codex-c9b959.yaml
- research/rapid_axopodial_contraction-example-sources-2026-12-26.json
- research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
- research/rapid_axopodial_contraction-timing-sources-2026-12-26.json
- reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml
- data/traits/physiology/cellular_contraction.yaml
limitations:
- The abstract describing feeding in Actinophrys sol does not identify an isolate
  or report the contraction speed.
- The isolated precipitate contains many proteins. Its contraction does not identify
  the force generator in the living cell.
- The force study names Echinosphaerium at genus level in its abstract. The species
  in other reports cannot be assigned to that preparation.
- Three primary reports were available as abstracts. The comparison in Ikeda et al.
  is introductory context. Local text coverage is incomplete.
- Two existing priority assertions about combining records still fail on both versions.
  All 91 differences in example labels are unchanged and outside this record.
tags:
- microbiology
- axopodia
- protists
```
