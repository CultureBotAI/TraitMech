# Fungal Hartig-net development: conditional MiSSP7 mechanism

- Review: 20261214T222528Z-fungal-hartig-net-missp7
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T21:03:55Z
- Finished UTC: 2026-12-14T22:25:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a fungal MiSSP7 contribution to host JAZ repression and Hartig-net development, preserving distinct assay systems and reference-strain boundaries.

## Scope And Provenance

Whole record, five nodes, five edges, one qualified genomic reference example, unchanged historical evidence and canonical example, discussions, history and derived products.

Selection: One whole fungal morphological phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 23fe0a07b5c5c5b31330a7329da4406ee753c81b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000667 | data/traits/morphology/fungal_hartig_net_formation.yaml | maintained | fungal Hartig net formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000667 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000667 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000667 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000667 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000667 | Five selected objects, actual library receipts and six bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000667 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000667 | One unreviewed fungal locus reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Intercellular network morphology remains separate from symbiotic function

identity: supported. Targets: traitmech:000667.

The identifier, definition, parent, PROPOSED status and qualified S238N canonical example are unchanged. The graph is a representative Laccaria mechanism, not a universal account of all fungal Hartig nets or a transfer of H82 identity to the phenotyped culture. Historical arbutoid and morphology distinctions remain intact.

### MiSSP7 promotes retention of the host JAZ repressor; edge 0

graph: supported. Targets: traitmech:000667.

Plett (2014) reports preserved PtJAZ6-GFP fluorescence and immunoblot signal in transient N. benthamiana leaves exposed to MeJA. Yeast, E. coli relocalization and poplar-protoplast assays support association. Daguerre (2020) Figure 4/S4b and the selected raw filter support weakened COI1-JAZ6 reporter interaction, not its complete abolition. These experiments do not measure native poplar-root half-life or directly establish the entire pathway in one root.

### Host JAZ repression and jasmonate restriction of development; edges 1-2

graph: supported. Targets: traitmech:000667.

The 2014 main Results reports reduced JA-marker expression after PtJAZ6 overexpression. Root MeJA intervention, genetic bypass and pharmacological bypass connect the host response to morphology. The graph does not identify individual marker transcripts as causal effectors, assume SHAM/aspirin specificity, or import proposed cell-wall reactions. MiSSP7 and colonization affect overlapping subsets of markers measured on different platforms. Full original SI controls remain unavailable and are not claimed as independently verified.

### Conditional fungal contribution and phenotype realization; edges 3-4

graph: supported. Targets: traitmech:000667.

The 2014 caption defines the endpoint as intercellular hyphal penetration between epidermal root cells. Synthetic MiSSP7 rescues development under inhibitory MeJA, while host JAZ6 overexpression or inhibitors can bypass fungal MiSSP7 RNAi. The source notation delta-missp7 is not treated as a verified deletion. These findings support contribution and morphological realization, without universal necessity, complete wild-type equivalence, network absence or nutrient-transfer inference.

### Exact locus reference without culture or construct equivalence

grounding: supported. Targets: traitmech:000667.

Native UniProt B0DD66 identifies MISSP7.2/LACBIDRAFT_298595, 68 residues, entry 25/sequence 1, taxon 486041 and proteome UP000001194. The 2020 primary Methods and original Table S2 explicitly identify 298595; the distinct MISSP7.7 entry is excluded. The forward primer begins the precursor while Methods describes signal-peptide deletion, so complete construct equality is not asserted. H82 is a qualified genomic reference, not the S238N phenotype culture. The host JAZ locus is source-defined; an empty bounded keyword query does not justify a substitute accession or database-absence claim.

### Whole-protein identities and experimental model limits

grounding: supported. Targets: traitmech:000667.

MiSSP7 and the JAZ repressor retain reviewed labels; generic binding/secretion activities and TIFY domains do not exactly identify these whole proteins. The host response is the measured marker process, and hyphal development is a morphology process. Figure 6 of the 2020 paper is a proposed signaling model, not direct root promoter occupancy or proven dimerization-mediated stabilization. Source numbering, domain-deletion confounds and selected reporter differences are preserved without false specificity.

### Original representations, bounded inspections and exact-source checks

provenance: supported. Targets: traitmech:000667.

Five selected objects include four native files and one official publisher web-tool extraction. The zero-result host query is search context, not causal evidence. Six literal occurrences contain 22 words from 2014 and 6 from 2020; three historical root excerpts are unchanged. Current publication states are {'pending': 4, 'shared': 1}; pending is not shared. Guarded writing, append-only history, maintained regeneration, product verification, focused live UniProt audit and full QC at the exact source commit passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:pnas:pnas1322671111-official-web-main; https://www.pnas.org/doi/10.1073/pnas.1322671111 | supports | Official PNAS tool-extracted main scientific text from Significance through Materials and Methods, all four main captions and data-deposition text read. This is a derived web-tool representation; original PDF/HTML bytes, main figure pixels, full SI methods and supplements have not yet been inspected. References are leads only. Original XML failed twice with HTTP500; direct publisher HTML returned403 and the web PDF link returned an HTML shell. The publisher main text remained readable through the web tool. No exhaustive notice or literature clearance. |
| source-2 | doi:10.1038/s41598-020-76832-6; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7683724/fullTextXML | supports | Read native identity, CC BY4.0 permissions, abstract, all numbered body paragraphs0-39 and all six main-figure captions. The first combined read truncated part of paragraph10; paragraphs9-11 were reread in full. Figure pixels, supplementary original files, raw data, construct sequences and independent replication remain uninspected at this canary. |
| source-3 | source:pmc:PMC7683724:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7683724/supplementaryFiles | supports | All six native main JPEGs visually inspected. Supplement PDF text through legends and selected raw-filter annotations read; rendered original pages3,5,6,7,16,18 viewed (S1,S3,S4,S5 and filters for main Figures4b/5). Both original XLSX workbooks were parsed as Office XML; all nonempty rows of TablesS1/S2 read, including source identifiers, expression columns and primers. The first combined text read truncated raw-blot annotations; no claim of complete supplement or image-forensics review. Full experimental construct sequences were not independently recovered. |
| source-4 | source:uniprot:MiSSP7-Laccaria-bicolor-candidates-json; https://rest.uniprot.org/uniprotkb/search | context_only | Read both complete native UniProt JSON entries, including genes, organism, sequences, versions, predicted signal/chain features, references and database cross-references. Accepted only as candidate/reference context; experimental culture/construct equivalence remains open. |
| source-5 | source:uniprot:Potri003G068900-JAZ6-candidates-json; https://rest.uniprot.org/uniprotkb/search | context_only | Read complete109-byte native UniProt JSON response for the exact locus query. It returned no entries and suggested a different locus; no absence-of-protein or absence-of-UniProt-entry conclusion follows. |

## Limits And Additional Notes

- Representative Laccaria bicolor effector mechanism, not a universal mechanism of every Hartig net. Plett (2014) studies S238N and MiSSP7 RNAi lines CL03/Cl19, not a verified gene deletion. The root morphology assay uses Populus tremula x P. alba 717-1B4 at two weeks; cloning uses P. trichocarpa roots. Protein stabilization was measured with PtJAZ6-GFP in transient Nicotiana benthamiana leaves, whereas JA-marker expression and functional bypass were assessed in poplar roots. Thus the graph integrates distinct experiments and does not claim direct measurement of the whole chain in one colonized root. PtJAZ6 overexpression and pharmacological inhibition can bypass MiSSP7 knockdown under tested conditions; neither universal necessity nor complete wild-type equivalence follows. SHAM/aspirin are not assumed JA-specific. The 2014 official publisher main text and captions were readable as a preserved web-tool extraction; original figure pixels and full SI methods remained inaccessible after documented attempts. No precise morphology effect size, complete network absence, off-target clearance or independent biological replicate count is asserted. Daguerre (2020) native XML, all main figures, gene/primer tables and selected supplementary figures supply locus and interaction context, not an independent Hartig-net phenotype replication. The cited locus 298595 matches the B0DD66 reference in S238N-H82; H82 is not substituted for S238N, and full experimental construct/stock sequence identity remains unverified. JAZ dimerization-to-stability mediation, exact cell-wall chemistry, nutrient flux and host benefit are not represented as established downstream steps.
- One fungal locus is represented by its explicitly cited H82 genomic reference. The host JAZ protein has a source-defined locus but no verified UniProt example; the empty keyword query is not an exhaustive database absence finding. No exact experimental-stock or mature-construct sequence identity is asserted.
- The 2020 native full text, six main figures, two gene/primer workbooks and selected supplemental images were inspected. Supplemental pages 3,5,6,7,16,18 were viewed; this is not complete raw-image or laboratory-data review. Its mechanistic model is not a second Hartig-net phenotype experiment.
- The 2014 evidence is preserved official publisher tool text and captions, not original figure pixels or full SI. Source-access failures and budget-blocked CBORG access remain explicit. Qualitative intervention findings are retained without inferred replicate counts, precise effect sizes, pharmacological specificity or statistical equivalence.
- The three historical root excerpts, definition, hierarchy, canonical example and PROPOSED status are unchanged. Their earlier source-review scopes are retained without a new full-source audit.
- Library publication is reported from actual receipts. Durable local import with pending publication is not reported as shared. This is author self-review, not independent sign-off or exhaustive literature clearance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T222528Z-fungal-hartig-net-missp7
kind: record
repository: culturebotai/TraitMech
title: 'Fungal Hartig-net development: conditional MiSSP7 mechanism'
started_at: '2026-12-14T21:03:55Z'
finished_at: '2026-12-14T22:25:28Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess a fungal MiSSP7 contribution to host JAZ repression and Hartig-net
  development, preserving distinct assay systems and reference-strain boundaries.
source:
  git_revision: 23fe0a07b5c5c5b31330a7329da4406ee753c81b
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
    sha256: a0b16232445cd68dc6d74de884d9a29420ce9ed15388d40dd864607f1a33fbb8
    role: context
  - path: app/dashboard/priority.json
    sha256: 0d1cad6e15d9d0b1864e2030ab3ca86cf2adc1db4a57a974db37806660a79a3c
    role: context
  - path: app/discussions/data.js
    sha256: 6bb0f8aedc62998cae7b67068c59b4503cdda34f4e91ecf70432f0193230f02b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/fungal_hartig_net_formation.yaml
    sha256: 58e3b29312bba2fd79b3e0f67deff5a18b9defbc3c5a2965427e77bb7bc30141
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/fungal_hartig_net_formation/2026-12-14T220747Z-codex-ed347e.yaml
    sha256: dc77b115945784658b02d041a834379ed1ecb9ab0fc70f9b24fe7851f01d4bf5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: e8becf7910811fda3c040d05f8cb3cb06d0ba0dcb4229e20eb0a735d0980784a
    role: context
  - path: pages/category/morphology.html
    sha256: fe613cd456ef475af07d46dbfdb07d1994ab0afedb2017e70c62a28ff326df3b
    role: context
  - path: pages/data/traits.json
    sha256: c0e0bc2277d17ce6449733a3d1036049e112bd932ea9071561e466c986f8dbc7
    role: context
  - path: pages/traits/morphology/fungal_hartig_net_formation.html
    sha256: 1a47758dc153175065121ee835089ebea63e4343735515d551012dc2e015e03f
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bcaf8b6ad60bc2215c377d4be6e0551423b1b20640a3b41d790df711ce004bc4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8165965cc1c4799b16eb77d535b9b607f4f0a913fbef3fc24cfbcd48783df41e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: cd41e137626155f3f4473f3c4046abbcad67e51679ab0ca9d4460cf8414fc946
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6b78a95c8ea8733bad8396cba312e8ca7c145388b02c98f295bd3622c890de46
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 5a7262daa2f8f8eff64df68b1a8df2c22ff6ef2248a17f67bd270d4d7f21792d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 71ffb5b4fe9c009be6afe202866a1166de2a02721f41d24fc1fb82a22da05ab5
    role: context
  - path: research/fungal_hartig_net_formation-causal-research-2026-12-14.md
    sha256: 05d058d0f9d4e1d60cfe55c79e55349573b14fa1d4e6df0b3cbbd3e24d5b3aac
    role: context
  - path: research/fungal_hartig_net_formation-causal-sources-2026-12-14.json
    sha256: a60898fe6ba43c92225f4c10ba51ca2c7216f2b45c53192dfb9263c6a89bac22
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
- target_id: traitmech:000667
  path: data/traits/morphology/fungal_hartig_net_formation.yaml
  label: fungal Hartig net formation
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes, five edges, one qualified genomic reference
    example, unchanged historical evidence and canonical example, discussions, history
    and derived products.
  selection: One whole fungal morphological phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000667
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Inaccessible 2014 source components
    reason: Official publisher tool text and all main captions were inspected. Original
      figure pixels and full SI remained inaccessible. Exact effect sizes, complete
      replicate definitions and uninspected growth controls are not asserted.
  - target: 2020 supplemental scope
    reason: All main figures and two original workbooks were inspected. Supplemental
      images were limited to pages 3, 5, 6, 7, 16, 18; no complete raw-data or image-forensics
      audit.
  - target: Sequence and causal extrapolation
    reason: The H82 locus reference is distinct from the S238N phenotyping culture.
      No complete construct identity, native-root turnover rate, dimerization-to-stability
      mediation, cell-wall chemistry, nutrient flux or host benefit is asserted.
  - target: Historical evidence and exhaustive surveillance
    reason: Three historical excerpts and the canonical example retain prior recorded
      source scopes. Bounded searches and CBORG budget failures do not establish exhaustive
      literature, identifier or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000667
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000667
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000667
  command: uv run --offline python .temp/causal-20261210/inspect_hartig_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000667
  command: uv run --offline python .temp/causal-20261210/verify_hartig_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Five selected objects, actual library receipts and six bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000667
  command: uv run --offline python .temp/causal-20261210/verify_hartig_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000667
  command: uv run --offline python .temp/causal-20261210/check_hartig_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One unreviewed fungal locus reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000667
  command: uv run --offline python .temp/causal-20261210/run_hartig_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:pnas:pnas1322671111-official-web-main
  locator: https://www.pnas.org/doi/10.1073/pnas.1322671111
  accessed_at: '2026-12-14T22:06:24.639082Z'
  support: supports
  summary: Official PNAS tool-extracted main scientific text from Significance through
    Materials and Methods, all four main captions and data-deposition text read. This
    is a derived web-tool representation; original PDF/HTML bytes, main figure pixels,
    full SI methods and supplements have not yet been inspected. References are leads
    only. Original XML failed twice with HTTP500; direct publisher HTML returned403
    and the web PDF link returned an HTML shell. The publisher main text remained
    readable through the web tool. No exhaustive notice or literature clearance.
  snapshot_sha256: 821af005aacfc231df206176d19b678144b2bea85f6d42082677f4c49cad7212
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41598-020-76832-6
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7683724/fullTextXML
  accessed_at: '2026-12-14T22:06:24.642424Z'
  support: supports
  summary: Read native identity, CC BY4.0 permissions, abstract, all numbered body
    paragraphs0-39 and all six main-figure captions. The first combined read truncated
    part of paragraph10; paragraphs9-11 were reread in full. Figure pixels, supplementary
    original files, raw data, construct sequences and independent replication remain
    uninspected at this canary.
  snapshot_sha256: a373b301e27816ae010940f08a1902de5e7fde5575b82a4fe7b9fda788ec28dd
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC7683724:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7683724/supplementaryFiles
  accessed_at: '2026-12-14T22:06:24.855966Z'
  support: supports
  summary: All six native main JPEGs visually inspected. Supplement PDF text through
    legends and selected raw-filter annotations read; rendered original pages3,5,6,7,16,18
    viewed (S1,S3,S4,S5 and filters for main Figures4b/5). Both original XLSX workbooks
    were parsed as Office XML; all nonempty rows of TablesS1/S2 read, including source
    identifiers, expression columns and primers. The first combined text read truncated
    raw-blot annotations; no claim of complete supplement or image-forensics review.
    Full experimental construct sequences were not independently recovered.
  snapshot_sha256: 9c2877d4ca77422a0f297674a25505914990bc0fe194578ed3c03ff427ab1c3f
- evidence_id: source-4
  kind: database
  reference: source:uniprot:MiSSP7-Laccaria-bicolor-candidates-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-14T22:06:24.857451Z'
  support: context_only
  summary: Read both complete native UniProt JSON entries, including genes, organism,
    sequences, versions, predicted signal/chain features, references and database
    cross-references. Accepted only as candidate/reference context; experimental culture/construct
    equivalence remains open.
  snapshot_sha256: f5623c8f8d487efa25313079dbd507883d02753851bf498ad6d60d2dfdad2754
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Potri003G068900-JAZ6-candidates-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-14T22:06:24.858590Z'
  support: context_only
  summary: Read complete109-byte native UniProt JSON response for the exact locus
    query. It returned no entries and suggested a different locus; no absence-of-protein
    or absence-of-UniProt-entry conclusion follows.
  snapshot_sha256: 5fda12bfd31d7aba8e5f3a62e911d9400efeb42bf6fcb5f19abba9283fcb79c7
assessments:
- assessment_id: identity
  area: identity
  topic: Intercellular network morphology remains separate from symbiotic function
  outcome: supported
  summary: The identifier, definition, parent, PROPOSED status and qualified S238N
    canonical example are unchanged. The graph is a representative Laccaria mechanism,
    not a universal account of all fungal Hartig nets or a transfer of H82 identity
    to the phenotyped culture. Historical arbutoid and morphology distinctions remain
    intact.
  target_ids:
  - traitmech:000667
  evidence_ids:
  - source-1
- assessment_id: effector-stability
  area: graph
  topic: MiSSP7 promotes retention of the host JAZ repressor; edge 0
  outcome: supported
  summary: Plett (2014) reports preserved PtJAZ6-GFP fluorescence and immunoblot signal
    in transient N. benthamiana leaves exposed to MeJA. Yeast, E. coli relocalization
    and poplar-protoplast assays support association. Daguerre (2020) Figure 4/S4b
    and the selected raw filter support weakened COI1-JAZ6 reporter interaction, not
    its complete abolition. These experiments do not measure native poplar-root half-life
    or directly establish the entire pathway in one root.
  target_ids:
  - traitmech:000667
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: host-response
  area: graph
  topic: Host JAZ repression and jasmonate restriction of development; edges 1-2
  outcome: supported
  summary: The 2014 main Results reports reduced JA-marker expression after PtJAZ6
    overexpression. Root MeJA intervention, genetic bypass and pharmacological bypass
    connect the host response to morphology. The graph does not identify individual
    marker transcripts as causal effectors, assume SHAM/aspirin specificity, or import
    proposed cell-wall reactions. MiSSP7 and colonization affect overlapping subsets
    of markers measured on different platforms. Full original SI controls remain unavailable
    and are not claimed as independently verified.
  target_ids:
  - traitmech:000667
  evidence_ids:
  - source-1
- assessment_id: morphology
  area: graph
  topic: Conditional fungal contribution and phenotype realization; edges 3-4
  outcome: supported
  summary: The 2014 caption defines the endpoint as intercellular hyphal penetration
    between epidermal root cells. Synthetic MiSSP7 rescues development under inhibitory
    MeJA, while host JAZ6 overexpression or inhibitors can bypass fungal MiSSP7 RNAi.
    The source notation delta-missp7 is not treated as a verified deletion. These
    findings support contribution and morphological realization, without universal
    necessity, complete wild-type equivalence, network absence or nutrient-transfer
    inference.
  target_ids:
  - traitmech:000667
  evidence_ids:
  - source-1
- assessment_id: reference-identity
  area: grounding
  topic: Exact locus reference without culture or construct equivalence
  outcome: supported
  summary: Native UniProt B0DD66 identifies MISSP7.2/LACBIDRAFT_298595, 68 residues,
    entry 25/sequence 1, taxon 486041 and proteome UP000001194. The 2020 primary Methods
    and original Table S2 explicitly identify 298595; the distinct MISSP7.7 entry
    is excluded. The forward primer begins the precursor while Methods describes signal-peptide
    deletion, so complete construct equality is not asserted. H82 is a qualified genomic
    reference, not the S238N phenotype culture. The host JAZ locus is source-defined;
    an empty bounded keyword query does not justify a substitute accession or database-absence
    claim.
  target_ids:
  - traitmech:000667
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-5
- assessment_id: semantic-boundaries
  area: grounding
  topic: Whole-protein identities and experimental model limits
  outcome: supported
  summary: MiSSP7 and the JAZ repressor retain reviewed labels; generic binding/secretion
    activities and TIFY domains do not exactly identify these whole proteins. The
    host response is the measured marker process, and hyphal development is a morphology
    process. Figure 6 of the 2020 paper is a proposed signaling model, not direct
    root promoter occupancy or proven dimerization-mediated stabilization. Source
    numbering, domain-deletion confounds and selected reporter differences are preserved
    without false specificity.
  target_ids:
  - traitmech:000667
  evidence_ids:
  - source-2
  - source-3
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Original representations, bounded inspections and exact-source checks
  outcome: supported
  summary: 'Five selected objects include four native files and one official publisher
    web-tool extraction. The zero-result host query is search context, not causal
    evidence. Six literal occurrences contain 22 words from 2014 and 6 from 2020;
    three historical root excerpts are unchanged. Current publication states are {''pending'':
    4, ''shared'': 1}; pending is not shared. Guarded writing, append-only history,
    maintained regeneration, product verification, focused live UniProt audit and
    full QC at the exact source commit passed. This is author self-review.'
  target_ids:
  - traitmech:000667
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
findings: []
actions: []
links:
- research/fungal_hartig_net_formation-causal-sources-2026-12-14.json
- research/fungal_hartig_net_formation-causal-research-2026-12-14.md
- history/records/fungal_hartig_net_formation/2026-12-14T220747Z-codex-ed347e.yaml
limitations:
- Representative Laccaria bicolor effector mechanism, not a universal mechanism of
  every Hartig net. Plett (2014) studies S238N and MiSSP7 RNAi lines CL03/Cl19, not
  a verified gene deletion. The root morphology assay uses Populus tremula x P. alba
  717-1B4 at two weeks; cloning uses P. trichocarpa roots. Protein stabilization was
  measured with PtJAZ6-GFP in transient Nicotiana benthamiana leaves, whereas JA-marker
  expression and functional bypass were assessed in poplar roots. Thus the graph integrates
  distinct experiments and does not claim direct measurement of the whole chain in
  one colonized root. PtJAZ6 overexpression and pharmacological inhibition can bypass
  MiSSP7 knockdown under tested conditions; neither universal necessity nor complete
  wild-type equivalence follows. SHAM/aspirin are not assumed JA-specific. The 2014
  official publisher main text and captions were readable as a preserved web-tool
  extraction; original figure pixels and full SI methods remained inaccessible after
  documented attempts. No precise morphology effect size, complete network absence,
  off-target clearance or independent biological replicate count is asserted. Daguerre
  (2020) native XML, all main figures, gene/primer tables and selected supplementary
  figures supply locus and interaction context, not an independent Hartig-net phenotype
  replication. The cited locus 298595 matches the B0DD66 reference in S238N-H82; H82
  is not substituted for S238N, and full experimental construct/stock sequence identity
  remains unverified. JAZ dimerization-to-stability mediation, exact cell-wall chemistry,
  nutrient flux and host benefit are not represented as established downstream steps.
- One fungal locus is represented by its explicitly cited H82 genomic reference. The
  host JAZ protein has a source-defined locus but no verified UniProt example; the
  empty keyword query is not an exhaustive database absence finding. No exact experimental-stock
  or mature-construct sequence identity is asserted.
- The 2020 native full text, six main figures, two gene/primer workbooks and selected
  supplemental images were inspected. Supplemental pages 3,5,6,7,16,18 were viewed;
  this is not complete raw-image or laboratory-data review. Its mechanistic model
  is not a second Hartig-net phenotype experiment.
- The 2014 evidence is preserved official publisher tool text and captions, not original
  figure pixels or full SI. Source-access failures and budget-blocked CBORG access
  remain explicit. Qualitative intervention findings are retained without inferred
  replicate counts, precise effect sizes, pharmacological specificity or statistical
  equivalence.
- The three historical root excerpts, definition, hierarchy, canonical example and
  PROPOSED status are unchanged. Their earlier source-review scopes are retained without
  a new full-source audit.
- Library publication is reported from actual receipts. Durable local import with
  pending publication is not reported as shared. This is author self-review, not independent
  sign-off or exhaustive literature clearance.
tags:
- microbiology
- fungal-effector
- hartig-net
- primary-evidence
```
