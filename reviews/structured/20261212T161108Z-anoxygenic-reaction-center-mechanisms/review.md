# Anoxygenic photosynthesis: Type II charge separation and Type I ferredoxin transfer

- Review: 20261212T161108Z-anoxygenic-reaction-center-mechanisms
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T15:45:04Z
- Finished UTC: 2026-12-12T16:11:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess two representative reaction-center mechanisms at the stated source commit. Separate isolated Type II kinetic models and mutant growth from the Type I coupled ferredoxin assay; remove the unsupported generic sulfide-product shortcut.

## Scope And Provenance

Both complete causal graphs, 19 node occurrences, 18 edges, two protein examples, graph evidence, discussions, curation history and affected products. Retained identity fields checked for preservation.

Selection: One whole anoxygenic photosynthesis record, with graph-focused scientific review and no record sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ce179da94f1fbfa72bd50e7314f97744510700bc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000035 | data/traits/metabolism/anoxygenic_photosynthesis.yaml | maintained | anoxygenic photosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000035 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000035 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000035 | Public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000035 | Both rendered graphs and search record agree with the maintained record; unrelated protein-audit uses and definition text are preserved. |
| source-integrity | passed | True | traitmech:000035 | Seven selected original objects, local library records and pending publication receipts verified. |
| candidate-science | passed | True | traitmech:000035 | Twenty-two source-exact excerpt occurrences, graph typing, anchors and corpus compatibility verified. One inherited missing definition snippet remains baselined. The initial private canary path-normalization error was corrected in v2 without changing maintained validation or scientific content. |
| focused-uniprot | passed | True | traitmech:000035 | Both P0C0Y9 and Q8KAY0 passed the live native audit with zero findings; Q8KAY0 retains unreviewed status and its experimental-structure qualification. |
| Native abstract-only cross-check | passed | False | traitmech:000035 | Optional native abstract-only check returned exit 0; report tallies {"NOT_IN_ABSTRACT": 13, "VERIFIED": 9}. This does not establish full-text absence or fabrication. Source-exact full-source checks independently verify all 22 selected snippet occurrences. |

## Scientific And Domain Assessments

### Two bounded mechanisms under the preserved parent

identity: supported. Targets: traitmech:000035.

The identifier, definition, synonym, canonical example, parent photosynthesis (traitmech:000038) and REVIEWED status are preserved. The trait remains distinct from processes and protein entities. The former composite sulfide/type-II sketch is replaced by separate purple-bacterial and green-sulfur branches without assigning universal donor oxidation or elemental-sulfur production.

### Primary-donor route with explicit model limits

graph: supported. Targets: traitmech:000035.

In anoxygenic_type_ii_charge_separation, anoxy_type_ii_rc and illumination enable initial separation, followed by the bacteriopheophytin and QA process nodes. These describe the literature-informed P*-initiated target model in isolated R. sphaeroides reaction centers, particularly primary-donor excitation, not a universal pathway at every wavelength. BL low-population spectral uncertainty and alternative accessory-pigment routes remain explicit. Global/target lifetimes are not all microscopic rate constants. Protein amide responses do not establish a specific motion as a causal switch; conflicting PL/PM localization statements are excluded.

### Mutant and suppressor physiology remain distinct from spectroscopy

graph: supported. Targets: traitmech:000035.

Edges from anoxy_am260w and anoxy_m260_suppressors connect their perturbations to the QA branch and photosynthetic-growth readout. AM260W is an amino-acid substitution with photosynthetic impairment, not gene deletion or failure in every condition. M260 glycine/cysteine suppressors restore QA and photosynthetic competence; recovery is not QA-independent growth or plasmid complementation. Chemical QA removal is a separate preparation with distinct recombination behavior. No edge claims QA restoration alone was isolated as sufficient for growth.

### Native ferredoxin transfer inferred from a defined assay endpoint

graph: supported. Targets: traitmech:000035.

In anoxygenic_type_i_ferredoxin, illumination and purified RC support anoxy_type_i_fd_photoreduction, with native Fd fractions as inputs. The process supplies anoxy_coupled_nadp_reduction, explicitly enabled by spinach FNR reagent. NADP reduction at 340 nm in the nitrogen/ascorbate/DCPIP system supports functional coupling, not direct time-resolved observation of each internal cofactor transfer. The contribution-to-trait edge describes one mechanistic component and does not assert whole-cell sufficiency. NADP substrate/product are operational assay pools without a fully balanced reaction or specified single protonation state.

### Fraction identity and structural preparation limits

evidence: supported. Targets: traitmech:000035.

FdA-D are operational native fractions. The manuscript Summary reverses FdA/B gene labels relative to Results and repository metadata; FdC/D share reported N-terminal sequence while their isoform/modification/distinct-protein relation remains unresolved. No four-gene or exact UniProt mapping is assigned. Seo preparation-level function and Xie FMO-RC architecture are separate contexts; two PscA core subunits in the complete structural abstract do not establish native FNR identity, PscA-specific perturbation or identical preparations.

### Component references preserve taxon-agnostic nodes

grounding: supported. Targets: traitmech:000035.

PufM is grounded to the native IPR005781 M-subunit family and linked part-of to the Type II complex. P0C0Y9 is a reviewed species-level wild-type reference, entry 110/sequence 2, 308 aa, distinct from sequence-verified historical mutants; chain 2-308 and Ala261 make the mature M260 offset a stated inference. Q8KAY0 is an unreviewed TLS PscA/CT2020 component, entry 101/sequence 1, 731 aa, taxon 194439 and native proteome UP000001007. UniProt directly links experimental 7Z6Q to Xie 2023. The complex example is explicitly one component, not a whole-complex accession. Four protein nodes retain reviewed label-only status; broad families and activity terms are not substituted for unresolved exact entities. The empty gene-name query is not evidence of absence.

### Evidence breadth and remaining work

evidence: supported. Targets: traitmech:000035.

All main pages, figures and tables of the 17-page Pawlowicz PDF and 23-page official Seo manuscript were inspected. Wakeham and Xie are complete-native-abstract evidence only. Unread supplements, raw spectra/maps, missing detailed growth conditions and the Seo version of record remain outside scope. Two anchored OPEN discussions retain source-localization/Fd-identity conflicts and missing donor, cyclic-energy and native carbon/energy modules.

### Guarded curation at an exact reviewed source commit

provenance: supported. Targets: traitmech:000035.

Seven original source objects and local library records, 22 exact excerpt occurrences, guarded curation, per-record event, append-only history, 18 maintained preparation commands, live two-accession audit and full exact-source QC are verified. Both rendered graphs and the search entry match the maintained record. The legacy definition missing-snippet warning is unchanged. Existing CBORG budget failures were respected; no paid research or independent sign-off occurred. Drive publication remains pending.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1073/pnas.2216734120; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A36693097+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Native MED identity, DOI/PMID/PMCID, authors, date, journal, open-access flag, full-text link metadata and complete abstract inspected. No full Methods, figure pixels, supplements, map quality, model coordinates or transfer kinetics were inspected. Structural claims are author reports at abstract level; energy-transfer and donor-function statements are background context rather than newly inspected functional measurements. |
| source-2 | DOI:10.1529/biophysj.108.130880; https://www.nat.vu.nl/~ivo/pub/2008/Pawlowicz_BJ95_1268.pdf | supports | All 17 original PDF pages (printed 1268-1284), including identity/abstract, complete Introduction, Materials and Methods, Results, Discussion, Conclusions, Figures 1-11, Tables 1-2 and bibliography, were visually inspected. Layout text extraction was cross-checked for selected details. Supplemental Figures S1/S2, Data S1 and raw spectra were not acquired or reviewed. No quantitative refitting or independent sequence analysis was performed. |
| source-3 | DOI:10.1016/j.bbabio.2003.08.008; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14556913+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Native MED identity, DOI/PMID, authors, journal/date, access flag and complete abstract inspected. Full Methods, figure pixels, growth medium, illumination, incubation duration, quantitative growth curves, exact construct sequences and supplements were not inspected. The abstract supports a bounded perturbation/suppressor association between the M260 quinone-binding region and photosynthetic competence. |
| source-4 | DOI:10.1016/S0005-2728(00)00245-0; https://kanazawa-u.repo.nii.ac.jp/record/10206/files/SC-PR-SEO-T-BBA%202001.pdf | supports | All 23 pages of the official university repository manuscript were visually inspected: repository cover, title, summary, introduction, complete Methods/Results/Discussion, references, all four figures with captions, and both tables. Layout text extraction was cross-checked against page pixels. This is an author manuscript, not an inspected publisher version of record. Original raw data and referenced papers were not inspected through this source; no independent reanalysis was performed. |
| source-5 | source:uniprot:P0C0Y9-json; https://rest.uniprot.org/uniprotkb/P0C0Y9.json | context_only | Inspected native primary accession, reviewed status, names, organism/taxon, pufM gene, entry/sequence versions, protein existence, complete sequence, chain feature, InterPro cross-references and selected citation-DOI lookup. This is a species-level wild-type reference, not independently sequenced historical R26, AM260W or suppressor material. |
| source-6 | source:interpro:IPR005781-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005781/ | context_only | Inspected the full native InterPro metadata object, including accession/name/type, hierarchy, description, member signatures, linked terms, references and representative structure. Family semantics were assessed; database summaries were not treated as newly inspected primary mechanism experiments. |
| source-7 | source:uniprot:Q8KAY0-json; https://rest.uniprot.org/uniprotkb/Q8KAY0.json | context_only | Inspected native accession/status, protein name, taxon/strain, CT2020 locus, versions, sequence length, protein-existence level, Proteomes/InterPro/KEGG/PDB cross-references and the Xie 2023 DOI/PMID-to-7Z6Q citation link. No raw structure, residue-level construct comparison or independent whole-sequence experimental validation was performed. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off and no mapping-status promotion.
- Type II isolated-RC spectroscopy, fitted kinetic models and mutant/suppressor growth are separate experiments. Model lifetimes are not all independently measured microscopic rates.
- Alternative accessory-pigment charge-separation routes are acknowledged; the represented P*-initiated sequence is not universal across excitation conditions.
- AM260W and chemical QA removal are distinct preparations. Suppressor growth recovery accompanies QA restoration, not persistent QA absence.
- The Type I readout is coupled NADP reduction with spinach FNR in an anaerobic purified preparation, not native FNR identity, native NADPH flux, carbon fixation or ATP synthesis.
- The Seo author-manuscript Summary conflicts with its Results and repository metadata on FdA/B gene labels; the FdC/D relationship is unresolved. Exact fraction-to-gene/accession assignments are excluded.
- Pawlowicz abstract/discussion and Conclusions disagree on PL versus PM hole localization; that exact claim is excluded.
- Wakeham and Xie were inspected as complete native abstracts only. Full Methods, figure pixels and supplements were unavailable for those two sources.
- All main pages, figures and tables of Pawlowicz and the Seo author manuscript were inspected. Supplements/raw data and the Seo publisher version of record were not inspected; no data refitting was performed.
- PufM is a species-level reference distinct from historical mutant constructs. PscA Q8KAY0 is an unreviewed TLS component reference with verified proteome, not an accession for the entire complex or proof of exact equivalence between historical preparations.
- Existing definition, synonym, canonical-example and parent claims were retained without renewed complete-source authentication. The existing definition-evidence missing-snippet warning remains baselined.
- No universal donor module, sulfur product speciation, whole-cell energy/carbon budget, oxygen-evolution assay or complete atom/charge balance is claimed.
- Seven selected originals and library records were verified locally with Drive publication pending. Existing CBORG budget failures and source-access failures were retained without bypass or paid calls.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T161108Z-anoxygenic-reaction-center-mechanisms
kind: record
repository: culturebotai/TraitMech
title: 'Anoxygenic photosynthesis: Type II charge separation and Type I ferredoxin
  transfer'
started_at: '2026-12-12T15:45:04Z'
finished_at: '2026-12-12T16:11:08Z'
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
summary: Assess two representative reaction-center mechanisms at the stated source
  commit. Separate isolated Type II kinetic models and mutant growth from the Type
  I coupled ferredoxin assay; remove the unsupported generic sulfide-product shortcut.
source:
  git_revision: ce179da94f1fbfa72bd50e7314f97744510700bc
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 70b8b58ef6ac7b3c4f7a25f3ea7d13a1259b9c2397762f00993e6b35ed930be0
    role: context
  - path: app/dashboard/priority.json
    sha256: 9b42fa414055790736c982acbfa7bb4dae4e1e5653db7b4f6e8d464ed4d9852c
    role: context
  - path: app/discussions/data.js
    sha256: 05cb417ced695822a330ab5cdbf4e9161dd7f872a363cd578e77a0ae406d6e40
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/anoxygenic_photosynthesis.yaml
    sha256: 58dec8d6dcd9ed469638caa3c298ead876ecd06745e13079b253566c27601625
    role: target
  - path: data/traits/metabolism/photosynthesis.yaml
    sha256: b8b1b54bf25a7832f21a9436c03bb101fae9f5ad1d9ffc9d97b65f73a5bab88a
    role: context
  - path: data/traits/metabolism/phototrophy.yaml
    sha256: 877c15bb8654ed7f20eb98dff83b4cda4e5842ca399dc6728e2ceb6ad79e6bf5
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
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
  - path: history/records/anoxygenic_photosynthesis/2026-12-12T155046Z-codex-9bf2ce.yaml
    sha256: d5c16f4558468c1fb5636df54abaa2a4e888d7c0994dcffe97050f7c2f8dc9e9
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4adc79a77fcd5bc7b0a6082223a48bb04ced9269ee9bd49b4f61cf2d23d0f198
    role: context
  - path: pages/category/metabolism.html
    sha256: 6ee340d55b196aba08ee20649410d237932039765cb1c2464ad73ab97f552cb8
    role: context
  - path: pages/data/traits.json
    sha256: 848b7159d8420a84fe163418730bbcac2289103f1e658f8812343c130a33369b
    role: context
  - path: pages/traits/metabolism/anoxygenic_photosynthesis.html
    sha256: 323e3b5bd079f5c85893e198d6d779df2fb8931be46ecc8815146e339e7afec8
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 051b5fa5b44e5aac4394b9876764a06ba7074d629cb92e3f4e741f5d236f2173
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 53ce64214e91d0f67a1c1cd6783964877fa16f58cb059aa5e11cb9fff580460b
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 66b3c103093cd434c1fbf68d8beaddfdc5a0afa84dbfdaef75792807451d42a3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2736831b63396a4a94e9638e1aa72db36d4cb5fc654167f9eb730de71612d809
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 11ee717cc2d9c9c1c53746b15b814ae34f755512a7c4ada643b272b1f408611b
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 454c3007869df993d36f42c0170faad352a383b8b731f1491df26471f89cc303
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cd0ef497e768edce3b1cc6d4fa0179d7ab738dfbfe47b8d3f22d07528d9faa59
    role: context
  - path: research/anoxygenic-photosynthesis-causal-research-2026-12-12.md
    sha256: 1524d9ab69f7567990dd8ebc390843598a83284f7cff277f6fe6d4537b9ac566
    role: context
  - path: research/anoxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: e6e27648dde8361661ee48f785b9dbfdabcb1df51e5d287b8402ed92bc22a3b5
    role: context
  - path: research/traits/metabolism/anoxygenic_photosynthesis-deep-research-falcon.md
    sha256: ee0c3c9aab5d849681d4272e787489e3946a1b94ce74e7785d6728de29646dd7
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000035
  path: data/traits/metabolism/anoxygenic_photosynthesis.yaml
  label: anoxygenic photosynthesis
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; target retained
    from frozen inspection.
scope:
  description: Both complete causal graphs, 19 node occurrences, 18 edges, two protein
    examples, graph evidence, discussions, curation history and affected products.
    Retained identity fields checked for preservation.
  selection: One whole anoxygenic photosynthesis record, with graph-focused scientific
    review and no record sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000035
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Legacy definition, synonym, canonical-example and hierarchy source authentication
    reason: Identity fields and existing claims are retained; their original citations
      were not fully reauthenticated in this graph-focused review.
  - target: Uninspected primary materials
    reason: Xie 2023 and Wakeham 2003 were complete-abstract inspections. Their full
      Methods/figure pixels/supplements, the Seo publisher version of record, and
      supplements/raw data for the other studies were not inspected.
  - target: Universal lineage coverage and native cellular budgets
    reason: The two representative mechanisms do not establish all donor pathways,
      sulfur products, native ATP/NADPH/carbon flux or all excitation routes.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000035
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000035
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000035
  command: uv run --offline python .temp/causal-20261210/inspect_anoxy_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and search record agree with the maintained record;
    unrelated protein-audit uses and definition text are preserved.
  target_ids:
  - traitmech:000035
  command: uv run --offline python .temp/causal-20261210/verify_anoxy_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seven selected original objects, local library records and pending publication
    receipts verified.
  target_ids:
  - traitmech:000035
  command: uv run --offline python .temp/causal-20261210/verify_anoxy_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Twenty-two source-exact excerpt occurrences, graph typing, anchors and
    corpus compatibility verified. One inherited missing definition snippet remains
    baselined. The initial private canary path-normalization error was corrected in
    v2 without changing maintained validation or scientific content.
  target_ids:
  - traitmech:000035
  command: uv run --offline python .temp/causal-20261210/check_anoxy_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both P0C0Y9 and Q8KAY0 passed the live native audit with zero findings;
    Q8KAY0 retains unreviewed status and its experimental-structure qualification.
  target_ids:
  - traitmech:000035
  command: uv run --offline python .temp/causal-20261210/run_anoxy_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstract-crosscheck
  name: Native abstract-only cross-check
  status: passed
  required: false
  summary: 'Optional native abstract-only check returned exit 0; report tallies {"NOT_IN_ABSTRACT":
    13, "VERIFIED": 9}. This does not establish full-text absence or fabrication.
    Source-exact full-source checks independently verify all 22 selected snippet occurrences.'
  target_ids:
  - traitmech:000035
  command: just verify-snippets --record data/traits/metabolism/anoxygenic_photosynthesis.yaml
    --out .temp/causal-20261210/anoxy-abstract-snippets.tsv
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1073/pnas.2216734120
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A36693097+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T15:48:34.295140Z'
  support: supports
  summary: Native MED identity, DOI/PMID/PMCID, authors, date, journal, open-access
    flag, full-text link metadata and complete abstract inspected. No full Methods,
    figure pixels, supplements, map quality, model coordinates or transfer kinetics
    were inspected. Structural claims are author reports at abstract level; energy-transfer
    and donor-function statements are background context rather than newly inspected
    functional measurements.
  snapshot_sha256: 0c15b6ecf429fdf0fbd264d8b55c5cff4907b2633316147f017f73a08cc3d119
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1529/biophysj.108.130880
  locator: https://www.nat.vu.nl/~ivo/pub/2008/Pawlowicz_BJ95_1268.pdf
  accessed_at: '2026-12-12T15:48:34.301486Z'
  support: supports
  summary: All 17 original PDF pages (printed 1268-1284), including identity/abstract,
    complete Introduction, Materials and Methods, Results, Discussion, Conclusions,
    Figures 1-11, Tables 1-2 and bibliography, were visually inspected. Layout text
    extraction was cross-checked for selected details. Supplemental Figures S1/S2,
    Data S1 and raw spectra were not acquired or reviewed. No quantitative refitting
    or independent sequence analysis was performed.
  snapshot_sha256: 96f26bd43c9355c26c70014c653e1efcb172120633b8c6005700cb53b9678bcb
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1016/j.bbabio.2003.08.008
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14556913+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T15:48:34.302395Z'
  support: supports
  summary: Native MED identity, DOI/PMID, authors, journal/date, access flag and complete
    abstract inspected. Full Methods, figure pixels, growth medium, illumination,
    incubation duration, quantitative growth curves, exact construct sequences and
    supplements were not inspected. The abstract supports a bounded perturbation/suppressor
    association between the M260 quinone-binding region and photosynthetic competence.
  snapshot_sha256: 9c0a8388b968c55d277ded540739f466fe92f35bb21c041db872305a738a8ba1
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1016/S0005-2728(00)00245-0
  locator: https://kanazawa-u.repo.nii.ac.jp/record/10206/files/SC-PR-SEO-T-BBA%202001.pdf
  accessed_at: '2026-12-12T15:48:34.304618Z'
  support: supports
  summary: 'All 23 pages of the official university repository manuscript were visually
    inspected: repository cover, title, summary, introduction, complete Methods/Results/Discussion,
    references, all four figures with captions, and both tables. Layout text extraction
    was cross-checked against page pixels. This is an author manuscript, not an inspected
    publisher version of record. Original raw data and referenced papers were not
    inspected through this source; no independent reanalysis was performed.'
  snapshot_sha256: baa03e9f9d1aa20a409afd2b52dd5355c864d25c2511d5a7769dfec938ea3066
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P0C0Y9-json
  locator: https://rest.uniprot.org/uniprotkb/P0C0Y9.json
  accessed_at: '2026-12-12T15:48:34.305834Z'
  support: context_only
  summary: Inspected native primary accession, reviewed status, names, organism/taxon,
    pufM gene, entry/sequence versions, protein existence, complete sequence, chain
    feature, InterPro cross-references and selected citation-DOI lookup. This is a
    species-level wild-type reference, not independently sequenced historical R26,
    AM260W or suppressor material.
  snapshot_sha256: f9fd67829a26f7ee2f4abb1f681c3e745f118eccd0f265f448851f074baa1363
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR005781-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005781/
  accessed_at: '2026-12-12T15:48:34.306657Z'
  support: context_only
  summary: Inspected the full native InterPro metadata object, including accession/name/type,
    hierarchy, description, member signatures, linked terms, references and representative
    structure. Family semantics were assessed; database summaries were not treated
    as newly inspected primary mechanism experiments.
  snapshot_sha256: 5f4c069ede3cc4b8cd64d7f93d155e00692e2980f999fa5e2d64a28dc00430c5
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q8KAY0-json
  locator: https://rest.uniprot.org/uniprotkb/Q8KAY0.json
  accessed_at: '2026-12-12T15:48:34.307796Z'
  support: context_only
  summary: Inspected native accession/status, protein name, taxon/strain, CT2020 locus,
    versions, sequence length, protein-existence level, Proteomes/InterPro/KEGG/PDB
    cross-references and the Xie 2023 DOI/PMID-to-7Z6Q citation link. No raw structure,
    residue-level construct comparison or independent whole-sequence experimental
    validation was performed.
  snapshot_sha256: be720459fdce66e99e8a6e3950dcf729aec67db9bc5a04d51ea99dc24ef0cdae
assessments:
- assessment_id: identity-and-branch-scope
  area: identity
  topic: Two bounded mechanisms under the preserved parent
  outcome: supported
  summary: The identifier, definition, synonym, canonical example, parent photosynthesis
    (traitmech:000038) and REVIEWED status are preserved. The trait remains distinct
    from processes and protein entities. The former composite sulfide/type-II sketch
    is replaced by separate purple-bacterial and green-sulfur branches without assigning
    universal donor oxidation or elemental-sulfur production.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-1
- assessment_id: type-ii-photochemistry
  area: graph
  topic: Primary-donor route with explicit model limits
  outcome: supported
  summary: In anoxygenic_type_ii_charge_separation, anoxy_type_ii_rc and illumination
    enable initial separation, followed by the bacteriopheophytin and QA process nodes.
    These describe the literature-informed P*-initiated target model in isolated R.
    sphaeroides reaction centers, particularly primary-donor excitation, not a universal
    pathway at every wavelength. BL low-population spectral uncertainty and alternative
    accessory-pigment routes remain explicit. Global/target lifetimes are not all
    microscopic rate constants. Protein amide responses do not establish a specific
    motion as a causal switch; conflicting PL/PM localization statements are excluded.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-2
- assessment_id: type-ii-perturbation
  area: graph
  topic: Mutant and suppressor physiology remain distinct from spectroscopy
  outcome: supported
  summary: Edges from anoxy_am260w and anoxy_m260_suppressors connect their perturbations
    to the QA branch and photosynthetic-growth readout. AM260W is an amino-acid substitution
    with photosynthetic impairment, not gene deletion or failure in every condition.
    M260 glycine/cysteine suppressors restore QA and photosynthetic competence; recovery
    is not QA-independent growth or plasmid complementation. Chemical QA removal is
    a separate preparation with distinct recombination behavior. No edge claims QA
    restoration alone was isolated as sufficient for growth.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-3
  - source-2
- assessment_id: type-i-coupled-assay
  area: graph
  topic: Native ferredoxin transfer inferred from a defined assay endpoint
  outcome: supported
  summary: In anoxygenic_type_i_ferredoxin, illumination and purified RC support anoxy_type_i_fd_photoreduction,
    with native Fd fractions as inputs. The process supplies anoxy_coupled_nadp_reduction,
    explicitly enabled by spinach FNR reagent. NADP reduction at 340 nm in the nitrogen/ascorbate/DCPIP
    system supports functional coupling, not direct time-resolved observation of each
    internal cofactor transfer. The contribution-to-trait edge describes one mechanistic
    component and does not assert whole-cell sufficiency. NADP substrate/product are
    operational assay pools without a fully balanced reaction or specified single
    protonation state.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-4
- assessment_id: type-i-identity-boundaries
  area: evidence
  topic: Fraction identity and structural preparation limits
  outcome: supported
  summary: FdA-D are operational native fractions. The manuscript Summary reverses
    FdA/B gene labels relative to Results and repository metadata; FdC/D share reported
    N-terminal sequence while their isoform/modification/distinct-protein relation
    remains unresolved. No four-gene or exact UniProt mapping is assigned. Seo preparation-level
    function and Xie FMO-RC architecture are separate contexts; two PscA core subunits
    in the complete structural abstract do not establish native FNR identity, PscA-specific
    perturbation or identical preparations.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-4
  - source-1
- assessment_id: protein-and-grounding
  area: grounding
  topic: Component references preserve taxon-agnostic nodes
  outcome: supported
  summary: PufM is grounded to the native IPR005781 M-subunit family and linked part-of
    to the Type II complex. P0C0Y9 is a reviewed species-level wild-type reference,
    entry 110/sequence 2, 308 aa, distinct from sequence-verified historical mutants;
    chain 2-308 and Ala261 make the mature M260 offset a stated inference. Q8KAY0
    is an unreviewed TLS PscA/CT2020 component, entry 101/sequence 1, 731 aa, taxon
    194439 and native proteome UP000001007. UniProt directly links experimental 7Z6Q
    to Xie 2023. The complex example is explicitly one component, not a whole-complex
    accession. Four protein nodes retain reviewed label-only status; broad families
    and activity terms are not substituted for unresolved exact entities. The empty
    gene-name query is not evidence of absence.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-1
  - source-4
- assessment_id: source-inspection-and-open-steps
  area: evidence
  topic: Evidence breadth and remaining work
  outcome: supported
  summary: All main pages, figures and tables of the 17-page Pawlowicz PDF and 23-page
    official Seo manuscript were inspected. Wakeham and Xie are complete-native-abstract
    evidence only. Unread supplements, raw spectra/maps, missing detailed growth conditions
    and the Seo version of record remain outside scope. Two anchored OPEN discussions
    retain source-localization/Fd-identity conflicts and missing donor, cyclic-energy
    and native carbon/energy modules.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-2
  - source-4
  - source-3
  - source-1
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded curation at an exact reviewed source commit
  outcome: supported
  summary: Seven original source objects and local library records, 22 exact excerpt
    occurrences, guarded curation, per-record event, append-only history, 18 maintained
    preparation commands, live two-accession audit and full exact-source QC are verified.
    Both rendered graphs and the search entry match the maintained record. The legacy
    definition missing-snippet warning is unchanged. Existing CBORG budget failures
    were respected; no paid research or independent sign-off occurred. Drive publication
    remains pending.
  target_ids:
  - traitmech:000035
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-1
  - source-5
  - source-7
findings: []
actions: []
links:
- research/anoxygenic-photosynthesis-causal-research-2026-12-12.md
- research/anoxygenic-photosynthesis-causal-sources-2026-12-12.json
- history/records/anoxygenic_photosynthesis/2026-12-12T155046Z-codex-9bf2ce.yaml
limitations:
- Author self-review; no independent or human scientific sign-off and no mapping-status
  promotion.
- Type II isolated-RC spectroscopy, fitted kinetic models and mutant/suppressor growth
  are separate experiments. Model lifetimes are not all independently measured microscopic
  rates.
- Alternative accessory-pigment charge-separation routes are acknowledged; the represented
  P*-initiated sequence is not universal across excitation conditions.
- AM260W and chemical QA removal are distinct preparations. Suppressor growth recovery
  accompanies QA restoration, not persistent QA absence.
- The Type I readout is coupled NADP reduction with spinach FNR in an anaerobic purified
  preparation, not native FNR identity, native NADPH flux, carbon fixation or ATP
  synthesis.
- The Seo author-manuscript Summary conflicts with its Results and repository metadata
  on FdA/B gene labels; the FdC/D relationship is unresolved. Exact fraction-to-gene/accession
  assignments are excluded.
- Pawlowicz abstract/discussion and Conclusions disagree on PL versus PM hole localization;
  that exact claim is excluded.
- Wakeham and Xie were inspected as complete native abstracts only. Full Methods,
  figure pixels and supplements were unavailable for those two sources.
- All main pages, figures and tables of Pawlowicz and the Seo author manuscript were
  inspected. Supplements/raw data and the Seo publisher version of record were not
  inspected; no data refitting was performed.
- PufM is a species-level reference distinct from historical mutant constructs. PscA
  Q8KAY0 is an unreviewed TLS component reference with verified proteome, not an accession
  for the entire complex or proof of exact equivalence between historical preparations.
- Existing definition, synonym, canonical-example and parent claims were retained
  without renewed complete-source authentication. The existing definition-evidence
  missing-snippet warning remains baselined.
- No universal donor module, sulfur product speciation, whole-cell energy/carbon budget,
  oxygen-evolution assay or complete atom/charge balance is claimed.
- Seven selected originals and library records were verified locally with Drive publication
  pending. Existing CBORG budget failures and source-access failures were retained
  without bypass or paid calls.
tags:
- microbiology
- photosynthesis
- electron-transfer
- primary-evidence
```
