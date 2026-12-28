# How calcium reaches a responsive trichocyst matrix

- Review: 20261228T072652Z-trichocyst-calcium-access
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T07:14:16Z
- Finished UTC: 2026-12-28T07:26:52Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A fusion pore permits outside access even when cargo remains compact. Calcium promotes elongation of the responsive matrix in isolated wild-type organelles. The authors infer that the ion reaches the matrix from the medium during rapid discharge in intact cells.

## Scope And Provenance

Check all four edges of the physical graph in P. caudatum, its wild-type example, its distinction from the molecular graph and the limits of the calcium evidence.

Selection: The previous graph began after membrane fusion. The same study compares access and matrix expansion separately in living cells and isolated organelles.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 32a4752f2aba53143246807f06db3881de544679.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000683 | data/traits/physiology/trichocyst_discharge.yaml | maintained | trichocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000683 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000683 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000683 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000683 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000683 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000683 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000683 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000683 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000683 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000683 | The discussion export remains unchanged. The two existing questions remain open. |
| validate history | passed | True | traitmech:000683 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000683 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000683 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000683 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000683 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000683 | All 445 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000683 | All 2,062 history links passed. |
| strict recheck | passed | True | traitmech:000683 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000683 | All 998 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000683 | The guarded writer accepted the record. The physical mechanism checks rejected a missing reference, an invalid driver, a disconnected node, a protein node, a broken causal path and a missing evidence note. |
| source check | passed | True | traitmech:000683 | All 17 evidence occurrences matched four archived source texts after normalization. The new evidence was checked against six printed pages, including the controls in Figures 7, 9 and 10. |
| rendered | passed | True | traitmech:000683 | Only trichocyst discharge changed in the corpus export. The page includes the revised scope, all five physical nodes, both new ontology identifiers and the five passages. |
| taxonomy | passed | True | traitmech:000683 | All 998 identifiers resolved. Both examples on this record have matching labels. The same 88 label differences on other records were present before this edit. |
| qc | passed | True | traitmech:000683 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000683 | All 132 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000683 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000683 | Only the trichocyst score and supporting counts changed. The score fell from 18 to 6 with three additional edges. The top 80 view was unchanged. |

## Scientific And Domain Assessments

### Which event counts as discharge?

identity: supported. Targets: traitmech:000683.

The phenotype requires release across the cell surface. A fusion pore with compact cargo remains short of that endpoint. Extension of isolated contents tests the capacity to change shape. The live images establish extrusion.

### What does membrane fusion cause?

graph: supported. Targets: traitmech:000683.

The fused membranes provide a path from the medium to the contents. A marker reaches the exposed matrix even in tnd1. The micrographs show continuity separately in untriggered cells. These observations support access without treating it as proof of release.

### Which source of calcium is proposed?

evidence: supported. Targets: traitmech:000683.

The authors infer access from the medium after fusion, drawing partly on prior work in a second Paramecium species. The graph uses a contribution to elongation. The paper does not measure ion concentration in an individual pore.

### What supports calcium participation in matrix expansion?

graph: supported. Targets: traitmech:000683.

Figure 10 compares isolated trichocysts with their membranes retained. The wild-type preparation extends when an ionophore permits calcium access. An identical challenge leaves tnd1 contents condensed. This test separates matrix responsiveness from the ability of membranes to fuse.

### What places elongation on the causal path to release?

consistency: supported. Targets: traitmech:000683.

The reported expulsion of needles from living cells and expansion of isolated wild-type organelles support the existing physical driver. The mutant can have an opening without extrusion. The slower response described by Knoll et al. limits the claim to rapid release.

### Which labels identify the individual events?

identity: supported. Targets: traitmech:000683.

GO:0061025 covers joining membranes. GO:0099500 includes release of vesicle contents. CHEBI:29108 specifies the ion. Exposure while material remains condensed and the later shape change each retain a reviewed descriptive label. GO:0055039 names the organelle.

### Which observations belong together?

scope: supported. Targets: traitmech:000683.

The calcium comparison and the wild-type example both concern P. caudatum. Calmodulin and the assembly of secretion sites concern P. tetraurelia. The Ephelota abstract gives no evidence for a comparable calcium response in haptocysts. These comparisons do not identify the defective protein in tnd1.

### How were the source claims checked?

provenance: supported. Targets: traitmech:000683.

The new excerpts match the article text in two extractions. The images and captions were checked on six printed pages. The article and the indexed summary count as one study. All earlier edge excerpts, the protein example and the three record excerpts also match archived texts.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/trichocyst_discharge.yaml; Physical graph for rapid extrusion and separate calmodulin graph | supports | The new links concern access of the surrounding medium to the packed matrix and participation of calcium in elongation. The two species and the original molecular example remain distinct. |
| previous | reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.yaml; Earlier assessment of rapid expulsion in wild type | supports | The prior review connected elongation to expulsion. It began with an opening already present and preserved a slower mode of release as a separate observation. |
| analysis | research/trichocyst_discharge-calcium-research-2026-12-28.md; Evidence from intact cells and isolated organelles | supports | The article uses a cortical indicator, an external marker and a comparison of isolated trichocysts. These readouts answer different questions about the calcium response. |
| manifest | research/trichocyst_discharge-calcium-sources-2026-12-28.json; Source versions and five edge excerpts | supports | The five passages for the new links occur in the archived Klauke paper. Its indexed abstract describes the same study. The manifest identifies each passage and the two ontology releases. |
| display | pages/traits/physiology/trichocyst_discharge.html; Rapid trichocyst discharge | supports | The page renders the five physical nodes and states that external calcium access at a single opening is inferred. The separate molecular graph describes assembly of secretion sites. |
| cells | DOI:10.1016/s0143-4160(98)90030-6; Figures 1–5, pp. 351–353 | supports | False-colour images show cortical calcium signals. Transmitted light reveals release of needles in wild type. A cortical signal in tnd1 can accompany retention. |
| marker | DOI:10.1016/s0143-4160(98)90030-6; Results on p. 353 and Figures 6–7 on p. 354 | supports | An external marker can reach condensed matrix at openings in the mutant. The marker detects access. It does not identify calcium at the pore. |
| continuity | DOI:10.1016/s0143-4160(98)90030-6; Figure 9c and e, p. 356 | supports | Electron micrographs of untriggered mutant cells show continuity between the cell and trichocyst membranes with a retained matrix. |
| isolation | DOI:10.1016/s0143-4160(98)90030-6; Results on p. 355 and Figure 10a–d, p. 357 | supports | An ionophore allowed calcium access to isolated organelles. Wild-type trichocysts extended into needles in this comparison. Mutant organelles stayed compact. |
| calcium | DOI:10.1016/s0143-4160(98)90030-6; Figure 11 on p. 357 and Table 4 and Discussion on p. 358 | supports | The authors infer that calcium from outside the cell reaches the matrix. Some bands show weaker calcium binding in the mutant. The authors suggest a molecular explanation. |
| slow | DOI:10.1016/0143-4160(93)90065-e; PubMed 7684653, abstract | context_only | The authors describe slow extrusion followed by resealing under different calcium conditions. |
| ephelota | DOI:10.1515/znc-1984-7-821; English abstract, membrane continuity and attachment of internal structures | context_only | The haptocyst membrane joins the membrane of the tentacle. Internal structures attach to prey. The account gives no mechanism of expansion. |
| terms | reports/causal_grounding_exactness.tsv; Causal nodes for membrane fusion and calcium | supports | Both canonical labels match the local ontology terms. The additional occurrences are confined to the trichocyst record. |

## Limits And Additional Notes

- The authors infer calcium access in the intact wild-type cell from several comparisons. The markers establish access without measuring calcium inside a pore.
- The comparison of isolated organelles concerns expansion. The authors observed release from living cells separately.
- The slow discharge and haptocyst comparisons rely on abstracts. Neither the identity of a mutant protein nor a cause of haptocyst discharge follows.
- This review covers the physical graph. The molecular graph retains its earlier scientific assessment. The current comparison verifies its textual evidence and checks that the graph is unchanged.
- The product check skipped 122 entries without adapters. Two optional priority assertions fail on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T072652Z-trichocyst-calcium-access
kind: record
repository: CultureBotAI/TraitMech
title: How calcium reaches a responsive trichocyst matrix
started_at: '2026-12-28T07:14:16Z'
finished_at: '2026-12-28T07:26:52Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the physical graph with the article, inspected
    the relevant controls and figures, checked each passage against a second extraction
    and verified the two ontology labels.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A fusion pore permits outside access even when cargo remains compact. Calcium
  promotes elongation of the responsive matrix in isolated wild-type organelles. The
  authors infer that the ion reaches the matrix from the medium during rapid discharge
  in intact cells.
scope:
  description: Check all four edges of the physical graph in P. caudatum, its wild-type
    example, its distinction from the molecular graph and the limits of the calcium
    evidence.
  selection: The previous graph began after membrane fusion. The same study compares
    access and matrix expansion separately in living cells and isolated organelles.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000683
  exclusions:
  - target: A molecular assignment for tnd1 and transfer of the mechanism to Ephelota
    reason: The molecular defect is unresolved and an observation of haptocyst contents
      on prey does not identify a force or ion.
source:
  git_revision: 32a4752f2aba53143246807f06db3881de544679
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
    sha256: 4b8e7143d8825b32768cd6477b3fc93ee8023385802408a449e02f7917428a5a
    role: context
  - path: app/dashboard/priority.json
    sha256: 8a2f8cb343905bba7ea2fa47b26851ca6a613aa5bf01e11c719a92148cce457b
    role: context
  - path: app/discussions/data.js
    sha256: a2571c44b503610f35aaa7fd70fd11b04298e9250ce2701242b26c6aa73a10cf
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
    sha256: 7d0f45626b2cb1498032edde5fd78087f8da8bb3c6bcab2b52d7172da139cfd9
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: e0c6d858b8676566655b64c2a8b1ebcfdf69d8c7051c1ce46ab0a7550ef9a9d7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 383b287210445fa7e77db4d9d02770800b2d6b8dd8d08289663c362a0eb49597
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: cb19d6a13271472dd007a36e1389b16665377317a59fc8cf2165ae5007c1b631
    role: context
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: fec4dd075e7be35fc2551facfb11ab58191d0d920ba15994003b8cf0c26fb110
    role: target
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
  - path: history/records/trichocyst_discharge/2026-10-08T160607Z-codex-c3f17a.yaml
    sha256: 6fbb1ef51c3a385f22fec96afa3f6ab3d8ce513e7053f2cf3419a4b32f59b588
    role: context
  - path: history/records/trichocyst_discharge/2026-12-16T075803Z-codex-dee983.yaml
    sha256: 9b5c14c87ab08d5fec0c8d04410616268f39aa331ae906f7d78edb9aa2c47ce9
    role: context
  - path: history/records/trichocyst_discharge/2026-12-27T045854Z-codex-0381f8.yaml
    sha256: 4cdfb59266ea8e69bf6bd0ffe3aa9b9a5983d5a1b7b76f77b692a6947b1ec28b
    role: context
  - path: history/records/trichocyst_discharge/2026-12-28T071730Z-codex-de6d41.yaml
    sha256: 5b6601e3b4f7408691610b27362477e4b7ae4da0269ef3cf4555322cb3f0a34e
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
    sha256: 9bc9eebf70c36e1f4ad8fe829c55bb4fc9acf33b1b2434afea3e3a93cdc16f9b
    role: context
  - path: pages/category/ecology.html
    sha256: f7aa8e527f1fe94cf4c88db47bfa7f99ecd8e58973adf9b92a19c5c64375397c
    role: context
  - path: pages/category/environment.html
    sha256: 7ca119dcf15bf08250eaa2e659a76b8b39c3009154b08ba097a0fd1aaf42d67f
    role: context
  - path: pages/category/genomics.html
    sha256: 4d5ac7169e4d022f7cf35fe4fdd4f7ad0b0ecbf47c8c3be01f2714292d1e52db
    role: context
  - path: pages/category/metabolism.html
    sha256: 3d28d288065b51867a341e901aa0844069b10ae03fd6fb54b269301f1b21c0d3
    role: context
  - path: pages/category/morphology.html
    sha256: 524b0e62681e672aa7bf65a8cbe645dd1841f5313576a5d464ff01e64fecf443
    role: context
  - path: pages/category/observation.html
    sha256: bc933a47cb8f178fca85b7c8cd04977fa63161cdd75134b2382cc4b9a404d59a
    role: context
  - path: pages/category/other.html
    sha256: fb7e1951456f7cc71ab02c4adf085a2c9da2d115b0aaa95ee85b8c94a0a9aa04
    role: context
  - path: pages/category/physiology.html
    sha256: 40893bb487bcc497c522e4261e94afa780ec00056226e807ce65a52d2c4cfe2a
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 707fc3f52b138d6944e99129fb52e131a183c55b9ae4fa506317ff65aa7b3af9
    role: context
  - path: pages/category/upper.html
    sha256: 4a56c1d13fc2fe49e8cdd8267006b5e607274723561c3e4766e220fae42dffb3
    role: context
  - path: pages/data/traits.json
    sha256: 73e9a578a4553e3a8f4b21d440cda130893cc9b4ec23924326ab720fdeae7191
    role: context
  - path: pages/graph.html
    sha256: 87493dc4c8a317ed2de2e33c15761141c8be58d9cded4177c7bdab2147a386b9
    role: context
  - path: pages/index.html
    sha256: 079683d4e8b5ad9b40d49cab7f73b7ddd5cb313aa860883429f18fcef3f0d6fa
    role: context
  - path: pages/map.html
    sha256: f0a72f9917223d957b2e443a037d4c485e443667dfbff54291566608a07f2694
    role: context
  - path: pages/sequence-map.html
    sha256: aa7ad23de06455130a3f11ae55ce73a0debf03d5b0275f70968016b884483204
    role: context
  - path: pages/traits/physiology/trichocyst_discharge.html
    sha256: dcad1b883fbf7aea03c0ab0f211b188e9b005f636cc04599669fc764eb62e4de
    role: context
  - path: pages/umap.html
    sha256: 7ae50f315142b16fee98ae7732f2777a1a7891a1fc266b0039dfa453c85005a0
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9156c1622c6380705bff374c4e74b9d9398cb514c2e8e1b26df4337b5404c456
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e0994f920b08315984fbf24e1e0a49c0180866da1446617f79dcda70ceea1c27
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be3000f51085f349d30a003fc37d5a83415eb4b9840e1e3407070dc9d5c4e36b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 637e3247a314632e273e555a476a770a0e399564f484daa0810d15300fe23282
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
  - path: research/gravikinesis-causal-sources-2026-12-16.json
    sha256: df348dc77eb0f864c939496006fb01302c0bcfb2bdbc65851925e0a94e50cffb
    role: context
  - path: research/haptocyst_discharge-access-research-2026-12-27.md
    sha256: d4134d7b95ff0aab53ad5aebef2636f04f8b448bfd531ce2a595b14b4f3b3c47
    role: context
  - path: research/haptocyst_discharge-access-sources-2026-12-27.json
    sha256: 7f363f0db7ab062a26a8f5810ceba5377e213c3fc9fda08a5d357e5d8d2a36bd
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/trichocyst_discharge-calcium-research-2026-12-28.md
    sha256: 0921c36e0173c2fafbb2241ad0d50c356e8c4c99b06e55559a8191ed59c99a69
    role: context
  - path: research/trichocyst_discharge-calcium-sources-2026-12-28.json
    sha256: cb8fa7af674b6c3dfd60bad9250c80b142cb47a0c7cff2ef560a6fe34cc8f79d
    role: context
  - path: research/trichocyst_discharge-causal-research-2026-12-15.md
    sha256: bec363a3d24a12218a11215eab07f19f0211ca4cebb022df6e9cf1c3cc714487
    role: context
  - path: research/trichocyst_discharge-causal-sources-2026-12-15.json
    sha256: d6a56a1c3fe5aed3d8e1d49c7e0128063cbc21fb5756408d31ddb00c4176dbc6
    role: context
  - path: research/trichocyst_discharge-expansion-research-2026-12-27.md
    sha256: 949f85b3b876bf24307de39dab0e1d79ad01a1247d9ae253a3aed0ae9410e4f5
    role: context
  - path: research/trichocyst_discharge-expansion-sources-2026-12-27.json
    sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
    role: context
  - path: reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.md
    sha256: e03fbfa9793bb6dfc859efbe0559d92d298a825b8cb37a234bf9816a8c0a187a
    role: context
  - path: reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.yaml
    sha256: aadc279a51aeca9c10c5dc63a95574629632ccef8d76ae9d5b2df70fed5f2131
    role: context
  - path: reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.md
    sha256: 045fb845042587525f4ec5d8dfbb58bc65156f692a89cbaaba1be29fcc017a29
    role: context
  - path: reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.yaml
    sha256: f71801a1531793faf1c3b762d402884ae7f4c0b1a34729da932278af9017c018
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_trichocyst_discharge_trait.py
    sha256: 90f90e8441bae24805e992012a2414c4e21dd0b8973c1011692b8a51681b213a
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
  - path: tests/test_add_trichocyst_discharge_trait.py
    sha256: 3c9c89a57afb27931acf05f460b60575430c4caf155304e6c2ab2e2991efbde7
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
  target_id: traitmech:000683
  path: data/traits/physiology/trichocyst_discharge.yaml
  label: trichocyst discharge
  ownership_note: Check the causal step between membrane fusion and rapid matrix elongation
    in Paramecium caudatum. Distinguish calcium access from the cellular calcium signal
    and from the separate evidence for haptocyst discharge.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000683
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion export remains unchanged. The two existing questions remain
    open.
  target_ids:
  - traitmech:000683
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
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
  - traitmech:000683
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
  - traitmech:000683
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000683
  command: just validate data/traits/physiology/trichocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000683
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 445 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000683
  command: uv run --offline pytest -q --tb=short tests/test_add_trichocyst_discharge_trait.py
    tests/test_curation_event.py tests/test_new_history_record.py tests/test_validate_history_links.py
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
  summary: All 2,062 history links passed.
  target_ids:
  - traitmech:000683
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000683
  command: just validate-strict data/traits/physiology/trichocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 998 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000683
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded writer accepted the record. The physical mechanism checks rejected
    a missing reference, an invalid driver, a disconnected node, a protein node, a
    broken causal path and a missing evidence note.
  target_ids:
  - traitmech:000683
  command: Test the candidate and six invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 17 evidence occurrences matched four archived source texts after normalization.
    The new evidence was checked against six printed pages, including the controls
    in Figures 7, 9 and 10.
  target_ids:
  - traitmech:000683
  command: Match every excerpt, recheck the five additions in a second PDF extraction
    and inspect the figures
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only trichocyst discharge changed in the corpus export. The page includes
    the revised scope, all five physical nodes, both new ontology identifiers and
    the five passages.
  target_ids:
  - traitmech:000683
  command: Compare the exported records and page with the committed graph
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 998 identifiers resolved. Both examples on this record have matching
    labels. The same 88 label differences on other records were present before this
    edit.
  target_ids:
  - traitmech:000683
  command: Check canonical examples against the local taxonomy release
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000683
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 132 inputs matched the local source commit.
  target_ids:
  - traitmech:000683
  command: Compare review inputs with Git objects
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
  - traitmech:000683
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the trichocyst score and supporting counts changed. The score fell
    from 18 to 6 with three additional edges. The top 80 view was unchanged.
  target_ids:
  - traitmech:000683
  command: Compare the two prioritization tables and rendered HTML against their sources
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/trichocyst_discharge.yaml
  locator: Physical graph for rapid extrusion and separate calmodulin graph
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: The new links concern access of the surrounding medium to the packed matrix
    and participation of calcium in elongation. The two species and the original molecular
    example remain distinct.
  snapshot_sha256: fec4dd075e7be35fc2551facfb11ab58191d0d920ba15994003b8cf0c26fb110
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.yaml
  locator: Earlier assessment of rapid expulsion in wild type
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: The prior review connected elongation to expulsion. It began with an opening
    already present and preserved a slower mode of release as a separate observation.
  snapshot_sha256: f71801a1531793faf1c3b762d402884ae7f4c0b1a34729da932278af9017c018
- evidence_id: analysis
  kind: record_content
  reference: research/trichocyst_discharge-calcium-research-2026-12-28.md
  locator: Evidence from intact cells and isolated organelles
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: The article uses a cortical indicator, an external marker and a comparison
    of isolated trichocysts. These readouts answer different questions about the calcium
    response.
  snapshot_sha256: 0921c36e0173c2fafbb2241ad0d50c356e8c4c99b06e55559a8191ed59c99a69
- evidence_id: manifest
  kind: record_content
  reference: research/trichocyst_discharge-calcium-sources-2026-12-28.json
  locator: Source versions and five edge excerpts
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: The five passages for the new links occur in the archived Klauke paper.
    Its indexed abstract describes the same study. The manifest identifies each passage
    and the two ontology releases.
  snapshot_sha256: cb8fa7af674b6c3dfd60bad9250c80b142cb47a0c7cff2ef560a6fe34cc8f79d
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/trichocyst_discharge.html
  locator: Rapid trichocyst discharge
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: The page renders the five physical nodes and states that external calcium
    access at a single opening is inferred. The separate molecular graph describes
    assembly of secretion sites.
  snapshot_sha256: dcad1b883fbf7aea03c0ab0f211b188e9b005f636cc04599669fc764eb62e4de
- evidence_id: cells
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Figures 1–5, pp. 351–353
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: False-colour images show cortical calcium signals. Transmitted light reveals
    release of needles in wild type. A cortical signal in tnd1 can accompany retention.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: marker
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Results on p. 353 and Figures 6–7 on p. 354
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: An external marker can reach condensed matrix at openings in the mutant.
    The marker detects access. It does not identify calcium at the pore.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: continuity
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Figure 9c and e, p. 356
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: Electron micrographs of untriggered mutant cells show continuity between
    the cell and trichocyst membranes with a retained matrix.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: isolation
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Results on p. 355 and Figure 10a–d, p. 357
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: An ionophore allowed calcium access to isolated organelles. Wild-type trichocysts
    extended into needles in this comparison. Mutant organelles stayed compact.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: calcium
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Figure 11 on p. 357 and Table 4 and Discussion on p. 358
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: The authors infer that calcium from outside the cell reaches the matrix.
    Some bands show weaker calcium binding in the mutant. The authors suggest a molecular
    explanation.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: slow
  kind: primary_source
  reference: DOI:10.1016/0143-4160(93)90065-e
  locator: PubMed 7684653, abstract
  accessed_at: '2026-12-28T07:26:52Z'
  support: context_only
  summary: The authors describe slow extrusion followed by resealing under different
    calcium conditions.
  snapshot_sha256: 1773e536b9661f1b7df754e923d13ad57b9053d566547065eb4289a6e874cc42
- evidence_id: ephelota
  kind: primary_source
  reference: DOI:10.1515/znc-1984-7-821
  locator: English abstract, membrane continuity and attachment of internal structures
  accessed_at: '2026-12-28T07:26:52Z'
  support: context_only
  summary: The haptocyst membrane joins the membrane of the tentacle. Internal structures
    attach to prey. The account gives no mechanism of expansion.
  snapshot_sha256: 07392bb9d5b8d34d6567f010635cbf325becb3d65de80c4a3a46d8911dc1a6be
- evidence_id: terms
  kind: record_content
  reference: reports/causal_grounding_exactness.tsv
  locator: Causal nodes for membrane fusion and calcium
  accessed_at: '2026-12-28T07:26:52Z'
  support: supports
  summary: Both canonical labels match the local ontology terms. The additional occurrences
    are confined to the trichocyst record.
  snapshot_sha256: e0994f920b08315984fbf24e1e0a49c0180866da1446617f79dcda70ceea1c27
assessments:
- assessment_id: identity
  area: identity
  topic: Which event counts as discharge?
  outcome: supported
  summary: The phenotype requires release across the cell surface. A fusion pore with
    compact cargo remains short of that endpoint. Extension of isolated contents tests
    the capacity to change shape. The live images establish extrusion.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - record
  - cells
  - marker
  - isolation
- assessment_id: fusion
  area: graph
  topic: What does membrane fusion cause?
  outcome: supported
  summary: The fused membranes provide a path from the medium to the contents. A marker
    reaches the exposed matrix even in tnd1. The micrographs show continuity separately
    in untriggered cells. These observations support access without treating it as
    proof of release.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - marker
  - continuity
  - cells
- assessment_id: extracellular
  area: evidence
  topic: Which source of calcium is proposed?
  outcome: supported
  summary: The authors infer access from the medium after fusion, drawing partly on
    prior work in a second Paramecium species. The graph uses a contribution to elongation.
    The paper does not measure ion concentration in an individual pore.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - calcium
  - marker
  - analysis
- assessment_id: elongation
  area: graph
  topic: What supports calcium participation in matrix expansion?
  outcome: supported
  summary: Figure 10 compares isolated trichocysts with their membranes retained.
    The wild-type preparation extends when an ionophore permits calcium access. An
    identical challenge leaves tnd1 contents condensed. This test separates matrix
    responsiveness from the ability of membranes to fuse.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - isolation
  - calcium
  - continuity
- assessment_id: release
  area: consistency
  topic: What places elongation on the causal path to release?
  outcome: supported
  summary: The reported expulsion of needles from living cells and expansion of isolated
    wild-type organelles support the existing physical driver. The mutant can have
    an opening without extrusion. The slower response described by Knoll et al. limits
    the claim to rapid release.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - previous
  - cells
  - isolation
  - marker
  - slow
- assessment_id: groundings
  area: identity
  topic: Which labels identify the individual events?
  outcome: supported
  summary: GO:0061025 covers joining membranes. GO:0099500 includes release of vesicle
    contents. CHEBI:29108 specifies the ion. Exposure while material remains condensed
    and the later shape change each retain a reviewed descriptive label. GO:0055039
    names the organelle.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - terms
  - manifest
  - record
  - display
- assessment_id: species
  area: scope
  topic: Which observations belong together?
  outcome: supported
  summary: The calcium comparison and the wild-type example both concern P. caudatum.
    Calmodulin and the assembly of secretion sites concern P. tetraurelia. The Ephelota
    abstract gives no evidence for a comparable calcium response in haptocysts. These
    comparisons do not identify the defective protein in tnd1.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - record
  - cells
  - calcium
  - ephelota
- assessment_id: verification
  area: provenance
  topic: How were the source claims checked?
  outcome: supported
  summary: The new excerpts match the article text in two extractions. The images
    and captions were checked on six printed pages. The article and the indexed summary
    count as one study. All earlier edge excerpts, the protein example and the three
    record excerpts also match archived texts.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - manifest
  - previous
  - analysis
  - display
findings: []
actions: []
links:
- research/trichocyst_discharge-calcium-sources-2026-12-28.json
- research/trichocyst_discharge-calcium-research-2026-12-28.md
- history/records/trichocyst_discharge/2026-12-28T071730Z-codex-de6d41.yaml
- research/trichocyst_discharge-expansion-sources-2026-12-27.json
- research/trichocyst_discharge-expansion-research-2026-12-27.md
- research/haptocyst_discharge-access-sources-2026-12-27.json
- reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.yaml
limitations:
- The authors infer calcium access in the intact wild-type cell from several comparisons.
  The markers establish access without measuring calcium inside a pore.
- The comparison of isolated organelles concerns expansion. The authors observed release
  from living cells separately.
- The slow discharge and haptocyst comparisons rely on abstracts. Neither the identity
  of a mutant protein nor a cause of haptocyst discharge follows.
- This review covers the physical graph. The molecular graph retains its earlier scientific
  assessment. The current comparison verifies its textual evidence and checks that
  the graph is unchanged.
- The product check skipped 122 entries without adapters. Two optional priority assertions
  fail on both revisions.
tags:
- microbiology
- ciliates
- trichocyst
- calcium
```
