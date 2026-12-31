# What can the Glu-Glu arylamidase panel establish about the first cleavage?

- Review: 20261227T141726Z-glu-glu-reporter-bonds
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T14:06:04Z
- Finished UTC: 2026-12-27T14:17:26Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

All three Glu-Glu readings occurred in groups negative for glutamine arylamidase. The glutamine reporter differs chemically from a possible intermediate. The reference and the archived Ggt studies do not identify a protein or a first reaction for the historical reporter.

## Scope And Provenance

Test whether the panel, reference structure and Ggt annotations resolve the cleavage order and protein assignment.

Selection: The historical table, an alternate enzyme name and two linkage isomers suggest distinct interpretations that can be checked against the archived sources.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ee2a0a2b02d4b7308ef09590457ee0c7180b912c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000173 | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml | maintained | glutamyl glutamic acid arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000173 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000173 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000173 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000173 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000173 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000173 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000173 | The ontology question has three pieces of evidence and the protein question has nine. All 1,072 other discussions are unchanged. |
| validate history | passed | True | traitmech:000173 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000173 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000173 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000173 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000173 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000173 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000173 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000173 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000173 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000173 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000173 | The validator rejected a missing reference and an invalid support code on the new discussion evidence. The candidate passed the writer and the checks for snippets, anchors and graph integrity. |
| source check | passed | True | traitmech:000173 | Four new and two retained excerpts match the sources. Both PDF pages reproduced by hash. The two dipeptides have the same elemental formula but different connectivity. |
| rendered | passed | True | traitmech:000173 | Both questions, their rationales and twelve discussion excerpts appear on the page. The exported data match the revised record. The priority table is unchanged. |
| taxonomy | passed | True | traitmech:000173 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000173 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000173 | All 132 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000173 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000173 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### How far does the comparison with glutamine extend?

consistency: supported. Targets: traitmech:000173.

In the nine uniformly negative groups for glutamine, Glu-Glu gave 23 strong, 14 weak and 10 negative readings. The legend precludes an exact breakdown of the six other glutamine results.

### Is glutamine a proxy for the proposed glutamate intermediate?

identity: supported. Targets: traitmech:000173.

The side-chain amide of glutamine changes the formula of its free reporter to C15H17N3O2. The calculated glutamate intermediate has formula C15H16N2O3. Column 34 cannot establish turnover of that intermediate.

### Which observations distinguish the possible first reactions?

graph: concern. Targets: traitmech:000173.

An intact dipeptide and a residual single-residue arylamide would indicate different early cuts. Complete hydrolysis can erase this distinction. The dipeptide mass alone would leave its linkage unknown.

### Do the names specify the reaction?

grounding: supported. Targets: traitmech:000173.

MicrO assigns the assay a specific substrate and a general product class. The alternate alpha label for EC 2.3.2.2 cannot override the 5-glutamyl donor in the reaction.

### Do the Ggt or PepA records support a protein example?

evidence: concern. Targets: traitmech:000173.

The cited donor and structural evidence agree with the curated reactions. They leave the mechanism of the Glu-Glu readout open. The dipeptide accepts a glutamyl group. A separate PepA lead concerns a Lactococcus comparator from DSM 20481, whereas the Q48677 header specifies MG1363. Neither observation identifies a catalyst for this reporter.

### How much of the original material could be checked?

provenance: supported. Targets: traitmech:000173.

The original panel pages were read visually. The two enzyme papers were assessed through their PubMed abstracts. The archive search could miss image-only results or uncached documents.

## Findings

### exact-reporter-mechanism-gap: The first cleavage and the responsible protein remain unresolved

major / open / confirmed; issue key: glutamyl-glutamate-arylamidase-exact-reporter-mechanism-gap.

The table gives no evidence for turnover of the possible glutamate intermediate. Glutamine is a different substrate. The cited Ggt reactions cannot settle which protein acts on a Glu-Glu reporter or which bond it cleaves first.

## Recommended Actions And Acceptance Checks

### resolve-exact-reporter-mechanism

Look for a study tying a specific microbial protein to early products from a Glu-Glu arylamide of known connectivity. Distinguish a measured linkage from a mass match.

- Check the linkage between residues, the reporter and the observed cleavage products in the same study.
- Verify the tested protein and its sequence reference before assigning a causal edge. Keep activity on other substrates distinct.
- Retain strain and assay context, including weak scores and the uncertain sign of omitted columns.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml; Table 4 reconstruction and two open discussions | supports | The revised record retains all four examples and separates a question about the phenotype from the evidence required to name a catalyst. |
| table | DOI:10.1007/BF00429320; Table 2 on p. 166 and Table 4 on p. 168 with the superscript legend | supports | Column 34 uses glutamine. The nine uniformly negative groups contain 47 isolates and give the full range of scores on Glu-Glu. The six isolates in the mixed group are all weak on Glu-Glu. Neither row 36 nor row 39 has a reported sign. |
| assay | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; MICRO:0000322 and MICRO:0000814 | supports | MicrO specifies CHEBI:90727 and an aminopeptidase function. The assay product restriction points to a carboxamide class broad enough to include the substrate. |
| structures | ChEBI release 254; CHEBI:90727, 5390, 73705, 90446, 16015, 15377, 27878 and 88330 | supports | The alpha-linked reporter carries two free side-chain carboxyl groups. The free alpha and gamma dipeptides have different connectivity and a shared elemental formula. The glutamine and glutamate reporters differ in their side chains. |
| functions | GO release 2026-07-26; GO:0004177, GO:0008239, GO:0004230, GO:0034722 and GO:0036374 | supports | GO distinguishes removal of one residue, removal of a pair, gamma-linked cleavage and hydrolysis of glutathione. The obsolete GO:0003840 cannot supply a current mapping. |
| transfer | https://iubmb.qmul.ac.uk/enzyme/EC2/3/2/2.html; EC 2.3.2.2 reaction, alternate names and systematic name | supports | One synonym contains an alpha label. The group transferred is explicitly 5-glutamyl in the reaction and systematic name. |
| water | https://iubmb.qmul.ac.uk/enzyme/EC3/4/19/13.html; EC 3.4.19.13 reactions 1 and 2 | supports | Water participates in hydrolysis of glutathione and a glutathione conjugate. These reactions do not establish activity on a Glu-Glu arylamide. |
| donors | DOI:10.1128/jb.168.3.1325-1331.1986; PubMed 2877974 abstract, transfer reaction | partial | Suzuki and colleagues identify glutathione and a single glutamyl nitroanilide as donors. The dipeptide glycylglycine appears as an acceptor. |
| intermediate | DOI:10.1073/pnas.0511020103; PubMed 16618936 abstract, enzyme intermediate | partial | Okada and colleagues identify an intermediate with glutathione in K-12 Ggt. This structure leaves open the identity and turnover of the panel reporter. |
| enzyme | UniProtKB:P18956; Entry 195, sequence 1, references 5 and 8 and catalytic activities | supports | The E. coli K-12 entry cites both papers. The Rhea reactions cover transfer of a 5-glutamyl group and two hydrolyses. None specifies the reporter in row 57. |
| inventory | research/glutamyl_glutamic_acid_arylamidase_activity-bonds-sources-2026-12-27.json; Verified page hashes, transcribed rows, structures and neutral formula checks | supports | The two possible initial cuts give different first products. Further hydrolysis can yield the same two glutamates and one amine. These balances describe possible outcomes for a defined structure. |
| search | Local catalog and archived documents; Glu-Glu arylamides, linkages, glutamyl aminopeptidases and Ggt identifiers | context_only | The screen flagged 40 units. The matches included diagnostic comparisons, metabolism of a free dipeptide, other substrates and an abbreviation for glucosidase. No inspected match linked a specific protein to the defined two-residue arylamide. |
| headers | Local Swiss-Prot FASTA descriptions; Header lines for Q48677 and P18956 in compressed objects a9c3496aa727e61d25d9e1291c9ba28d2c2ad19c0e26569dc083d53ec4169536, ee99d69f61547d4730fb5e3f71fa574447fbf51f7e841704a3b0f18b98321ac5 | context_only | The two snapshots gave the same seven exact name matches for glutamyl aminopeptidase. Q48677 names Lactococcus lactis subsp. cremoris MG1363 and PEPA_LACLM. Both descriptions of P18956 identify the K-12 glutathione hydrolase. Neither name establishes turnover of the reporter. |
| pepa | DOI:10.1371/journal.pone.0152139; Europe PMC abstract, PMID 27003449, Lactococcus comparator | partial | The abstract identifies the Lactococcus comparator as L. lactis subsp. lactis DSM 20481. It supplies no direct assignment to MG1363 and gives no turnover result for the two-glutamate arylamide. |

## Limits And Additional Notes

- The historical label does not specify the linkage between the two glutamates.
- No product measurement or causal protein for this reporter was identified in the inspected material.
- Elemental balances cannot establish the route or distinguish linkage isomers.
- Two optional priority assertions failed on both the preceding and the revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T141726Z-glu-glu-reporter-bonds
kind: record
repository: CultureBotAI/TraitMech
title: What can the Glu-Glu arylamidase panel establish about the first cleavage?
started_at: '2026-12-27T14:06:04Z'
finished_at: '2026-12-27T14:17:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the two original table pages, chemical
    structures and enzyme reaction records with the edited trait.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: All three Glu-Glu readings occurred in groups negative for glutamine arylamidase.
  The glutamine reporter differs chemically from a possible intermediate. The reference
  and the archived Ggt studies do not identify a protein or a first reaction for the
  historical reporter.
scope:
  description: Test whether the panel, reference structure and Ggt annotations resolve
    the cleavage order and protein assignment.
  selection: The historical table, an alternate enzyme name and two linkage isomers
    suggest distinct interpretations that can be checked against the archived sources.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000173
  exclusions:
  - target: Other kits and individual isolates
    reason: The printed table reports groups and an experimental panel. It cannot
      identify other commercial reagents or individual weak reactions within a mixed
      group.
source:
  git_revision: ee2a0a2b02d4b7308ef09590457ee0c7180b912c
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
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/dashboard/priority.json
    sha256: 0b399da73fe93bab3e0cf0993084bc758e04a6380e578fe4d49b099cbc4c6c44
    role: context
  - path: app/discussions/data.js
    sha256: dae8d8ba75eb02c5620d164d677d28018957f7ba5220d899019d43c12e8a07a8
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
    sha256: 205b1bfa7ec4f5c9b200758741eb05fedbd73b06aeab8baf7dc9527e3da0178b
    role: context
  - path: data/traits/physiology/gamma_glutamyltransferase_activity.yaml
    sha256: 30dab510d2b069e4c03d8434d8b18c91537bd3a5fc4f2cd0a140feaa2484b8a2
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 9533cf923cf7ef532054d9371a1c9a0090eed3cdeaa7b2ecad7ec61f8a03c89a
    role: target
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: f36f7f8877c73f446a51a5cc8b4ba6c786cdc044a25913012f32e8f12cca165b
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
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-09-12T142358Z-codex-3c7c84.yaml
    sha256: fc85bae88b6911eb100b9f7fb20c83c1988d813d635b2f8e7ac89402680cb15b
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-13T142901Z-codex-1e46c3.yaml
    sha256: f87691b035bbe9e7c033aeacbab197ac9f698f0ea46ec20bb96a8b3e07371895
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-26T132128Z-codex-69e78a.yaml
    sha256: dcc5f614304210678f66d1c81471c3076d89d5c11458ca05491b17f4f6baf45e
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-26T234150Z-codex-81eae8.yaml
    sha256: b4cae7231c885cba7383a741dc078a5a41e5e60bfbbf75afc539f8d9fb2f08ec
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-27T031144Z-codex-e913c2.yaml
    sha256: f6b07f7ebcaa1dad2524c2e8e3c88bb60778682e11db97ff04a3ed0c894f91b6
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-27T141104Z-codex-8b3bcd.yaml
    sha256: ec6dfb4a206ca46c838e55527c508475ddafaad245a8afbc661a351d9b55ba4f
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
    sha256: 78d0c22e1c9364f72dc268c088f1e918a74ab24873a35c56b3a7e63f7e3b3d73
    role: context
  - path: pages/category/ecology.html
    sha256: 8f990025e91324ffc384d20d88b54331a8254a3049b90d421a5a18be38b037cb
    role: context
  - path: pages/category/environment.html
    sha256: 1da7cdd3382bb48b76f7cf50be58f4a1c427287ab82ebdb054d63e3ae2359ae5
    role: context
  - path: pages/category/genomics.html
    sha256: 4f16fd7b802be8e033df5117afe285bbb33c0b9210377eb48ac9588f66a7e2c6
    role: context
  - path: pages/category/metabolism.html
    sha256: 17528c1cc13594b3814b2b2f99b4a0ee65bd15fde976b10e7a00360ba110d851
    role: context
  - path: pages/category/morphology.html
    sha256: 3c28f16717948abe0a9a8efa4aa34fcebbb05903358b18e9627f869b8e634854
    role: context
  - path: pages/category/observation.html
    sha256: 3f771646f6f141cb92f71718c9f417c0d0d632e688ce6be37e18b64c714e65b4
    role: context
  - path: pages/category/other.html
    sha256: 8ee0c04740ac06110e67b185cc25dbef0aa12b781939e4ed698ba9d6b6077c16
    role: context
  - path: pages/category/physiology.html
    sha256: 2c1bb3c0b3fa4d7d1d5027a1249510146960b3b408d89bdcf43f678ee883137b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: d09c2fd897de4bce231e471fe398e21322906a599609b46b165150c7d5c55bd6
    role: context
  - path: pages/category/upper.html
    sha256: eeeb2485bcb2184d1bff5a7a22c4dbf57e5cfd3b072087c1e40d64ace3f40cad
    role: context
  - path: pages/data/traits.json
    sha256: 4a4611f988d7535f1a95eaec470bd2760bec3aa3d93d994dc16115f8c82cb7ea
    role: context
  - path: pages/graph.html
    sha256: 4c618a8e92a9d0631c01c4b785a90d843d8d2d27c85ac3c4ae9c0c36fd612923
    role: context
  - path: pages/index.html
    sha256: 6ad7e5de98793a56a90cc666ab587277d76897747bbffff37b3717c0921aff8e
    role: context
  - path: pages/map.html
    sha256: ccdc30e28f8ea463140690d6fe8e3080d83c6daa96b43de0f1cc29c0c84ebc33
    role: context
  - path: pages/sequence-map.html
    sha256: d0af23c76ab1c6d8f2727f6d8bed07b02d72af917a06657e6e4ec196657cca1a
    role: context
  - path: pages/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.html
    sha256: 474e6516d41d950a9d7553a5ac930d914c6e0ddb9b02f90d363b1617eabeea97
    role: context
  - path: pages/umap.html
    sha256: 3fde205e29be2a5e9b11b76f44b4a8979fcf9075bc8e9d4764e24c8efc02eb67
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d1e6d3da06de78232060154b1122c9b9afea2154e49944b7c3e137261f0a80a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3e860df69c14493379f3da74099bb2af3a34cbeb2b3abef4e3655f68f2067f49
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c26ec1a07b71356945fcb85a7f8a1dbbbad8929cb93e2a722528ffc48e2671fc
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
    sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-research-2026-12-26.md
    sha256: de436932bd45b7a52bc9ded40568a0aa5f79496459897e1b2cb0f12028f355bb
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
    sha256: 4c0c942ccf420d427685a1633f4c639648982ca968da6e2886c88a8be2f22da8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-bonds-research-2026-12-27.md
    sha256: 32131602f6296ee9aa3fcc2931aa46cf808b22469a68b917ccda3771e94e306f
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-bonds-sources-2026-12-27.json
    sha256: d8256d7525e2c5d855dcb21fd64962115ba28dfbaabc83f40f7df57d7c660f4a
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 48f55e2355887609c5e79d1a0be2850fa35fa195058bd4106baa591293ee09b9
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 2ca451dd746a07b6810782c32359b93ef18da60f73ce0601288ba62a7096d932
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md
    sha256: 081ac47006373c8e4f9693b2e5731f5bc400749ea9aa6fe818a254817e125cb8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
    sha256: 88d7a1a0ab46a538cc731c86e78fcda375705a171e934ccd2de58451bad10f74
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-marine-research-2026-12-26.md
    sha256: 40948479cd21b52b3ab9ad20696f3c9968e8f0cc6364a83d7840f23bab1e0823
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-marine-sources-2026-12-26.json
    sha256: 82ece9cff20a4dfd525e7784e9746b52eb0c691cdda6db38990387933585e778
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 970b802c11df55b886d9373379566d18e9992f4505cd8c7c5ee2a452cc8aebab
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: 09f1848a7a3aa794120fe909d569e6abf34bf908cae922c240ea18c5be3ececc
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-pairs-research-2026-12-27.md
    sha256: 4f5539dbc75c80922ce0e2c646a69b7a2f78b4bfc71f82c1a8dd317cccd68a1d
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-pairs-sources-2026-12-27.json
    sha256: 50284dba5993e53e584781cec3781e58bbd9f0204f21cb9778e2211a2d408d95
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
    sha256: cdcd3904689f01252e7f938493a53c581d5d09e9a2e098ccdc9f58853c223115
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
    sha256: 8570525ba5195b8cc7929d05cf27750dcfa63d6ac7025bf80c8e69f54742623a
    role: context
  - path: reviews/structured/20261226T132702Z-glutamyl-linkage/review.yaml
    sha256: 1c178cc0d10cd5769fc8dfec50a7adfdf55711cd6cc9efc9f4d69c3c4fffbdc5
    role: context
  - path: reviews/structured/20261226T234816Z-glu-glu-marine-strain/review.yaml
    sha256: 3849f9f34335797cbfcb37cc5ecf17a16b2f8abca6132a1dd320f65abb545a1a
    role: context
  - path: reviews/structured/20261227T031819Z-glu-glu-panel-pairs/review.md
    sha256: cd5e2e1b7da362e96882e30a7a1bead0ab6645d9b775d294366ef7aaa421d08f
    role: context
  - path: reviews/structured/20261227T031819Z-glu-glu-panel-pairs/review.yaml
    sha256: 6400b6442ad23b7e505e6c8536285fd00642860fd97842e1f6627354f720bc43
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_gamma_glutamyltransferase_activity_trait.py
    sha256: 27df355eb5708922d02de03327caa12cbf5fd6d6d43a72cc5c1aab41bc341f91
    role: context
  - path: scripts/add_glutamyl_glutamic_acid_arylamidase_activity_trait.py
    sha256: df66579cea6763854f1753aeb527ae7745eef2c7e524d50f696d760222dda1b9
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
  target_id: traitmech:000173
  path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  label: glutamyl glutamic acid arylamidase activity
  ownership_note: Test the candidate glutamyl aminopeptidase and Ggt assignments against
    the bonds in the MicrO reagent, the historical assay and the indexed enzymatic
    reactions. Distinguish shared names from direct evidence of turnover.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - traitmech:000173
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The ontology question has three pieces of evidence and the protein question
    has nine. All 1,072 other discussions are unchanged.
  target_ids:
  - traitmech:000173
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000173
  command: just validate data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000173
  command: just validate-strict data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000173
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
  - traitmech:000173
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected a missing reference and an invalid support code
    on the new discussion evidence. The candidate passed the writer and the checks
    for snippets, anchors and graph integrity.
  target_ids:
  - traitmech:000173
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Four new and two retained excerpts match the sources. Both PDF pages reproduced
    by hash. The two dipeptides have the same elemental formula but different connectivity.
  target_ids:
  - traitmech:000173
  command: Read the panel, compare the chemical structures and trace the two Ggt citations
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both questions, their rationales and twelve discussion excerpts appear
    on the page. The exported data match the revised record. The priority table is
    unchanged.
  target_ids:
  - traitmech:000173
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000173
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000173
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 132 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000173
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
  - traitmech:000173
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. The two assertions failed on the
    same lines for both revisions.
  target_ids:
  - traitmech:000173
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  locator: Table 4 reconstruction and two open discussions
  accessed_at: '2026-12-27T14:17:25Z'
  support: supports
  summary: The revised record retains all four examples and separates a question about
    the phenotype from the evidence required to name a catalyst.
  snapshot_sha256: 9533cf923cf7ef532054d9371a1c9a0090eed3cdeaa7b2ecad7ec61f8a03c89a
- evidence_id: table
  kind: primary_source
  reference: DOI:10.1007/BF00429320
  locator: Table 2 on p. 166 and Table 4 on p. 168 with the superscript legend
  accessed_at: '2026-12-27T14:17:25Z'
  support: supports
  summary: Column 34 uses glutamine. The nine uniformly negative groups contain 47
    isolates and give the full range of scores on Glu-Glu. The six isolates in the
    mixed group are all weak on Glu-Glu. Neither row 36 nor row 39 has a reported
    sign.
  snapshot_sha256: 086cc515ceea16795621aa685e8d90b42720ad180cb0e97d1ed7d1f9f925caa7
- evidence_id: assay
  kind: authority
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: MICRO:0000322 and MICRO:0000814
  accessed_at: '2026-12-27T14:17:25Z'
  support: supports
  summary: MicrO specifies CHEBI:90727 and an aminopeptidase function. The assay product
    restriction points to a carboxamide class broad enough to include the substrate.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: structures
  kind: authority
  reference: ChEBI release 254
  locator: CHEBI:90727, 5390, 73705, 90446, 16015, 15377, 27878 and 88330
  accessed_at: '2026-12-27T14:17:26Z'
  support: supports
  summary: The alpha-linked reporter carries two free side-chain carboxyl groups.
    The free alpha and gamma dipeptides have different connectivity and a shared elemental
    formula. The glutamine and glutamate reporters differ in their side chains.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: functions
  kind: authority
  reference: GO release 2026-07-26
  locator: GO:0004177, GO:0008239, GO:0004230, GO:0034722 and GO:0036374
  accessed_at: '2026-12-27T14:17:26Z'
  support: supports
  summary: GO distinguishes removal of one residue, removal of a pair, gamma-linked
    cleavage and hydrolysis of glutathione. The obsolete GO:0003840 cannot supply
    a current mapping.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: transfer
  kind: authority
  reference: https://iubmb.qmul.ac.uk/enzyme/EC2/3/2/2.html
  locator: EC 2.3.2.2 reaction, alternate names and systematic name
  accessed_at: '2026-12-27T14:17:26Z'
  support: supports
  summary: One synonym contains an alpha label. The group transferred is explicitly
    5-glutamyl in the reaction and systematic name.
  snapshot_sha256: 7757cc58b67c25be32708a28da8d358ecc3c093af6e5170b277a1de3c292e2f6
- evidence_id: water
  kind: authority
  reference: https://iubmb.qmul.ac.uk/enzyme/EC3/4/19/13.html
  locator: EC 3.4.19.13 reactions 1 and 2
  accessed_at: '2026-12-27T14:17:26Z'
  support: supports
  summary: Water participates in hydrolysis of glutathione and a glutathione conjugate.
    These reactions do not establish activity on a Glu-Glu arylamide.
  snapshot_sha256: f93b2fe0f193ea703055a2cd181f4dbb4b2d67cda4f8ab388c45391abcb92c3b
- evidence_id: donors
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1325-1331.1986
  locator: PubMed 2877974 abstract, transfer reaction
  accessed_at: '2026-12-27T14:17:26Z'
  support: partial
  summary: Suzuki and colleagues identify glutathione and a single glutamyl nitroanilide
    as donors. The dipeptide glycylglycine appears as an acceptor.
  snapshot_sha256: 2a13825dd3dcbdf0e17e46f86243a73ecfda74c3edacfc350b61bf44263a9663
- evidence_id: intermediate
  kind: primary_source
  reference: DOI:10.1073/pnas.0511020103
  locator: PubMed 16618936 abstract, enzyme intermediate
  accessed_at: '2026-12-27T14:17:26Z'
  support: partial
  summary: Okada and colleagues identify an intermediate with glutathione in K-12
    Ggt. This structure leaves open the identity and turnover of the panel reporter.
  snapshot_sha256: cbe9f04e60c83764d31da57c272139c11699e1bee59a6f8c8cbdaa9edc65cf3b
- evidence_id: enzyme
  kind: database
  reference: UniProtKB:P18956
  locator: Entry 195, sequence 1, references 5 and 8 and catalytic activities
  accessed_at: '2026-12-27T14:17:26Z'
  support: supports
  summary: The E. coli K-12 entry cites both papers. The Rhea reactions cover transfer
    of a 5-glutamyl group and two hydrolyses. None specifies the reporter in row 57.
  snapshot_sha256: 8da7ababed00b0062c1270ddee6a51dde29652aad50b8e015193d7bfa6c913c8
- evidence_id: inventory
  kind: record_content
  reference: research/glutamyl_glutamic_acid_arylamidase_activity-bonds-sources-2026-12-27.json
  locator: Verified page hashes, transcribed rows, structures and neutral formula
    checks
  accessed_at: '2026-12-27T14:17:26Z'
  support: supports
  summary: The two possible initial cuts give different first products. Further hydrolysis
    can yield the same two glutamates and one amine. These balances describe possible
    outcomes for a defined structure.
  snapshot_sha256: d8256d7525e2c5d855dcb21fd64962115ba28dfbaabc83f40f7df57d7c660f4a
- evidence_id: search
  kind: search
  reference: Local catalog and archived documents
  locator: Glu-Glu arylamides, linkages, glutamyl aminopeptidases and Ggt identifiers
  accessed_at: '2026-12-27T14:17:26Z'
  support: context_only
  summary: The screen flagged 40 units. The matches included diagnostic comparisons,
    metabolism of a free dipeptide, other substrates and an abbreviation for glucosidase.
    No inspected match linked a specific protein to the defined two-residue arylamide.
  snapshot_sha256: 05a7419be2785e9903e3e16cf1dc2bd0b59c58a214b92e3678d4980121beb67a
  search_scope: The screen covered 2,319 catalog entries and 7,399 local objects checked
    by hash, including ignored sources. It read PDF text and selected ZIP and Office
    members. Uncached objects, file size limits and image-only text limit coverage.
    No retrieval or registration.
- evidence_id: headers
  kind: search
  reference: Local Swiss-Prot FASTA descriptions
  locator: Header lines for Q48677 and P18956 in compressed objects a9c3496aa727e61d25d9e1291c9ba28d2c2ad19c0e26569dc083d53ec4169536,
    ee99d69f61547d4730fb5e3f71fa574447fbf51f7e841704a3b0f18b98321ac5
  accessed_at: '2026-12-27T14:17:26Z'
  support: context_only
  summary: The two snapshots gave the same seven exact name matches for glutamyl aminopeptidase.
    Q48677 names Lactococcus lactis subsp. cremoris MG1363 and PEPA_LACLM. Both descriptions
    of P18956 identify the K-12 glutathione hydrolase. Neither name establishes turnover
    of the reporter.
  snapshot_sha256: 02455b2147d3d175f3a2f841205c422aa1d08186cdadc3fce70573a01242ba10
  search_scope: Searched 575,748 and 576,073 protein description lines respectively
    in the two local compressed FASTA objects excluded by the general size cutoff.
    Compared names and taxon labels only.
- evidence_id: pepa
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0152139
  locator: Europe PMC abstract, PMID 27003449, Lactococcus comparator
  accessed_at: '2026-12-27T14:17:26Z'
  support: partial
  summary: The abstract identifies the Lactococcus comparator as L. lactis subsp.
    lactis DSM 20481. It supplies no direct assignment to MG1363 and gives no turnover
    result for the two-glutamate arylamide.
  snapshot_sha256: e8fbcd8d7d2a9a3b89cbe42ab5e71ec38a6f19ae6fa1aa4c519bbb8d6da3e50c
assessments:
- assessment_id: groups
  area: consistency
  topic: How far does the comparison with glutamine extend?
  outcome: supported
  summary: In the nine uniformly negative groups for glutamine, Glu-Glu gave 23 strong,
    14 weak and 10 negative readings. The legend precludes an exact breakdown of the
    six other glutamine results.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - table
  - inventory
  - record
- assessment_id: substrate
  area: identity
  topic: Is glutamine a proxy for the proposed glutamate intermediate?
  outcome: supported
  summary: The side-chain amide of glutamine changes the formula of its free reporter
    to C15H17N3O2. The calculated glutamate intermediate has formula C15H16N2O3. Column
    34 cannot establish turnover of that intermediate.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - structures
  - inventory
  - table
- assessment_id: routes
  area: graph
  topic: Which observations distinguish the possible first reactions?
  outcome: concern
  summary: An intact dipeptide and a residual single-residue arylamide would indicate
    different early cuts. Complete hydrolysis can erase this distinction. The dipeptide
    mass alone would leave its linkage unknown.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - inventory
  - structures
  - table
- assessment_id: terms
  area: grounding
  topic: Do the names specify the reaction?
  outcome: supported
  summary: MicrO assigns the assay a specific substrate and a general product class.
    The alternate alpha label for EC 2.3.2.2 cannot override the 5-glutamyl donor
    in the reaction.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - functions
  - assay
  - transfer
  - structures
- assessment_id: catalyst
  area: evidence
  topic: Do the Ggt or PepA records support a protein example?
  outcome: concern
  summary: The cited donor and structural evidence agree with the curated reactions.
    They leave the mechanism of the Glu-Glu readout open. The dipeptide accepts a
    glutamyl group. A separate PepA lead concerns a Lactococcus comparator from DSM
    20481, whereas the Q48677 header specifies MG1363. Neither observation identifies
    a catalyst for this reporter.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - enzyme
  - donors
  - intermediate
  - transfer
  - water
  - headers
  - pepa
- assessment_id: coverage
  area: provenance
  topic: How much of the original material could be checked?
  outcome: supported
  summary: The original panel pages were read visually. The two enzyme papers were
    assessed through their PubMed abstracts. The archive search could miss image-only
    results or uncached documents.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - table
  - search
  - donors
  - intermediate
  - inventory
findings:
- finding_id: exact-reporter-mechanism-gap
  issue_key: glutamyl-glutamate-arylamidase-exact-reporter-mechanism-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The first cleavage and the responsible protein remain unresolved
  description: The table gives no evidence for turnover of the possible glutamate
    intermediate. Glutamine is a different substrate. The cited Ggt reactions cannot
    settle which protein acts on a Glu-Glu reporter or which bond it cleaves first.
  target_ids:
  - traitmech:000173
  field_paths:
  - causal_graphs
  - discussions#glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - table
  - structures
  - enzyme
  - inventory
  - donors
  - intermediate
  - search
  - headers
  - pepa
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-exact-reporter-mechanism
  description: Look for a study tying a specific microbial protein to early products
    from a Glu-Glu arylamide of known connectivity. Distinguish a measured linkage
    from a mass match.
  finding_ids:
  - exact-reporter-mechanism-gap
  target_ids:
  - traitmech:000173
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Check the linkage between residues, the reporter and the observed cleavage products
    in the same study.
  - Verify the tested protein and its sequence reference before assigning a causal
    edge. Keep activity on other substrates distinct.
  - Retain strain and assay context, including weak scores and the uncertain sign
    of omitted columns.
links:
- research/glutamyl_glutamic_acid_arylamidase_activity-bonds-sources-2026-12-27.json
- research/glutamyl_glutamic_acid_arylamidase_activity-bonds-research-2026-12-27.md
- history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-27T141104Z-codex-8b3bcd.yaml
- research/glutamyl_glutamic_acid_arylamidase_activity-causal-sources-2026-12-13.json
- research/glutamyl_glutamic_acid_arylamidase_activity-causal-research-2026-12-13.md
- research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
- data/traits/physiology/gamma_glutamyltransferase_activity.yaml
- reviews/structured/20261227T031819Z-glu-glu-panel-pairs/review.yaml
- reviews/structured/20261226T132702Z-glutamyl-linkage/review.yaml
- research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
- research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
limitations:
- The historical label does not specify the linkage between the two glutamates.
- No product measurement or causal protein for this reporter was identified in the
  inspected material.
- Elemental balances cannot establish the route or distinguish linkage isomers.
- Two optional priority assertions failed on both the preceding and the revised corpus.
tags:
- microbiology
- arylamidase
- glutamate
```
