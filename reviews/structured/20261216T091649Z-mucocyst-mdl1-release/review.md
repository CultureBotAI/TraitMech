# Mdl1p, cortical docking and mucocyst discharge in Tetrahymena

- Review: 20261216T091649Z-mucocyst-mdl1-release
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T01:54:18Z
- Finished UTC: 2026-12-16T09:16:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The genetic comparisons implicate Mdl1p in efficient docking and discharge. A smaller cargo pool in the disruption strain limits attribution of the secretion defect to docking alone.

## Scope And Provenance

Complete trait record, four nodes, four edges, organism example, protein reference, all eight excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aac90f6df216dca9e7563005d57a33e327f1af37.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000684 | data/traits/physiology/mucocyst_discharge.yaml | maintained | mucocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000684 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000684 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000684 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000684 | Both rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000684 | The paired check verified 25 native files, one derived text extraction and 16 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000684 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000684 | The live reference check passed for UniProtKB:I7MM25. |
| live-abstract-snippets | passed | False | traitmech:000684 | Five passages matched abstracts. Three were verified in full text. |

## Scientific And Domain Assessments

### Discharge of mucocyst contents

identity: supported. Targets: traitmech:000684.

The historical study reports synchronous release after stimulation. The CTH4 study shows that crystalline material can form in cells with deficient extrusion. The endpoint is external release, which distinguishes this phenotype from the formation of a core or the presence of an organelle.

### Cortical positioning of the organelles

graph: supported. Targets: traitmech:000684.

After disruption of expressed MDL1 copies, most organelles remained cytoplasmic despite the presence of polarized markers and cores. Tagged Mdl1p localized to the tip before docking. The intervention supports a role in docking. The localization result alone cannot do so.

### Bulk release after stimulation

graph: supported. Targets: traitmech:000684.

Disrupted cells had no detectable bulk release in the assay and less mature Grl1p. MN175 retained some release and had two candidate coding variants. The flocculent layer can trap cells, and its volume cannot yield a count of individual fusion events.

### Evidence for the sequence of events

graph: supported. Targets: traitmech:000684.

The authors measured a mean peripheral fraction of 23 percent in each group in Figure 1, with 15 cells per group. The comparison cannot prove equivalent docking. The Figure 4 overlap values instead concern two markers. Figure 4D and the supplementary comparison reuse the same eleven wild-type values. Docking before discharge remains a mechanistic inference. Completed release establishes the trait.

### Which stock and protein the evidence identifies

grounding: supported. Targets: traitmech:000684.

The 346-residue I7MM25 sequence represents the MDL1 locus TTHERM_00658810 in SB210. IPR058332 identifies a domain with broader scope. The species-level example comes from a wild-type control. The CU428-derived disruption background and MN175 have separate genetic histories.

### Source coverage and record history

provenance: supported. Targets: traitmech:000684.

The review checked eight excerpts against the original sources. The manifest covers 9 files, with 7 locally imported with publication pending, 2 awaiting receipt verification. Both ciliate records have separate event histories and share a validated source revision. The author verified the generated pages and search entries against the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pgen.1010194; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9159632/fullTextXML — Results and Figure 1C–E | supports | Peripheral Grl1p signal in cross sections was 23 percent in each group with 15 cells per group. This proxy and its nonsignificant comparison do not establish equivalent docking at ultrastructural resolution. The MN175 secretion proxy fell at least twofold despite higher cargo abundance. Cells trapped in the flocculent layer affect pellet interpretation. |
| source-2 | doi:10.1371/journal.pgen.1010194; https://journals.plos.org/plosgenetics/article/file — Figure 1A–E, page 5 | supports | Cortical structures and peripheral marker signal remain visible in MN175. The bulk flocculent layer is smaller in MN175 despite substantial Grl1p. Cell pellets and extracellular flocculent material are distinct. |
| source-3 | source:pmc:PMC9159632:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9159632/supplementaryFiles — S1 Table, pgen.1010194.s007.docx | supports | CU428 is exo-positive and MN175 exo-negative by the table classification. MN175 retains measurable release in the main article. UC300 is marked exo-positive in this table despite the association of UC300 and the mutant in Figure 2. The last strain cell contains multiple lines. Do not infer finer strain assignments from that composite cell. |
| source-4 | doi:10.1128/ec.00058-15; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Scientific abstract, disruption phenotype | supports | In the CTH4-disrupted Tetrahymena cells, crystalline core assembly can occur with impaired directional expansion and inefficient extrusion. This separates core presence from completion of secretion. The report does not establish complete absence of release. |
| source-5 | doi:10.1016/0309-1651(77)90012-1; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Scientific abstract | supports | The B III designation and the spelling thermophilia belong to this historical report. Synchronous discharge refers to specific late-log cultures and a pharmacological stimulus. Recovery-associated temporal coincidence between precursors and fusion rosettes is not sufficient to establish a mechanistic dependency between them. |
| source-6 | source:uniprot:I7MM25-json; https://rest.uniprot.org/uniprotkb/I7MM25.json — UniProtKB I7MM25, entry 30, sequence 2 | context_only | Unreviewed, predicted, 346 residues. TTHERM_00658810 matches the reported MDL1 locus. The strain is SB210, taxon 312017, proteome UP000009168. GeneID 7833737 and RefSeq XP_001024082.2 are cross-references. |
| source-7 | source:interpro:IPR058332; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR058332/ — InterPro metadata and member_databases | context_only | IPR058332 denotes a domain represented by PF26058. It cannot identify the complete Mdl1 polypeptide, establish a docking function, or imply that all DUF8019 proteins mediate release. |
| source-8 | source:uniprot:taxonomy-312017-json; https://rest.uniprot.org/taxonomy/312017.json — Active taxon and parent | context_only | The active strain record 312017 has species parent 5911. The strain is the protein reference. The species-level literature context is broader. |
| source-9 | source:uniprot:UP000009168-json; https://rest.uniprot.org/proteomes/UP000009168.json — Proteome and assembly | context_only | The SB210 reference proteome is associated with GCA_000189635.1 and NCBITaxon 312017. I7MM25 lists the same proteome and organism. This establishes the reference context for TTHERM_00658810. |

## Limits And Additional Notes

- Loss of expressed MDL1 copies reduced docking and secretion. Mature Grl1p also decreased, which limits attribution of the bulk phenotype to docking alone. The figures separate cargo marker overlap from the fraction of peripheral organelles.
- MN175 retains some release and has two mapped coding candidates. A nonsignificant difference in peripheral marker fraction cannot demonstrate equivalent docking. The predicted substitution has not been isolated as the only cause here.
- The flocculent layer can trap cells. Its volume does not count fusion events. The historical synchronous secretion study and the CTH4 maturation study give complementary context for the endpoint.
- The 346-residue SB210 reference and the experimental stocks serve different purposes. The IPR058332 domain does not identify the whole protein or establish its function. Tagged localization provides additional context for the genetic evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T091649Z-mucocyst-mdl1-release
kind: record
repository: culturebotai/TraitMech
title: Mdl1p, cortical docking and mucocyst discharge in Tetrahymena
started_at: '2026-12-16T01:54:18Z'
finished_at: '2026-12-16T09:16:49Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The genetic comparisons implicate Mdl1p in efficient docking and discharge.
  A smaller cargo pool in the disruption strain limits attribution of the secretion
  defect to docking alone.
source:
  git_revision: aac90f6df216dca9e7563005d57a33e327f1af37
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
    sha256: cc0bd749e443fa52b2b45ea021d75d7ffb92c35f33e3276395c778bd372e1c36
    role: context
  - path: app/dashboard/priority.json
    sha256: 839c048dab29456a5cef3d381316c72aa8e1b616676157faebaf0e372d517990
    role: context
  - path: app/discussions/data.js
    sha256: 0d38bec41fa7737a311de9a9edc5c29f0da4b0c8f42f99714ec3ea21edf7f71e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 01fa93d47af8678cb058c0b4e4218978b7efc8c487bd2ce4c8ca29aa36038bd4
    role: target
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 07e3269ebc5e33b0ad6fd4d459d0c6796d1f6ade3d6e6bc8b560cb50daffdb7b
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/mucocyst_discharge/2026-10-08T172018Z-codex-b36772.yaml
    sha256: f979e2ff457a3c413a619451c591eb2a84edfc7ccf84070981159ebf2b5fc434
    role: context
  - path: history/records/mucocyst_discharge/2026-12-16T075810Z-codex-279f3e.yaml
    sha256: 2b4f3a5dc2a9cdc74918a161fee48a2a90b5fd0363f20b381fee2fa85e84c22e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 46aa0bd0a65d0fc949b6f4923c3438f7ac72efc77654d0a82cd3c581497906f6
    role: context
  - path: pages/category/physiology.html
    sha256: c893774274b50e3edd1c712b8e1390c27b0dd79df0c0a1fe99c11129800ed9d0
    role: context
  - path: pages/data/traits.json
    sha256: 9d37d24db8c8768b53337dfe719f53a9e872ae20d6366a1faa3f0659988f2ad5
    role: context
  - path: pages/traits/physiology/mucocyst_discharge.html
    sha256: 49e419dd62d085c9c9b69f50e0c81fb944b3dbeba90a01b00cb64efaa173f1e9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1de8f82c858b5407b54f0e717fac0843b5afc42687f092d651dd7224e3aac968
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2ff03ad4ce5567b6eb11aaa645928113366d353a6f8762258c7f0fa5fb594bf5
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0728b2a905a4ad1fd5a2cd132ac075b59d96a3d81e23ae8796ddafcdf35071ae
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6fde396c7e1ce32964ec305a548d10d8ee6d3053510b1cd12a0e40373291df4f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0101694bbae7b278fa53eaacf5b2ccfd4f3423ec40fb72c13da686980492eb13
    role: context
  - path: research/exocytosis-causal-sources-2026-12-15.json
    sha256: 0ce1f821c34c1fd88c652cfb528ef282e2afd06f70962263791e617d5161341e
    role: context
  - path: research/mucocyst_discharge-causal-research-2026-12-15.md
    sha256: b20f2e5372e2216b9017d325fa8929a57d5b0304489780de42b12f34bc4be690
    role: context
  - path: research/mucocyst_discharge-causal-sources-2026-12-15.json
    sha256: 9c35fab3e92e83e4e2efbdc985b154a138539808eb5e937287b5d4f5e651e9dd
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_mucocyst_discharge_trait.py
    sha256: ffb421f69590013c6626a04424c53f6c144c4236de91d93f111ce0c8513c0791
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/mucocyst_discharge.yaml
  target_id: traitmech:000684
  label: mucocyst discharge
  ownership_note: Assess microbial mucocyst release. Distinguish organelle biogenesis,
    docking, fusion, and cargo release in the cited system.
scope:
  description: Complete trait record, four nodes, four edges, organism example, protein
    reference, all eight excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000684
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The two older comparisons use abstracts. The original MDL1 article, images
      and selected supplementary data provide the mechanistic evidence. The assay
      cannot assign an elementary fusion reaction to Mdl1p.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000684
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000684
  command: uv run --offline python .temp/causal-20261210/inspect_paired_final_v1.py
    extrusomes v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000684
  command: uv run --offline python .temp/causal-20261210/verify_extrusomes_products_v1.py
    extrusomes v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 25 native files, one derived text extraction
    and 16 excerpt occurrences across the two records.
  target_ids:
  - traitmech:000684
  command: uv run --offline python .temp/causal-20261210/verify_extrusome_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000684
  command: uv run --offline python .temp/causal-20261210/check_paired_mechanisms_v1.py
    extrusomes check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:I7MM25.
  target_ids:
  - traitmech:000684
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/mucocyst-canary --out .temp/causal-20261210/mucocyst-canary-uniprot.tsv
    --accession I7MM25
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: live-abstract-snippets
  status: passed
  required: false
  summary: Five passages matched abstracts. Three were verified in full text.
  target_ids:
  - traitmech:000684
  command: just verify-snippets --record .temp/causal-20261210/mucocyst-record-draft-v2.yaml
    --out .temp/causal-20261210/mucocyst-live-snippets.tsv --delay 3
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1010194
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9159632/fullTextXML
    — Results and Figure 1C–E
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: Peripheral Grl1p signal in cross sections was 23 percent in each group
    with 15 cells per group. This proxy and its nonsignificant comparison do not establish
    equivalent docking at ultrastructural resolution. The MN175 secretion proxy fell
    at least twofold despite higher cargo abundance. Cells trapped in the flocculent
    layer affect pellet interpretation.
  snapshot_sha256: 1ad3d7b31aaa3ecf8db541f5b0a1a1a889a0ecb3a66ffcbc68850185ffc6963b
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1010194
  locator: https://journals.plos.org/plosgenetics/article/file — Figure 1A–E, page
    5
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: Cortical structures and peripheral marker signal remain visible in MN175.
    The bulk flocculent layer is smaller in MN175 despite substantial Grl1p. Cell
    pellets and extracellular flocculent material are distinct.
  snapshot_sha256: 767fcab3c8643e5479f64c0d16c97079573dca0f43b141323ad654acc668d440
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC9159632:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9159632/supplementaryFiles
    — S1 Table, pgen.1010194.s007.docx
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: CU428 is exo-positive and MN175 exo-negative by the table classification.
    MN175 retains measurable release in the main article. UC300 is marked exo-positive
    in this table despite the association of UC300 and the mutant in Figure 2. The
    last strain cell contains multiple lines. Do not infer finer strain assignments
    from that composite cell.
  snapshot_sha256: 64d0943dee68b6ffaf0ddc695d92b46e08f134befc85ac60b78e15de24131977
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/ec.00058-15
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Scientific
    abstract, disruption phenotype
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: In the CTH4-disrupted Tetrahymena cells, crystalline core assembly can
    occur with impaired directional expansion and inefficient extrusion. This separates
    core presence from completion of secretion. The report does not establish complete
    absence of release.
  snapshot_sha256: 47574e8a4cc0bf6a1d8a33b46bfb888d08e5e91ba45a0763c5a865c19a7c1ff7
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1016/0309-1651(77)90012-1
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Scientific
    abstract
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: The B III designation and the spelling thermophilia belong to this historical
    report. Synchronous discharge refers to specific late-log cultures and a pharmacological
    stimulus. Recovery-associated temporal coincidence between precursors and fusion
    rosettes is not sufficient to establish a mechanistic dependency between them.
  snapshot_sha256: ba9357eb501d76ae5ac5ed9b2f8221a427e9f9af4293bb3ee38916a375d7e844
- evidence_id: source-6
  kind: database
  reference: source:uniprot:I7MM25-json
  locator: https://rest.uniprot.org/uniprotkb/I7MM25.json — UniProtKB I7MM25, entry
    30, sequence 2
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: Unreviewed, predicted, 346 residues. TTHERM_00658810 matches the reported
    MDL1 locus. The strain is SB210, taxon 312017, proteome UP000009168. GeneID 7833737
    and RefSeq XP_001024082.2 are cross-references.
  snapshot_sha256: 0254e50524289a683c8fd5164c966c4dbb424ab49b311f190aab12f5fbc2b06a
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR058332
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR058332/ — InterPro
    metadata and member_databases
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: IPR058332 denotes a domain represented by PF26058. It cannot identify the
    complete Mdl1 polypeptide, establish a docking function, or imply that all DUF8019
    proteins mediate release.
  snapshot_sha256: d362edf256587e329f3f0eb4166320cc2c901c6ac20a95ca49fa53001d937823
- evidence_id: source-8
  kind: database
  reference: source:uniprot:taxonomy-312017-json
  locator: https://rest.uniprot.org/taxonomy/312017.json — Active taxon and parent
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The active strain record 312017 has species parent 5911. The strain is
    the protein reference. The species-level literature context is broader.
  snapshot_sha256: a2f293e71f0d4afa7a76946749df9bdf4e04c04350a079d1c383a3f5d59a5e54
- evidence_id: source-9
  kind: database
  reference: source:uniprot:UP000009168-json
  locator: https://rest.uniprot.org/proteomes/UP000009168.json — Proteome and assembly
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The SB210 reference proteome is associated with GCA_000189635.1 and NCBITaxon
    312017. I7MM25 lists the same proteome and organism. This establishes the reference
    context for TTHERM_00658810.
  snapshot_sha256: 0ee1337d0a0708f2556a958e1494e667304f8abbf3342cd9718d079fdf04ddd2
assessments:
- assessment_id: endpoint
  area: identity
  topic: Discharge of mucocyst contents
  outcome: supported
  summary: The historical study reports synchronous release after stimulation. The
    CTH4 study shows that crystalline material can form in cells with deficient extrusion.
    The endpoint is external release, which distinguishes this phenotype from the
    formation of a core or the presence of an organelle.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - source-5
  - source-4
  - source-1
- assessment_id: docking
  area: graph
  topic: Cortical positioning of the organelles
  outcome: supported
  summary: After disruption of expressed MDL1 copies, most organelles remained cytoplasmic
    despite the presence of polarized markers and cores. Tagged Mdl1p localized to
    the tip before docking. The intervention supports a role in docking. The localization
    result alone cannot do so.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - source-1
  - source-2
- assessment_id: secretion
  area: graph
  topic: Bulk release after stimulation
  outcome: supported
  summary: Disrupted cells had no detectable bulk release in the assay and less mature
    Grl1p. MN175 retained some release and had two candidate coding variants. The
    flocculent layer can trap cells, and its volume cannot yield a count of individual
    fusion events.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: order
  area: graph
  topic: Evidence for the sequence of events
  outcome: supported
  summary: The authors measured a mean peripheral fraction of 23 percent in each group
    in Figure 1, with 15 cells per group. The comparison cannot prove equivalent docking.
    The Figure 4 overlap values instead concern two markers. Figure 4D and the supplementary
    comparison reuse the same eleven wild-type values. Docking before discharge remains
    a mechanistic inference. Completed release establishes the trait.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-5
- assessment_id: reference
  area: grounding
  topic: Which stock and protein the evidence identifies
  outcome: supported
  summary: The 346-residue I7MM25 sequence represents the MDL1 locus TTHERM_00658810
    in SB210. IPR058332 identifies a domain with broader scope. The species-level
    example comes from a wild-type control. The CU428-derived disruption background
    and MN175 have separate genetic histories.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - source-9
  - source-1
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: The review checked eight excerpts against the original sources. The manifest
    covers 9 files, with 7 locally imported with publication pending, 2 awaiting receipt
    verification. Both ciliate records have separate event histories and share a validated
    source revision. The author verified the generated pages and search entries against
    the written records.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
findings: []
actions: []
links:
- research/mucocyst_discharge-causal-sources-2026-12-15.json
- research/mucocyst_discharge-causal-research-2026-12-15.md
- history/records/mucocyst_discharge/2026-12-16T075810Z-codex-279f3e.yaml
limitations:
- Loss of expressed MDL1 copies reduced docking and secretion. Mature Grl1p also decreased,
  which limits attribution of the bulk phenotype to docking alone. The figures separate
  cargo marker overlap from the fraction of peripheral organelles.
- MN175 retains some release and has two mapped coding candidates. A nonsignificant
  difference in peripheral marker fraction cannot demonstrate equivalent docking.
  The predicted substitution has not been isolated as the only cause here.
- The flocculent layer can trap cells. Its volume does not count fusion events. The
  historical synchronous secretion study and the CTH4 maturation study give complementary
  context for the endpoint.
- The 346-residue SB210 reference and the experimental stocks serve different purposes.
  The IPR058332 domain does not identify the whole protein or establish its function.
  Tagged localization provides additional context for the genetic evidence.
tags:
- microbiology
- exocytosis
- tetrahymena
- primary-evidence
```
