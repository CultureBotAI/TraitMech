# When budding yeast lost glycogen during sporulation

- Review: 20261228T044103Z-yeast-glycogen-loss-over-time
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T04:30:48Z
- Finished UTC: 2026-12-28T04:41:03Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The decline in whole-cell glycogen was larger in cells lacking Atg45 immediately after the peak. Wild type showed the larger late decline. Neither interval identifies where the cells consumed the glycogen seen in vacuoles.

## Scope And Provenance

Verify the units, time course and interpretation of Figure 7 in Isoda et al. and its implications for autophagic glycogen degradation.

Selection: The earlier note generalized a faster decrease across sporulation. The plotted time course and the microscopy allow a more precise statement.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base af2098b6ccfb58209c5ee73339f64114ee41f5f4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000647 | data/traits/physiology/autophagic_glycogen_degradation.yaml | maintained | autophagic glycogen degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000647 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000647 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000647 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000647 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000647 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000647 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000647 | The open question about glycogen fate now cites the lysate measurement in Figure 7E. |
| validate history | passed | True | traitmech:000647 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000647 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000647 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000647 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000647 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000647 | All 430 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000647 | All 2,053 history links passed. |
| strict recheck | passed | True | traitmech:000647 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000647 | All 996 examples passed structural checks. The check omitted taxon resolution. This record has no examples. |
| discussion and provenance tests | passed | True | traitmech:000647 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000647 | The valid record passed. Validation rejected a missing reference, an invalid support value, an unknown field and a missing discussion prompt. |
| source check | passed | True | traitmech:000647 | The original caption, axis and XML agree on micrograms. The early and late rankings hold across both calibrations and every marker choice. The middle interval permits either ordering. |
| rendered | passed | True | traitmech:000647 | The data export contains the edited record exactly once. The discussion gained a ninth reference. The other discussion entries match the parent revision. |
| qc | passed | True | traitmech:000647 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000647 | All 149 recorded inputs match the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000647 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000647 | All priority rows and the dashboard match. This trait still requires a causal graph. |

## Scientific And Domain Assessments

### What must the evidence establish?

identity: supported. Targets: traitmech:000647.

The proposed trait narrows autophagy to degradation of a particular cargo. Demonstrating delivery fulfills only one part of that definition. The parent and scope remain appropriate.

### Which units and samples did the authors use?

evidence: supported. Targets: traitmech:000647.

The original axis and the XML caption identify micrograms per OD600 unit. A plain text extraction lost the Greek prefix. The measured material came from lysates, with two observations per group and time.

### When is the decline larger in cells lacking Atg45?

evidence: supported. Targets: traitmech:000647.

From 12 to 24 hours the mutant lost approximately 40 μg per OD600 unit compared with 24 in wild type. Over the final 24 hours the drops were about 1 and 5 respectively. A lower amount remaining at 72 hours can coexist with a smaller late decline.

### How much depends on the choice of marker?

evidence: supported. Targets: traitmech:000647.

All choices preserve the early and late ordering. The 24 to 48 hour comparison can reverse. The two representations belong to one study. The marker check supplies no pairing information or statistical test.

### Can the other panels resolve that uncertainty?

scope: supported. Targets: traitmech:000647.

The significance tests address different endpoints. Neither processing of the tagged protein nor an abundance difference identifies the rate or site of polymer cleavage.

### Can the measurements support a causal chain through hydrolysis?

graph: unknown. Targets: traitmech:000647.

The location at 12 hours and the subsequent change across the cell concern different pools. The time course cannot separate synthesis from loss, assign breakdown to a compartment or identify an enzyme acting on delivered material. A molecular graph and an exemplar of the entire process remain open.

### What did this review verify?

provenance: supported. Targets: traitmech:000647.

The author checked the original PDF against its XML, recomputed the interval comparisons from both calibrations, verified the four cited excerpts and compared the rendered page with the local record. The research inventory records the two files separately.

## Findings

### scope: The fate of the glycogen observed in vacuoles remains open

minor / open / confirmed; issue key: yeast-glycogen-fate-after-delivery.

The lysate assay pools compartments. Its time course cannot attribute the decline to local hydrolysis of the delivered material. The earlier enzyme review leaves the connection to that material unresolved.

## Recommended Actions And Acceptance Checks

### review-fate-of-delivered-glycogen

When additional local evidence becomes available, check whether a study follows the same glycogen pool through delivery and hydrolysis in a named organism.

- Check the organism, physiological state and compartment for each observation.
- Require evidence that distinguishes polymer hydrolysis from protein processing, retention and redistribution.
- Link an endogenous catalyst only when the evidence connects its activity to the delivered pool.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/autophagic_glycogen_degradation.yaml; Definition, parent, fourth evidence note and open discussion of assays | supports | The trait requires degradation of intracellular glycogen through delivery to a lysosome or vacuole. The note now locates the faster decline in the first interval after the peak. |
| previous | reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.yaml; Review of Sga1 localization and enzyme activity | supports | The enzyme and localization annotations do not connect hydrolysis to the glycogen seen in the vacuole. |
| parent | data/traits/physiology/autophagy.yaml; Autophagy, the immediate parent | supports | The parent covers a broader process. The daughter record adds the identity of the cargo and its degradation. |
| units | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11145338/fullTextXML; Isoda et al., Figure 7E caption and glycogen measurement in STAR Methods | supports | The authors report two observations and express glycogen in micrograms per unit of optical density at 600 nm. The assay measures glucose after enzyme treatment of lysates. |
| snapshot | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11145338/fullTextXML; Isoda et al., Results for Figure 7A and discussion of glycogen use during sporulation | supports | Microscopy at 12 hours places glycogen in vacuolar fluid and autophagic bodies. The location of subsequent consumption remains uncertain. |
| curves | https://pmc-oa-opendata.s3.amazonaws.com/PMC11145338.1/PMC11145338.1.pdf?md5=d5286b18ebdc8ff46971663496c7c74d; Isoda et al., printed page 11, Figure 7E, lines and symbols | supports | Both curves peak at 12 hours. The larger drop belongs to cells lacking Atg45 at 12 to 24 hours and to wild type at 48 to 72 hours. Wild type still has more glycogen at the last time point. |
| controls | https://pmc-oa-opendata.s3.amazonaws.com/PMC11145338.1/PMC11145338.1.pdf?md5=d5286b18ebdc8ff46971663496c7c74d; Isoda et al., Figure 7B to D and caption | supports | Panel B follows protein processing. Panels C and D concern protein and transcript abundance. The reported multiple comparisons do not test glycogen decline. |
| coordinates | research/autophagic_glycogen_degradation-time-course-sources-2026-12-28.json; Comparison of line vertices and individual markers using two outlines of the plot | supports | The same early and late inequalities hold for all 16 endpoint choices per interval. The middle interval gives a larger decline for the mutant in seven comparisons and for wild type in nine. |
| reading | research/autophagic_glycogen_degradation-time-course-research-2026-12-28.md; Time course table and description of the sensitivity check | supports | The estimates use the original units and clarify the unequal interval lengths. Marker combinations cannot identify paired measurements. |
| display | pages/traits/physiology/autophagic_glycogen_degradation.html; Evidence and discussion of the fate of glycogen | supports | The page retains the open question and reports the limits of the lysate assay beside the time course. |

## Limits And Additional Notes

- One study and two representations. Values estimated from the figure carry plotting and rounding uncertainty. Source measurements and biological replicate identities were unavailable.
- The whole-cell lysate assay gives glycogen per unit of optical density. Changes can reflect synthesis, loss or changes in the material represented by that optical density.
- Panel A is a snapshot at 12 hours. No time-resolved measurement in the vacuole identifies the subsequent fate of the glycogen seen there.
- This comparison addresses budding yeast during sporulation. It does not reassess the other organisms or nutrient conditions.
- This is an author self-review. Two unrelated priority assertions still fail on both revisions. The structural example check skipped taxonomy resolution.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T044103Z-yeast-glycogen-loss-over-time
kind: record
repository: CultureBotAI/TraitMech
title: When budding yeast lost glycogen during sporulation
started_at: '2026-12-28T04:30:48Z'
finished_at: '2026-12-28T04:41:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked both forms of the paper, read the plot and
    the underlying marker positions, and verified the committed record and its generated
    outputs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The decline in whole-cell glycogen was larger in cells lacking Atg45 immediately
  after the peak. Wild type showed the larger late decline. Neither interval identifies
  where the cells consumed the glycogen seen in vacuoles.
scope:
  description: Verify the units, time course and interpretation of Figure 7 in Isoda
    et al. and its implications for autophagic glycogen degradation.
  selection: The earlier note generalized a faster decrease across sporulation. The
    plotted time course and the microscopy allow a more precise statement.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000647
  exclusions:
  - target: Attribution of glycogen hydrolysis to a particular enzyme or compartment
    reason: The measured change combines material from across the cell.
source:
  git_revision: af2098b6ccfb58209c5ee73339f64114ee41f5f4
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
    sha256: 66f881c1ef239c640c25c724bf501815a5d18b22ad2efc2b6dfdfd507498249c
    role: context
  - path: app/dashboard/priority.json
    sha256: 9baa27c89ec6e95170e01a203c22ef9185b37c591e86cc604c0cc56df1e29d2b
    role: context
  - path: app/discussions/data.js
    sha256: 440e18cabb4013581a7c602a4d9f959ebb430fae84b99623c58d4f7098048b06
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
    sha256: e6c713eea1618e185c72b4536e766f65f25ea4d743e75de4bb35553275976d54
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 618733238f00a49a6241995df39e40911bd5144ea25d6869332c064ed9a75bfd
    role: target
  - path: data/traits/physiology/autophagy.yaml
    sha256: a626ada56e6241c3227895e670b250174c9bd40d32a2a16d906b1de8b06a82ff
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
  - path: history/records/autophagic_glycogen_degradation/2026-10-06T172918Z-codex-329b11.yaml
    sha256: 16a79943313201f1c71c96ed7e8df1eaa1bdb7ca3854993f11b442f356d749bd
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml
    sha256: c5e887ac63aeb59fb02c60f12ae5237e67ef170d1fb29c1785181258488ab9d3
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-26T145013Z-codex-1be502.yaml
    sha256: 3ca9eeebd5a0d65788b14ce584770239b424c5e4fcc47bc5ce06e462ef491975
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-26T195230Z-codex-3d6a0f.yaml
    sha256: 78df6830bd984254a02bf7d39beeefc34dce8d45b7bb64869b8786cda58c5a6d
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-27T130053Z-codex-a83947.yaml
    sha256: b18c033d5043f394f3b0f4d7d4bdef9c4959f76f150167dc54c1bd4978009ede
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-28T043344Z-codex-7a8867.yaml
    sha256: e3b4de92ad04cbf8fce5751c6ca09338d8c73aed79c0602eb9b36c8d771d78f1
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
    sha256: ec89186c8625f0f15941c8ff65db71c3619eed30901bb364848d6edf74558852
    role: context
  - path: pages/category/ecology.html
    sha256: b5ae9bf5200a968d36e71ed12e5cb6b13037ad363cd5f1a0f76314264b240ab4
    role: context
  - path: pages/category/environment.html
    sha256: 32d4e82543d56d67cb6834fccaf104518443ed519c3b7d2af7f37a2e38dc0dad
    role: context
  - path: pages/category/genomics.html
    sha256: 421edba8927e25a996bd6f99ab0221f6abb65eea1102a3b45063a105e15d1f60
    role: context
  - path: pages/category/metabolism.html
    sha256: bdf0352aca09c36fcff7d118e27769a5180832146e8a551d2aea40b12b62b6d2
    role: context
  - path: pages/category/morphology.html
    sha256: ff9b4b1a5fe58e3b6e1132fd680ae54fd263e991596676e6ce97be06813f329f
    role: context
  - path: pages/category/observation.html
    sha256: a527830825b921777d885b180df78885f784340caf24f27e829adf59b88c90cf
    role: context
  - path: pages/category/other.html
    sha256: a0b47345df3f0578e38793a19e9f1a234f49ff851269c57c419156dc5be5f27d
    role: context
  - path: pages/category/physiology.html
    sha256: a60e64654eb75e4f157096c41dfa45220831b97ae227d319a70684b358262754
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1e0e14bd35f4a0753d5311fecc79513e5b847ef0714c13559660f7deec8d3d08
    role: context
  - path: pages/category/upper.html
    sha256: c3c5fa0c4659959eda0a1d89a42358bc9c2244865a453be258a967d99b739e44
    role: context
  - path: pages/data/traits.json
    sha256: 18c41d4d40ad0b01e88060cdf434101141a9cc053659a1e35993007d936764f9
    role: context
  - path: pages/graph.html
    sha256: 2e7589f107fc96b1ab68710a33566e6a38ef2a0ad5a9206653714b21715ea3e0
    role: context
  - path: pages/index.html
    sha256: a96f2a6a192671a18cb430c5b488c1e4acdb0aed830c188ce037cd3c06ded31b
    role: context
  - path: pages/map.html
    sha256: f0f19e1029fcd7e9a36ece95d45951dbf52addef7fb53e87eb1989be788d974f
    role: context
  - path: pages/sequence-map.html
    sha256: e1fc8a50de9a20dec11dd0752eae17ce621fcc89231a2c57427df906789ec89b
    role: context
  - path: pages/traits/physiology/autophagic_glycogen_degradation.html
    sha256: 64a358018822a7bbd65cd795d0e1c7f757708ce118f43131e83e00fe71b9919f
    role: context
  - path: pages/umap.html
    sha256: 752e57e895be675b831ff171e7263c09e1f363dc75afa89d6b5eb3562140a312
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6c07309b9a830ad1278122dabb80be36d07c346f01712ed6e3b0f7863026113
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a5c6511b8d48f1a8d57e60e98f6839ba206675fa00770387bfc9cb685510af3b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/autophagic_glycogen_degradation-causal-research-2026-12-13.md
    sha256: cab5bb39d58cd1ba9f1fa15fe7e80b2772ed0106b1be73451d6b8a73331d4ddd
    role: context
  - path: research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
    sha256: 781f9570105a035a3a118a35b2f61ca5186bade8ed1ad42d061eecbba6f2b853
    role: context
  - path: research/autophagic_glycogen_degradation-comparisons-research-2026-12-26.md
    sha256: 0a883ee1b9b4fa0225ea5bfca4dcbebd4571f355045d4962b6931bb21b58f3b5
    role: context
  - path: research/autophagic_glycogen_degradation-comparisons-sources-2026-12-26.json
    sha256: dc661a59f7c798de4e8f8af1646448993c3021d5abd13b77e05b8b8d47794dd2
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-research-2026-12-26.md
    sha256: 53c70fc7ca42d544531d619a511d536939954c3e88206c47db16e8f8397fc367
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-sources-2026-12-26.json
    sha256: 04cde3ad781f54d03565ce819b0461b0a6ecea7f13451d6ee6eea884a9ccebb2
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.json
    sha256: 7f59c09f9e0d4c06f39bf0db4835b6c0c06986a70683d543c430db16dec8e93c
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.md
    sha256: 862e1d6007a55728b338dd82b50719c0d0cb205b8bfc30e0700b15e9f958ea6e
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.json
    sha256: 359c58e3cd22fd48839e47ed9c2dc976bb88fc957ada12a1f214eb15f7da3359
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.md
    sha256: 92d03dfaa8e113829d743d8c10e4af97d3604d633dabbe76f6eaaf6a6279336a
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.json
    sha256: 4786eef39d5342c12e81af9f2ca77e5ad899c3bc85fe856cedf70530e6e96dc5
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.md
    sha256: 73236ab174cd4a748aaa5a5eb817d22f5dde0a1ee2f45acd5e05f3efd323e6bb
    role: context
  - path: research/autophagic_glycogen_degradation-sga1-research-2026-12-27.md
    sha256: 2921a20cd956005c1a9d1a3c1af0ffec5e08094f4d797cf7ed7d03bfe53f5971
    role: context
  - path: research/autophagic_glycogen_degradation-sga1-sources-2026-12-27.json
    sha256: cdf1e367affd0932743b3c98ae93c92b3cdbaa1a122fd4611770cd449120110d
    role: context
  - path: research/autophagic_glycogen_degradation-time-course-research-2026-12-28.md
    sha256: a44ff5519177ed16d2129825f3ef053c28f45f3bf31eda55a3444bad9aaae65d
    role: context
  - path: research/autophagic_glycogen_degradation-time-course-sources-2026-12-28.json
    sha256: 11b783c90e0790522429bd8730556d90850f3724b8782747ac16bc8c98e9b2d9
    role: context
  - path: research/autophagy-activation-research-2026-12-27.md
    sha256: 5d3feb6888754b3ca269ad78f8fa2d6a9633827ad2e21c365f779da236531c80
    role: context
  - path: research/autophagy-activation-sources-2026-12-27.json
    sha256: 187568e75c03ae3e09c9644bc875c8b172221b592e429355899979b4898e6170
    role: context
  - path: research/autophagy-causal-research-2026-12-13.md
    sha256: e9dd66232a489401a5c489d45f30604988c94df3d8491867594b5840df11f300
    role: context
  - path: research/autophagy-causal-sources-2026-12-13.json
    sha256: 7fab32e12d51e157fd5ece0e7b09ec3cda22bc59bd8729cc7315848757c7f95e
    role: context
  - path: research/autophagy-glycogen-capture-research-2026-12-27.md
    sha256: 93f03da17b687d7819ee5023bd0df4c5b2d38d50e676c3a7000d19205540f856
    role: context
  - path: research/autophagy-glycogen-capture-sources-2026-12-27.json
    sha256: dc0d23a1fca9513b1fa161b48c6510e8cc75165cf4896148d1f762a760a756fe
    role: context
  - path: research/autophagy-gsy2-control-research-2026-12-27.md
    sha256: a4e5dcdd5afbb69dbeb4437bac1f6e77d08d06e44e2bd8a8835659aa940761f9
    role: context
  - path: research/autophagy-gsy2-control-sources-2026-12-27.json
    sha256: eba56c6c294bac7ae1b419bf1670bb7f3d62c28373357ff89acbfa05bdc64dec
    role: context
  - path: research/autophagy-gsy2-research-2026-12-27.md
    sha256: 03c37d747d377d04202a2369b70cb3ea81a0830984d523fffd2e46f2f78932a4
    role: context
  - path: research/autophagy-gsy2-sources-2026-12-27.json
    sha256: e6d47d1a8d3bc59938146a02be80d42313cc87e878fdd694431135206d68b1cc
    role: context
  - path: research/autophagy-vacuolar-delivery-research-2026-12-27.md
    sha256: 6d3124ded08e90b85d5a787b2e2854b03c38faedb0df53a3c90a45c7f32d35b0
    role: context
  - path: research/autophagy-vacuolar-delivery-sources-2026-12-27.json
    sha256: ba3befa1109373d58b767da6d76f0509ee9342bcd246dbc6effc4b1d26958815
    role: context
  - path: reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml
    sha256: ba1baa75e92e26ae2bee6e52a8b3a892f8131dde24e2a385b29cd3a84e151a09
    role: context
  - path: reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.md
    sha256: f5d11bc18d46cba25d903a79bba3e5b559ef051cda4034c791ffd575bd416449
    role: context
  - path: reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.yaml
    sha256: 2e9660fe72059487cb3c8d83c1bb74e3204ba420182cd69392dfdb736450e3b6
    role: context
  - path: reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.md
    sha256: 9f79d83bd531be5f1e4502b73f00e4a9ce05be47501e62a8534f31bc6f9ace3f
    role: context
  - path: reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.yaml
    sha256: b3edcd50a6396a5aa54b6ea026f3b62fb6712c608498e9594a13276b798246a0
    role: context
  - path: reviews/structured/20261227T230234Z-yeast-glycogen-and-gsy2-turnover/review.md
    sha256: c0924bab1bbcc38d3a527c84dd22703f9becdc2de2efd450ce1c44e1b52155ce
    role: context
  - path: reviews/structured/20261227T230234Z-yeast-glycogen-and-gsy2-turnover/review.yaml
    sha256: bf43affb9f66e042cc629f5c365f46ab79fd8e30164e0bfa803563280e822c03
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagic_glycogen_degradation_trait.py
    sha256: 4fc118ae460a6ad8b3e0c7bd98d3a9ed5c7a0f9cc7c96dd72e34046c4ebbe2aa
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
  - path: tests/test_add_autophagic_glycogen_degradation_trait.py
    sha256: d0ee54e4e650fcb895665ed70a785535bb0599c4135daa903b6a291b94c7af1f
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
  target_id: traitmech:000647
  path: data/traits/physiology/autophagic_glycogen_degradation.yaml
  label: autophagic glycogen degradation
  ownership_note: Reconcile Figure 7E units, the time course and normalization with
    Figure 7A and the authors’ assay. Test which intervals and which compartments
    the observed changes identify.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000647
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The open question about glycogen fate now cites the lysate measurement
    in Figure 7E.
  target_ids:
  - traitmech:000647
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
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
  - traitmech:000647
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000647
  command: just validate data/traits/physiology/autophagic_glycogen_degradation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000647
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 430 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000647
  command: uv run --offline pytest -q --tb=short tests/test_add_autophagic_glycogen_degradation_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  summary: All 2,053 history links passed.
  target_ids:
  - traitmech:000647
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000647
  command: just validate-strict data/traits/physiology/autophagic_glycogen_degradation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 996 examples passed structural checks. The check omitted taxon resolution.
    This record has no examples.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The valid record passed. Validation rejected a missing reference, an invalid
    support value, an unknown field and a missing discussion prompt.
  target_ids:
  - traitmech:000647
  command: Check the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The original caption, axis and XML agree on micrograms. The early and late
    rankings hold across both calibrations and every marker choice. The middle interval
    permits either ordering.
  target_ids:
  - traitmech:000647
  command: Read the figure and the XML, calibrate two frames and test each of 16 possible
    marker combinations per interval
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The data export contains the edited record exactly once. The discussion
    gained a ninth reference. The other discussion entries match the parent revision.
  target_ids:
  - traitmech:000647
  command: Check the trait page, full corpus export and discussion index against the
    record
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000647
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 149 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000647
  command: Native review inspection and local Git blob comparison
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
  - traitmech:000647
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: All priority rows and the dashboard match. This trait still requires a
    causal graph.
  target_ids:
  - traitmech:000647
  command: Compare the complete prioritization tables and rendered HTML on both revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/autophagic_glycogen_degradation.yaml
  locator: Definition, parent, fourth evidence note and open discussion of assays
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: The trait requires degradation of intracellular glycogen through delivery
    to a lysosome or vacuole. The note now locates the faster decline in the first
    interval after the peak.
  snapshot_sha256: 618733238f00a49a6241995df39e40911bd5144ea25d6869332c064ed9a75bfd
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.yaml
  locator: Review of Sga1 localization and enzyme activity
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: The enzyme and localization annotations do not connect hydrolysis to the
    glycogen seen in the vacuole.
  snapshot_sha256: b3edcd50a6396a5aa54b6ea026f3b62fb6712c608498e9594a13276b798246a0
- evidence_id: parent
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: Autophagy, the immediate parent
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: The parent covers a broader process. The daughter record adds the identity
    of the cargo and its degradation.
  snapshot_sha256: a626ada56e6241c3227895e670b250174c9bd40d32a2a16d906b1de8b06a82ff
- evidence_id: units
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11145338/fullTextXML
  locator: Isoda et al., Figure 7E caption and glycogen measurement in STAR Methods
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: The authors report two observations and express glycogen in micrograms
    per unit of optical density at 600 nm. The assay measures glucose after enzyme
    treatment of lysates.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: snapshot
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11145338/fullTextXML
  locator: Isoda et al., Results for Figure 7A and discussion of glycogen use during
    sporulation
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: Microscopy at 12 hours places glycogen in vacuolar fluid and autophagic
    bodies. The location of subsequent consumption remains uncertain.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: curves
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11145338.1/PMC11145338.1.pdf?md5=d5286b18ebdc8ff46971663496c7c74d
  locator: Isoda et al., printed page 11, Figure 7E, lines and symbols
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: Both curves peak at 12 hours. The larger drop belongs to cells lacking
    Atg45 at 12 to 24 hours and to wild type at 48 to 72 hours. Wild type still has
    more glycogen at the last time point.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: controls
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11145338.1/PMC11145338.1.pdf?md5=d5286b18ebdc8ff46971663496c7c74d
  locator: Isoda et al., Figure 7B to D and caption
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: Panel B follows protein processing. Panels C and D concern protein and
    transcript abundance. The reported multiple comparisons do not test glycogen decline.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: coordinates
  kind: record_content
  reference: research/autophagic_glycogen_degradation-time-course-sources-2026-12-28.json
  locator: Comparison of line vertices and individual markers using two outlines of
    the plot
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: The same early and late inequalities hold for all 16 endpoint choices per
    interval. The middle interval gives a larger decline for the mutant in seven comparisons
    and for wild type in nine.
  snapshot_sha256: 11b783c90e0790522429bd8730556d90850f3724b8782747ac16bc8c98e9b2d9
- evidence_id: reading
  kind: record_content
  reference: research/autophagic_glycogen_degradation-time-course-research-2026-12-28.md
  locator: Time course table and description of the sensitivity check
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: The estimates use the original units and clarify the unequal interval lengths.
    Marker combinations cannot identify paired measurements.
  snapshot_sha256: a44ff5519177ed16d2129825f3ef053c28f45f3bf31eda55a3444bad9aaae65d
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/autophagic_glycogen_degradation.html
  locator: Evidence and discussion of the fate of glycogen
  accessed_at: '2026-12-28T04:41:03Z'
  support: supports
  summary: The page retains the open question and reports the limits of the lysate
    assay beside the time course.
  snapshot_sha256: 64a358018822a7bbd65cd795d0e1c7f757708ce118f43131e83e00fe71b9919f
assessments:
- assessment_id: identity
  area: identity
  topic: What must the evidence establish?
  outcome: supported
  summary: The proposed trait narrows autophagy to degradation of a particular cargo.
    Demonstrating delivery fulfills only one part of that definition. The parent and
    scope remain appropriate.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - record
  - parent
- assessment_id: scale
  area: evidence
  topic: Which units and samples did the authors use?
  outcome: supported
  summary: The original axis and the XML caption identify micrograms per OD600 unit.
    A plain text extraction lost the Greek prefix. The measured material came from
    lysates, with two observations per group and time.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - units
  - curves
  - reading
- assessment_id: time
  area: evidence
  topic: When is the decline larger in cells lacking Atg45?
  outcome: supported
  summary: From 12 to 24 hours the mutant lost approximately 40 μg per OD600 unit
    compared with 24 in wild type. Over the final 24 hours the drops were about 1
    and 5 respectively. A lower amount remaining at 72 hours can coexist with a smaller
    late decline.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - curves
  - coordinates
  - reading
- assessment_id: sensitivity
  area: evidence
  topic: How much depends on the choice of marker?
  outcome: supported
  summary: All choices preserve the early and late ordering. The 24 to 48 hour comparison
    can reverse. The two representations belong to one study. The marker check supplies
    no pairing information or statistical test.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - units
  - curves
  - coordinates
- assessment_id: controls
  area: scope
  topic: Can the other panels resolve that uncertainty?
  outcome: supported
  summary: The significance tests address different endpoints. Neither processing
    of the tagged protein nor an abundance difference identifies the rate or site
    of polymer cleavage.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - controls
  - snapshot
  - units
- assessment_id: mechanism
  area: graph
  topic: Can the measurements support a causal chain through hydrolysis?
  outcome: unknown
  summary: The location at 12 hours and the subsequent change across the cell concern
    different pools. The time course cannot separate synthesis from loss, assign breakdown
    to a compartment or identify an enzyme acting on delivered material. A molecular
    graph and an exemplar of the entire process remain open.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - record
  - previous
  - units
  - snapshot
  - curves
- assessment_id: review
  area: provenance
  topic: What did this review verify?
  outcome: supported
  summary: The author checked the original PDF against its XML, recomputed the interval
    comparisons from both calibrations, verified the four cited excerpts and compared
    the rendered page with the local record. The research inventory records the two
    files separately.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - record
  - coordinates
  - reading
  - display
findings:
- finding_id: scope
  issue_key: yeast-glycogen-fate-after-delivery
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The fate of the glycogen observed in vacuoles remains open
  description: The lysate assay pools compartments. Its time course cannot attribute
    the decline to local hydrolysis of the delivered material. The earlier enzyme
    review leaves the connection to that material unresolved.
  target_ids:
  - traitmech:000647
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#autophagic-glycogen-degradation-assays-and-exemplars
  evidence_ids:
  - record
  - previous
  - units
  - snapshot
  - curves
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
actions:
- action_id: review-fate-of-delivered-glycogen
  description: When additional local evidence becomes available, check whether a study
    follows the same glycogen pool through delivery and hydrolysis in a named organism.
  finding_ids:
  - scope
  target_ids:
  - traitmech:000647
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Check the organism, physiological state and compartment for each observation.
  - Require evidence that distinguishes polymer hydrolysis from protein processing,
    retention and redistribution.
  - Link an endogenous catalyst only when the evidence connects its activity to the
    delivered pool.
links:
- research/autophagic_glycogen_degradation-time-course-sources-2026-12-28.json
- research/autophagic_glycogen_degradation-time-course-research-2026-12-28.md
- history/records/autophagic_glycogen_degradation/2026-12-28T043344Z-codex-7a8867.yaml
- research/autophagic_glycogen_degradation-sga1-sources-2026-12-27.json
- research/autophagic_glycogen_degradation-sga1-research-2026-12-27.md
- reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.yaml
- research/autophagic_glycogen_degradation-comparisons-research-2026-12-26.md
- research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
limitations:
- One study and two representations. Values estimated from the figure carry plotting
  and rounding uncertainty. Source measurements and biological replicate identities
  were unavailable.
- The whole-cell lysate assay gives glycogen per unit of optical density. Changes
  can reflect synthesis, loss or changes in the material represented by that optical
  density.
- Panel A is a snapshot at 12 hours. No time-resolved measurement in the vacuole identifies
  the subsequent fate of the glycogen seen there.
- This comparison addresses budding yeast during sporulation. It does not reassess
  the other organisms or nutrient conditions.
- This is an author self-review. Two unrelated priority assertions still fail on both
  revisions. The structural example check skipped taxonomy resolution.
tags:
- microbiology
- yeast
- autophagy
- glycogen
```
