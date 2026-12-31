# Naphthol AS-BI activity and the two standard phosphatase readings

- Review: 20261228T054021Z-as-bi-phosphate-profiles
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T05:26:27Z
- Finished UTC: 2026-12-28T05:40:21Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Four AS-BI positive strains span all four combinations of acid and alkaline phosphatase readings. Neither test identifies the AS-BI catalyst. A phenolic product is structurally plausible and lacks direct confirmation in the reviewed panels.

## Scope And Provenance

Examine the assay evidence and the reaction assignment for Naphthol AS-BI phosphohydrolase activity.

Selection: The open graph question requires a distinction between substrate-specific evidence and general phosphatase measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8480863d830d7dbff308a28dea9119b36234fddc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000174 | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml | maintained | naphthol-AS-BI-phosphohydrolase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000174 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000174 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000174 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000174 | Both open discussions have three additional pieces of evidence each. |
| validate history | passed | True | traitmech:000174 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000174 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000174 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000174 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000174 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000174 | All 418 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000174 | All 2,056 history links passed. |
| strict recheck | passed | True | traitmech:000174 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000174 | All 998 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000174 | The valid record passed. Validation rejected an omitted reference, invalid support, an unknown evidence field and a missing example taxon. |
| source check | passed | True | traitmech:000174 | All 31 excerpts matched. Eight are new. Independent table parsing confirmed the Treponema columns and the Geminicoccus acid result. |
| rendered | passed | True | traitmech:000174 | The export contains exactly the updated record. The two discussion entries and nine top-level citations match the YAML. |
| taxonomy | passed | True | traitmech:000174 | All 998 example IDs resolved, and all five labels on the target matched. The 88 existing label differences concern other records. |
| qc | passed | True | traitmech:000174 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000174 | All 159 input files matched the source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000174 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000174 | Only the example count for this trait changed. Its priority action is still to build a causal graph. |

## Scientific And Domain Assessments

### What does the test identify?

identity: supported. Targets: traitmech:000174.

The record describes activity with Naphthol AS-BI phosphate. The phenotype parent remains appropriate. A protein name, another reporter or a phosphoamidase label would change the claim.

### Which result supports the new example?

evidence: supported. Targets: traitmech:000174.

Zou et al. explicitly identify AF73-05CM02ᵀ and both deposits. A single positive AS-BI result among the nineteen activities distinguishes this profile. The other four example records retain their prior evidence.

### Do the other two positive readings have to accompany AS-BI activity?

evidence: supported. Targets: traitmech:000174.

Each combination of the other two readings occurs. The two Treponema rows agree with the text after accounting for the omitted control. The four selected strains cannot support a prevalence estimate.

### How should weak or conflicting observations enter the comparison?

consistency: concern. Targets: traitmech:000174.

A weak reaction is a separate reported grade. The internally inconsistent SPO723 result remains outside the four-strain table and the example list.

### Which comparison changes only the reporter in the reading table?

scope: supported. Targets: traitmech:000174.

Tests 11 and 12 list the same acidic pH with different substrates. The common substrate in tests 2 and 11 instead allows a comparison between two pH values. The articles need not have used the same kit lot.

### Does the generic reaction provide an exact match?

grounding: supported. Targets: traitmech:000174.

The hydroxy group predicted after phosphate cleavage is phenolic. RHEA:15017 assigns its generic product to an alcohol class that specifies a saturated carbon. The related glucuronide gives structural context alone. The other two reactions have different substrates.

### Do these observations identify a catalyst?

graph: unknown. Targets: traitmech:000174.

The readings cannot distinguish a single broad-specificity enzyme from several enzymes. The AphA reporter is different. The exact AS-BI products and a corresponding microbial catalyst remain unverified.

### What was checked directly?

provenance: supported. Targets: traitmech:000174.

The five article XML files, manufacturer table, archived AphA extraction and two database releases support eight new excerpts or constrain their interpretation. The previous 23 excerpts also matched their archived sources. The complete export, page and discussion data agree.

## Findings

### specificity: The AS-BI result does not identify the responsible protein

minor / open / confirmed; issue key: as-bi-phosphate-substrate-specificity.

The four profiles exclude a requirement for either positive phosphatase reading. The exact product and enzyme remain unassigned. A generic reaction cannot supply that missing link.

## Recommended Actions And Acceptance Checks

### verify-reporter-identity

Assess additional archived evidence for a named microbial catalyst acting on the specified AS-BI phosphate and for the identity of the released products.

- Require an unambiguous link between the protein and AS-BI phosphate in the same system.
- Distinguish authentic products from color, generic reaction classes and measurements on other substrates.
- Keep the SPO723 result unresolved unless independent evidence explains the discrepancy.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml; Definition, evidence, examples and both discussions | supports | The same named reporter defines the phenotype throughout. Five examples have direct observational support. The record makes no protein assignment. |
| previous | reviews/structured/20261227T190105Z-naphthol-reaction-identity/review.yaml; Previous reaction identity review | supports | The prior review distinguishes phosphorus–oxygen cleavage from the reaction suggested by the phosphoamidase label. |
| comparison | research/naphthol_as_bi_phosphohydrolase_activity-panel-research-2026-12-28.md; Strain table, weak results and reaction comparison | supports | The four chosen strains illustrate the four combinations. Three additional weak positives and one contradiction are treated separately. |
| manifest | research/naphthol_as_bi_phosphohydrolase_activity-panel-sources-2026-12-28.json; Primary passages, reaction participants and equation search | supports | The source locations link each new excerpt to its original material. The equation query tests a finite set of names. |
| display | pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html; Example list and discussions | supports | The rendered page preserves the type deposits and unresolved status of both questions. |
| zou | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7937921/fullTextXML; Species description, API ZYM results and type deposits | supports | The species description lists AS-BI as the one positive activity. The acid and alkaline phosphatase readings are both negative. The deposits refer to the same type strain. |
| bel | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8604162/fullTextXML; Table 1, legend and study-specific comparison | supports | The first two strains share the acid and AS-BI positives. Only RCC2812ᵀ is positive for alkaline phosphatase. The text identifies the substrate abbreviated in the table. |
| park | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12080928/fullTextXML; Shared activity statement and species description of Nesiotobacter zosterae | partial | The general statement and the Nesiotobacter zosterae description give opposite AS-BI results for SPO723ᵀ. |
| jiang | DOI:10.3389/fmicb.2022.1034816; Table 1, its footnote and the Geminicoccus flavidas description | supports | The strain column for CPCC 101082ᵀ has a negative acid result. The species description reports alkaline phosphatase and AS-BI activity. |
| soil | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML; Table 2, key and results | supports | Table 2 distinguishes weak AS-BI activity from both positive phosphatase readings in isolates 3, 7 and 11. |
| apha | https://hdl.handle.net/2108/37930#page=1; Competition assays in the archived text extraction | partial | The competition reporter in the archived AphA extraction is p-nitrophenyl phosphate. It does not establish AS-BI turnover. |
| chebi | https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo; ChEBI 254 definitions and structures for the five indicated terms | partial | The aromatic carbon attached to the reporter oxygen matters. Alcohols and phenols have different definitions. CHEBI:90145 supplies a structural comparison with a glucuronide. |
| insert | https://labware.saccosystem.com/download-pdf/10729/l020673.pdf; Page 6, tests 2, 11 and 12 | supports | Strip tests 2 and 11 share the simple substrate. The ditto mark in the pH column at test 12 carries forward the acidic pH of test 11. |
| rhea | https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RHEA:12977, RHEA:15017 and RHEA:21664 with their sides, participants and compound links | partial | The generic ester equation links to CHEBI:30879. Neither the phosphoamidase reaction nor the separate p-nitrophenyl phosphate reaction identifies the AS-BI substrate. |

## Limits And Additional Notes

- This is an author self-review. It covers existing local evidence.
- The comparison is qualitative. Supplementary Tables S3 and S1C were unavailable for this review. The AphA evidence uses a text extraction.
- The reaction search used specific equation name patterns. Chemical class definitions and the structural comparison do not constitute product identification.
- Two optional priority tests fail on both revisions. The offline product check skipped 122 entries without adapters.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T054021Z-as-bi-phosphate-profiles
kind: record
repository: CultureBotAI/TraitMech
title: Naphthol AS-BI activity and the two standard phosphatase readings
started_at: '2026-12-28T05:26:27Z'
finished_at: '2026-12-28T05:40:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the source documents, parsed the data
    tables independently and compared the committed record with its rendered outputs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Four AS-BI positive strains span all four combinations of acid and alkaline
  phosphatase readings. Neither test identifies the AS-BI catalyst. A phenolic product
  is structurally plausible and lacks direct confirmation in the reviewed panels.
scope:
  description: Examine the assay evidence and the reaction assignment for Naphthol
    AS-BI phosphohydrolase activity.
  selection: The open graph question requires a distinction between substrate-specific
    evidence and general phosphatase measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000174
  exclusions:
  - target: Enzyme or product assignment from panel color alone
    reason: The panel provides no molecular identification of the active catalyst
      or product.
source:
  git_revision: 8480863d830d7dbff308a28dea9119b36234fddc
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
    sha256: 0b281ef6584323be46728c76d41ce45f792ef550bc4ac1267ceebeca7c5c6944
    role: context
  - path: app/dashboard/priority.json
    sha256: bc7dbc0f4444eee3186164393baba04f379d1203cde53836a32842145deca4f3
    role: context
  - path: app/discussions/data.js
    sha256: e958bef64285578543f333cf286c8bc460c624fe5aefd5f53c3cc0f850b5830f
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
    sha256: 65a90f686365a8e47b06b6b97289b95986be2c61688a2c32c87d591d4a1ad79b
    role: context
  - path: data/traits/other/punctiform_colony.yaml
    sha256: a49a656b2a11a40577c40e7505c0cae6993aae40233be26125af6a754ad83b7f
    role: context
  - path: data/traits/physiology/acid_phosphatase_activity.yaml
    sha256: f46f392bc5a66f005e6eb45b3737c21ff1f5255a5153b752095a86585d79ce95
    role: context
  - path: data/traits/physiology/alkaline_phosphatase_activity.yaml
    sha256: f7ea077a2c105edb73eb6276dc2d013b7321858eacedfc7fcc23e9f36ad91ada
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 1b73448bb34c8827115910207ba85aa8e66206d2747a62298d5938b2248f8201
    role: context
  - path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    sha256: 56a462dad9d754e0fd9791ad2ba8b6acfd0e3463990c9c318b9c0e0d3ebe1d19
    role: target
  - path: data/traits/physiology/valine_arylamidase_activity.yaml
    sha256: 285a67a225912d9e5856a459e1717fad69b104bce2f43e4a6e1c674c43305506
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
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-09-12T150952Z-codex-886c4b.yaml
    sha256: d9b9797cb2aacea297456dcd2defed81053b67ae5ab49cb04de678b86431c956
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-13T152510Z-codex-ed008b.yaml
    sha256: 740160bd0da82f41262872af21f6ca92935c408b0acddde62c28cfe22d061916
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-26T121119Z-codex-177159.yaml
    sha256: 30de6e1c9f0a554431dead17fe9172973d1f7288fc8847c32f7f1b64bf821b10
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T010458Z-codex-057ff7.yaml
    sha256: 3e1e49892c14f865bb31008fa54871af143843ecc477c18ec81b8d6e18dc910d
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T022244Z-codex-d80133.yaml
    sha256: 169417c9a8bbfbe552c791f19af27db639498977bfc8680bf01c089f2a1c1ff9
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T090608Z-codex-d972cf.yaml
    sha256: d852b3cbd0cf09e10ccb88aac5093c90b798bccce8a4ed36307a8ef1988615a8
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T185316Z-codex-c11be6.yaml
    sha256: d0029d12f0954ad31f8e3d79535d023546959fff879c3362abe44405d9169c1e
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-28T053258Z-codex-3c6519.yaml
    sha256: 5231e395d3046dc98f2b9e351e64250e05c803198070aebdd7159b7bfb79b40f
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
    sha256: b82950fdcf498c44d977efe24d9ca90ed8a6ff51adefd11177fb29c33a24090a
    role: context
  - path: pages/category/ecology.html
    sha256: 548f9b6a47b8b95bab6fe7aca0a4b06007797e2f8c715a2bcf010bdbca0047dc
    role: context
  - path: pages/category/environment.html
    sha256: 34e9a82fccda5b949488e5ff713d099b74017c6b0bc86d890c668974ee728e48
    role: context
  - path: pages/category/genomics.html
    sha256: ddebcf422f1f9613815698e9db053f080228544a0a9fd2cf3378a326d7daf961
    role: context
  - path: pages/category/metabolism.html
    sha256: d0078add4daa84c20223e8a6cff436669bb4ff980d3f63f760a8cb78e7028add
    role: context
  - path: pages/category/morphology.html
    sha256: 8f7280705784590b6942bd08156c06724f9424bbe66aece61801747c7dd692c0
    role: context
  - path: pages/category/observation.html
    sha256: 5f7d5f0bb05c9c746ebd313f1f904acc8306b5797d3f5e9071f868733d5e1a59
    role: context
  - path: pages/category/other.html
    sha256: 8f77cb31f1b89c37acf9ec1b4199660868303c9a9b4995dbdc3e26afa30cbe9b
    role: context
  - path: pages/category/physiology.html
    sha256: 66acf89caf94e54958baa76b99dd5f20ff59d9a5d3d6e479128189b0d8519430
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 7954536c3eb86f71885d7d2d45c30604b4dc849d535bafe53571ff2b3bb5d09c
    role: context
  - path: pages/category/upper.html
    sha256: c54d9c871c6cea730a666866876612d7b43c31b3d14e772f99a4d550884ab292
    role: context
  - path: pages/data/traits.json
    sha256: da2daa349e098dc20e9bfea95109a086501ffb4e6322f1501d63c96256d5ab0d
    role: context
  - path: pages/graph.html
    sha256: 3b47a8a96c688ee681b53e24895021e9b1d8cea8b86b5ebc3d8ae0d09627dd31
    role: context
  - path: pages/index.html
    sha256: 2a73fda55b98b176bdd8dc81910ae8da22c8265e6bfb2aea80e74a07d0c44bf5
    role: context
  - path: pages/map.html
    sha256: d8252606cc07bf40cddaf202ed2a270ea673bb0526ccab2e23d0074d05e3fcb7
    role: context
  - path: pages/sequence-map.html
    sha256: 12ffca815d11d596356f5d2e2af8a6b7b33664bc05dec825064d3dbd0cc5b8f4
    role: context
  - path: pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html
    sha256: dde326cdbbaf6b3cf1ab648e1fab9d89b50319a02cc3a827436a1218dbfd528c
    role: context
  - path: pages/umap.html
    sha256: 8f10e9c967ff513bc6c3fbf30e8b8cefa84ff72d7ef7e57028b94cfdff8efe7b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3017fb19a51725beb6abf0dabaaf21802dc0a6480f8167f9ba03e7479bba3cdd
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 97792626c86d84083bb59b5779218830ba09dac317b17d620e49c7244172f118
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b37d0e44ae49e16a92eda055050817ccba4a67691892fd3caf5116dd6bed19d6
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
  - path: research/acid_phosphatase_activity-amp-research-2026-12-28.md
    sha256: 3a96bf40fa6228f2deba6fcb6144cf765e6e0b4d5fc1a40f399d8f7596bec869
    role: context
  - path: research/acid_phosphatase_activity-amp-sources-2026-12-28.json
    sha256: 577bb83c37fe665d3571908f68498af07cd77dd4711449fb9ffeaeb399ba7cef
    role: context
  - path: research/acid_phosphatase_activity-causal-research-2026-12-12.md
    sha256: fae0028cede680a0969fc256209260720f3806e351f11c267b5b03a519d59f70
    role: context
  - path: research/acid_phosphatase_activity-causal-sources-2026-12-12.json
    sha256: 5fd95bf71d587e98884319e55e69487fe04ef8e715f57eae25d2cc6430ed95df
    role: context
  - path: research/alpha_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: 5af2332773b240c544f72a1429aea6d1e3a022a9a037ad778203133d435e8d31
    role: context
  - path: research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
    sha256: 82103102b767d9d380a594d170f54a0ab439c105ba96fe49789e1c8a9efa4663
    role: context
  - path: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
    sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: e5beb3716f47ea66e31adcb3ab21323d42f03725bb443bb874acdb636624d726
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 1d83f6565d72104f4c43bad49c9810198635d65a42ebf907ea3f98af1a9041c6
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
    sha256: cdcd3904689f01252e7f938493a53c581d5d09e9a2e098ccdc9f58853c223115
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-research-2026-12-27.md
    sha256: a7d5fe0e90b0256191c1e0a97e24895692e46047f6ffad66a3e5ce2a4908ca77
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json
    sha256: bcf0b305060af1759a67e777e47f6da5083d1bdc1ef8866278c6708c2526816d
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bonds-research-2026-12-27.md
    sha256: 423ce5d9fe9eec874fdf5a443b78db73a71e1dd287e2ffd016737d430add7d42
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json
    sha256: c74ece1aac7e01463aaf41593e481bc7aea1bc56e5b7e43d89ed70953ebb1514
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-research-2026-12-13.md
    sha256: 5289070de834fdeb98bb01ef08501d79d9bc3b0901bbee75228fb2a7376eb132
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-sources-2026-12-13.json
    sha256: f913e68c20a37df9970bdadc2295ad7e1b69c6442f4745607a453678183be5d9
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.json
    sha256: 58e4e30b33a3f0d445e5890cf34bb61c4ce4f271e3a998dd931240117ee29cf0
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.md
    sha256: 66a61c2344663717245936144c8a5c5c0775895bb7da14767fe27b4d9a247011
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-panel-research-2026-12-28.md
    sha256: 1004df3766728d15495f52054020baa5be0038d611f53299eda320b6a66e5f24
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-panel-sources-2026-12-28.json
    sha256: 9dc14a5ff4522de6e34e6ba15268f18d61b4b6c1618315d665f0b29b9bc77831
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-research-2026-12-26.md
    sha256: f07397f3d6e5e648cd187af5b36abf869a5625932cd51434165e0ff6f66fe44e
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-sources-2026-12-26.json
    sha256: 396584c3b8281986aca5e9a0b988a2de0067f7dc536d0ed1957cdb6e7c7173db
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-specificity-research-2026-12-27.md
    sha256: bc1404d631d50e5912fd4e851831955d12065c5ca7a41d38a954565370cb8c07
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json
    sha256: 4d2beb89532ac8530a53a2a7699e9340e823510ea3d609bd916a767c1531ae22
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-research-2026-12-27.md
    sha256: d9c606c445a89c229c4b909ae9ac1e2b318b83db6b9b3dd3e60eaab509eaf624
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-sources-2026-12-27.json
    sha256: 1169fb59456ae7e1c4efb66f23e0826cc54e93493d8334ab19f48a413b33e471
    role: context
  - path: research/punctiform_colony-causal-sources-2026-12-17.json
    sha256: c686213ec05c618e003266a3f70b2e9ad8909fb8849a1711303212ac1b0f02dc
    role: context
  - path: research/valine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: ee23a71e1398bab82e0e6cecb444364fb7cd4dcdb1f0c70c86331caab74fb8c2
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.md
    sha256: 104840cd716b132c0845d0568bdb69c3dfcfe48d085657dc8b82cdaa7308bd51
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.yaml
    sha256: ebcd6065df48f1b573a507b585e870c1517f110db046431c8bb6c9bb6e9209ea
    role: context
  - path: reviews/structured/20261226T121704Z-naphthol-stains/review.md
    sha256: 5c7311c7cbe7af9534e6948e6cf5faf1ced24f0c174d6f0955e29b2ace1a02ba
    role: context
  - path: reviews/structured/20261226T121704Z-naphthol-stains/review.yaml
    sha256: 9472b20e35c7d20eb64fa26f2a3311091ee1e9ad76933602fa8f6c2dc31b7913
    role: context
  - path: reviews/structured/20261227T011058Z-utex635-reporter-controls/review.md
    sha256: 83aa69e4c06aae851dee720b0c6bb26ebd8bf534b0dc31c74cc8bc7e89e13158
    role: context
  - path: reviews/structured/20261227T011058Z-utex635-reporter-controls/review.yaml
    sha256: d287d359517092c02d556c6d746851fd812eb863248dcc34b33cbc06e8b2de3b
    role: context
  - path: reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.md
    sha256: 5ef9c7a0c4f6e2269c1f3872f63b6622ec345e8347af53c43cee819187e1475d
    role: context
  - path: reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.yaml
    sha256: a6f66d050d4daa23690a2268ac2dea0fa0cdb24fab584b483c8cdc6a2c40b19b
    role: context
  - path: reviews/structured/20261227T091211Z-naphthol-bands-and-substrates/review.md
    sha256: 55e1aaec82e5d08d08394d4f47e48b23db1046ef3c29af994bef356eabf81132
    role: context
  - path: reviews/structured/20261227T091211Z-naphthol-bands-and-substrates/review.yaml
    sha256: e6417ec48bb901c114f04d2b4c02370c740c8839aa8af213ac360c5cbae6d232
    role: context
  - path: reviews/structured/20261227T190105Z-naphthol-reaction-identity/review.md
    sha256: 899fd8a7e06f50e3997b69fdaec6fa75bbf1ca2a4ba7860ad79b7097a7f6c473
    role: context
  - path: reviews/structured/20261227T190105Z-naphthol-reaction-identity/review.yaml
    sha256: 271fb4af63bb814939825709c3973a81fa6aa105dbbae52d0bc46def5008414b
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_naphthol_as_bi_phosphohydrolase_activity_trait.py
    sha256: 6fb5427921f09c6774187ac7dd2c1dd6114efb3711515ef829dc0f4091584296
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
  target_id: traitmech:000174
  path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  label: naphthol-AS-BI-phosphohydrolase activity
  ownership_note: Evaluate the candidate reaction and compare matched Naphthol AS-BI,
    acid and alkaline phosphatase results. Check whether the archived evidence establishes
    an enzyme or a particular reaction.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000174
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: Both open discussions have three additional pieces of evidence each.
  target_ids:
  - traitmech:000174
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000174
  command: just validate data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000174
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 418 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_curation_event.py tests/test_new_history_record.py
    tests/test_validate_history_links.py tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py
    tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: All 2,056 history links passed.
  target_ids:
  - traitmech:000174
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000174
  command: just validate-strict data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 998 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000174
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The valid record passed. Validation rejected an omitted reference, invalid
    support, an unknown evidence field and a missing example taxon.
  target_ids:
  - traitmech:000174
  command: Check the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 31 excerpts matched. Eight are new. Independent table parsing confirmed
    the Treponema columns and the Geminicoccus acid result.
  target_ids:
  - traitmech:000174
  command: Check all excerpts and compare four profiles with the archived articles
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The export contains exactly the updated record. The two discussion entries
    and nine top-level citations match the YAML.
  target_ids:
  - traitmech:000174
  command: Compare the page, corpus export, proposal citations and both discussion
    rows with the source record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 998 example IDs resolved, and all five labels on the target matched.
    The 88 existing label differences concern other records.
  target_ids:
  - traitmech:000174
  command: Resolve example names with the pinned local taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000174
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 159 input files matched the source commit.
  target_ids:
  - traitmech:000174
  command: Inspect the native review inputs and compare with the Git objects
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two previously failing priority assertions
  status: failed
  required: false
  summary: Both tests expect zero recommendations to combine records. They fail on
    the source parent and on this revision, with the same 20 recommendations concerning
    salt and pH.
  target_ids:
  - traitmech:000174
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the example count for this trait changed. Its priority action is still
    to build a causal graph.
  target_ids:
  - traitmech:000174
  command: Compare the two prioritization tables and rendered HTML against their sources
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  locator: Definition, evidence, examples and both discussions
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The same named reporter defines the phenotype throughout. Five examples
    have direct observational support. The record makes no protein assignment.
  snapshot_sha256: 56a462dad9d754e0fd9791ad2ba8b6acfd0e3463990c9c318b9c0e0d3ebe1d19
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261227T190105Z-naphthol-reaction-identity/review.yaml
  locator: Previous reaction identity review
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The prior review distinguishes phosphorus–oxygen cleavage from the reaction
    suggested by the phosphoamidase label.
  snapshot_sha256: 271fb4af63bb814939825709c3973a81fa6aa105dbbae52d0bc46def5008414b
- evidence_id: comparison
  kind: record_content
  reference: research/naphthol_as_bi_phosphohydrolase_activity-panel-research-2026-12-28.md
  locator: Strain table, weak results and reaction comparison
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The four chosen strains illustrate the four combinations. Three additional
    weak positives and one contradiction are treated separately.
  snapshot_sha256: 1004df3766728d15495f52054020baa5be0038d611f53299eda320b6a66e5f24
- evidence_id: manifest
  kind: record_content
  reference: research/naphthol_as_bi_phosphohydrolase_activity-panel-sources-2026-12-28.json
  locator: Primary passages, reaction participants and equation search
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The source locations link each new excerpt to its original material. The
    equation query tests a finite set of names.
  snapshot_sha256: 9dc14a5ff4522de6e34e6ba15268f18d61b4b6c1618315d665f0b29b9bc77831
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html
  locator: Example list and discussions
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The rendered page preserves the type deposits and unresolved status of
    both questions.
  snapshot_sha256: dde326cdbbaf6b3cf1ab648e1fab9d89b50319a02cc3a827436a1218dbfd528c
- evidence_id: zou
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7937921/fullTextXML
  locator: Species description, API ZYM results and type deposits
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The species description lists AS-BI as the one positive activity. The acid
    and alkaline phosphatase readings are both negative. The deposits refer to the
    same type strain.
  snapshot_sha256: 15248dcb4a6778e61b2ea4b9eb37ddaa3bdcddabc84e6e8f4ed514599e582fd0
- evidence_id: bel
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8604162/fullTextXML
  locator: Table 1, legend and study-specific comparison
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The first two strains share the acid and AS-BI positives. Only RCC2812ᵀ
    is positive for alkaline phosphatase. The text identifies the substrate abbreviated
    in the table.
  snapshot_sha256: 06c796c8c415113c49f282ab27f3ca6d1349bf0d378df6c082a536ea55c72027
- evidence_id: park
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12080928/fullTextXML
  locator: Shared activity statement and species description of Nesiotobacter zosterae
  accessed_at: '2026-12-28T05:40:21Z'
  support: partial
  summary: The general statement and the Nesiotobacter zosterae description give opposite
    AS-BI results for SPO723ᵀ.
  snapshot_sha256: 6ff0e76f0372d8077ca01f48d15f829e476cf10a3d5edbe7c5b2d01527d2f691
- evidence_id: jiang
  kind: primary_source
  reference: DOI:10.3389/fmicb.2022.1034816
  locator: Table 1, its footnote and the Geminicoccus flavidas description
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: The strain column for CPCC 101082ᵀ has a negative acid result. The species
    description reports alkaline phosphatase and AS-BI activity.
  snapshot_sha256: ac8c89d26aad4351a18632210a0bbe99ef62f1c448b9b7df4ff5827c35ec7290
- evidence_id: soil
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML
  locator: Table 2, key and results
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: Table 2 distinguishes weak AS-BI activity from both positive phosphatase
    readings in isolates 3, 7 and 11.
  snapshot_sha256: 233c3e19323c48ff662ae8b0a73996106c27a0e6f6a0aaef0b69a1ab227eb1fc
- evidence_id: apha
  kind: primary_source
  reference: https://hdl.handle.net/2108/37930#page=1
  locator: Competition assays in the archived text extraction
  accessed_at: '2026-12-28T05:40:21Z'
  support: partial
  summary: The competition reporter in the archived AphA extraction is p-nitrophenyl
    phosphate. It does not establish AS-BI turnover.
  snapshot_sha256: f76b6f680d636c3c2fc8a460559083ab6627c59c5ab1e15cf51e1e9517264733
- evidence_id: chebi
  kind: database
  reference: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo
  locator: ChEBI 254 definitions and structures for the five indicated terms
  accessed_at: '2026-12-28T05:40:21Z'
  support: partial
  summary: The aromatic carbon attached to the reporter oxygen matters. Alcohols and
    phenols have different definitions. CHEBI:90145 supplies a structural comparison
    with a glucuronide.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: insert
  kind: authority
  reference: https://labware.saccosystem.com/download-pdf/10729/l020673.pdf
  locator: Page 6, tests 2, 11 and 12
  accessed_at: '2026-12-28T05:40:21Z'
  support: supports
  summary: Strip tests 2 and 11 share the simple substrate. The ditto mark in the
    pH column at test 12 carries forward the acidic pH of test 11.
  snapshot_sha256: 08b1cd32eb5d45802e4acff88fa3a062cd2f71dee15f6c13b8314e75c9d66488
- evidence_id: rhea
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RHEA:12977, RHEA:15017 and RHEA:21664 with their sides, participants and
    compound links
  accessed_at: '2026-12-28T05:40:21Z'
  support: partial
  summary: The generic ester equation links to CHEBI:30879. Neither the phosphoamidase
    reaction nor the separate p-nitrophenyl phosphate reaction identifies the AS-BI
    substrate.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
assessments:
- assessment_id: identity
  area: identity
  topic: What does the test identify?
  outcome: supported
  summary: The record describes activity with Naphthol AS-BI phosphate. The phenotype
    parent remains appropriate. A protein name, another reporter or a phosphoamidase
    label would change the claim.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - previous
  - insert
- assessment_id: examples
  area: evidence
  topic: Which result supports the new example?
  outcome: supported
  summary: Zou et al. explicitly identify AF73-05CM02ᵀ and both deposits. A single
    positive AS-BI result among the nineteen activities distinguishes this profile.
    The other four example records retain their prior evidence.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - zou
  - display
- assessment_id: comparison
  area: evidence
  topic: Do the other two positive readings have to accompany AS-BI activity?
  outcome: supported
  summary: Each combination of the other two readings occurs. The two Treponema rows
    agree with the text after accounting for the omitted control. The four selected
    strains cannot support a prevalence estimate.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - comparison
  - zou
  - bel
  - jiang
  - insert
- assessment_id: scores
  area: consistency
  topic: How should weak or conflicting observations enter the comparison?
  outcome: concern
  summary: A weak reaction is a separate reported grade. The internally inconsistent
    SPO723 result remains outside the four-strain table and the example list.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - soil
  - park
  - comparison
- assessment_id: reporter
  area: scope
  topic: Which comparison changes only the reporter in the reading table?
  outcome: supported
  summary: Tests 11 and 12 list the same acidic pH with different substrates. The
    common substrate in tests 2 and 11 instead allows a comparison between two pH
    values. The articles need not have used the same kit lot.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - insert
  - comparison
- assessment_id: chemical
  area: grounding
  topic: Does the generic reaction provide an exact match?
  outcome: supported
  summary: The hydroxy group predicted after phosphate cleavage is phenolic. RHEA:15017
    assigns its generic product to an alcohol class that specifies a saturated carbon.
    The related glucuronide gives structural context alone. The other two reactions
    have different substrates.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - previous
  - chebi
  - rhea
  - manifest
- assessment_id: mechanism
  area: graph
  topic: Do these observations identify a catalyst?
  outcome: unknown
  summary: The readings cannot distinguish a single broad-specificity enzyme from
    several enzymes. The AphA reporter is different. The exact AS-BI products and
    a corresponding microbial catalyst remain unverified.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - insert
  - bel
  - zou
  - apha
  - chebi
  - rhea
- assessment_id: source
  area: provenance
  topic: What was checked directly?
  outcome: supported
  summary: The five article XML files, manufacturer table, archived AphA extraction
    and two database releases support eight new excerpts or constrain their interpretation.
    The previous 23 excerpts also matched their archived sources. The complete export,
    page and discussion data agree.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - manifest
  - record
  - display
  - comparison
findings:
- finding_id: specificity
  issue_key: as-bi-phosphate-substrate-specificity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The AS-BI result does not identify the responsible protein
  description: The four profiles exclude a requirement for either positive phosphatase
    reading. The exact product and enzyme remain unassigned. A generic reaction cannot
    supply that missing link.
  target_ids:
  - traitmech:000174
  field_paths:
  - causal_graphs
  - discussions#naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - zou
  - bel
  - jiang
  - apha
  - rhea
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
actions:
- action_id: verify-reporter-identity
  description: Assess additional archived evidence for a named microbial catalyst
    acting on the specified AS-BI phosphate and for the identity of the released products.
  finding_ids:
  - specificity
  target_ids:
  - traitmech:000174
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Require an unambiguous link between the protein and AS-BI phosphate in the same
    system.
  - Distinguish authentic products from color, generic reaction classes and measurements
    on other substrates.
  - Keep the SPO723 result unresolved unless independent evidence explains the discrepancy.
links:
- research/naphthol_as_bi_phosphohydrolase_activity-panel-sources-2026-12-28.json
- research/naphthol_as_bi_phosphohydrolase_activity-panel-research-2026-12-28.md
- history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-28T053258Z-codex-3c6519.yaml
- research/punctiform_colony-causal-sources-2026-12-17.json
- research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json
- research/acid_phosphatase_activity-causal-sources-2026-12-12.json
- research/alpha_glucosidase_activity-causal-sources-2026-12-13.json
- research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json
- reviews/structured/20261227T190105Z-naphthol-reaction-identity/review.yaml
limitations:
- This is an author self-review. It covers existing local evidence.
- The comparison is qualitative. Supplementary Tables S3 and S1C were unavailable
  for this review. The AphA evidence uses a text extraction.
- The reaction search used specific equation name patterns. Chemical class definitions
  and the structural comparison do not constitute product identification.
- Two optional priority tests fail on both revisions. The offline product check skipped
  122 entries without adapters.
tags:
- microbiology
- phosphatase
- enzyme-activity
- substrate-specificity
```
