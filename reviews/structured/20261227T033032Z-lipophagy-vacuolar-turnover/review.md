# How do the yeast experiments separate droplet uptake from breakdown?

- Review: 20261227T033032Z-lipophagy-vacuolar-turnover
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T03:20:58Z
- Finished UTC: 2026-12-27T03:30:32Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The yeast vacuole measurements distinguish an Atg1 contribution to droplet delivery from an Atg15 contribution to breakdown. The evidence leaves open which enzyme cleaves the neutral lipid core.

## Scope And Provenance

Review the yeast lipophagy record and its four-node vacuolar graph alongside the existing contact graph.

Selection: The droplet-marker experiments can be compared with vacuole composition and enzyme activity for the same two yeast genes.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9e877c3bb0095aeeab785804a2ea7f5c22da6ffe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000644 | data/traits/physiology/lipophagy.yaml | maintained | lipophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000644 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000644 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000644 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000644 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000644 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000644 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000644 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000644 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000644 | The maintained UniProt audit checked the merged inventory with 624 uses and no findings. An offline comparison verified both added protein examples against the archived responses. |
| ground nodes | passed | True | traitmech:000644 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000644 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000644 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000644 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000644 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000644 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000644 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000644 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000644 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000644 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000644 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000644 | All 386 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000644 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000644 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000644 | The structural canonical example audit passed with live resolution disabled. The single canonical yeast example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000644 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000644 | The candidate passed strict, snippet, grounding, taxon coverage, discussion and graph checks. The new graph has four connected nodes and three edges. The earlier five-node graph is unchanged. |
| source check | passed | True | traitmech:000644 | Verified ten excerpts against the archived articles. Checked the 2014 fraction measurements and marker panels, the 2023 specificity panels and the 2015 text on cytosolic lipases. Verified ontology and protein records. |
| product comparison | passed | True | traitmech:000644 | Verified the page, data projection, discussion entry, exactness report and graph reports. Both protein families have identifiers. The page presents the two graphs separately and includes the discussion excerpts and explanations. Only the lipophagy row of the priority table changed. |
| qc | passed | True | traitmech:000644 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000644 | The 128 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000644 | Used the maintained resolver with the archived P53104 and P25641 records. Each earlier use now reports two files. All other fields of earlier rows are unchanged. |
| Corpus priority tests | failed | False | traitmech:000644 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000644 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Lipophagy retains the same action. Its score falls from 15 to 6 because two graphs now contain seven edges altogether. |

## Scientific And Domain Assessments

### What establishes lipophagy?

identity: supported. Targets: traitmech:000644.

Contact precedes uptake in one route. The second graph addresses degradation after delivery. These are complementary observations within the scope of the original definition.

### What indicates a role for Atg1 in delivery?

graph: supported. Targets: traitmech:000644.

The atg1 comparison combines poor marker processing with low vacuolar neutral lipid despite high activity when substrate is supplied. Recovery of some neutral lipid makes a claim of zero delivery too strong.

### When does Atg15 contribute?

graph: supported. Targets: traitmech:000644.

Cells lacking Atg15 retain lipid and a vacuolar reporter signal despite reduced processing and lower fraction activity. The observations support a contribution to breakdown following entry. The staining pattern alone is insufficient.

### Does Atg15 directly hydrolyze triacylglycerol?

evidence: supported. Targets: traitmech:000644.

The fraction assay cannot assign a reaction to a single protein. The later study tested different substrates and preparations. Its negative result bounds the catalytic claim under those conditions.

### Why keep the cytosolic comparison separate?

scope: supported. Targets: traitmech:000644.

The change in droplet number after the diauxic shift can reflect cytosolic consumption. It cannot quantify turnover in the vacuoles of nitrogen-starved cells.

### What do the two protein examples identify?

grounding: supported. Targets: traitmech:000644.

The reviewed S288c sequences correspond to YGL180W and YCR068W. The two S288c examples use strain 559292. Its parent is species 4932, the canonical example. The exact identifier comparison therefore reports zero taxon matches. The InterPro identifiers denote families. The experimental evidence applies to particular budding yeast proteins. It leaves the identity of the exact stock sequences open.

### What do the edges imply?

consistency: supported. Targets: traitmech:000644.

Both RO edges express a positive contribution to microlipophagy. Neither asserts direct substrate cleavage or binding between the proteins. The confers edge connects that process to the trait.

### How were the figure references verified?

provenance: supported. Targets: traitmech:000644.

The printed panels separate lipid quantities, enzyme activity and reporter processing. The figure and caption place the growth comparison in 7H despite the reference to 7G in the Results. No conclusion depends on the growth panel.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/lipophagy.yaml; Contact and vacuolar turnover graphs | supports | The two graphs distinguish contact from subsequent uptake and breakdown. The definition requires degradation. |
| prior | reviews/structured/20261214T070908Z-lipophagy-ldo-vac8-contact/review.yaml; LDO–Vac8 and the limits of contact | supports | The prior review retained the distinction between contact and uptake. The graph and the canonical laboratory example remain unchanged. |
| strains | doi:10.1091/mbc.e13-08-0448; Strains, lipid analysis and lipase assays | supports | The 2014 study used BY4742 derivatives. Fraction lipid mass was determined by chromatography. A separate assay followed fatty acid release from added triolein. |
| internal | doi:10.1091/mbc.e13-08-0448; Printed pages 293 and 294, Figures 2A–B and 3B–C | supports | Sections show droplets associated with the vacuole or inside it. Live imaging included a proteolysis block. Wild type and cells lacking Atg1 differ in free GFP from Faa4 after eight hours. |
| second | source:lipoph-zutphen2014supp:original; Pages 2 and 4, Figure S2 | supports | The legend identifies Erg6-GFP. The upper left group of lanes shows the contrast between wild type and atg1 with this second droplet protein. |
| lipids | doi:10.1091/mbc.e13-08-0448; Printed page 297, Figure 7A–E | supports | Compare the dark bars. Fractions from atg1 cells contained less neutral lipid than wild type, with high activity on supplied substrate. Fractions from atg15 cells retained both neutral lipids despite lower activity. Residual signals are visible. |
| proteins | doi:10.1091/mbc.e13-08-0448; Printed page 297, Figure 7F–H | supports | Faa4 and Erg6 reporter processing is weak without Atg15. Sec63 provides a comparison with another organelle. Panel G shows vacuolar fluorescence and H shows growth. The Results cite G for the growth comparison. |
| biochemistry | doi:10.1083/jcb.202306120; Pages 9 and 20, Figures 5B–F and S4D | supports | The processed protein preparation shows phospholipid cleavage. Panel 5F compares labeled triacylglycerol and cholesterol ester with controls. S4D uses vacuolar lysates. |
| specificity | doi:10.1083/jcb.202306120; Results for Figure 5F and Discussion | supports | The authors report no detectable activity on either neutral lipid under their conditions. They leave open different assay conditions or another enzyme. |
| stores | doi:10.1080/15548627.2015.1056969; Results for Figure 4A–B | supports | The difference in whole-cell droplet abundance after loss of Atg15 depends on cytosolic lipases. This comparison concerns another culture state. |
| atg1 | source:uniprot:P53104-json; P53104 | supports | Reviewed ATG1 entry. Checked YGL180W, protein identity, sequence checksum, strain, version, proteome and family. |
| atg15 | source:uniprot:atg15-pep4-prb1-reference-proteins-20261214; referenceproteins | supports | Selected only P25641 from the three records. Checked YCR068W, protein identity, sequence checksum, strain, version, proteome and family. |
| kinase | source:interpro:IPR045269-json; IPR045269 | supports | Checked the family accession, type and broad Atg1-like membership. The functional claim concerns the yeast example. |
| lipase | source:interpro:IPR050805-json; IPR050805 | supports | Checked family accession, type and name. Family membership cannot determine which neutral lipids the protein can hydrolyze. |
| proteome | source:uniprot:UP000002311-json; refproteome | supports | Checked reference status, assembly GCA_000146045.2, S288c taxon and chromosomes III and VII. |
| strain | source:uniprot:taxonomy-559292-json; taxonomy559292 | supports | Checked the S288c taxon and parent species. |
| terms | GO; GO:0140504 | supports | The term describes degradation of a lipid droplet by microautophagy. It covers the yeast route in this graph. The phenotype is broader. |
| roles | RO; RO:0004032 | supports | This relation expresses a positive effect of the gene product upstream of or within the process. It does not specify direct binding. |
| relations | mappings/predicate_grounding.tsv; The confers relation | supports | The observed turnover supplies an example of the trait. |
| proposal | proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv; METPO:2007700 | supports | The local proposal defines confers. The exactness report cannot resolve this proposed term against the upstream release. |

## Limits And Additional Notes

- The genetic comparisons distinguish contributions to a process. They do not demonstrate that Atg1 acts directly on Atg15 or a droplet protein.
- The fraction assay used added substrate. The identity of the enzyme responsible for neutral lipid hydrolysis in the vacuole remains open.
- The cited graphs cover particular yeast observations. BY4742-derived reporters and S288c protein reference sequences have different provenance.
- The two cytosolic lipases were assessed in a separate study under different conditions. Whole-cell abundance cannot substitute for a vacuolar measurement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T033032Z-lipophagy-vacuolar-turnover
kind: record
repository: CultureBotAI/TraitMech
title: How do the yeast experiments separate droplet uptake from breakdown?
started_at: '2026-12-27T03:20:58Z'
finished_at: '2026-12-27T03:30:32Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the cited texts, original figure panels,
    archived reference sequences and regenerated outputs. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The yeast vacuole measurements distinguish an Atg1 contribution to droplet
  delivery from an Atg15 contribution to breakdown. The evidence leaves open which
  enzyme cleaves the neutral lipid core.
scope:
  description: Review the yeast lipophagy record and its four-node vacuolar graph
    alongside the existing contact graph.
  selection: The droplet-marker experiments can be compared with vacuole composition
    and enzyme activity for the same two yeast genes.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000644
  exclusions:
  - target: Independent stock sequencing, raw replicate measurements, other species
      and a new assessment of the contact machinery
    reason: The comparison concerns the published yeast fraction and reporter experiments.
      The earlier contact graph and its limitations remain unchanged.
source:
  git_revision: 9e877c3bb0095aeeab785804a2ea7f5c22da6ffe
  state: git_commit
  inputs:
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/dashboard/priority.json
    sha256: 909d5ac276e5a3ae508f19228aac1ed2e676201cd3c70237d7cb62321b78a52b
    role: context
  - path: app/discussions/data.js
    sha256: 1c6fa9b42a69ae89d96437cfceb5352012eff6402da58a8ad27ef51f33eda890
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
    sha256: 0acbadfeb1cc64319df034f4b8b859245c9fa961bfd6e4b8e8be6ca21a9aa103
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 8f25b824fc48309ec42542922a02ee2db2400038f1a32ba79a61c84ca977d756
    role: context
  - path: data/traits/physiology/lipophagy.yaml
    sha256: 1ed115d2fde2947b78d9c4cbb2b18fbb73d77ce11c5ff61853104547f95b0bbb
    role: target
  - path: data/traits/physiology/mitophagy.yaml
    sha256: bc959c4a14a633464146f180cefbe748269ec8455e4bf14aa7f43ba9adf481c0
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
  - path: history/records/lipophagy/2026-10-06T143244Z-codex-443193.yaml
    sha256: 2ef9e396dcc091511617fc0f684c50f5df44eecd40def348c0a74929a9578255
    role: context
  - path: history/records/lipophagy/2026-12-14T064239Z-codex-e01b2c.yaml
    sha256: 13d1eb2adc7bad17651f187dacdb6697c0b6db3adeed4e2f4d9eadfe38dfe59f
    role: context
  - path: history/records/lipophagy/2026-12-27T032337Z-codex-cb01f5.yaml
    sha256: 720aa566389e32601e1676317d566320f561a9b76aa0b8b0bb77e1e4835d719b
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
    sha256: 96b88ea7433d1fdb0a63fe6a581ed8ddf0f7a54bf453c92227084034d272f2fa
    role: context
  - path: pages/category/ecology.html
    sha256: e49b598b8ec637369c05549b98c4c7e125686c3adcb6ee01526a676193e5d41e
    role: context
  - path: pages/category/environment.html
    sha256: 9cab9587f17a6d758ecfd0c3642e3623282a584c212de98fe9abf131b9cdcdef
    role: context
  - path: pages/category/genomics.html
    sha256: 62d6c2b8a83cf03347b765b2ef6bbae2b89fb5a14eb125457d06f183675ee720
    role: context
  - path: pages/category/metabolism.html
    sha256: c14ac94e655058b973e0d57f5c14452de870fa1d8832b4be8eb25ae0e7c186b6
    role: context
  - path: pages/category/morphology.html
    sha256: e63f83bb903e1db2e086f7eac3a2e5ec71580fd61bfa4b8961aedebe9b7a8bc5
    role: context
  - path: pages/category/observation.html
    sha256: 911b681cd0883c233ba630ecb7424ce1534d74f737142a56b45405fe0a7256c0
    role: context
  - path: pages/category/other.html
    sha256: df181fd4c0b023221c7d6e7e7c793514d8ede580a72543a5773b03221a5f9823
    role: context
  - path: pages/category/physiology.html
    sha256: 745eee3ce53b8054b2ff041a010be4ba5d57f9b9af9899a9692cfe1374f8d247
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b26289b1c746314c99e06df14a5dcef7dd680ccdb12c8bd78e684414d4bfc741
    role: context
  - path: pages/category/upper.html
    sha256: 7c5ade69eb99126ec5419c7776aa8a266471ece5a977c8f20b6b0964e4209f65
    role: context
  - path: pages/data/traits.json
    sha256: 48e32a9b492b04e63fd849054daab2d59e41c6cbd4a3fd002b87746278f972b5
    role: context
  - path: pages/graph.html
    sha256: d1c2e66631005c32f9b92c0b61fd2377dfc2b1f2c84197a3b22c2538ee78ee0c
    role: context
  - path: pages/index.html
    sha256: 2893ea35b55b3d6e6c5f04542f38c18ebb1644d3c4fb2c294dbfe9cf2dec82de
    role: context
  - path: pages/map.html
    sha256: fd37ba84d19d24f5de3195238c9b06b39d7d9f83a444d7138ee6b39686ccfb5a
    role: context
  - path: pages/sequence-map.html
    sha256: 0c2e2ab25b638c3015f37ca2b8643599540297cc1f28a2e731836c518e62b7bd
    role: context
  - path: pages/traits/physiology/lipophagy.html
    sha256: f76cc153cfa46fdb68d792d5569b8d6c9745ffa060f235f53f7e9732fc72dd18
    role: context
  - path: pages/umap.html
    sha256: d153aee7bdadefd04893aca7f79eff0c24352885a3a09fc6bada5f99e079606e
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a32366215e27c4237d25e241a3226ba8bc9e4ae78d48f8aca3c5c743484b95a6
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9ef42055317dec9a25169facb11e7bc5f21aff287523647399a6cab6933f3600
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: fd8849b82085fa1bac2b1c083a31fc599b20b4e15fa9370d9c34392d7b452418
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1384eb39f9b2e7d00f5b2c5fe7cbca8d831ff515e70fb0c5a7836621ff570510
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5c7ffca6881e5c0c2fcc24fc21c78e22de122226666e1c14bfc69f6f614e35b8
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/autophagy-causal-sources-2026-12-13.json
    sha256: 7fab32e12d51e157fd5ece0e7b09ec3cda22bc59bd8729cc7315848757c7f95e
    role: context
  - path: research/lipophagy-causal-research-2026-12-14.md
    sha256: d67ed7cbcb131ffaac4f37fbdd750ea2d65ccc2c236360c37e72450ed21a1c7d
    role: context
  - path: research/lipophagy-causal-sources-2026-12-14.json
    sha256: bbf15cc98b2541f4ac075182e4e29b228bac4c553a7b158bdc1446b7e738c872
    role: context
  - path: research/lipophagy-vacuole-research-2026-12-27.md
    sha256: 1404b29f739efb968b59f43fa0b115beebec5c4a36f3801b131e68ae1c2e9754
    role: context
  - path: research/lipophagy-vacuole-sources-2026-12-27.json
    sha256: fad0d30e12b91b49d9a9e2034cafd89fba2095b559311a80c004863f4110b04b
    role: context
  - path: research/proteaphagy-causal-sources-2026-12-16.json
    sha256: d0ba9175f8da19278e67933e1f9682d50c4fb0692844f471530d31dd085d5518
    role: context
  - path: reviews/structured/20261214T070908Z-lipophagy-ldo-vac8-contact/review.md
    sha256: bcf9d32adc65e4fe121d8ed0183e13699de416871ab87d3a131f213b0a9f12f1
    role: context
  - path: reviews/structured/20261214T070908Z-lipophagy-ldo-vac8-contact/review.yaml
    sha256: b2a10f5f90c19ef2cfba5987af2073815f9e4eb7577f7af80589415a791042aa
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
    role: context
  - path: scripts/add_lipophagy_trait.py
    sha256: 19ac2cacb39d1dbf4b4f952c02beae6402015586426f51b4c3e3dd006dd126ce
    role: context
  - path: scripts/add_pexophagy_trait.py
    sha256: 0cfd1750d2e0840c70e8351b5067769b0e38b432a30d792d951cacad6a17a147
    role: context
  - path: scripts/add_proteaphagy_trait.py
    sha256: 809d77a3c6541adc2cd69a4c2b8638b822c297a08d4b0845fdec88bcf3f25a09
    role: context
  - path: scripts/add_ribophagy_trait.py
    sha256: f69f39f6387ba7ff4aae412a40d809eacfbdcf68d90c9b90fef1083295151eb7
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
  - path: tests/test_add_autophagy_trait.py
    sha256: 26c68cab4cefb548ef8d80924c5e622673dd6d2033a7675c28087014a1dd6527
    role: context
  - path: tests/test_add_lipophagy_trait.py
    sha256: e8c32ed1e599aa2f3a67afebaae6a76730b02b2e0bb2f55ccf2af1affcd8c438
    role: context
  - path: tests/test_add_pexophagy_trait.py
    sha256: 1ef958c26976fc0912caa07891b5620d1be48582bdc7d8bbc8810f0a6d102a45
    role: context
  - path: tests/test_add_proteaphagy_trait.py
    sha256: a1b45dbc4198f71abc00040809c56f2cb4aebb08329d3d6561ed6ab25b734ab5
    role: context
  - path: tests/test_add_ribophagy_trait.py
    sha256: 2eb9c3677a642c3527a96ed0f4118c604c2e24b5adb66c503ebe8b3af44279fb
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
  path: data/traits/physiology/lipophagy.yaml
  target_id: traitmech:000644
  label: lipophagy
  ownership_note: Check the evidence for droplet uptake, catabolism inside the vacuole
    and the limits of assigning enzymatic activity to Atg15.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 624 uses
    and no findings. An offline comparison verified both added protein examples against
    the archived responses.
  target_ids:
  - traitmech:000644
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000644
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
  - traitmech:000644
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
  - traitmech:000644
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000644
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 386 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000644
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_lipophagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000644
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000644
  command: just validate-strict data/traits/physiology/lipophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The single canonical yeast example remains unchanged.
  target_ids:
  - traitmech:000644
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
  - traitmech:000644
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed strict, snippet, grounding, taxon coverage, discussion
    and graph checks. The new graph has four connected nodes and three edges. The
    earlier five-node graph is unchanged.
  target_ids:
  - traitmech:000644
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified ten excerpts against the archived articles. Checked the 2014 fraction
    measurements and marker panels, the 2023 specificity panels and the 2015 text
    on cytosolic lipases. Verified ontology and protein records.
  target_ids:
  - traitmech:000644
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the page, data projection, discussion entry, exactness report
    and graph reports. Both protein families have identifiers. The page presents the
    two graphs separately and includes the discussion excerpts and explanations. Only
    the lipophagy row of the priority table changed.
  target_ids:
  - traitmech:000644
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed. The source audit retained two earlier licensing
    warnings.
  target_ids:
  - traitmech:000644
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 128 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000644
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: Used the maintained resolver with the archived P53104 and P25641 records.
    Each earlier use now reports two files. All other fields of earlier rows are unchanged.
  target_ids:
  - traitmech:000644
  command: .venv/bin/python $REVIEW_WORK/local_protein.py --apply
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
  - traitmech:000644
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Lipophagy retains the same action. Its score falls from 15
    to 6 because two graphs now contain seven edges altogether.
  target_ids:
  - traitmech:000644
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/lipophagy.yaml
  locator: Contact and vacuolar turnover graphs
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The two graphs distinguish contact from subsequent uptake and breakdown.
    The definition requires degradation.
  snapshot_sha256: 1ed115d2fde2947b78d9c4cbb2b18fbb73d77ce11c5ff61853104547f95b0bbb
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261214T070908Z-lipophagy-ldo-vac8-contact/review.yaml
  locator: LDO–Vac8 and the limits of contact
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The prior review retained the distinction between contact and uptake. The
    graph and the canonical laboratory example remain unchanged.
  snapshot_sha256: b2a10f5f90c19ef2cfba5987af2073815f9e4eb7577f7af80589415a791042aa
- evidence_id: strains
  kind: primary_source
  reference: doi:10.1091/mbc.e13-08-0448
  locator: Strains, lipid analysis and lipase assays
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The 2014 study used BY4742 derivatives. Fraction lipid mass was determined
    by chromatography. A separate assay followed fatty acid release from added triolein.
  snapshot_sha256: 36d13345c5a6b54f47860a90e67b79509277a15cb334bb12ef9953b1d2a88be6
- evidence_id: internal
  kind: primary_source
  reference: doi:10.1091/mbc.e13-08-0448
  locator: Printed pages 293 and 294, Figures 2A–B and 3B–C
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Sections show droplets associated with the vacuole or inside it. Live imaging
    included a proteolysis block. Wild type and cells lacking Atg1 differ in free
    GFP from Faa4 after eight hours.
  snapshot_sha256: 0047333bbe8ad3d6b257429c29e9c3c840aea2db5b9202063d015472f1ceb2dd
- evidence_id: second
  kind: primary_source
  reference: source:lipoph-zutphen2014supp:original
  locator: Pages 2 and 4, Figure S2
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The legend identifies Erg6-GFP. The upper left group of lanes shows the
    contrast between wild type and atg1 with this second droplet protein.
  snapshot_sha256: e93a5fbc1bd511e82aa68bdb5a612c44ebeeec47bea4480caa35b374c0e981c2
- evidence_id: lipids
  kind: primary_source
  reference: doi:10.1091/mbc.e13-08-0448
  locator: Printed page 297, Figure 7A–E
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Compare the dark bars. Fractions from atg1 cells contained less neutral
    lipid than wild type, with high activity on supplied substrate. Fractions from
    atg15 cells retained both neutral lipids despite lower activity. Residual signals
    are visible.
  snapshot_sha256: 0047333bbe8ad3d6b257429c29e9c3c840aea2db5b9202063d015472f1ceb2dd
- evidence_id: proteins
  kind: primary_source
  reference: doi:10.1091/mbc.e13-08-0448
  locator: Printed page 297, Figure 7F–H
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Faa4 and Erg6 reporter processing is weak without Atg15. Sec63 provides
    a comparison with another organelle. Panel G shows vacuolar fluorescence and H
    shows growth. The Results cite G for the growth comparison.
  snapshot_sha256: 0047333bbe8ad3d6b257429c29e9c3c840aea2db5b9202063d015472f1ceb2dd
- evidence_id: biochemistry
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: Pages 9 and 20, Figures 5B–F and S4D
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The processed protein preparation shows phospholipid cleavage. Panel 5F
    compares labeled triacylglycerol and cholesterol ester with controls. S4D uses
    vacuolar lysates.
  snapshot_sha256: bca082419c36a3465f04844c8120f43bf552f9b674190bf4f05762ef87d8028c
- evidence_id: specificity
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: Results for Figure 5F and Discussion
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The authors report no detectable activity on either neutral lipid under
    their conditions. They leave open different assay conditions or another enzyme.
  snapshot_sha256: 671e2176450d8d4cb951d532adbc6cd827a4d621813bec9ce2e7d1bf686637ab
- evidence_id: stores
  kind: primary_source
  reference: doi:10.1080/15548627.2015.1056969
  locator: Results for Figure 4A–B
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The difference in whole-cell droplet abundance after loss of Atg15 depends
    on cytosolic lipases. This comparison concerns another culture state.
  snapshot_sha256: 96703b38889f5cd6e877d1798d4edcc914ef525d4bb3c03c52125574e1fb293d
- evidence_id: atg1
  kind: database
  reference: source:uniprot:P53104-json
  locator: P53104
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Reviewed ATG1 entry. Checked YGL180W, protein identity, sequence checksum,
    strain, version, proteome and family.
  snapshot_sha256: c57c49ed044a8394f91cdc9830da384a76903bb39259e64d1bd4808791b5dff9
- evidence_id: atg15
  kind: database
  reference: source:uniprot:atg15-pep4-prb1-reference-proteins-20261214
  locator: referenceproteins
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Selected only P25641 from the three records. Checked YCR068W, protein identity,
    sequence checksum, strain, version, proteome and family.
  snapshot_sha256: 18a9bd76f4416103488dd7293438e8212dad4f7027e013976cee613338ec9d58
- evidence_id: kinase
  kind: database
  reference: source:interpro:IPR045269-json
  locator: IPR045269
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Checked the family accession, type and broad Atg1-like membership. The
    functional claim concerns the yeast example.
  snapshot_sha256: 186827c80dc40c2e9ee693ff4eafe5cc6792465638b80c5921b535570ac36bf7
- evidence_id: lipase
  kind: database
  reference: source:interpro:IPR050805-json
  locator: IPR050805
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Checked family accession, type and name. Family membership cannot determine
    which neutral lipids the protein can hydrolyze.
  snapshot_sha256: 8a806eed0d40abcb8decdd39335c810f35b4c379f3557e04db038e582be8b136
- evidence_id: proteome
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: refproteome
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Checked reference status, assembly GCA_000146045.2, S288c taxon and chromosomes
    III and VII.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: strain
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: taxonomy559292
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: Checked the S288c taxon and parent species.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
- evidence_id: terms
  kind: authority
  reference: GO
  locator: GO:0140504
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The term describes degradation of a lipid droplet by microautophagy. It
    covers the yeast route in this graph. The phenotype is broader.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: roles
  kind: authority
  reference: RO
  locator: RO:0004032
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: This relation expresses a positive effect of the gene product upstream
    of or within the process. It does not specify direct binding.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: relations
  kind: authority
  reference: mappings/predicate_grounding.tsv
  locator: The confers relation
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The observed turnover supplies an example of the trait.
  snapshot_sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
- evidence_id: proposal
  kind: authority
  reference: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
  locator: METPO:2007700
  accessed_at: '2026-12-27T03:30:32Z'
  support: supports
  summary: The local proposal defines confers. The exactness report cannot resolve
    this proposed term against the upstream release.
  snapshot_sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
assessments:
- assessment_id: identity
  area: identity
  topic: What establishes lipophagy?
  outcome: supported
  summary: Contact precedes uptake in one route. The second graph addresses degradation
    after delivery. These are complementary observations within the scope of the original
    definition.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - record
  - prior
  - terms
- assessment_id: entry
  area: graph
  topic: What indicates a role for Atg1 in delivery?
  outcome: supported
  summary: The atg1 comparison combines poor marker processing with low vacuolar neutral
    lipid despite high activity when substrate is supplied. Recovery of some neutral
    lipid makes a claim of zero delivery too strong.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - internal
  - second
  - lipids
  - strains
- assessment_id: turnover
  area: graph
  topic: When does Atg15 contribute?
  outcome: supported
  summary: Cells lacking Atg15 retain lipid and a vacuolar reporter signal despite
    reduced processing and lower fraction activity. The observations support a contribution
    to breakdown following entry. The staining pattern alone is insufficient.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - lipids
  - proteins
  - internal
- assessment_id: specificity
  area: evidence
  topic: Does Atg15 directly hydrolyze triacylglycerol?
  outcome: supported
  summary: The fraction assay cannot assign a reaction to a single protein. The later
    study tested different substrates and preparations. Its negative result bounds
    the catalytic claim under those conditions.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - strains
  - lipids
  - biochemistry
  - specificity
- assessment_id: limits
  area: scope
  topic: Why keep the cytosolic comparison separate?
  outcome: supported
  summary: The change in droplet number after the diauxic shift can reflect cytosolic
    consumption. It cannot quantify turnover in the vacuoles of nitrogen-starved cells.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - stores
  - lipids
- assessment_id: reference
  area: grounding
  topic: What do the two protein examples identify?
  outcome: supported
  summary: The reviewed S288c sequences correspond to YGL180W and YCR068W. The two
    S288c examples use strain 559292. Its parent is species 4932, the canonical example.
    The exact identifier comparison therefore reports zero taxon matches. The InterPro
    identifiers denote families. The experimental evidence applies to particular budding
    yeast proteins. It leaves the identity of the exact stock sequences open.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - atg1
  - atg15
  - kinase
  - lipase
  - proteome
  - strain
  - strains
- assessment_id: reactions
  area: consistency
  topic: What do the edges imply?
  outcome: supported
  summary: Both RO edges express a positive contribution to microlipophagy. Neither
    asserts direct substrate cleavage or binding between the proteins. The confers
    edge connects that process to the trait.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - record
  - terms
  - roles
  - relations
  - proposal
- assessment_id: figures
  area: provenance
  topic: How were the figure references verified?
  outcome: supported
  summary: The printed panels separate lipid quantities, enzyme activity and reporter
    processing. The figure and caption place the growth comparison in 7H despite the
    reference to 7G in the Results. No conclusion depends on the growth panel.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - proteins
  - lipids
  - strains
  - second
findings: []
actions: []
links:
- research/lipophagy-vacuole-sources-2026-12-27.json
- research/lipophagy-vacuole-research-2026-12-27.md
- history/records/lipophagy/2026-12-27T032337Z-codex-cb01f5.yaml
- reviews/structured/20261214T070908Z-lipophagy-ldo-vac8-contact/review.yaml
limitations:
- The genetic comparisons distinguish contributions to a process. They do not demonstrate
  that Atg1 acts directly on Atg15 or a droplet protein.
- The fraction assay used added substrate. The identity of the enzyme responsible
  for neutral lipid hydrolysis in the vacuole remains open.
- The cited graphs cover particular yeast observations. BY4742-derived reporters and
  S288c protein reference sequences have different provenance.
- The two cytosolic lipases were assessed in a separate study under different conditions.
  Whole-cell abundance cannot substitute for a vacuolar measurement.
tags:
- microbiology
- autophagy
- proteins
```
