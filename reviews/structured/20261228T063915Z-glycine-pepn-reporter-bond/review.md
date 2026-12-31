# How PepN releases 4-nitroaniline from a glycine reporter

- Review: 20261228T063915Z-glycine-pepn-reporter-bond
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T06:29:04Z
- Finished UTC: 2026-12-28T06:39:15Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The E. coli PepN example supports cleavage of the amide joining glycine to 4-nitroaniline. GO:0016285 includes this substrate class and is annotated on the K-12 reference. Reporter release was measured. The free glycine product follows from the chemical structure.

## Scope And Provenance

Check the complete representative PepN graph, its evidence, its organism and protein assignments, and the distinct grounds for the two products.

Selection: The previous graph linked a single amino acid reporter to a term defined by removal from a polypeptide. The archived structures and protein entry allow a more precise assignment.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9082da8ab8e7d363c7377cbb9ff0cca573925b30.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000170 | data/traits/physiology/glycine_arylamidase_activity.yaml | maintained | glycine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000170 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000170 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000170 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000170 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000170 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000170 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000170 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000170 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000170 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000170 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000170 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000170 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000170 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000170 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000170 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000170 | The external term question stays open and its rationale describes the scope of the molecular function. |
| validate history | passed | True | traitmech:000170 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000170 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000170 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000170 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000170 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000170 | All 448 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000170 | All 2,059 history links passed. |
| strict recheck | passed | True | traitmech:000170 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000170 | All 998 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000170 | The guarded writer accepted the valid record. The validator rejected a missing reference, an invalid node type, an extra field and a missing edge subject. |
| source check | passed | True | traitmech:000170 | All 11 excerpts matched the preserved text. The connectivity check found one bond lost between carbon 8 and nitrogen 10, and one bond gained between carbon 8 and the oxygen supplied by net hydrolysis. |
| rendered | passed | True | traitmech:000170 | Only the glycine record changed in the corpus export. The two affected grounding rows reflect the change from the parent molecular function to its child. The revised evidence and product distinction appear on the page. |
| taxonomy | passed | True | traitmech:000170 | All 998 identifiers resolved. Both examples on this record have matching labels. The same 88 label differences on other records were present before this edit. |
| qc | passed | True | traitmech:000170 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000170 | All 119 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000170 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000170 | The priority rows and both rendered views were unchanged. The glycine graph still has seven nodes and six edges. |

## Scientific And Domain Assessments

### What does the trait describe?

identity: supported. Targets: traitmech:000170.

The definition asks whether a cell can produce activity against a glycyl arylamide. An enzyme function alone cannot replace that phenotype. The identifier, physiological class, parent and unresolved organism-level match are preserved.

### Which protein does the assay support?

grounding: supported. Targets: traitmech:000170.

The authors identify PepN from E. coli carrying pBM15. The family has a reviewed K-12 example with matching taxon and proteome. That reference does not establish the complete historical sequence. The graph limits substrate specificity to the characterized example.

### Does alanyl aminopeptidase activity describe the glycine assay?

grounding: supported. Targets: traitmech:000170.

The name reflects a general preference. Its definition includes arylamides and P04825 carries this exact annotation. The paper ranks the arginine reporter ahead of the alanine reporter in its own comparison. Neither the term nor this ranking implies exclusive specificity.

### Which part of the molecule is hydrolysed?

graph: supported. Targets: traitmech:000170.

The standard InChI connects the glycyl carbonyl directly to a nitrogen on the aromatic ring. The two sides therefore represent a single amino acid and an aromatic amine. The structure excludes a cleavage between two amino acid residues.

### How do the two product claims differ?

graph: supported. Targets: traitmech:000170.

The authors measured release of the coloured amine by calibrated absorbance at 410 nm. Glycine and net water consumption follow from the structures of the identified reactant and product. The neutral balance establishes neither solution speciation nor a particular catalytic water.

### Can this result identify a diagnostic enzyme or settle the other reporters?

scope: supported. Targets: traitmech:000170.

The diagnostic observations document activity in whole cells. The reactions observed for the purified E. coli protein cannot assign that protein to the panel strains. A Leu-Gly naphthylamide has another cleavable bond. A cystine substrate can release the same coloured amine from a different acyl group.

### Do the citations distinguish protein annotation from the reporter experiment?

evidence: supported. Targets: traitmech:000170.

The study linked to the broader term by UniProt identifies the substrate and its hydrolysis. The narrower activity has separate evidence in the accession. These references answer different questions. The article extraction supports the qualitative reaction only.

### Which inputs were checked?

provenance: supported. Targets: traitmech:000170.

All eleven evidence fields matched preserved text. The source inventory records the original access context and the older Hall panel result was checked in extracted PDF text. The release header identifies the GO version. No fresh figure reading or independent sequence verification was performed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/glycine_arylamidase_activity.yaml; Definition, canonical examples, protein role and six PepN edges | supports | The record describes cellular capacity. A recombinant preparation illustrates this activity and the native diagnostic panels provide separate phenotype evidence. |
| previous | reviews/structured/20261213T120931Z-glycine-arylamidase-pepn-reporter-hydrolysis/review.yaml; Earlier PepN graph and evidence limits | supports | The earlier assessment used the general aminopeptidase term and already distinguished the signal from the inferred amino acid coproduct. |
| analysis | research/glycine_arylamidase_activity-bond-research-2026-12-28.md; Assay interpretation and chemical balance | supports | The aromatic nitrogen stays on the ring when the glycyl carbonyl loses the aromatic amine. The neutral products account for the atoms in one reporter and one water molecule. |
| manifest | research/glycine_arylamidase_activity-bond-sources-2026-12-28.json; Source identifiers, retrieval context, protein annotations and graph evidence | supports | The inventory links each excerpt to preserved material. It distinguishes the author-text extraction from the original database records. |
| display | pages/traits/physiology/glycine_arylamidase_activity.html; Function, protein example, reporter input and product edges | supports | The displayed function explicitly accommodates arylamides. The glycine edge gives the chemical inference and the aromatic product edge explains what the optical assay measured. |
| chandu2003web | https://www.researchgate.net/publication/8970155_PepN_is_the_major_aminopeptidase_in_Escherichia_coli_insights_on_substrate_specificity_and_role_during_sodium-salicylate-induced_stress; Derived author text. Lines 480–484 identify the enzyme source, 522–525 the substrate, 548–556 the optical readout, 616–622 and 727–729 the qualitative result, 830 and 885 the table heading and glycine row. | supports | The archived author text names the substrate in Methods and Table 1. The Results include glycine among the substrates hydrolysed by purified PepN. The Methods describe the readout with free reporter standards. |
| PubChem3738367 | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/3738367/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON; CID, IUPAC name, standard InChI, formula and charge. | supports | The covalent structure places a single aminoacetyl group on the nitrogen of a para-substituted aromatic amine. No peptide chain is required. |
| P04825 | https://rest.uniprot.org/uniprotkb/P04825.json; Entry 218, sequence 2. Catalytic activity, GO evidence codes and PMID links, taxon, proteome and InterPro. | supports | The reviewed K-12 entry assigns the arylamide-inclusive function to PepN. Different publications support the parent and child annotations. The catalytic entry covers amides and arylamides. |
| IPR012779 | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/; Family accession, type and name. | supports | The InterPro entry identifies a family of M1 aminopeptidases. The reviewed accession belongs to this family. |
| go | https://release.geneontology.org/2026-08-05/ontology/go-basic.obo; Header dated 2026-07-26. The archive URL contains 2026-08-05. Definitions, immediate parents and cross-references of the five compared terms. | supports | GO:0016285 is a child of GO:0004177. Its text explicitly includes arylamides. The term describes the protein function at a broader level than the particular reporter. |
| chebi | https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo; Release 254. Names, neutral formulas, charges, SMILES and InChI of the selected compounds. | supports | The glycine and 4-nitroaniline structures match the two products after hydrolysis. Aniline and 2-naphthylamine both have different formulas and structures. |
| amygdalobacter2023xml | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML; Table 3, five positive values for glycine arylamidase. | context_only | Table 3 lists five positive panel results. That evidence does not assign an enzyme or specify the reporter. |
| audit | reports/graph_protein_taxon_coverage.tsv; glycine_arylamidase_pepn_hydrolysis | supports | The one protein example matches a cited taxon. The audit reports no unmet graph requirements. |

## Limits And Additional Notes

- This is a self-review of one representative mechanism. No independent scientific sign-off is implied.
- The historical protein sequence and exact substrates of diagnostic panels remain uncertain. The preserved author text does not support numerical kinetic estimates or a fresh reading of figure bars.
- The three studies cited for GO:0016285 were checked as annotation metadata only. The conclusion concerns a synthetic reporter. Natural substrates and physiological necessity remain outside the evidence.
- The ontology product validator skipped 122 entries without adapters. Two optional priority assertions fail in both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T063915Z-glycine-pepn-reporter-bond
kind: record
repository: CultureBotAI/TraitMech
title: How PepN releases 4-nitroaniline from a glycine reporter
started_at: '2026-12-28T06:29:04Z'
finished_at: '2026-12-28T06:39:15Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the committed graph against the archived
    assay text, protein evidence, ontology definitions and chemical structures.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The E. coli PepN example supports cleavage of the amide joining glycine to
  4-nitroaniline. GO:0016285 includes this substrate class and is annotated on the
  K-12 reference. Reporter release was measured. The free glycine product follows
  from the chemical structure.
scope:
  description: Check the complete representative PepN graph, its evidence, its organism
    and protein assignments, and the distinct grounds for the two products.
  selection: The previous graph linked a single amino acid reporter to a term defined
    by removal from a polypeptide. The archived structures and protein entry allow
    a more precise assignment.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000170
  exclusions:
  - target: Historical clone authentication and numerical kinetics
    reason: The preserved materials lack a complete experimental sequence and legible
      numerical data.
  - target: Causal enzyme assignment in panel isolates
    reason: Panel positivity alone does not identify the protein.
source:
  git_revision: 9082da8ab8e7d363c7377cbb9ff0cca573925b30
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
  - path: app/dashboard/priority.html
    sha256: 4b8e7143d8825b32768cd6477b3fc93ee8023385802408a449e02f7917428a5a
    role: context
  - path: app/dashboard/priority.json
    sha256: 00298dca674b96f9e0ebb1521103905b97ca598200df7b79cb6700b578348f1a
    role: context
  - path: app/discussions/data.js
    sha256: 7ffdba9ff10114c57b5a83712695091e8d337fd66341e02e19f129ce12e03e73
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 8b25756a0a2d9157f336789413a5a0074ee8b611bb588765b9e92a11e0f607fa
    role: context
  - path: data/traits/physiology/alanine_arylamidase_activity.yaml
    sha256: ec8cbc50c765f3e6c3cca346040c515b4d614f468b13aef6a128e52a2cf25308
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 1b73448bb34c8827115910207ba85aa8e66206d2747a62298d5938b2248f8201
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: f258078eeb1470d28e747193748067afe383ae767d0228efb02b36914dc3c9fd
    role: target
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 55f1e4bdffce91fe772f92ed2be1acc5a984d5454077719df1341c935646db44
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
  - path: history/records/glycine_arylamidase_activity/2026-09-12T130526Z-codex-ba2826.yaml
    sha256: 2f09821680393fffac168c9dfb262fd835733249a70975d704b2953fc7dac54e
    role: context
  - path: history/records/glycine_arylamidase_activity/2026-12-13T114758Z-codex-9d2fcc.yaml
    sha256: cd8381dfb1428c49cd329ad7ca6e0dbc9ea88e15ac0042dc0d4935060a7ac991
    role: context
  - path: history/records/glycine_arylamidase_activity/2026-12-28T063226Z-codex-d6f5d1.yaml
    sha256: 038dc2e73972cceffded5f7075dd0579d91af9ba342f1772b6f5ba412eb0b929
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
    sha256: 74aa9b914adf17c3528fc7014ebb0d38540eb1c624ed13d1a23ed7db493f8ab2
    role: context
  - path: pages/category/ecology.html
    sha256: 3c772bcfd179d5472bfde1d7e19ef993cfd6381f8acde25bb48ddfa6c28fef26
    role: context
  - path: pages/category/environment.html
    sha256: be4b38974edfdf30b55c2d97bbfe464f2442d5006f86af6195cf021d000ba647
    role: context
  - path: pages/category/genomics.html
    sha256: c0468b8941c0460859c01b42b315e4e73b93f14293fb77777eb601f345c5ded9
    role: context
  - path: pages/category/metabolism.html
    sha256: 3fbf34accbe8c6089bf89c8d1fe3c517cb5640d8222bdfb9b8fe2ca8a7529245
    role: context
  - path: pages/category/morphology.html
    sha256: 9864ab61cde2329c9201ea5f4c54f6542de12b58c57c12861e73f0b698531fb1
    role: context
  - path: pages/category/observation.html
    sha256: 91bc5be2537df5429fcb8fc1372f679a6c3594515a16bd12cf64ac2061a9f45c
    role: context
  - path: pages/category/other.html
    sha256: 0c2bd3e34b2271a12b4ae7089da6e1673fa077193ad364db9d9b1137b4cd309b
    role: context
  - path: pages/category/physiology.html
    sha256: b3d07585f66289bcbb8e242cd61a637d01343e6841f4081edce8397e8c9b9a28
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 831407356aea7a3072862150c130d575c7e066cb346463ed25b88602705f12ff
    role: context
  - path: pages/category/upper.html
    sha256: 5bbc1146134ab562ed6bd0bd0be949aaed12abb0c12dd00331b9d4a36513e721
    role: context
  - path: pages/data/traits.json
    sha256: 591169f1f9536ae9813520f860a552e5d55c463e2a5d6610eebe56678c0dffa7
    role: context
  - path: pages/graph.html
    sha256: d3f83285d0831d84ead29725febd04e11ce1b60d96094cd24526555f72020e94
    role: context
  - path: pages/index.html
    sha256: 87080dcad9885a43ef1659629e7d59e7aa78e55ceeb4fa3d72209c59342a80c2
    role: context
  - path: pages/map.html
    sha256: 5499b52174d47ff80805a9f2675794f27c462c734e74fe0f439a361997130f4d
    role: context
  - path: pages/sequence-map.html
    sha256: 1effd375f98f45143ed5dd81691d4675a087397172dcd27db32c3c9713529f06
    role: context
  - path: pages/traits/physiology/glycine_arylamidase_activity.html
    sha256: 09402737a5ef3b11030f5a7471f7f62809da620bd99697f1dba90f861b36f5fc
    role: context
  - path: pages/umap.html
    sha256: 884c0683782be5130d63fb1927bfc0abd1a2f795930f1d023479b970fd9637ea
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ee4129ba0009375ef24907315b38494aa7904abfb8e6cb925b25c014738b096b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5baf80ee5b508ab732c55578e7a9500c2dbd352a9660ba77294707f946889e3a
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be3000f51085f349d30a003fc37d5a83415eb4b9840e1e3407070dc9d5c4e36b
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 60bc457a0f866bcfc92a3601de04fdd24625a45c91509a32b018d94251151a4b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 59ba8e288ada26ad52e48331f1568c1dc2cfd9a0f13a983570141c3805d7841f
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/cystine_arylamidase_activity-first-cleavage-research-2026-12-27.md
    sha256: 294fb47b35a9339f05fc16bd087721bdb06606c8c292ed84cba721fc820a5506
    role: context
  - path: research/cystine_arylamidase_activity-first-cleavage-sources-2026-12-27.json
    sha256: 8a3a9fed4de15173c2180086d3aa40d3cc6a8c1b6124b1d614ef08954d5a8be2
    role: context
  - path: research/glycine_arylamidase_activity-bond-research-2026-12-28.md
    sha256: 0efa06f8d1621ee163caf7b52608f2dfc5f072fc51bcf7a9f8898a2464d210cc
    role: context
  - path: research/glycine_arylamidase_activity-bond-sources-2026-12-28.json
    sha256: 64540ff02ca66cf5b7f03004040b2a1f4209330a9b497ffbbc6e94fba0fcbc64
    role: context
  - path: research/glycine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: e135bbe725a0ffd5335cab010581a79147d424bd234d3661bd8b9ce60fd82fac
    role: context
  - path: research/glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8a088ae0f92264067619988dd8d1d98eaaaa06d18589e51a21df1795ffb807e6
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
    sha256: cdcd3904689f01252e7f938493a53c581d5d09e9a2e098ccdc9f58853c223115
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
    sha256: 8570525ba5195b8cc7929d05cf27750dcfa63d6ac7025bf80c8e69f54742623a
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json
    sha256: c74ece1aac7e01463aaf41593e481bc7aea1bc56e5b7e43d89ed70953ebb1514
    role: context
  - path: reviews/structured/20261213T120931Z-glycine-arylamidase-pepn-reporter-hydrolysis/review.md
    sha256: 62e0ef34067e3035ce4e7cf89de44d2c017ba0a3f65f103ac81efd1c830ecbf9
    role: context
  - path: reviews/structured/20261213T120931Z-glycine-arylamidase-pepn-reporter-hydrolysis/review.yaml
    sha256: 119589e4418c508a12d140c9ae34c77626482efaca40fbcf84b97dba9ddd78a9
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_glycine_arylamidase_activity_trait.py
    sha256: 311b28942fcbf2e0c57556addec8fa6e173ca8b9ac25177c48eca15cc79322f6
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
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: tests/test_audit_research_groundings.py
    sha256: 274c80f4af95b448f7adaf0d51412b7b56359c6e61b4e0346d37f5f8932d6118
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
  - path: tests/test_protein_structure_provenance.py
    sha256: 17107687e2668a4ae2ee14ce61b5db128a961b154f74960223ab1652339d852f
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
  target_id: traitmech:000170
  path: data/traits/physiology/glycine_arylamidase_activity.yaml
  label: glycine arylamidase activity
  ownership_note: Check which bond PepN cleaves in glycine p-nitroanilide, the molecular
    function attached to the reporter and the distinction between measured and inferred
    products.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000170
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The external term question stays open and its rationale describes the scope
    of the molecular function.
  target_ids:
  - traitmech:000170
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000170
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
  - traitmech:000170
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
  - traitmech:000170
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000170
  command: just validate data/traits/physiology/glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000170
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 448 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000170
  command: uv run --offline pytest -q --tb=short tests/test_audit_research_groundings.py
    tests/test_protein_structure_provenance.py tests/test_curation_event.py tests/test_new_history_record.py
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
  summary: All 2,059 history links passed.
  target_ids:
  - traitmech:000170
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000170
  command: just validate-strict data/traits/physiology/glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 998 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000170
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded writer accepted the valid record. The validator rejected a
    missing reference, an invalid node type, an extra field and a missing edge subject.
  target_ids:
  - traitmech:000170
  command: Validate the candidate and four invalid versions
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 11 excerpts matched the preserved text. The connectivity check found
    one bond lost between carbon 8 and nitrogen 10, and one bond gained between carbon
    8 and the oxygen supplied by net hydrolysis.
  target_ids:
  - traitmech:000170
  command: Compare each evidence field with the archived sources and map the heavy
    atoms between the reporter and products
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only the glycine record changed in the corpus export. The two affected
    grounding rows reflect the change from the parent molecular function to its child.
    The revised evidence and product distinction appear on the page.
  target_ids:
  - traitmech:000170
  command: Compare the corpus export, discussion data, grounding rows and rendered
    record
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
  - traitmech:000170
  command: Check canonical examples against the local taxonomy release
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000170
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 119 inputs matched the local source commit.
  target_ids:
  - traitmech:000170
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
  - traitmech:000170
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The priority rows and both rendered views were unchanged. The glycine graph
    still has seven nodes and six edges.
  target_ids:
  - traitmech:000170
  command: Compare the two prioritization tables and rendered HTML against their sources
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/glycine_arylamidase_activity.yaml
  locator: Definition, canonical examples, protein role and six PepN edges
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The record describes cellular capacity. A recombinant preparation illustrates
    this activity and the native diagnostic panels provide separate phenotype evidence.
  snapshot_sha256: f258078eeb1470d28e747193748067afe383ae767d0228efb02b36914dc3c9fd
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261213T120931Z-glycine-arylamidase-pepn-reporter-hydrolysis/review.yaml
  locator: Earlier PepN graph and evidence limits
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The earlier assessment used the general aminopeptidase term and already
    distinguished the signal from the inferred amino acid coproduct.
  snapshot_sha256: 119589e4418c508a12d140c9ae34c77626482efaca40fbcf84b97dba9ddd78a9
- evidence_id: analysis
  kind: record_content
  reference: research/glycine_arylamidase_activity-bond-research-2026-12-28.md
  locator: Assay interpretation and chemical balance
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The aromatic nitrogen stays on the ring when the glycyl carbonyl loses
    the aromatic amine. The neutral products account for the atoms in one reporter
    and one water molecule.
  snapshot_sha256: 0efa06f8d1621ee163caf7b52608f2dfc5f072fc51bcf7a9f8898a2464d210cc
- evidence_id: manifest
  kind: record_content
  reference: research/glycine_arylamidase_activity-bond-sources-2026-12-28.json
  locator: Source identifiers, retrieval context, protein annotations and graph evidence
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The inventory links each excerpt to preserved material. It distinguishes
    the author-text extraction from the original database records.
  snapshot_sha256: 64540ff02ca66cf5b7f03004040b2a1f4209330a9b497ffbbc6e94fba0fcbc64
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/glycine_arylamidase_activity.html
  locator: Function, protein example, reporter input and product edges
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The displayed function explicitly accommodates arylamides. The glycine
    edge gives the chemical inference and the aromatic product edge explains what
    the optical assay measured.
  snapshot_sha256: 09402737a5ef3b11030f5a7471f7f62809da620bd99697f1dba90f861b36f5fc
- evidence_id: chandu2003web
  kind: primary_source
  reference: https://www.researchgate.net/publication/8970155_PepN_is_the_major_aminopeptidase_in_Escherichia_coli_insights_on_substrate_specificity_and_role_during_sodium-salicylate-induced_stress
  locator: Derived author text. Lines 480–484 identify the enzyme source, 522–525
    the substrate, 548–556 the optical readout, 616–622 and 727–729 the qualitative
    result, 830 and 885 the table heading and glycine row.
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The archived author text names the substrate in Methods and Table 1. The
    Results include glycine among the substrates hydrolysed by purified PepN. The
    Methods describe the readout with free reporter standards.
  snapshot_sha256: 048a7a374afd1198118144ca0ba2c42282411e0016bff9fca2fa4bd17617b373
- evidence_id: PubChem3738367
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/3738367/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  locator: CID, IUPAC name, standard InChI, formula and charge.
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The covalent structure places a single aminoacetyl group on the nitrogen
    of a para-substituted aromatic amine. No peptide chain is required.
  snapshot_sha256: 0b85d2232f52b8f334f8d1fb6ac60c69037b5a2e481cdf9d023b5ecfc785cde3
- evidence_id: P04825
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P04825.json
  locator: Entry 218, sequence 2. Catalytic activity, GO evidence codes and PMID links,
    taxon, proteome and InterPro.
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The reviewed K-12 entry assigns the arylamide-inclusive function to PepN.
    Different publications support the parent and child annotations. The catalytic
    entry covers amides and arylamides.
  snapshot_sha256: 2835dc196836bae24427fa5f2e5c13ed055dfa2712f9e7668c987b4c889cfba9
- evidence_id: IPR012779
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/
  locator: Family accession, type and name.
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The InterPro entry identifies a family of M1 aminopeptidases. The reviewed
    accession belongs to this family.
  snapshot_sha256: 618e8f2177d3ba687e51655ed4743a8312f47ad90ee54604bccbcbbba58eeb6e
- evidence_id: go
  kind: database
  reference: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  locator: Header dated 2026-07-26. The archive URL contains 2026-08-05. Definitions,
    immediate parents and cross-references of the five compared terms.
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: GO:0016285 is a child of GO:0004177. Its text explicitly includes arylamides.
    The term describes the protein function at a broader level than the particular
    reporter.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: chebi
  kind: database
  reference: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo
  locator: Release 254. Names, neutral formulas, charges, SMILES and InChI of the
    selected compounds.
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The glycine and 4-nitroaniline structures match the two products after
    hydrolysis. Aniline and 2-naphthylamine both have different formulas and structures.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: amygdalobacter2023xml
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
  locator: Table 3, five positive values for glycine arylamidase.
  accessed_at: '2026-12-28T06:39:15Z'
  support: context_only
  summary: Table 3 lists five positive panel results. That evidence does not assign
    an enzyme or specify the reporter.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: audit
  kind: validation
  reference: reports/graph_protein_taxon_coverage.tsv
  locator: glycine_arylamidase_pepn_hydrolysis
  accessed_at: '2026-12-28T06:39:15Z'
  support: supports
  summary: The one protein example matches a cited taxon. The audit reports no unmet
    graph requirements.
  snapshot_sha256: be3000f51085f349d30a003fc37d5a83415eb4b9840e1e3407070dc9d5c4e36b
assessments:
- assessment_id: identity
  area: identity
  topic: What does the trait describe?
  outcome: supported
  summary: The definition asks whether a cell can produce activity against a glycyl
    arylamide. An enzyme function alone cannot replace that phenotype. The identifier,
    physiological class, parent and unresolved organism-level match are preserved.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - record
  - previous
  - go
- assessment_id: family
  area: grounding
  topic: Which protein does the assay support?
  outcome: supported
  summary: The authors identify PepN from E. coli carrying pBM15. The family has a
    reviewed K-12 example with matching taxon and proteome. That reference does not
    establish the complete historical sequence. The graph limits substrate specificity
    to the characterized example.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - record
  - IPR012779
  - P04825
  - chandu2003web
  - audit
- assessment_id: term
  area: grounding
  topic: Does alanyl aminopeptidase activity describe the glycine assay?
  outcome: supported
  summary: The name reflects a general preference. Its definition includes arylamides
    and P04825 carries this exact annotation. The paper ranks the arginine reporter
    ahead of the alanine reporter in its own comparison. Neither the term nor this
    ranking implies exclusive specificity.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - go
  - P04825
  - chandu2003web
  - analysis
- assessment_id: bond
  area: graph
  topic: Which part of the molecule is hydrolysed?
  outcome: supported
  summary: The standard InChI connects the glycyl carbonyl directly to a nitrogen
    on the aromatic ring. The two sides therefore represent a single amino acid and
    an aromatic amine. The structure excludes a cleavage between two amino acid residues.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - PubChem3738367
  - chebi
  - analysis
- assessment_id: outputs
  area: graph
  topic: How do the two product claims differ?
  outcome: supported
  summary: The authors measured release of the coloured amine by calibrated absorbance
    at 410 nm. Glycine and net water consumption follow from the structures of the
    identified reactant and product. The neutral balance establishes neither solution
    speciation nor a particular catalytic water.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - chandu2003web
  - PubChem3738367
  - chebi
  - display
- assessment_id: scope
  area: scope
  topic: Can this result identify a diagnostic enzyme or settle the other reporters?
  outcome: supported
  summary: The diagnostic observations document activity in whole cells. The reactions
    observed for the purified E. coli protein cannot assign that protein to the panel
    strains. A Leu-Gly naphthylamide has another cleavable bond. A cystine substrate
    can release the same coloured amine from a different acyl group.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - amygdalobacter2023xml
  - record
  - analysis
  - chebi
- assessment_id: support
  area: evidence
  topic: Do the citations distinguish protein annotation from the reporter experiment?
  outcome: supported
  summary: The study linked to the broader term by UniProt identifies the substrate
    and its hydrolysis. The narrower activity has separate evidence in the accession.
    These references answer different questions. The article extraction supports the
    qualitative reaction only.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - P04825
  - chandu2003web
  - manifest
- assessment_id: sources
  area: provenance
  topic: Which inputs were checked?
  outcome: supported
  summary: All eleven evidence fields matched preserved text. The source inventory
    records the original access context and the older Hall panel result was checked
    in extracted PDF text. The release header identifies the GO version. No fresh
    figure reading or independent sequence verification was performed.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - manifest
  - record
  - analysis
findings: []
actions: []
links:
- research/glycine_arylamidase_activity-bond-sources-2026-12-28.json
- research/glycine_arylamidase_activity-bond-research-2026-12-28.md
- history/records/glycine_arylamidase_activity/2026-12-28T063226Z-codex-d6f5d1.yaml
- research/glycine_arylamidase_activity-causal-sources-2026-12-13.json
- research/glycine_arylamidase_activity-causal-research-2026-12-13.md
- reviews/structured/20261213T120931Z-glycine-arylamidase-pepn-reporter-hydrolysis/review.yaml
limitations:
- This is a self-review of one representative mechanism. No independent scientific
  sign-off is implied.
- The historical protein sequence and exact substrates of diagnostic panels remain
  uncertain. The preserved author text does not support numerical kinetic estimates
  or a fresh reading of figure bars.
- The three studies cited for GO:0016285 were checked as annotation metadata only.
  The conclusion concerns a synthetic reporter. Natural substrates and physiological
  necessity remain outside the evidence.
- The ontology product validator skipped 122 entries without adapters. Two optional
  priority assertions fail in both revisions.
tags:
- microbiology
- arylamidase
- glycine
- pepn
```
