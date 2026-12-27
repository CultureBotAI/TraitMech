# What do the Naphthol AS-BI bands identify?

- Review: 20261227T091211Z-naphthol-bands-and-substrates
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T08:59:15Z
- Finished UTC: 2026-12-27T09:12:11Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The acid stain marked particles and cell sap in Aspergillus niger 1617. The cited purification concerns A. nidulans. The 1986 panel descriptions do not establish use of the phosphate ester named in the 2009 instructions.

## Scope And Provenance

Assess whether the fungal bands or historical reporter tests identify a microbial catalyst for the exact substrate.

Selection: The fungal paper links the stain to the gel and cites enzyme purification. The older assay tables use a familiar test position with different substrate names.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c4dff776117e38e3412ae488609e1ddc065d6541.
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
| audit uniprot | passed | True | traitmech:000174 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000174 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000174 | The discussion now distinguishes the fungal species and the historical reagent labels. |
| validate history | passed | True | traitmech:000174 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000174 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000174 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000174 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000174 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000174 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000174 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000174 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000174 | All 968 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000174 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000174 | The validated candidate preserved all four organism examples. The graph, predicate, discussion anchor and snippet audits found no new issues. |
| source check | passed | True | traitmech:000174 | All six passages match the archived PDFs. The 1986 row labels and the later test 12 substrate retain their published spellings. The species attribution follows the subject in the original Discussion. |
| rendered | passed | True | traitmech:000174 | The exported record and one discussion changed. The priority queue and all graph reports stayed unchanged. The page carries the reporter evidence, its limits and all four examples. |
| taxonomy | passed | True | traitmech:000174 | All 968 examples resolve. The 91 label warnings on other records are identical to those before the change. The four organism examples are unchanged. |
| qc | passed | True | traitmech:000174 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000174 | All 137 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000174 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000174 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows remained identical. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which substrate defines the phenotype?

identity: supported. Targets: traitmech:000174.

The definition requires Naphthol AS-BI phosphate. The 2009 instructions specify it, and the fungal paper describes the sodium salt for staining. The earlier panel results leave the reagent ambiguous.

### What does the microscopic comparison establish?

evidence: supported. Targets: traitmech:000174.

The granules and cell sap stained in young and old hyphae. Comparing apparent sizes across different stains cannot determine the identity of each particle.

### Can migration and age identify a catalyst?

consistency: supported. Targets: traitmech:000174.

The change at C is clear in the text. The uncertain B label limits the correspondence between lanes. Activity distributed across bands cannot establish a count of genes.

### Which fungus supplied the purified enzymes?

grounding: supported. Targets: traitmech:000174.

The antecedent of the purification statement is A. nidulans. The citation does not identify the enzyme responsible for the reporter band in A. niger 1617.

### Can the 2009 kit instructions be applied retrospectively?

scope: supported. Targets: traitmech:000174.

MicrO groups the phosphate and phosphodiamide labels under a single assay. That supports a possible naming explanation for the historical difference. It leaves the older reagent identity open, and the assay class cannot supply an exact phenotype mapping.

### Can the reaction be assigned to a protein?

graph: concern. Targets: traitmech:000174.

The reporter chemistry and the species both need to match the tested protein. A spatial pattern, a migrating band and an enzyme purified in a different species leave the required causal link open.

## Findings

### catalyst: The protein responsible for the reporter reaction remains unresolved

major / open / confirmed; issue key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap.

The sources support the stain in A. niger. They leave the protein behind the activity and the products of the specific reaction unverified.

## Recommended Actions And Acceptance Checks

### check-products

Check for a source that assigns this reaction to an identified microbial protein and establishes the products.

- Verify that the identified protein came from the organism supplying the activity evidence.
- Check the exact reporter substrate and the evidence for each product.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml; Reporter evidence and discussion of the missing graph | supports | The record keeps the four positive examples and assigns the electrophoresis to A. niger 1617. The enzyme identity and products remain open. |
| prior | reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.yaml; Comparison of two panel tests | context_only | The two bacterial results can disagree in both directions. Acid phosphatase activity alone cannot identify the Naphthol AS-BI reaction. |
| stain | DOI:10.2323/jgam.14.263; Pages 264–269, Figure 3E–H and its legend | supports | The stain was visible in cell sap and in particles that appeared smaller and more numerous than those in the succinic dehydrogenase images. The author cautions that staining can alter apparent shape. |
| bands | DOI:10.2323/jgam.14.263; Page 274, Figure 6 and associated text | supports | The fast acid band C lost much of its signal. The later B label carries a question mark. The gel cannot by itself identify a protein or a regulatory event. |
| species | DOI:10.2323/jgam.14.263; Discussion on page 276 and references 25 and 26 on page 277 | supports | The author cites genetic work and purification in Aspergillus nidulans. The proposed interpretation involving shared subunits is conditional. The paper reports activity bands for A. niger. |
| historical | DOI:10.1007/BF00429320; Pages 164–169, Tables 1–4 | context_only | The commercial test and extended panel use the printed substrate names phosphodiamide and phosphadiamide respectively. The footnote to Table 4 covers both possible directions for an omitted result. |
| insert | https://labware.saccosystem.com/download-pdf/10729/l020673.pdf; English reading table, PDF page 6, tests 11, 12 and 15 | supports | The 2009 instructions specify the phosphate ester at position 12. A shared test number does not identify the earlier reagent. |
| terms | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; MicrO class MICRO:0000670, related synonyms and parent MICRO:0000650 | context_only | The phosphoamidase assay lists phosphate and phosphodiamide names as related synonyms. The parent is a phosphatase assay. This grouping explains a possible terminology overlap. It cannot identify a reagent lot or equate an assay with an organism phenotype. |
| inventory | research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json; Source locators and six verified passages | supports | The two research articles and the manufacturer instructions each have a source hash and page references. |

## Limits And Additional Notes

- Granule size and band mobility cannot identify the protein responsible for reporter hydrolysis. The review checked the Dorn citations in Nagasaki without inferring their primary data.
- The 1986 labels do not establish equivalence to the 2009 substrate or prove that the formulation changed.
- Only previously available sources were considered. A text search can miss image labels, abbreviated names and alternative spellings.
- The supplementary search covered 7,667 non-PDF text units. It found 31 matches in 19 archived objects. It skipped missing files, large containers and unsupported formats. The MicrO entry is terminology evidence only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T091211Z-naphthol-bands-and-substrates
kind: record
repository: CultureBotAI/TraitMech
title: What do the Naphthol AS-BI bands identify?
started_at: '2026-12-27T08:59:15Z'
finished_at: '2026-12-27T09:12:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original figures, citations and reagent
    tables with the updated record and its rendered page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The acid stain marked particles and cell sap in Aspergillus niger 1617. The
  cited purification concerns A. nidulans. The 1986 panel descriptions do not establish
  use of the phosphate ester named in the 2009 instructions.
scope:
  description: Assess whether the fungal bands or historical reporter tests identify
    a microbial catalyst for the exact substrate.
  selection: The fungal paper links the stain to the gel and cites enzyme purification.
    The older assay tables use a familiar test position with different substrate names.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000174
  exclusions:
  - target: The original Dorn experiments and any unpublished kit formulation history
    reason: The species attribution comes from Nagasaki’s discussion. The printed
      reagent labels do not settle the composition of earlier lots.
source:
  git_revision: c4dff776117e38e3412ae488609e1ddc065d6541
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
    sha256: 3a03a96ae982183d54f6694791b40c06fc292acf639fdcfcd4972fb08183c234
    role: context
  - path: app/dashboard/priority.json
    sha256: b5405f4939a5d5a17b2ae2fd65d5af5484165752400a6675a0335c46e3216b6d
    role: context
  - path: app/discussions/data.js
    sha256: f93d3da1eb8cc54444e1b1db7aa51471f60191c41e532035427a9ea22f7ac84f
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
    sha256: 9775a65ba43828bcd322672a2c8e6768e582d0d98540689d1483977a0361cde1
    role: context
  - path: data/traits/physiology/acid_phosphatase_activity.yaml
    sha256: 46b352bd695c358c3ad5a966ac51a5796b64c749ddc50d42a534834f22cfe81f
    role: context
  - path: data/traits/physiology/alkaline_phosphatase_activity.yaml
    sha256: f7ea077a2c105edb73eb6276dc2d013b7321858eacedfc7fcc23e9f36ad91ada
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 55db09c605042e3ea8ac6aee4beac99f4a6f3d34960068bdcba53d9b94858056
    role: context
  - path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    sha256: 4e29dd355ea36ac4398d5a42057ca7d0587de9a36eceb3ceff7b2cb9c307cf80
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
    sha256: 681d73a14b10095c5657c57ae65e99b22588b0dae5fcdffb5c317533b4d1ddd0
    role: context
  - path: pages/category/ecology.html
    sha256: 7c978083a544d867d87d021bad228258734ed3a58db0042413c7269178bbaa35
    role: context
  - path: pages/category/environment.html
    sha256: 1800e8d4602a4d78d550d0c46a65f12d5e2e2cee5c78e2412d42147982af2bcc
    role: context
  - path: pages/category/genomics.html
    sha256: c3ba789216040b95d7c22b0f72c6fe00cd2a994a121bca36a28856abd16139b6
    role: context
  - path: pages/category/metabolism.html
    sha256: dbc5c4bf47e01e70b33b0b1b141cd3d80f51889a3621d84fb5112b68981ea7af
    role: context
  - path: pages/category/morphology.html
    sha256: 96e8351c3f8524c60cd30f95e001679939b274fb84c3c6cd29157a4cc61198b5
    role: context
  - path: pages/category/observation.html
    sha256: ed0e3232716522114452ddb8c65464e1800c3333e7166ba45a048fcef25b70f9
    role: context
  - path: pages/category/other.html
    sha256: 68f9daed9671b1fdc5e9ef11ab19a9a966606a03d10bd54a92e20cfce526f5bd
    role: context
  - path: pages/category/physiology.html
    sha256: fb22dc989f6bf86bcfe76e35b7c969037e03dcdea959db4ef43434a4bcfe1260
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b3ce526111e864ab2edd6dd2cbb79fe1a2f95f5bb30c6d9ecd1f4752358d7bc3
    role: context
  - path: pages/category/upper.html
    sha256: 9c4e92d79a19707dfe16047819e6bb2091f05f20e4f10b81f07073932abda9f7
    role: context
  - path: pages/data/traits.json
    sha256: dffbd6a2904202db7423eb2f4079a0ea3751a08c39d268ec31a676b2313e7a44
    role: context
  - path: pages/graph.html
    sha256: c92783471550e6d737ee833bf538128da23593b9911669e07ba37d296e57ef12
    role: context
  - path: pages/index.html
    sha256: 126269e6bdb9b19ce891e530a7624b32a193366958ef4b41c0c1cceee63e4729
    role: context
  - path: pages/map.html
    sha256: 0a421d0c6477ded727e0539a8c3453c9853ec1e0a252abf9f1ddcca3c87614f7
    role: context
  - path: pages/sequence-map.html
    sha256: c113b0a344b80eae25facd13289727f6d945364b6caadc3962fa0189a107e6a1
    role: context
  - path: pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html
    sha256: e233c5e62783804fcce783ef9cd6098bb56de3bf42539870b1afcdea0ccf5834
    role: context
  - path: pages/umap.html
    sha256: 2116cd6f7a94c142c823a81dbc6128217ce855b2da17390385e1342ffe617477
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a3085f7f04fc9aa86df6e49f3ee63d6fb9340f304b882d193606bbc646ce34a8
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1f0c29c0015498fecd6c4e0f84987c64bdfa7931104c5ba198331c209b3083e6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a50b8fc45a9f6c6902cdf4fefd5277c44e688f53fcb69f1712e52572cdbba4ac
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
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
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-research-2026-12-27.md
    sha256: a7d5fe0e90b0256191c1e0a97e24895692e46047f6ffad66a3e5ce2a4908ca77
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json
    sha256: bcf0b305060af1759a67e777e47f6da5083d1bdc1ef8866278c6708c2526816d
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
  target_id: traitmech:000174
  path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  label: naphthol-AS-BI-phosphohydrolase activity
  ownership_note: Check for direct attribution of the Naphthol AS-BI reaction to a
    sequence-defined microbial phosphatase. Inspect individual electrophoretic bands
    and distinguish the activity stain from other substrates and assays.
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
  summary: The UniProt audit reported no findings for 627 uses.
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
  summary: The discussion now distinguishes the fungal species and the historical
    reagent labels.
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
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000174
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
  summary: All 968 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validated candidate preserved all four organism examples. The graph,
    predicate, discussion anchor and snippet audits found no new issues.
  target_ids:
  - traitmech:000174
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All six passages match the archived PDFs. The 1986 row labels and the later
    test 12 substrate retain their published spellings. The species attribution follows
    the subject in the original Discussion.
  target_ids:
  - traitmech:000174
  command: Compare the original article pages, commercial reading table and gel figures
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The exported record and one discussion changed. The priority queue and
    all graph reports stayed unchanged. The page carries the reporter evidence, its
    limits and all four examples.
  target_ids:
  - traitmech:000174
  command: Compare the page, discussion index, priority table and exported traits
    to the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 968 examples resolve. The 91 label warnings on other records are identical
    to those before the change. The four organism examples are unchanged.
  target_ids:
  - traitmech:000174
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000174
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 137 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority rows remained identical. The two assertions failed on the same lines
    for both revisions.
  target_ids:
  - traitmech:000174
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  locator: Reporter evidence and discussion of the missing graph
  accessed_at: '2026-12-27T09:12:10Z'
  support: supports
  summary: The record keeps the four positive examples and assigns the electrophoresis
    to A. niger 1617. The enzyme identity and products remain open.
  snapshot_sha256: 4e29dd355ea36ac4398d5a42057ca7d0587de9a36eceb3ceff7b2cb9c307cf80
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.yaml
  locator: Comparison of two panel tests
  accessed_at: '2026-12-27T09:12:10Z'
  support: context_only
  summary: The two bacterial results can disagree in both directions. Acid phosphatase
    activity alone cannot identify the Naphthol AS-BI reaction.
  snapshot_sha256: a6f66d050d4daa23690a2268ac2dea0fa0cdb24fab584b483c8cdc6a2c40b19b
- evidence_id: stain
  kind: primary_source
  reference: DOI:10.2323/jgam.14.263
  locator: Pages 264–269, Figure 3E–H and its legend
  accessed_at: '2026-12-27T09:12:10Z'
  support: supports
  summary: The stain was visible in cell sap and in particles that appeared smaller
    and more numerous than those in the succinic dehydrogenase images. The author
    cautions that staining can alter apparent shape.
  snapshot_sha256: 7fbc928d220043c7656aaee09be95512f295a2c33bf437c61c92534cca529e2f
- evidence_id: bands
  kind: primary_source
  reference: DOI:10.2323/jgam.14.263
  locator: Page 274, Figure 6 and associated text
  accessed_at: '2026-12-27T09:12:10Z'
  support: supports
  summary: The fast acid band C lost much of its signal. The later B label carries
    a question mark. The gel cannot by itself identify a protein or a regulatory event.
  snapshot_sha256: 7fbc928d220043c7656aaee09be95512f295a2c33bf437c61c92534cca529e2f
- evidence_id: species
  kind: primary_source
  reference: DOI:10.2323/jgam.14.263
  locator: Discussion on page 276 and references 25 and 26 on page 277
  accessed_at: '2026-12-27T09:12:10Z'
  support: supports
  summary: The author cites genetic work and purification in Aspergillus nidulans.
    The proposed interpretation involving shared subunits is conditional. The paper
    reports activity bands for A. niger.
  snapshot_sha256: 7fbc928d220043c7656aaee09be95512f295a2c33bf437c61c92534cca529e2f
- evidence_id: historical
  kind: primary_source
  reference: DOI:10.1007/BF00429320
  locator: Pages 164–169, Tables 1–4
  accessed_at: '2026-12-27T09:12:10Z'
  support: context_only
  summary: The commercial test and extended panel use the printed substrate names
    phosphodiamide and phosphadiamide respectively. The footnote to Table 4 covers
    both possible directions for an omitted result.
  snapshot_sha256: 086cc515ceea16795621aa685e8d90b42720ad180cb0e97d1ed7d1f9f925caa7
- evidence_id: insert
  kind: primary_source
  reference: https://labware.saccosystem.com/download-pdf/10729/l020673.pdf
  locator: English reading table, PDF page 6, tests 11, 12 and 15
  accessed_at: '2026-12-27T09:12:10Z'
  support: supports
  summary: The 2009 instructions specify the phosphate ester at position 12. A shared
    test number does not identify the earlier reagent.
  snapshot_sha256: 08b1cd32eb5d45802e4acff88fa3a062cd2f71dee15f6c13b8314e75c9d66488
- evidence_id: terms
  kind: authority
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: MicrO class MICRO:0000670, related synonyms and parent MICRO:0000650
  accessed_at: '2026-12-27T09:12:11Z'
  support: context_only
  summary: The phosphoamidase assay lists phosphate and phosphodiamide names as related
    synonyms. The parent is a phosphatase assay. This grouping explains a possible
    terminology overlap. It cannot identify a reagent lot or equate an assay with
    an organism phenotype.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: inventory
  kind: record_content
  reference: research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json
  locator: Source locators and six verified passages
  accessed_at: '2026-12-27T09:12:11Z'
  support: supports
  summary: The two research articles and the manufacturer instructions each have a
    source hash and page references.
  snapshot_sha256: bcf0b305060af1759a67e777e47f6da5083d1bdc1ef8866278c6708c2526816d
assessments:
- assessment_id: reporter
  area: identity
  topic: Which substrate defines the phenotype?
  outcome: supported
  summary: The definition requires Naphthol AS-BI phosphate. The 2009 instructions
    specify it, and the fungal paper describes the sodium salt for staining. The earlier
    panel results leave the reagent ambiguous.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - insert
  - historical
  - stain
- assessment_id: localization
  area: evidence
  topic: What does the microscopic comparison establish?
  outcome: supported
  summary: The granules and cell sap stained in young and old hyphae. Comparing apparent
    sizes across different stains cannot determine the identity of each particle.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - stain
  - record
- assessment_id: mobility
  area: consistency
  topic: Can migration and age identify a catalyst?
  outcome: supported
  summary: The change at C is clear in the text. The uncertain B label limits the
    correspondence between lanes. Activity distributed across bands cannot establish
    a count of genes.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - bands
  - species
- assessment_id: organism
  area: grounding
  topic: Which fungus supplied the purified enzymes?
  outcome: supported
  summary: The antecedent of the purification statement is A. nidulans. The citation
    does not identify the enzyme responsible for the reporter band in A. niger 1617.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - species
  - bands
  - record
- assessment_id: history
  area: scope
  topic: Can the 2009 kit instructions be applied retrospectively?
  outcome: supported
  summary: MicrO groups the phosphate and phosphodiamide labels under a single assay.
    That supports a possible naming explanation for the historical difference. It
    leaves the older reagent identity open, and the assay class cannot supply an exact
    phenotype mapping.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - historical
  - insert
  - terms
  - prior
- assessment_id: assignment
  area: graph
  topic: Can the reaction be assigned to a protein?
  outcome: concern
  summary: The reporter chemistry and the species both need to match the tested protein.
    A spatial pattern, a migrating band and an enzyme purified in a different species
    leave the required causal link open.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - inventory
  - stain
  - bands
  - species
findings:
- finding_id: catalyst
  issue_key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The protein responsible for the reporter reaction remains unresolved
  description: The sources support the stain in A. niger. They leave the protein behind
    the activity and the products of the specific reaction unverified.
  target_ids:
  - traitmech:000174
  field_paths:
  - causal_graphs
  - discussions#naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - bands
  - species
  - insert
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-products
  description: Check for a source that assigns this reaction to an identified microbial
    protein and establishes the products.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000174
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify that the identified protein came from the organism supplying the activity
    evidence.
  - Check the exact reporter substrate and the evidence for each product.
links:
- research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json
- research/naphthol_as_bi_phosphohydrolase_activity-bands-research-2026-12-27.md
- history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T090608Z-codex-d972cf.yaml
- reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.yaml
limitations:
- Granule size and band mobility cannot identify the protein responsible for reporter
  hydrolysis. The review checked the Dorn citations in Nagasaki without inferring
  their primary data.
- The 1986 labels do not establish equivalence to the 2009 substrate or prove that
  the formulation changed.
- Only previously available sources were considered. A text search can miss image
  labels, abbreviated names and alternative spellings.
- The supplementary search covered 7,667 non-PDF text units. It found 31 matches in
  19 archived objects. It skipped missing files, large containers and unsupported
  formats. The MicrO entry is terminology evidence only.
tags:
- microbiology
- phosphatase
- reporter
```
