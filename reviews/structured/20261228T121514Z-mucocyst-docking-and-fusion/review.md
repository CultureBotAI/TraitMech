# Where is Mdl1p on the mucocyst, and what establishes membrane fusion?

- Review: 20261228T121514Z-mucocyst-docking-and-fusion
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T12:03:05Z
- Finished UTC: 2026-12-28T12:15:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Tagged Mdl1p concentrates at one end of the organelle, including in some undocked mucocysts. A separate study shows how the membranes join during discharge. The graph keeps these observations distinct and leaves the strain in Figure S3B unresolved.

## Scope And Provenance

Review the four new edges for Mdl1p localization, mucocyst docking and membrane fusion during release.

Selection: The existing Tetrahymena graph connected Mdl1p to docking and release. Images in the primary studies also identify the organelle and the opening to the exterior.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4de837ca30898a11a7ec1b0628c2dfcf41e83805.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000684 | data/traits/physiology/mucocyst_discharge.yaml | maintained | mucocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| initial validation | passed | True | traitmech:000684 | LinkML validated the original record. |
| initial strict | passed | True | traitmech:000684 | Strict validation accepted the original record. |
| initial tests | passed | True | traitmech:000684 | All 337 tests in the initial selection passed. |
| profiles | passed | True | traitmech:000684 | Compared the four means computed from sheet S3 with both panels of the published figure. Recomputed means after omitting each row in the second group and compared the plotted and calculated error bars. |
| entry checks | passed | True | traitmech:000684 | Seven excerpts match the indicated sources. Removing evidence from any of the four new edges caused validation to fail. Graph, snippet, predicate and anchor checks passed on the trial record. |
| corpus validation | passed | True | traitmech:000684 | Strict validation found zero errors in 1,130 records. |
| exact synonyms | passed | True | traitmech:000684 | Checked exact synonyms against the pinned local ontology. The two new nodes have active GO identifiers. |
| pathway links | passed | True | traitmech:000684 | Checked 20 links to pathway context. |
| proposed links | passed | True | traitmech:000684 | The dry run proposed no record changes. |
| graph structure | passed | True | traitmech:000684 | All nine structural warnings were on the existing baseline. |
| protein taxa | passed | True | traitmech:000684 | Of 1,040 audited graphs, 431 passed protein checks, 31 qualified as physical mechanisms, 577 were nonmechanistic and one was protected. There were no new graphs. |
| predicate domains | passed | True | traitmech:000684 | The predicate audit found no domain or range issues. |
| evidence snippets | passed | True | traitmech:000684 | All 611 findings were on the baseline. None was for this record. |
| uniprot | passed | True | traitmech:000684 | The UniProt audit retained the previous report. |
| node grounding | passed | True | traitmech:000684 | The dry run proposed no new identifier. The docking event retains its descriptive label. |
| predicate grounding | passed | True | traitmech:000684 | The dry run proposed no changes to predicate grounding. |
| proposals | passed | True | traitmech:000684 | All 616 proposed records passed the citation audit. |
| biolink | passed | True | traitmech:000684 | Biolink coverage was unchanged. |
| pages | passed | True | traitmech:000684 | Checked the updated trait page and verified that only the selected record changed in the export of 1,130 traits. |
| priority | passed | True | traitmech:000684 | Only the mucocyst record changed in the priority rows. The score fell from 18 to 6. The two graphs remain separate. |
| discussions | passed | True | traitmech:000684 | The 1,111 exported discussions are unchanged. |
| history | passed | True | traitmech:000684 | The new event and record history passed validation. |
| products | passed | True | traitmech:000684 | The offline mapping check accepted 362 canonical labels, one synonym and one exception. It skipped 122 pairs without an adapter. |
| writers | passed | True | traitmech:000684 | The maintained writer audit completed. The edit used the guarded writer and curation history helper. |
| validation | passed | True | traitmech:000684 | LinkML validated the revised record. |
| dashboard | passed | True | traitmech:000684 | Regenerated the QC dashboard. The latest curation time changed. |
| focused tests | passed | True | traitmech:000684 | All 418 focused tests passed. |
| history recheck | passed | True | traitmech:000684 | History validation passed again after regeneration. |
| strict recheck | passed | True | traitmech:000684 | Strict validation accepted the revised record. |
| canonical | passed | True | traitmech:000684 | The structural check of canonical examples completed. Taxonomic resolution was checked separately. |
| local taxonomy | passed | True | traitmech:000684 | The pinned taxonomy resolved all 1,001 examples. The set of audit findings is unchanged. |
| qc | passed | True | traitmech:000684 | Repository QC passed on the curation commit. The source audit reported two existing warnings about ENIGMA licences. |
| Corpus priority tests | failed | False | traitmech:000684 | 39 tests passed. Two assertions expect no recommendations to combine records. The same assertions fail on the original records. |
| priority comparison | passed | True | traitmech:000684 | Compared all priority rows and rendered dashboards on both revisions. The same 20 pH and salinity recommendations account for both failed assertions. |

## Scientific And Domain Assessments

### Can Mdl1p concentrate at one end before docking?

evidence: supported. Targets: traitmech:000684.

Figure 3D shows the signal toward the surface. In Figure 3H, the signal at one end of some undocked organelles supports polarity without prior docking. Selection for favorable orientations limits inference about frequency or timing.

### How does the organelle participate in release?

graph: supported. Targets: traitmech:000684.

The microscopy supports docking at the cell surface. Release falls in cells with impaired docking, but the reduced supply of mature cargo could also affect bulk release. The order of events remains an inference in this graph.

### What identifies fusion during regulated exocytosis?

graph: supported. Targets: traitmech:000684.

The continuity at the rim of the opening identifies the joining of two membranes. The authors reconstructed stages from different views. Those structures support the two edges involving membrane fusion without assigning this activity to Mdl1p.

### Which strain contributes the second group in Figure S3?

consistency: unknown. Targets: traitmech:000684.

The workbook and article disagree. The names refer to distinct strains with different docking phenotypes. The graph relies on the labeled main figures for localization and draws no strain-specific conclusion from S3B.

### What can the plotted measurements establish?

quantity: supported. Targets: traitmech:000684.

The mean observed fractions were 0.9244 and 0.7500. Random placement within cells gave 0.1578 and 0.2383. Omitting any one row in the second block worsens agreement with the plot. Dividing the seven-row standard deviations by the square root of six reproduces both plotted half widths closely. The calculation cannot determine which denominator the authors used. Overlap alone says little about membrane joining.

### Which identifiers fit the observations?

grounding: supported. Targets: traitmech:000684.

GO:0036000 and GO:0061025 match the organelle and membrane event. The record keeps a descriptive docking label because the molecular function GO:0160321 would require evidence of direct activity. The existing protein reference identifies the SB210 locus.

### How far do the species and mechanism assignments extend?

scope: supported. Targets: traitmech:000684.

The 1973 study supports the membrane event in cells named T. pyriformis. Only the T. thermophila work supports Mdl1p localization and a genetic effect on docking. The two studies leave the molecular cause of fusion open. Neither establishes a shared protein mechanism in kinetocysts or haptocysts. Core expansion remains separate.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/mucocyst_discharge.yaml; Graph mdl1_docking_and_release, nodes mdl1_mucocyst and mucocyst_membrane_fusion and the four edges involving them | supports | Mdl1p localizes to the mucocyst. The organelle participates in docking and membrane fusion. The graph places fusion within regulated exocytosis and leaves the identity of the protein that joins the membranes open. |
| cells | DOI:10.1371/journal.pgen.1010194; Results on secretion and docking, Figures 1 and 4, and descriptions of MN173 and MN175 | supports | Loss of MDL1 impairs docking and reduces bulk release. Mature cargo also decreases. Peripheral organelles in MN175 coexist with inefficient release. The two named mutants have different phenotypes. |
| tip | DOI:10.1371/journal.pgen.1010194; Figure 3B, D and H on page 9 and accompanying Results | supports | The tagged allele retained secretion. Mdl1p signal concentrates at the plasma membrane end of docked mucocysts labeled with Grl3p. The selected views of undocked organelles in MN173 use Grt1p and show a signal at one end. |
| controls | DOI:10.1371/journal.pgen.1010194; Figures 1A and D and 4, pages 5 and 11 | supports | A mature mucocyst docks at the surface. Many organelles in the deletion mutant are displaced despite having crystalline cores. The volume assay measures overall release and can include trapped cells. |
| names | DOI:10.1371/journal.pgen.1010194; Figure S3 caption on page 26, panel B and main text | supports | The paper calls the second group MN173. Panel A specifies six cells. The description of panel B refers readers to A. |
| supplement | DOI:10.1371/journal.pgen.1010194; S1 Dataset, sheet S3, A11 and rows 4–9 and 13–19. S1 Table and S3 Figure | supports | The workbook labels the second group MN175 and gives seven rows. S1 Table lists MN173 and MN175 separately. The figure gives observed and randomized overlap in each group. |
| comparison | research/mucocyst_discharge-fusion-sources-2026-12-28.json; comparison, overlap of Mdl1p spots with a marker across the two panels | supports | All four means agree with the plotted centers within half a pixel. The conventional standard errors across the seven rows in B differ from the plotted half widths. The agreement of the means cannot resolve the conflicting names. |
| fusion | DOI:10.1083/jcb.56.1.153; PMID 4629881, abstract, membrane faces and opening during secretion | supports | In cells described as Tetrahymena pyriformis, the authors reconstructed membrane joining and a continuous rim at the opening. Fixation triggered some events. |
| locus | https://rest.uniprot.org/uniprotkb/I7MM25.json; I7MM25, entry version 30, sequence version 2, gene and organism fields | supports | The 346-residue reference entry identifies TTHERM_00658810 in Tetrahymena thermophila SB210. The images do not establish an exact sequence for every experimental strain. |
| proteome | https://rest.uniprot.org/proteomes/UP000009168.json; UP000009168, reference strain and taxon | supports | The reference proteome uses NCBITaxon:312017 for SB210. The canonical examples remain at the species level. |
| terms | GO:0036000; Gene Ontology release of 2026-07-26, GO:0036000, GO:0061025, GO:0045055, GO:0006904 and GO:0160321 | supports | The active terms distinguish a ciliate organelle, membrane fusion and regulated exocytosis. The obsolete docking process points to a molecular function that would imply a stronger claim. |
| prior | reviews/structured/20261227T051812Z-mucocyst-core-expansion/review.yaml; Scope and assessments of the core expansion graph | context_only | The earlier review treats core expansion and extrusion as a distinct physical step. The first graph can now describe the membrane opening without attributing cargo expansion to Mdl1p. |

## Limits And Additional Notes

- The numerator counts Mdl1p features that overlap the marker. The overlap fraction cannot establish docking or fusion. The S3B group remains unidentified.
- The two Tetrahymena studies use different species names. The earlier study contributes structural evidence only.
- The SB210 reference identifies a locus. Direct membrane fusion by Mdl1p, transfer of the mechanism to haptocysts or kinetocysts and the fraction of cargo discharged per organelle remain open.
- This self-review covers the four new edges and their interpretation. The core expansion graph and the canonical examples are unchanged.
- The article, figures, workbook and supplement for Mdl1p describe one study. The membrane study was available as an abstract.
- The offline product check skipped 122 pairs. Two priority assertions failed identically before and after the edit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T121514Z-mucocyst-docking-and-fusion
kind: record
repository: CultureBotAI/TraitMech
title: Where is Mdl1p on the mucocyst, and what establishes membrane fusion?
started_at: '2026-12-28T12:03:05Z'
finished_at: '2026-12-28T12:15:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator who added the four edges checked the published images,
    the workbook and the membrane study abstract against the committed graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Tagged Mdl1p concentrates at one end of the organelle, including in some
  undocked mucocysts. A separate study shows how the membranes join during discharge.
  The graph keeps these observations distinct and leaves the strain in Figure S3B
  unresolved.
scope:
  description: Review the four new edges for Mdl1p localization, mucocyst docking
    and membrane fusion during release.
  selection: The existing Tetrahymena graph connected Mdl1p to docking and release.
    Images in the primary studies also identify the organelle and the opening to the
    exterior.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000684
  exclusions:
  - target: Other extrusomes
    reason: The cited localization evidence concerns mucocysts in Tetrahymena thermophila.
source:
  git_revision: 4de837ca30898a11a7ec1b0628c2dfcf41e83805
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
    sha256: 8c2ed3a91522119ca71cd7260a702aeeba388b68ea1c8118e558e273152e4b04
    role: context
  - path: app/discussions/data.js
    sha256: dfbb46112aa2f94c7c2644a0e7b8a1ff4a26376c8c64fe27c680888a395ee3e8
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
    sha256: a22044c5702c3edf885450e57906589eb30c63516c6ecd4a475fa8519317bc14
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
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 2b439beba3cd9fb0201bc6e98d4e3d6e81c0c341ed75312bb73c735738ba5dbe
    role: target
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: fec4dd075e7be35fc2551facfb11ab58191d0d920ba15994003b8cf0c26fb110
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
  - path: history/records/haptocyst_discharge/2026-10-10T015213Z-codex-64152c.yaml
    sha256: 67045a9cc54ada58810e93c5ec2f93819adf70c59a59a40c576b18fa68abd66c
    role: context
  - path: history/records/haptocyst_discharge/2026-12-26T201558Z-codex-097251.yaml
    sha256: a82e2213b6b3bd6518467be86a97ab2cc299e029a840c04a6d25b9e045df92a2
    role: context
  - path: history/records/haptocyst_discharge/2026-12-27T171341Z-codex-a3356e.yaml
    sha256: b73dae18703a01c6b483fb41d8cd3d2ff51eee7b86e42b32cb0d2cafef277ea5
    role: context
  - path: history/records/mucocyst_discharge/2026-10-08T172018Z-codex-b36772.yaml
    sha256: f979e2ff457a3c413a619451c591eb2a84edfc7ccf84070981159ebf2b5fc434
    role: context
  - path: history/records/mucocyst_discharge/2026-12-16T075810Z-codex-279f3e.yaml
    sha256: 2b4f3a5dc2a9cdc74918a161fee48a2a90b5fd0363f20b381fee2fa85e84c22e
    role: context
  - path: history/records/mucocyst_discharge/2026-12-27T051152Z-codex-77e2d3.yaml
    sha256: 74d7f2bd7c2d55877aa9bde6051a635b4a6c1d2d2a9cb6ade66da120603e9a07
    role: context
  - path: history/records/mucocyst_discharge/2026-12-28T120820Z-codex-ce638e.yaml
    sha256: 5c9c34ae9cd70c5597a076ab0b2adc55491d773ba74c9da3a55dc34172ad4a04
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
    sha256: b72e78ceb73a8498926a5c1b21c582e6380aa5be90afedc53a2cd7be59e8a88b
    role: context
  - path: pages/category/ecology.html
    sha256: d6fbb2bb7b0ed67549e54697e85df7214658ecc9303d8603509011131dfb5caa
    role: context
  - path: pages/category/environment.html
    sha256: caa2a74fd2887f9971875c6e6a55da224328e862c65e947f730ab8448e5abbf0
    role: context
  - path: pages/category/genomics.html
    sha256: 90b826ec5327476e6feb757789950178e281391fdb4012a88247b52e35f0aaf5
    role: context
  - path: pages/category/metabolism.html
    sha256: 85c66e2fb8e08d3591583a0f2597bf176b9e6f6071831500270ce6202e457b64
    role: context
  - path: pages/category/morphology.html
    sha256: fe082031f1ba438fc8c9a01d70e98941ce9d2639d228373d5a5d9181bad20430
    role: context
  - path: pages/category/observation.html
    sha256: 37d3f3c0ddfac5371e6ec4b56c05b36b5d6d33e545fe2f062eafdaaa04c50938
    role: context
  - path: pages/category/other.html
    sha256: a48d3c1ffc6ed1c01dbaff17be8d3e09d89ae5688e8f00e5a0e887d2e18fdbab
    role: context
  - path: pages/category/physiology.html
    sha256: f6587bca8f375e64d2279451e53578279bf4edc7c609010aa9461b0dbf71b594
    role: context
  - path: pages/category/quantitative_property.html
    sha256: d746d9315050fdd8ae9ade25f3170aab01167663501c1a79adca18275013279a
    role: context
  - path: pages/category/upper.html
    sha256: af8781a7b94830251663d8bb55b5f9b3e56034ee165a8c00918f9d5dc6d8b573
    role: context
  - path: pages/data/traits.json
    sha256: 02ca8d90185c06e200f3f214bdecac5f43011fcf8deeab3344a53dd8cfca5a25
    role: context
  - path: pages/graph.html
    sha256: 0522a8bb6f6b9698c5f5e8ca01c7d749a6793a4773fc435b553f7c03d33b82c4
    role: context
  - path: pages/index.html
    sha256: a390e58dbdbfe5331492d2fd25fd5eddf1bab4b70578ce5293e49d604d19a414
    role: context
  - path: pages/map.html
    sha256: e08549c5c0bab42d4866a67fe98e49ff4a78717d8463a242aeb4e4bb9607bf60
    role: context
  - path: pages/sequence-map.html
    sha256: 55a6c3d686ff3555f96214f9a6ec6956fbca55499a72f6e0dab6a2a2e40b94f2
    role: context
  - path: pages/traits/physiology/mucocyst_discharge.html
    sha256: f5df79a07ddc200b1a2ecd5dc587c34db36d49b872f23099315e8dbcfb58c911
    role: context
  - path: pages/umap.html
    sha256: 67fec946ca12d463b3d64e6c4bb80675e6d705766af7365165702aa3024f6bf3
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
    sha256: 615d9a83ac3cef5922f0160b6924c98dc246762b7ebc6601743ca206f2947c2b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9eef208c0b62066a826c06772dc7fa5eaf5eb59229491544f4b54a6c4cd291b0
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: efd1971da6e34d7af576ba367ebc3fcbacfb24428a133fdb10fe891ffcbba008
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
  - path: research/exocytosis-causal-sources-2026-12-15.json
    sha256: 0ce1f821c34c1fd88c652cfb528ef282e2afd06f70962263791e617d5161341e
    role: context
  - path: research/exocytosis-trichocyst-sources-2026-12-27.json
    sha256: 65e2171e5e3008433f2325cf45e0ffe47e256b26eb0b3a443c7074402dc526e2
    role: context
  - path: research/haptocyst_discharge-access-research-2026-12-27.md
    sha256: d4134d7b95ff0aab53ad5aebef2636f04f8b448bfd531ce2a595b14b4f3b3c47
    role: context
  - path: research/haptocyst_discharge-access-sources-2026-12-27.json
    sha256: 7f363f0db7ab062a26a8f5810ceba5377e213c3fc9fda08a5d357e5d8d2a36bd
    role: context
  - path: research/haptocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 24c4f8584f36846aa667d1b67a486a5f89f3f24ff6a1912f191d075db044ce5c
    role: context
  - path: research/haptocyst_discharge-mechanism-assessment-2026-12-17.md
    sha256: 1178286b5700554a6881ceaa95c14fdaf79e56ccf1b2bca5f8c38a3749fff00d
    role: context
  - path: research/haptocyst_discharge-membranes-research-2026-12-26.md
    sha256: 3be8b2277e11e693806ffa3827ee5d476c89b8053f18a9f4f286a4672e6238ca
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/kinetocyst_discharge-cargo-research-2026-12-26.md
    sha256: a62aeb095410b9f1bf2b95acc1b4545ccc819a280471070645328e61f974365c
    role: context
  - path: research/kinetocyst_discharge-cargo-sources-2026-12-26.json
    sha256: 919d7fca9bcb7aa66ca60afc0b5b2d66e9f329ad30a148004c58eca2c0158e06
    role: context
  - path: research/kinetocyst_discharge-evidence-research-2026-12-26.md
    sha256: cfa972c3fa1dc72ca8e30012e435d140a98c016457e367cd90d8514f2696c72f
    role: context
  - path: research/kinetocyst_discharge-evidence-sources-2026-12-26.json
    sha256: 30cb6ffe6a55f34064207221ad411f8d9adace8a78ec24a7cc40654690d91ebf
    role: context
  - path: research/kinetocyst_discharge-localization-research-2026-12-27.md
    sha256: 54b83fb67a8503707c957163467d52364a1b5ac9029e729fd30260a1a151157a
    role: context
  - path: research/kinetocyst_discharge-localization-sources-2026-12-27.json
    sha256: f6b325da226c2ea398b09397a5cdc790dd2b959be58f379dc7dc66a79486f32d
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 2ba685dc6a90fe7ed89899d9ee1ca27667262d884c4ca05483103ee7f46ee827
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.md
    sha256: 82b1fba905833838d8208b5165dc04e405fb0b05f159a49c3f097da8c20dc23b
    role: context
  - path: research/motility-overview-sources-2026-12-27.json
    sha256: 7dc3c678626e45f18860ce90e4f4d73603f54dae4f221206634d60386e7c3144
    role: context
  - path: research/mucocyst_discharge-causal-research-2026-12-15.md
    sha256: b20f2e5372e2216b9017d325fa8929a57d5b0304489780de42b12f34bc4be690
    role: context
  - path: research/mucocyst_discharge-causal-sources-2026-12-15.json
    sha256: 9c35fab3e92e83e4e2efbdc985b154a138539808eb5e937287b5d4f5e651e9dd
    role: context
  - path: research/mucocyst_discharge-expansion-research-2026-12-27.md
    sha256: abb30537d92cfc0773508001a408dcfce647b7fcec87e6c34f63c1c1d7106cdc
    role: context
  - path: research/mucocyst_discharge-expansion-sources-2026-12-27.json
    sha256: 25c5d95f87117434918e1fd8b8697edfddff774982b2a75b0f76f8f5d17f1f98
    role: context
  - path: research/mucocyst_discharge-fusion-research-2026-12-28.md
    sha256: c3a521f56e656160a646b0cf8986ed6bf9dcacdba405484a97f8784219e45048
    role: context
  - path: research/mucocyst_discharge-fusion-sources-2026-12-28.json
    sha256: 4f1eb582ad2f6a70d5765aa64bd6fb51585c81a4865009e144f970c190f70472
    role: context
  - path: research/trichocyst_discharge-expansion-research-2026-12-27.md
    sha256: 949f85b3b876bf24307de39dab0e1d79ad01a1247d9ae253a3aed0ae9410e4f5
    role: context
  - path: research/trichocyst_discharge-expansion-sources-2026-12-27.json
    sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
    role: context
  - path: reviews/structured/20261216T091649Z-mucocyst-mdl1-release/review.md
    sha256: b8a7fec1f8ffa1e699191b436d6ac0a528b69eea65e25cae58bc2105926e77e6
    role: context
  - path: reviews/structured/20261216T091649Z-mucocyst-mdl1-release/review.yaml
    sha256: 86707fadb6cb5e866eb385928b8aed650c6c1450884da6319c1f389aa413aab2
    role: context
  - path: reviews/structured/20261227T051812Z-mucocyst-core-expansion/review.md
    sha256: 8c83d77d5926a92ce3ee3fe0f06a0d390ee969dabe562defaa65da19fa60a718
    role: context
  - path: reviews/structured/20261227T051812Z-mucocyst-core-expansion/review.yaml
    sha256: 43f31cfab2f723965ba2c7b5f88c614baf8f2d1321c9cb16ad3889b7638a8a20
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_mucocyst_discharge_trait.py
    sha256: ffb421f69590013c6626a04424c53f6c144c4236de91d93f111ce0c8513c0791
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
  - path: tests/test_add_mucocyst_discharge_trait.py
    sha256: 2a472a1197715d1dfe90582bfcf84dd40576572ad473642704a47c9a6f32274a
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
  target_id: traitmech:000684
  path: data/traits/physiology/mucocyst_discharge.yaml
  label: mucocyst discharge
  ownership_note: Assess Mdl1p localization and the evidence for distinct effects
    on mucocyst docking and discharge in Tetrahymena. Check the limits of comparisons
    with haptocyst and kinetocyst release.
checks:
- check_id: initial-validation
  name: initial validation
  status: passed
  required: true
  summary: LinkML validated the original record.
  target_ids:
  - traitmech:000684
  command: just validate data/traits/physiology/mucocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-strict
  name: initial strict
  status: passed
  required: true
  summary: Strict validation accepted the original record.
  target_ids:
  - traitmech:000684
  command: just validate-strict data/traits/physiology/mucocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-tests
  name: initial tests
  status: passed
  required: true
  summary: All 337 tests in the initial selection passed.
  target_ids:
  - traitmech:000684
  command: uv run --offline pytest -q --tb=short tests/test_validate_strict.py tests/test_audit_uniprot_grounding.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_predicate_domains.py
    tests/test_audit_discussion_anchors.py tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py
    tests/test_audit_causal_graphs.py tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py
    tests/test_audit_canonical_examples.py tests/test_write_validated_round_trip.py
    tests/test_curation_event.py
  exit_code: 0
  expected_exit_code: 0
- check_id: profiles
  name: profiles
  status: passed
  required: true
  summary: Compared the four means computed from sheet S3 with both panels of the
    published figure. Recomputed means after omitting each row in the second group
    and compared the plotted and calculated error bars.
  target_ids:
  - traitmech:000684
  command: python "$REVIEW_WORK/profile.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: entry-checks
  name: entry checks
  status: passed
  required: true
  summary: Seven excerpts match the indicated sources. Removing evidence from any
    of the four new edges caused validation to fail. Graph, snippet, predicate and
    anchor checks passed on the trial record.
  target_ids:
  - traitmech:000684
  command: python "$REVIEW_WORK/curate.py" test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: corpus-validation
  name: corpus validation
  status: passed
  required: true
  summary: Strict validation found zero errors in 1,130 records.
  target_ids:
  - traitmech:000684
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: exact-synonyms
  name: exact synonyms
  status: passed
  required: true
  summary: Checked exact synonyms against the pinned local ontology. The two new nodes
    have active GO identifiers.
  target_ids:
  - traitmech:000684
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: pathway-links
  name: pathway links
  status: passed
  required: true
  summary: Checked 20 links to pathway context.
  target_ids:
  - traitmech:000684
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: proposed-links
  name: proposed links
  status: passed
  required: true
  summary: The dry run proposed no record changes.
  target_ids:
  - traitmech:000684
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: graph-structure
  name: graph structure
  status: passed
  required: true
  summary: All nine structural warnings were on the existing baseline.
  target_ids:
  - traitmech:000684
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-taxa
  name: protein taxa
  status: passed
  required: true
  summary: Of 1,040 audited graphs, 431 passed protein checks, 31 qualified as physical
    mechanisms, 577 were nonmechanistic and one was protected. There were no new graphs.
  target_ids:
  - traitmech:000684
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-domains
  name: predicate domains
  status: passed
  required: true
  summary: The predicate audit found no domain or range issues.
  target_ids:
  - traitmech:000684
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: evidence-snippets
  name: evidence snippets
  status: passed
  required: true
  summary: All 611 findings were on the baseline. None was for this record.
  target_ids:
  - traitmech:000684
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: uniprot
  name: uniprot
  status: passed
  required: true
  summary: The UniProt audit retained the previous report.
  target_ids:
  - traitmech:000684
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: node-grounding
  name: node grounding
  status: passed
  required: true
  summary: The dry run proposed no new identifier. The docking event retains its descriptive
    label.
  target_ids:
  - traitmech:000684
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-grounding
  name: predicate grounding
  status: passed
  required: true
  summary: The dry run proposed no changes to predicate grounding.
  target_ids:
  - traitmech:000684
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: proposals
  name: proposals
  status: passed
  required: true
  summary: All 616 proposed records passed the citation audit.
  target_ids:
  - traitmech:000684
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: biolink
  name: biolink
  status: passed
  required: true
  summary: Biolink coverage was unchanged.
  target_ids:
  - traitmech:000684
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: pages
  name: pages
  status: passed
  required: true
  summary: Checked the updated trait page and verified that only the selected record
    changed in the export of 1,130 traits.
  target_ids:
  - traitmech:000684
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: priority
  name: priority
  status: passed
  required: true
  summary: Only the mucocyst record changed in the priority rows. The score fell from
    18 to 6. The two graphs remain separate.
  target_ids:
  - traitmech:000684
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: discussions
  name: discussions
  status: passed
  required: true
  summary: The 1,111 exported discussions are unchanged.
  target_ids:
  - traitmech:000684
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: history
  name: history
  status: passed
  required: true
  summary: The new event and record history passed validation.
  target_ids:
  - traitmech:000684
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The offline mapping check accepted 362 canonical labels, one synonym and
    one exception. It skipped 122 pairs without an adapter.
  target_ids:
  - traitmech:000684
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: writers
  name: writers
  status: passed
  required: true
  summary: The maintained writer audit completed. The edit used the guarded writer
    and curation history helper.
  target_ids:
  - traitmech:000684
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: validation
  name: validation
  status: passed
  required: true
  summary: LinkML validated the revised record.
  target_ids:
  - traitmech:000684
  command: just validate data/traits/physiology/mucocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: dashboard
  name: dashboard
  status: passed
  required: true
  summary: Regenerated the QC dashboard. The latest curation time changed.
  target_ids:
  - traitmech:000684
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 418 focused tests passed.
  target_ids:
  - traitmech:000684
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
  summary: History validation passed again after regeneration.
  target_ids:
  - traitmech:000684
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Strict validation accepted the revised record.
  target_ids:
  - traitmech:000684
  command: just validate-strict data/traits/physiology/mucocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical
  name: canonical
  status: passed
  required: true
  summary: The structural check of canonical examples completed. Taxonomic resolution
    was checked separately.
  target_ids:
  - traitmech:000684
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The pinned taxonomy resolved all 1,001 examples. The set of audit findings
    is unchanged.
  target_ids:
  - traitmech:000684
  command: python "$REVIEW_WORK/taxonomy.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Repository QC passed on the curation commit. The source audit reported
    two existing warnings about ENIGMA licences.
  target_ids:
  - traitmech:000684
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. Two assertions expect no recommendations to combine records.
    The same assertions fail on the original records.
  target_ids:
  - traitmech:000684
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-comparison
  name: priority comparison
  status: passed
  required: true
  summary: Compared all priority rows and rendered dashboards on both revisions. The
    same 20 pH and salinity recommendations account for both failed assertions.
  target_ids:
  - traitmech:000684
  command: python "$REVIEW_WORK/priority_comparison.py" --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/mucocyst_discharge.yaml
  locator: Graph mdl1_docking_and_release, nodes mdl1_mucocyst and mucocyst_membrane_fusion
    and the four edges involving them
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: Mdl1p localizes to the mucocyst. The organelle participates in docking
    and membrane fusion. The graph places fusion within regulated exocytosis and leaves
    the identity of the protein that joins the membranes open.
  snapshot_sha256: 2b439beba3cd9fb0201bc6e98d4e3d6e81c0c341ed75312bb73c735738ba5dbe
- evidence_id: cells
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: Results on secretion and docking, Figures 1 and 4, and descriptions of
    MN173 and MN175
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: Loss of MDL1 impairs docking and reduces bulk release. Mature cargo also
    decreases. Peripheral organelles in MN175 coexist with inefficient release. The
    two named mutants have different phenotypes.
  snapshot_sha256: 1ad3d7b31aaa3ecf8db541f5b0a1a1a889a0ecb3a66ffcbc68850185ffc6963b
- evidence_id: tip
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: Figure 3B, D and H on page 9 and accompanying Results
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: The tagged allele retained secretion. Mdl1p signal concentrates at the
    plasma membrane end of docked mucocysts labeled with Grl3p. The selected views
    of undocked organelles in MN173 use Grt1p and show a signal at one end.
  snapshot_sha256: 767fcab3c8643e5479f64c0d16c97079573dca0f43b141323ad654acc668d440
- evidence_id: controls
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: Figures 1A and D and 4, pages 5 and 11
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: A mature mucocyst docks at the surface. Many organelles in the deletion
    mutant are displaced despite having crystalline cores. The volume assay measures
    overall release and can include trapped cells.
  snapshot_sha256: 767fcab3c8643e5479f64c0d16c97079573dca0f43b141323ad654acc668d440
- evidence_id: names
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: Figure S3 caption on page 26, panel B and main text
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: The paper calls the second group MN173. Panel A specifies six cells. The
    description of panel B refers readers to A.
  snapshot_sha256: 767fcab3c8643e5479f64c0d16c97079573dca0f43b141323ad654acc668d440
- evidence_id: supplement
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: S1 Dataset, sheet S3, A11 and rows 4–9 and 13–19. S1 Table and S3 Figure
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: The workbook labels the second group MN175 and gives seven rows. S1 Table
    lists MN173 and MN175 separately. The figure gives observed and randomized overlap
    in each group.
  snapshot_sha256: 64d0943dee68b6ffaf0ddc695d92b46e08f134befc85ac60b78e15de24131977
- evidence_id: comparison
  kind: validation
  reference: research/mucocyst_discharge-fusion-sources-2026-12-28.json
  locator: comparison, overlap of Mdl1p spots with a marker across the two panels
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: All four means agree with the plotted centers within half a pixel. The
    conventional standard errors across the seven rows in B differ from the plotted
    half widths. The agreement of the means cannot resolve the conflicting names.
  snapshot_sha256: 4f1eb582ad2f6a70d5765aa64bd6fb51585c81a4865009e144f970c190f70472
- evidence_id: fusion
  kind: primary_source
  reference: DOI:10.1083/jcb.56.1.153
  locator: PMID 4629881, abstract, membrane faces and opening during secretion
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: In cells described as Tetrahymena pyriformis, the authors reconstructed
    membrane joining and a continuous rim at the opening. Fixation triggered some
    events.
  snapshot_sha256: ad1e5b7644e6097406813fe8790dd5aa37c6b9dd4b437a66f5babc29a9a75809
- evidence_id: locus
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/I7MM25.json
  locator: I7MM25, entry version 30, sequence version 2, gene and organism fields
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: The 346-residue reference entry identifies TTHERM_00658810 in Tetrahymena
    thermophila SB210. The images do not establish an exact sequence for every experimental
    strain.
  snapshot_sha256: 0254e50524289a683c8fd5164c966c4dbb424ab49b311f190aab12f5fbc2b06a
- evidence_id: proteome
  kind: database
  reference: https://rest.uniprot.org/proteomes/UP000009168.json
  locator: UP000009168, reference strain and taxon
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: The reference proteome uses NCBITaxon:312017 for SB210. The canonical examples
    remain at the species level.
  snapshot_sha256: 0ee1337d0a0708f2556a958e1494e667304f8abbf3342cd9718d079fdf04ddd2
- evidence_id: terms
  kind: database
  reference: GO:0036000
  locator: Gene Ontology release of 2026-07-26, GO:0036000, GO:0061025, GO:0045055,
    GO:0006904 and GO:0160321
  accessed_at: '2026-12-28T12:15:14Z'
  support: supports
  summary: The active terms distinguish a ciliate organelle, membrane fusion and regulated
    exocytosis. The obsolete docking process points to a molecular function that would
    imply a stronger claim.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T051812Z-mucocyst-core-expansion/review.yaml
  locator: Scope and assessments of the core expansion graph
  accessed_at: '2026-12-28T12:15:14Z'
  support: context_only
  summary: The earlier review treats core expansion and extrusion as a distinct physical
    step. The first graph can now describe the membrane opening without attributing
    cargo expansion to Mdl1p.
  snapshot_sha256: 43f31cfab2f723965ba2c7b5f88c614baf8f2d1321c9cb16ad3889b7638a8a20
assessments:
- assessment_id: location
  area: evidence
  topic: Can Mdl1p concentrate at one end before docking?
  outcome: supported
  summary: Figure 3D shows the signal toward the surface. In Figure 3H, the signal
    at one end of some undocked organelles supports polarity without prior docking.
    Selection for favorable orientations limits inference about frequency or timing.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - record
  - tip
  - cells
- assessment_id: docking
  area: graph
  topic: How does the organelle participate in release?
  outcome: supported
  summary: The microscopy supports docking at the cell surface. Release falls in cells
    with impaired docking, but the reduced supply of mature cargo could also affect
    bulk release. The order of events remains an inference in this graph.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - record
  - controls
  - cells
- assessment_id: membranes
  area: graph
  topic: What identifies fusion during regulated exocytosis?
  outcome: supported
  summary: The continuity at the rim of the opening identifies the joining of two
    membranes. The authors reconstructed stages from different views. Those structures
    support the two edges involving membrane fusion without assigning this activity
    to Mdl1p.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - record
  - fusion
  - terms
  - prior
- assessment_id: strain
  area: consistency
  topic: Which strain contributes the second group in Figure S3?
  outcome: unknown
  summary: The workbook and article disagree. The names refer to distinct strains
    with different docking phenotypes. The graph relies on the labeled main figures
    for localization and draws no strain-specific conclusion from S3B.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - names
  - supplement
  - cells
  - tip
  - comparison
- assessment_id: overlap
  area: quantity
  topic: What can the plotted measurements establish?
  outcome: supported
  summary: The mean observed fractions were 0.9244 and 0.7500. Random placement within
    cells gave 0.1578 and 0.2383. Omitting any one row in the second block worsens
    agreement with the plot. Dividing the seven-row standard deviations by the square
    root of six reproduces both plotted half widths closely. The calculation cannot
    determine which denominator the authors used. Overlap alone says little about
    membrane joining.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - supplement
  - comparison
  - names
- assessment_id: grounding
  area: grounding
  topic: Which identifiers fit the observations?
  outcome: supported
  summary: GO:0036000 and GO:0061025 match the organelle and membrane event. The record
    keeps a descriptive docking label because the molecular function GO:0160321 would
    require evidence of direct activity. The existing protein reference identifies
    the SB210 locus.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - terms
  - record
  - locus
  - proteome
  - tip
- assessment_id: boundary
  area: scope
  topic: How far do the species and mechanism assignments extend?
  outcome: supported
  summary: The 1973 study supports the membrane event in cells named T. pyriformis.
    Only the T. thermophila work supports Mdl1p localization and a genetic effect
    on docking. The two studies leave the molecular cause of fusion open. Neither
    establishes a shared protein mechanism in kinetocysts or haptocysts. Core expansion
    remains separate.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - record
  - fusion
  - cells
  - tip
  - prior
  - terms
findings: []
actions: []
links:
- research/mucocyst_discharge-fusion-sources-2026-12-28.json
- research/mucocyst_discharge-fusion-research-2026-12-28.md
- research/mucocyst_discharge-causal-sources-2026-12-15.json
- research/exocytosis-causal-sources-2026-12-15.json
- research/motility-overview-sources-2026-12-27.json
- reviews/structured/20261227T051812Z-mucocyst-core-expansion/review.yaml
limitations:
- The numerator counts Mdl1p features that overlap the marker. The overlap fraction
  cannot establish docking or fusion. The S3B group remains unidentified.
- The two Tetrahymena studies use different species names. The earlier study contributes
  structural evidence only.
- The SB210 reference identifies a locus. Direct membrane fusion by Mdl1p, transfer
  of the mechanism to haptocysts or kinetocysts and the fraction of cargo discharged
  per organelle remain open.
- This self-review covers the four new edges and their interpretation. The core expansion
  graph and the canonical examples are unchanged.
- The article, figures, workbook and supplement for Mdl1p describe one study. The
  membrane study was available as an abstract.
- The offline product check skipped 122 pairs. Two priority assertions failed identically
  before and after the edit.
tags:
- microbiology
- mucocyst
- exocytosis
```
