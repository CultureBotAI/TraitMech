# Which glutamyl amide would remain after cleavage between the residues?

- Review: 20261228T143026Z-glutamyl-amide-position
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T14:20:20Z
- Finished UTC: 2026-12-28T14:30:26Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Cutting between the residues of CHEBI:90727 would leave CHEBI:90440. The gamma isomer has the same formula and a different bond. Separate assays use these compounds as substrates. Their definitions leave the actual reaction sequence unresolved.

## Scope And Provenance

Check the structure of the proposed intermediate, the mapping of single-residue assays and the specificity of the linked reactions.

Selection: The earlier assessment left the possible intermediate identified only by its calculated composition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ce400550abfbea66cd09bc031e9d07e82993b2c4.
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
| audit uniprot | passed | True | traitmech:000173 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000173 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000173 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000173 | The discussion distinguishes two isomers and keeps the order of cleavage open. |
| validate history | passed | True | traitmech:000173 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000173 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000173 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000173 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000173 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000173 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000173 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000173 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000173 | All 1002 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000173 | All 45 overlapping checks passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000173 | The writer accepted the change. Two negative checks rejected a missing reference and an invalid support value. |
| source check | passed | True | traitmech:000173 | The four excerpts match the stored names or definitions. Only CHEBI:90440 preserves the terminal amide of the reference after removal of the first residue. Its gamma isomer passes the same atom balance. |
| rendered | passed | True | traitmech:000173 | The page and index preserve the evidence, its qualifications and the open question. The priority table did not change. |
| taxonomy | passed | True | traitmech:000173 | All 1002 examples resolve. The 88 label warnings on other records are identical to those before the change. All four examples on this record retain their original labels and identifiers. |
| qc | passed | True | traitmech:000173 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000173 | All 141 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000173 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000173 | Both versions give the same 20 recommendations for pH and salinity traits. All priority scores and actions agree. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What does the phenotype describe?

identity: supported. Targets: traitmech:000173.

Cells can produce enzymes that hydrolyze a Glu-Glu arylamide. A particular assay, substrate or product cannot serve as the identity of that phenotype.

### Which product would keep the original aromatic amide?

evidence: supported. Targets: traitmech:000173.

Removing the first glutamyl residue from CHEBI:90727 leaves the alpha amide. Both isomers satisfy the formula constraint. Their different bond positions resolve the prediction.

### What is the relationship between the two alpha compounds?

nomenclature: supported. Targets: traitmech:000173.

The assay term uses CHEBI:90439. The neutral formula belongs to its conjugate acid CHEBI:90440. The gamma compound differs in connectivity.

### How reliable is the name of the glutamine comparator?

evidence: supported. Targets: traitmech:000173.

The condensation wording in ChEBI is ambiguous. The structure has a second amide and an extra nitrogen. MicrO uses the glutamine compound as a separate substrate.

### Does the assay restriction identify an observed product?

scope: supported. Targets: traitmech:000173.

The predicted intermediate can serve as a substrate in a different assay. The product class includes the starting dipeptide and cannot establish the first bond cleaved.

### Which links survive the structure check?

provenance: supported. Targets: traitmech:000173.

The annotation and reaction database agree on the three equations for Ggt. A separate gamma-linked reaction involves a D,D product. Neither source assigns the Glu-Glu arylamide reaction.

### Can the reaction be assigned to a microbial enzyme?

graph: concern. Targets: traitmech:000173.

No observation in this comparison identifies the first cleavage by a specific microbial protein. The route remains a prediction for the reference structure.

## Findings

### role: The first reaction and the enzyme remain unassigned

major / open / confirmed; issue key: glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap.

The reference structure fixes the position of a retained amide. The historical reagent, order of cleavage and enzyme responsible in a microbial example remain uncertain.

## Recommended Actions And Acceptance Checks

### check-role

Review direct evidence of Glu-Glu arylamide hydrolysis by an identified microbial protein.

- Verify the microbial source, protein accession and full substrate connectivity.
- Check for evidence that distinguishes the first products from the common products of complete hydrolysis.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml; Second discussion, rationale and four new evidence entries | supports | The record distinguishes a possible first product from a substrate used in a separate assay. |
| prior | reviews/structured/20261227T141726Z-glu-glu-reporter-bonds/review.yaml; Cleavage routes for Glu-Glu | context_only | The earlier assessment calculated the neutral formula of a possible intermediate. It preserved the uncertainty in the order of hydrolysis. |
| alpha | https://www.ebi.ac.uk/chebi/CHEBI:90440; ChEBI 254, CHEBI:90440 and CHEBI:90439 | supports | The alpha amide retains the carboxyl group on the side chain. Its conjugate base has one less proton. |
| gamma | https://www.ebi.ac.uk/chebi/CHEBI:90444; ChEBI 254, CHEBI:90444 and CHEBI:90443 | supports | The gamma amide uses the side chain. The free alpha carboxyl distinguishes it from the isomer of equal formula. |
| substrate | https://www.ebi.ac.uk/chebi/CHEBI:90727; ChEBI 254, structure of the dipeptide reporter | supports | The second residue carries the aromatic amide on the alpha carboxyl. Both side chains end in free carboxyl groups. |
| assays | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; MICRO:0000814, MICRO:0000856, MICRO:0000939, MICRO:0000857 and MICRO:0000865 | supports | The substrate restrictions distinguish the dipeptide, the alpha anion, the gamma amide and the glutamine compound. The same broad product restriction applies to all five assays. |
| glutamine | https://www.ebi.ac.uk/chebi/CHEBI:90446; ChEBI 254, preferred name, definition, SMILES and formula | context_only | The definition names glutamic acid in its condensation description. The preferred name specifies glutamine. The side-chain amide and formula C15H17N3O2 agree with the name. The structure distinguishes this compound from both positional isomers. |
| balance | research/glutamyl_glutamic_acid_arylamidase_activity-amide-sources-2026-12-28.json; Comparison of the five hypothetical reactions and the two positional isomers | supports | Both neutral amides have formula C15H16N2O3. The alpha amide alone retains the original bond after one cut between the glutamates. |
| enzymes | https://rest.uniprot.org/uniprotkb/P18956.json; P18956 catalytic activity comments and Rhea cross-references | context_only | The annotation concerns 5-glutamyl transfer and hydrolysis of glutathione and an S-substituted derivative. A specific reaction with this reporter remains open. |
| stereo | https://www.rhea-db.org/rhea/35623; Rhea 142, RHEA:35623, product CHEBI:71681 | context_only | The gamma-linked product contains two D residues. A connectivity match with CHEBI:73705 cannot resolve stereochemistry. |

## Limits And Additional Notes

- The assignments are conditional on the alpha-linked reference structure. Historical and proprietary assay formulations remain uncertain.
- A possible reaction product can be the starting material of a separate assay. An ontology restriction supplies no observation of the first product in a microbial sample.
- The Rhea comparison uses registered small molecules, ChEBI alternate identifiers and the first InChIKey block. It can miss generic or incompletely described reactions and cannot establish absence of activity.
- No study assigning the first reaction to an identified microbial protein was verified in this check.
- Two optional priority tests failed on both the preceding and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T143026Z-glutamyl-amide-position
kind: record
repository: CultureBotAI/TraitMech
title: Which glutamyl amide would remain after cleavage between the residues?
started_at: '2026-12-28T14:20:20Z'
finished_at: '2026-12-28T14:30:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source structures, ontology restrictions,
    release equations and rendered record against the proposed interpretation.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Cutting between the residues of CHEBI:90727 would leave CHEBI:90440. The
  gamma isomer has the same formula and a different bond. Separate assays use these
  compounds as substrates. Their definitions leave the actual reaction sequence unresolved.
scope:
  description: Check the structure of the proposed intermediate, the mapping of single-residue
    assays and the specificity of the linked reactions.
  selection: The earlier assessment left the possible intermediate identified only
    by its calculated composition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000173
  exclusions:
  - target: Historical reagent formulations and direct microbial product data
    reason: This comparison uses the reference structure and stored annotations. It
      cannot reconstruct the contents of a diagnostic panel or identify an observed
      product.
source:
  git_revision: ce400550abfbea66cd09bc031e9d07e82993b2c4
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
    sha256: 4912206cc4c6431000249457260525a6076fde171d48ea4d13418f51c209b901
    role: context
  - path: app/dashboard/priority.json
    sha256: 8d6fb006dcad5deed1693df69bae192ed6506ae887f55e98a90161a8962dc845
    role: context
  - path: app/discussions/data.js
    sha256: 0ef5b4328560a31e4e0a0e4d6371631828a944dff07603b8c774dd7073b1eb1f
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
    sha256: 7f92a95b77988eb15ecdf72e164f86e7cc83d201613d7869eebf379552eb1779
    role: context
  - path: data/traits/physiology/gamma_glutamyltransferase_activity.yaml
    sha256: 30dab510d2b069e4c03d8434d8b18c91537bd3a5fc4f2cd0a140feaa2484b8a2
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 021f7536f710eb00294cc21a2cab65dd12f9b486b58043b0db2a0be359ea2627
    role: target
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 8e34852ceb8dc3ffff0b965aec19b5e4e2ab3c1acf31fb335320ff4772941548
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
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-28T142334Z-codex-9bed7c.yaml
    sha256: 36769a17fc3d5b818e73cd869463da3172eec4ee14d7939076f2310023ae2684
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
    sha256: ad8bf31632a3dae1f84df6214896a746d522b0c2a711d36bda0f4e3131b7a8a2
    role: context
  - path: pages/category/ecology.html
    sha256: 2dda71dce6bcb22ab4145673ea3d09aaffe98298aa7c9775739062270fb45227
    role: context
  - path: pages/category/environment.html
    sha256: c045c9a0d27feebcd75726dff6ce413bbe7366b782a3a66aa3e92abdb94f46e0
    role: context
  - path: pages/category/genomics.html
    sha256: 64179fcc55672030929d944539931a125f65c69df920e394b45b07ea62faa488
    role: context
  - path: pages/category/metabolism.html
    sha256: 79e57ad756504c8291865ad3f84c2fa883c54c8dd579c480582f64f035fc7b64
    role: context
  - path: pages/category/morphology.html
    sha256: edc00b77eae09ad2e129276b0d6986dff1e95a786ac216469ec4c0d799da9cdd
    role: context
  - path: pages/category/observation.html
    sha256: dc3bfbadb3324433664c09df5227c41b36636d8b6899a5ef53d8346312989850
    role: context
  - path: pages/category/other.html
    sha256: 876a395ee2919698971128cf67e2c6b9d86ce751ebc600a799626b44db3977fb
    role: context
  - path: pages/category/physiology.html
    sha256: 9fdf221755665c33e9cda74be08745cfac626afc35132b55140ea753c5b18e53
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 76373bbf994fa2076c3c24d249b2f1a541062e1d288e273307c6a2ae3cd237a5
    role: context
  - path: pages/category/upper.html
    sha256: 01fc5fd0a35b4f9cb0396b0d29f4233400385ddfe9aec21224b77e606534da7b
    role: context
  - path: pages/data/traits.json
    sha256: 443f7bea7701feec950428e362144303f68d6a9fd150e7e1d53910c80066df33
    role: context
  - path: pages/graph.html
    sha256: dbdf8f8435b0052a6e3692ce54c2ef3606a865d60efcf2c0454122cbe58b87f6
    role: context
  - path: pages/index.html
    sha256: 3d34660f01c965d527aa85644d3d415f24f3b4910a0b6e5be02f999b9263e3b9
    role: context
  - path: pages/map.html
    sha256: 35609cf2bc1b73292296f0c8d4ed778a21229f1fbe162cb8e5649a230a08943c
    role: context
  - path: pages/sequence-map.html
    sha256: be32804761da7aeae2bc78adceb4ccff91f2c4e65229d76413ec04c3baba5e79
    role: context
  - path: pages/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.html
    sha256: 07327af17694795700565826354c42c55b23334db615b9021709020a6ccd1ae5
    role: context
  - path: pages/umap.html
    sha256: 85003ecedba71762e2ac9a50ccd16e07c564339105e5b1201d3b726edf5400a1
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: de7bb457785234c49641a43e64b5ba33717d6e2fc28bad3f0ab2f3f9e698bba4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d49cba59643e3eebfad15673212fcb6f2a995706f32a077bf77323b54fbf8cd6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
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
  - path: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
    sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-research-2026-12-26.md
    sha256: de436932bd45b7a52bc9ded40568a0aa5f79496459897e1b2cb0f12028f355bb
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
    sha256: 4c0c942ccf420d427685a1633f4c639648982ca968da6e2886c88a8be2f22da8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-amide-research-2026-12-28.md
    sha256: 01dde56793f9e4a91587a7f89bb92f849bb715b9a6ebd1e5c840ca7d9975f709
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-amide-sources-2026-12-28.json
    sha256: d1102accf49e4ef003dbdc141c33d9eedfebc960d573a006287614dbe88f2b0d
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
  - path: research/leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json
    sha256: ad3e6553c3b0ac745803a445afa447bf376b96ae5cc279571500e23fdbda0375
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
    sha256: cdcd3904689f01252e7f938493a53c581d5d09e9a2e098ccdc9f58853c223115
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
    sha256: 8570525ba5195b8cc7929d05cf27750dcfa63d6ac7025bf80c8e69f54742623a
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-panel-sources-2026-12-28.json
    sha256: 9dc14a5ff4522de6e34e6ba15268f18d61b4b6c1618315d665f0b29b9bc77831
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
  - path: reviews/structured/20261227T141726Z-glu-glu-reporter-bonds/review.md
    sha256: 2b8b3579d1ed5e2dc6664fe80ac2bfd163d3992ef5bf2f534dc26b4a28dd4e16
    role: context
  - path: reviews/structured/20261227T141726Z-glu-glu-reporter-bonds/review.yaml
    sha256: c522be84fe53faf49636214954e60630ca14018de426a05a6758959b4f5e9269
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
  ownership_note: Resolve the predicted single-residue product for the defined Glu-Glu
    substrate. Check the alpha and gamma structures, their ontology links and the
    reaction scope of the proposed enzyme.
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
  summary: The UniProt audit reported no findings for 657 uses.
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
  summary: The discussion distinguishes two isomers and keeps the order of cleavage
    open.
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
  summary: All 1002 examples passed structural checks. Taxon resolution was checked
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
  summary: All 45 overlapping checks passed for discussion anchors and data, curation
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
  summary: The writer accepted the change. Two negative checks rejected a missing
    reference and an invalid support value.
  target_ids:
  - traitmech:000173
  command: Run the guarded writer and inspect evidence and anchors
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The four excerpts match the stored names or definitions. Only CHEBI:90440
    preserves the terminal amide of the reference after removal of the first residue.
    Its gamma isomer passes the same atom balance.
  target_ids:
  - traitmech:000173
  command: Check four excerpts, the structures, five balances and the assay restrictions
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page and index preserve the evidence, its qualifications and the open
    question. The priority table did not change.
  target_ids:
  - traitmech:000173
  command: Compare the record and discussion with their rendered versions
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1002 examples resolve. The 88 label warnings on other records are identical
    to those before the change. All four examples on this record retain their original
    labels and identifiers.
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
  summary: All 141 recorded inputs match the local source commit.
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
    All priority scores and actions agree. The two assertions failed on the same lines
    for both revisions.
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
  locator: Second discussion, rationale and four new evidence entries
  accessed_at: '2026-12-28T14:30:25Z'
  support: supports
  summary: The record distinguishes a possible first product from a substrate used
    in a separate assay.
  snapshot_sha256: 021f7536f710eb00294cc21a2cab65dd12f9b486b58043b0db2a0be359ea2627
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T141726Z-glu-glu-reporter-bonds/review.yaml
  locator: Cleavage routes for Glu-Glu
  accessed_at: '2026-12-28T14:30:25Z'
  support: context_only
  summary: The earlier assessment calculated the neutral formula of a possible intermediate.
    It preserved the uncertainty in the order of hydrolysis.
  snapshot_sha256: c522be84fe53faf49636214954e60630ca14018de426a05a6758959b4f5e9269
- evidence_id: alpha
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:90440
  locator: ChEBI 254, CHEBI:90440 and CHEBI:90439
  accessed_at: '2026-12-28T14:30:25Z'
  support: supports
  summary: The alpha amide retains the carboxyl group on the side chain. Its conjugate
    base has one less proton.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: gamma
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:90444
  locator: ChEBI 254, CHEBI:90444 and CHEBI:90443
  accessed_at: '2026-12-28T14:30:25Z'
  support: supports
  summary: The gamma amide uses the side chain. The free alpha carboxyl distinguishes
    it from the isomer of equal formula.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: substrate
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:90727
  locator: ChEBI 254, structure of the dipeptide reporter
  accessed_at: '2026-12-28T14:30:25Z'
  support: supports
  summary: The second residue carries the aromatic amide on the alpha carboxyl. Both
    side chains end in free carboxyl groups.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: assays
  kind: authority
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: MICRO:0000814, MICRO:0000856, MICRO:0000939, MICRO:0000857 and MICRO:0000865
  accessed_at: '2026-12-28T14:30:25Z'
  support: supports
  summary: The substrate restrictions distinguish the dipeptide, the alpha anion,
    the gamma amide and the glutamine compound. The same broad product restriction
    applies to all five assays.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: glutamine
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:90446
  locator: ChEBI 254, preferred name, definition, SMILES and formula
  accessed_at: '2026-12-28T14:30:26Z'
  support: context_only
  summary: The definition names glutamic acid in its condensation description. The
    preferred name specifies glutamine. The side-chain amide and formula C15H17N3O2
    agree with the name. The structure distinguishes this compound from both positional
    isomers.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: balance
  kind: record_content
  reference: research/glutamyl_glutamic_acid_arylamidase_activity-amide-sources-2026-12-28.json
  locator: Comparison of the five hypothetical reactions and the two positional isomers
  accessed_at: '2026-12-28T14:30:26Z'
  support: supports
  summary: Both neutral amides have formula C15H16N2O3. The alpha amide alone retains
    the original bond after one cut between the glutamates.
  snapshot_sha256: d1102accf49e4ef003dbdc141c33d9eedfebc960d573a006287614dbe88f2b0d
- evidence_id: enzymes
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P18956.json
  locator: P18956 catalytic activity comments and Rhea cross-references
  accessed_at: '2026-12-28T14:30:26Z'
  support: context_only
  summary: The annotation concerns 5-glutamyl transfer and hydrolysis of glutathione
    and an S-substituted derivative. A specific reaction with this reporter remains
    open.
  snapshot_sha256: 8da7ababed00b0062c1270ddee6a51dde29652aad50b8e015193d7bfa6c913c8
- evidence_id: stereo
  kind: database
  reference: https://www.rhea-db.org/rhea/35623
  locator: Rhea 142, RHEA:35623, product CHEBI:71681
  accessed_at: '2026-12-28T14:30:26Z'
  support: context_only
  summary: The gamma-linked product contains two D residues. A connectivity match
    with CHEBI:73705 cannot resolve stereochemistry.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
assessments:
- assessment_id: identity
  area: identity
  topic: What does the phenotype describe?
  outcome: supported
  summary: Cells can produce enzymes that hydrolyze a Glu-Glu arylamide. A particular
    assay, substrate or product cannot serve as the identity of that phenotype.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - record
  - assays
  - substrate
- assessment_id: position
  area: evidence
  topic: Which product would keep the original aromatic amide?
  outcome: supported
  summary: Removing the first glutamyl residue from CHEBI:90727 leaves the alpha amide.
    Both isomers satisfy the formula constraint. Their different bond positions resolve
    the prediction.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - substrate
  - alpha
  - gamma
  - balance
- assessment_id: forms
  area: nomenclature
  topic: What is the relationship between the two alpha compounds?
  outcome: supported
  summary: The assay term uses CHEBI:90439. The neutral formula belongs to its conjugate
    acid CHEBI:90440. The gamma compound differs in connectivity.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - assays
  - alpha
  - gamma
- assessment_id: glutamine
  area: evidence
  topic: How reliable is the name of the glutamine comparator?
  outcome: supported
  summary: The condensation wording in ChEBI is ambiguous. The structure has a second
    amide and an extra nitrogen. MicrO uses the glutamine compound as a separate substrate.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - glutamine
  - assays
  - alpha
  - gamma
- assessment_id: assay
  area: scope
  topic: Does the assay restriction identify an observed product?
  outcome: supported
  summary: The predicted intermediate can serve as a substrate in a different assay.
    The product class includes the starting dipeptide and cannot establish the first
    bond cleaved.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - assays
  - prior
  - balance
- assessment_id: links
  area: provenance
  topic: Which links survive the structure check?
  outcome: supported
  summary: The annotation and reaction database agree on the three equations for Ggt.
    A separate gamma-linked reaction involves a D,D product. Neither source assigns
    the Glu-Glu arylamide reaction.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - enzymes
  - stereo
  - substrate
- assessment_id: role
  area: graph
  topic: Can the reaction be assigned to a microbial enzyme?
  outcome: concern
  summary: No observation in this comparison identifies the first cleavage by a specific
    microbial protein. The route remains a prediction for the reference structure.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - prior
  - record
  - balance
  - enzymes
findings:
- finding_id: role
  issue_key: glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The first reaction and the enzyme remain unassigned
  description: The reference structure fixes the position of a retained amide. The
    historical reagent, order of cleavage and enzyme responsible in a microbial example
    remain uncertain.
  target_ids:
  - traitmech:000173
  field_paths:
  - causal_graphs
  - discussions#glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - prior
  - balance
  - assays
  - enzymes
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-role
  description: Review direct evidence of Glu-Glu arylamide hydrolysis by an identified
    microbial protein.
  finding_ids:
  - role
  target_ids:
  - traitmech:000173
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the microbial source, protein accession and full substrate connectivity.
  - Check for evidence that distinguishes the first products from the common products
    of complete hydrolysis.
links:
- research/glutamyl_glutamic_acid_arylamidase_activity-amide-sources-2026-12-28.json
- research/glutamyl_glutamic_acid_arylamidase_activity-amide-research-2026-12-28.md
- history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-28T142334Z-codex-9bed7c.yaml
- reviews/structured/20261227T141726Z-glu-glu-reporter-bonds/review.yaml
- research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
- research/glutamyl_glutamic_acid_arylamidase_activity-bonds-sources-2026-12-27.json
limitations:
- The assignments are conditional on the alpha-linked reference structure. Historical
  and proprietary assay formulations remain uncertain.
- A possible reaction product can be the starting material of a separate assay. An
  ontology restriction supplies no observation of the first product in a microbial
  sample.
- The Rhea comparison uses registered small molecules, ChEBI alternate identifiers
  and the first InChIKey block. It can miss generic or incompletely described reactions
  and cannot establish absence of activity.
- No study assigning the first reaction to an identified microbial protein was verified
  in this check.
- Two optional priority tests failed on both the preceding and revised corpus.
tags:
- microbiology
- arylamidase
- reaction-products
```
