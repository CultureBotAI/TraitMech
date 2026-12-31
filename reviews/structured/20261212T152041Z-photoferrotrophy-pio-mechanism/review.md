# Photoferrotrophy: PioAB oxidation and PioC reaction-center donation

- Review: 20261212T152041Z-photoferrotrophy-pio-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T14:54:02Z
- Finished UTC: 2026-12-12T15:20:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Resolve the representative TIE-1 Pio mechanism while keeping native Fe(II) oxidation, alkaline recombinant heme reduction and membrane reaction-center assays distinct. Preserve unresolved electron-transfer and energy-budget steps.

## Scope And Provenance

All 18 nodes and 18 edges, A1EBT4 example, refreshed definition evidence, preserved identity fields, discussion, history and affected products.

Selection: One complete photoferrotrophy record with a representative TIE-1 mechanism, without record sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base be4ce884179aafee15b7d7ae787d0c4f57108f0a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000193 | data/traits/metabolism/photoferrotrophy.yaml | maintained | photoferrotrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000193 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000193 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000193 | Public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000193 | Rendered scientific fields, search record and unrelated protein-audit uses verified; definition text is unchanged. |
| source-integrity | passed | True | traitmech:000193 | Eight selected source objects, library records and pending publication receipts verified. |
| candidate-science | passed | True | traitmech:000193 | Twenty-five source-exact excerpt occurrences, graph typing, discussion anchors and corpus node-type compatibility checked; no complete chemical balance claimed. |
| focused-uniprot | passed | True | traitmech:000193 | Unreviewed A1EBT4 passed the existing experimental-structure qualification and live native audit with zero findings. |

## Scientific And Domain Assessments

### Representative mechanism without status promotion

identity: supported. Targets: traitmech:000193.

Identifier, definition text, hierarchy, synonyms, canonical example, PROPOSED mapping status and graph ID are preserved. Refreshed definition evidence supports light-dependent Fe(II) oxidation and autotrophic growth. The trait node remains separate from the process and carbon-fixation output; the Pio machinery is scoped to R. palustris TIE-1.

### Native-host processing and PioAC/PioB association

graph: supported. Targets: traitmech:000193.

The photoferro_pioa_precursor-to-photoferro_pioa_processing-to-photoferro_pioac path distinguishes the 540-residue precursor from the processed heme protein. Edman evidence supports the Val242/Ala243 boundary. Native fractionation and immunoblot/MS support PioAC/PioB membrane association, not an atomic conduit, native oligomer stoichiometry or measured assembly chronology. The delta-200 construct retains altered growth/activity; unchanged transcript levels do not exclude translation or stability effects.

### Operon and component perturbations with assay context

graph: supported. Targets: traitmech:000193.

Edges from photoferro_pioacb to photoferro_native_feii_oxidation and onward to growth retain pioABC deletion/complementation evidence. Individual pioB or pioC loss was partially inhibitory in the 2007 abstract; the selected 2019 delta-pioB cell assay had no detected activity. Both observations remain explicit without assigning an unsupported explanation. The 2019 pH 7 cell assay uses Fe(II)/NTA and H2/CO2-grown cells, distinct from Fe(II)-dependent growth.

### Operational iron pool and isolated-protein capacity

graph: supported. Targets: traitmech:000193.

photoferro_pioac_acceptance is an activity separate from the PioAC protein and native cell oxidation. Purified recombinant PioAC heme reduction by Fe(II) was detected only at pH 9-10; it does not establish steady-state pH 7 turnover or an O2-dependent ferroxidase reaction. Assayed Fe(II) is an operational pool rather than measured free-ion activity. No ferric mineral product, complete reaction balance, electron yield or electrode-to-Fe(II) flux equivalence is assigned.

### PioC and cytochrome c2 occupy distinct evidence branches

graph: supported. Targets: traitmech:000193.

photoferro_pioc enables the distinct photoferro_pioc_rc_reduction activity; photoferro_cytochrome_c2 enables photoferro_c2_rc_reduction. Membrane EPR/flash experiments support light-associated PioC donation with ascorbate and bc1 inhibition. The observed relaxation is equilibration rather than intrinsic electron-transfer rate, and the 450 mV midpoint is a pH 9 result. CycA loss impairs acetate/H2 phototrophic growth, while its Fe(II)-growth result was inconclusive. The reaction-center-to-growth edge is a qualified physiological synthesis; no direct PioA-to-PioC handoff is asserted.

### Native identity, structural construct and allowed example

grounding: supported. Targets: traitmech:000193.

All six protein roles remain reviewed taxon-agnostic labels rather than organism-specific protein groundings. The one A1EBT4 example is explicitly UNREVIEWED, entry 111/sequence 1, TIE-1 taxon 395960. Native UniProt links NMR 6XYV to the same structural DOI; together with direct functional evidence it qualifies under the existing experimental-structure rule. The 94-aa precursor is distinct from the 54-aa structured fragment at residues 41-94 and the E. coli BL21(DE3) fusion-expression/tag-removal system. No proteome, experimental native signal cleavage or PioC/RC atomic interface is invented. A1EBT2 is identity context only, not a qualifying example. CO2 and carbon-fixation groundings match the inspected native registry records.

### Inspection limits and unresolved mechanisms

evidence: supported. Targets: traitmech:000193.

Jiao 2007 was assessed through the complete native abstract. Gupta 2019 main text, Methods and captions were read without figure pixels or SI. Bird 2014 publisher HTML supplies excerpt anchors; web-tool PDF text has encoding and original-file limitations and no inspected figure pixels. The licensed NMR PDF supplied visually inspected Results/figures and all main Methods, but not SI or raw NMR. Processing protease, PioA-to-PioC transfer, assembly order and quantitative native carbon/energy budgets remain open in the record discussion.

### Guarded curation and exact-source checks

provenance: supported. Targets: traitmech:000193.

Eight source objects and 25 exact excerpt occurrences were verified. The guarded writer and per-record event, append-only repository history, 18 maintained validation/regeneration commands, live native protein audit and exact-source QC passed. Rendered graph fields and search data agree with the maintained record, definition text is unchanged and unrelated protein-audit uses are preserved. Drive publication is pending; this review is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1128/JB.00776-06; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17189359%20AND%20SRC:MED&amp;resultType=core&amp;format=json | supports | Native MED identity, DOI/PMID/PMCID, authors, online2006 and print2007 dates, OA flag and complete abstract read. Full Methods, figures, supplements, quantitative assay conditions and sequence accessions were unavailable. This source supports bounded genetic necessity and complementation, not a directly measured molecular electron-transfer chain or experimentally resolved localization. |
| source-2 | doi:10.1128/mbio.02668-19; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6831781/fullTextXML | supports | Read native identity, authors (excluding editor Komeili), both abstracts, Introduction, all Results/Discussion s2.1-s2.9, all main Methods s3, main figure captions, inline supplementary captions and bibliography entries33/34/52/60. Figure pixels, supplementary file bodies/tables/Methods and raw data were not inspected. |
| source-3 | DOI:10.1128/JB.00843-13; https://journals.asm.org/doi/pdf/10.1128/jb.00843-13 | supports | Reviewed publisher HTML identity/complete abstract/introduction/initial Methods and web-tool PDF text excerpts covering main article through Discussion and Figure7 caption (p850-857), plus selected bibliography. The tool labels PDF output rewritten summary/extraction and contains encoding defects; it is not a locally acquired original PDF or exact numeric-table transcription. Both screenshot requests supplied no inspectable pixels, so figure pixels, SI and raw data are unreviewed. Quote anchors will be limited to independently read publisher HTML; mechanistic qualifications use bounded extracted main-text context. |
| source-4 | doi:10.1111/febs.15615; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Ffebs.15615 | supports | Read original PDF identity/abstract/database statement (p3010), PioC introduction and initial results(p3012), complete results continuation/figures1-4(p3013-3017), all main Methods(p3017-3018), and selected bibliography77. Visually inspected PDF pages1,4,5,6,7,8,9; page3 via extracted text. General methodological introduction onp3011, full bibliography, supporting files and raw NMR data were not fully reviewed. Native UniProt independently links NMR6XYV to this DOI and chain41-94. |
| source-5 | source:uniprot:A1EBT4-json; https://rest.uniprot.org/uniprotkb/A1EBT4.json | context_only | Read native protein/taxon identity, versions, existence level,94aa sequence, PDB methods/chains, citation DOI/PMID and directPDB evidence links, comments, signal/chain/domain/binding features. Functional rule-derived annotations are distinguished from primary experimental evidence. |
| source-6 | source:uniprot:photoferro-rpal0817-search-json; https://rest.uniprot.org/uniprotkb/search?query=Rpal_0817&amp;format=json&amp;size=500 | context_only | Read complete returned entry identity, taxonomy, entry/sequence versions, protein name, sequence, cross-reference database list and selected exact KEGG/EMBL/InterPro mappings and features. Search-result identity is supported; no global protein-absence claim. |
| source-7 | source:ols:GO0015977-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Native cached identity, definition and active state re-read; original retrieval timestamp preserved, object/record/receipt hashes reverified. General carbon-fixation process identity, without asserting a specific cycle or measured flux in TIE-1. |
| source-8 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native cached identity, definition and active state re-read; original retrieval timestamp preserved, object/record/receipt hashes reverified. CO2 formula and neutral charge distinguish carbon dioxide from bicarbonate; this is not a measured intracellular speciation claim. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off and no mapping-status promotion.
- Native TIE-1 processing/growth, recombinant alkaline PioAC redox capacity, and reconstituted PioC/cytochrome c2 membrane assays are distinct experimental contexts.
- No complete PioA-to-PioC handoff, atomic conduit/interface, identified processing protease, native assembly chronology or experimentally measured native PioC cleavage site.
- The2007/2019 PioB activity difference is retained; its cause is unresolved. CycA loss on FeII did not give a conclusive growth result in Bird2014.
- PioC450mV is a pH9 measurement and the observed relaxation is equilibration; no intrinsic electron-transfer rate or complete cell energy/carbon budget is assigned.
- Assayed FeII preparations are not measured free-ion activities, ferric mineral phases or complete product balances. Electrode uptake is not FeII flux.
- Jiao2007 was reviewed as a complete native abstract; Bird2014 as publisher HTML and web-tool PDF text with encoding and original-file limits. Neither source provided inspected figure pixels or supplements.
- Gupta2019 native main text/captions were inspected without figure pixels or SI. Trindade2021 original licensed PDF had selected scientific pages/figures and all main Methods inspected, but not SI or raw NMR data.
- Existing synonym citations and broader parent-record claims were retained without renewed full-source authentication. Other lineages are outside this representative mechanism.
- Eight source objects and local library records are verified; Drive publication remains pending. Existing CBORG budget and publication failures were retained without bypass.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T152041Z-photoferrotrophy-pio-mechanism
kind: record
repository: culturebotai/TraitMech
title: 'Photoferrotrophy: PioAB oxidation and PioC reaction-center donation'
started_at: '2026-12-12T14:54:02Z'
finished_at: '2026-12-12T15:20:41Z'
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
summary: Resolve the representative TIE-1 Pio mechanism while keeping native Fe(II)
  oxidation, alkaline recombinant heme reduction and membrane reaction-center assays
  distinct. Preserve unresolved electron-transfer and energy-budget steps.
source:
  git_revision: be4ce884179aafee15b7d7ae787d0c4f57108f0a
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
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
    sha256: 36c805dfdbed3d1d2dcbaefce4137a6cac3fc1c8748b8a674eefd508069eca18
    role: context
  - path: app/discussions/data.js
    sha256: 93d7702de8f3879aa19d4c83793e629076ea31dc8c586a36d0a8e19032251d1a
    role: context
  - path: data/traits/metabolism/anoxygenic_photosynthesis.yaml
    sha256: 6325b36e3adcbed000f80a294f8aa57833a8f68262b424e2909a1face5e60660
    role: context
  - path: data/traits/metabolism/iron_oxidation.yaml
    sha256: 60b58e107da4ac0900a190d98b3a1c765cbc4d7f7129d17e3828281e09bdb1e2
    role: context
  - path: data/traits/metabolism/photoferrotrophy.yaml
    sha256: 7935bf34f56322feac99bb152aa1db0d80d1645e9575ae893027b72ecadcd49e
    role: target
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
  - path: history/records/photoferrotrophy/2026-12-12T150059Z-codex-3a6039.yaml
    sha256: d36a09ab6328b8f0df8af5debf4eaa891c0ab8956ffff04050f2f935d1faa6c5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 166e90aee45a78c224d3ea2f34abd49b9ff827ab07673a3ef6757be7bf2a04dd
    role: context
  - path: pages/category/metabolism.html
    sha256: 2035ab28d434838a8f6bab9d41e409e9376463ecb3f7ae73b278c53bb260847a
    role: context
  - path: pages/data/traits.json
    sha256: 20c9f80fbc3b5f6a1154e29ff47a02c02fbc19b7feceea67b9dbf3d63c7a9fb3
    role: context
  - path: pages/traits/metabolism/photoferrotrophy.html
    sha256: 5b816b93f97baecf3df0720d4e511e2b4fe477cd4026c6cce154a2235f410660
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: e76176f75afb1c03cce6319096607d1f0abb5c648db11dca500534549f8f24be
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6e4aa0f753733c079b4e977d765be00bb9e2533024c685abcc582ac789ac6ab6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: f14ea647f93ee9917d1ec52ddee7f65a48e36df6160d8db52c0343142bc4e7e0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 065236c5f2ce1639fdb18176052aedd543745d8b4c7252237ebf7085e04772e7
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 8ee90ba15d881666a28d6c06f22d925eb1e53cd78d4db10222d0ba7974296442
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 454c3007869df993d36f42c0170faad352a383b8b731f1491df26471f89cc303
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0f0947e3283329c1dee8ad8975c2167ce850456df0f85e2107c4bf8c7e7da22b
    role: context
  - path: research/photoferrotrophy-causal-research-2026-12-12.md
    sha256: 09013f158fcfba5a84f08e491a2db32e013c3b85a7c01edd27d089e90d692b14
    role: context
  - path: research/photoferrotrophy-causal-sources-2026-12-12.json
    sha256: 678cae8adf07e91d93060f52ee2519d3913d0398a4743381bfef1203ba604176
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
- target_id: traitmech:000193
  path: data/traits/metabolism/photoferrotrophy.yaml
  label: photoferrotrophy
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; exact maintained
    target retained from frozen inspection.
scope:
  description: All 18 nodes and 18 edges, A1EBT4 example, refreshed definition evidence,
    preserved identity fields, discussion, history and affected products.
  selection: One complete photoferrotrophy record with a representative TIE-1 mechanism,
    without record sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000193
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Legacy synonym sources and parent claims
    reason: Unchanged citations and broader parent records were not newly authenticated.
  - target: Uninspected primary materials
    reason: Jiao 2007 is complete-abstract evidence. Bird 2014 is publisher web text
      with original-file and encoding limits. Gupta 2019 figure pixels and SI, Trindade
      2021 SI and raw NMR, and all other uninspected figures and supplements are outside
      scope.
  - target: Other photoferrotrophic lineages and quantitative cell budgets
    reason: The selected TIE-1 mechanism does not establish their machinery, fluxes
      or energy yields.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000193
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000193
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000193
  command: uv run --offline python .temp/causal-20261210/inspect_photoferro_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields, search record and unrelated protein-audit uses
    verified; definition text is unchanged.
  target_ids:
  - traitmech:000193
  command: uv run --offline python .temp/causal-20261210/verify_photoferro_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eight selected source objects, library records and pending publication
    receipts verified.
  target_ids:
  - traitmech:000193
  command: uv run --offline python .temp/causal-20261210/prepare_photoferro_sources.py
    assemble --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Twenty-five source-exact excerpt occurrences, graph typing, discussion
    anchors and corpus node-type compatibility checked; no complete chemical balance
    claimed.
  target_ids:
  - traitmech:000193
  command: uv run --offline python .temp/causal-20261210/check_photoferro_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Unreviewed A1EBT4 passed the existing experimental-structure qualification
    and live native audit with zero findings.
  target_ids:
  - traitmech:000193
  command: uv run --offline python .temp/causal-20261210/run_photoferro_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1128/JB.00776-06
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17189359%20AND%20SRC:MED&resultType=core&format=json
  accessed_at: '2026-12-12T14:53:59.335900Z'
  support: supports
  summary: Native MED identity, DOI/PMID/PMCID, authors, online2006 and print2007
    dates, OA flag and complete abstract read. Full Methods, figures, supplements,
    quantitative assay conditions and sequence accessions were unavailable. This source
    supports bounded genetic necessity and complementation, not a directly measured
    molecular electron-transfer chain or experimentally resolved localization.
  snapshot_sha256: 55ac2fea6c4ae0e6f0bcb672a97e3523152dc9ff42e6ad50b60bd59a2d8f9384
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/mbio.02668-19
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6831781/fullTextXML
  accessed_at: '2026-12-12T14:53:59.337927Z'
  support: supports
  summary: Read native identity, authors (excluding editor Komeili), both abstracts,
    Introduction, all Results/Discussion s2.1-s2.9, all main Methods s3, main figure
    captions, inline supplementary captions and bibliography entries33/34/52/60. Figure
    pixels, supplementary file bodies/tables/Methods and raw data were not inspected.
  snapshot_sha256: 668aebfba65266e256e58a4a7a62d4a618d3dab4362607ec8b01f10be6dae850
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1128/JB.00843-13
  locator: https://journals.asm.org/doi/pdf/10.1128/jb.00843-13
  accessed_at: '2026-12-12T14:53:59.339056Z'
  support: supports
  summary: Reviewed publisher HTML identity/complete abstract/introduction/initial
    Methods and web-tool PDF text excerpts covering main article through Discussion
    and Figure7 caption (p850-857), plus selected bibliography. The tool labels PDF
    output rewritten summary/extraction and contains encoding defects; it is not a
    locally acquired original PDF or exact numeric-table transcription. Both screenshot
    requests supplied no inspectable pixels, so figure pixels, SI and raw data are
    unreviewed. Quote anchors will be limited to independently read publisher HTML;
    mechanistic qualifications use bounded extracted main-text context.
  snapshot_sha256: 5d306ca01a99e4c0753df391989151ec73ebf86f73cd10289182351effa0649b
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1111/febs.15615
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Ffebs.15615
  accessed_at: '2026-12-12T14:53:59.349170Z'
  support: supports
  summary: Read original PDF identity/abstract/database statement (p3010), PioC introduction
    and initial results(p3012), complete results continuation/figures1-4(p3013-3017),
    all main Methods(p3017-3018), and selected bibliography77. Visually inspected
    PDF pages1,4,5,6,7,8,9; page3 via extracted text. General methodological introduction
    onp3011, full bibliography, supporting files and raw NMR data were not fully reviewed.
    Native UniProt independently links NMR6XYV to this DOI and chain41-94.
  snapshot_sha256: f15eb87f06195490f755efb29fedbf59ddaabe0e63e366f95571511553e64c14
- evidence_id: source-5
  kind: database
  reference: source:uniprot:A1EBT4-json
  locator: https://rest.uniprot.org/uniprotkb/A1EBT4.json
  accessed_at: '2026-12-12T14:53:59.349768Z'
  support: context_only
  summary: Read native protein/taxon identity, versions, existence level,94aa sequence,
    PDB methods/chains, citation DOI/PMID and directPDB evidence links, comments,
    signal/chain/domain/binding features. Functional rule-derived annotations are
    distinguished from primary experimental evidence.
  snapshot_sha256: ddebb332237fd1d7dd469882b1b1891737b853750b8a9678f39b018d58cee108
- evidence_id: source-6
  kind: database
  reference: source:uniprot:photoferro-rpal0817-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=Rpal_0817&format=json&size=500
  accessed_at: '2026-12-12T14:53:59.350288Z'
  support: context_only
  summary: Read complete returned entry identity, taxonomy, entry/sequence versions,
    protein name, sequence, cross-reference database list and selected exact KEGG/EMBL/InterPro
    mappings and features. Search-result identity is supported; no global protein-absence
    claim.
  snapshot_sha256: d9bfdbfbe904fb3b4cd38412e500cd22f980491cd499c1abdda85e1a0f9537a7
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0015977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-12T14:53:59.350757Z'
  support: context_only
  summary: Native cached identity, definition and active state re-read; original retrieval
    timestamp preserved, object/record/receipt hashes reverified. General carbon-fixation
    process identity, without asserting a specific cycle or measured flux in TIE-1.
  snapshot_sha256: 9f901a7b0863089d148d9c39392f1e8eb7465d07887077199b88d5f00f5b861a
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T14:53:59.351289Z'
  support: context_only
  summary: Native cached identity, definition and active state re-read; original retrieval
    timestamp preserved, object/record/receipt hashes reverified. CO2 formula and
    neutral charge distinguish carbon dioxide from bicarbonate; this is not a measured
    intracellular speciation claim.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Representative mechanism without status promotion
  outcome: supported
  summary: Identifier, definition text, hierarchy, synonyms, canonical example, PROPOSED
    mapping status and graph ID are preserved. Refreshed definition evidence supports
    light-dependent Fe(II) oxidation and autotrophic growth. The trait node remains
    separate from the process and carbon-fixation output; the Pio machinery is scoped
    to R. palustris TIE-1.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-1
  - source-2
  - source-8
  - source-7
- assessment_id: processing-and-complex
  area: graph
  topic: Native-host processing and PioAC/PioB association
  outcome: supported
  summary: The photoferro_pioa_precursor-to-photoferro_pioa_processing-to-photoferro_pioac
    path distinguishes the 540-residue precursor from the processed heme protein.
    Edman evidence supports the Val242/Ala243 boundary. Native fractionation and immunoblot/MS
    support PioAC/PioB membrane association, not an atomic conduit, native oligomer
    stoichiometry or measured assembly chronology. The delta-200 construct retains
    altered growth/activity; unchanged transcript levels do not exclude translation
    or stability effects.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-2
  - source-6
- assessment_id: native-oxidation
  area: graph
  topic: Operon and component perturbations with assay context
  outcome: supported
  summary: Edges from photoferro_pioacb to photoferro_native_feii_oxidation and onward
    to growth retain pioABC deletion/complementation evidence. Individual pioB or
    pioC loss was partially inhibitory in the 2007 abstract; the selected 2019 delta-pioB
    cell assay had no detected activity. Both observations remain explicit without
    assigning an unsupported explanation. The 2019 pH 7 cell assay uses Fe(II)/NTA
    and H2/CO2-grown cells, distinct from Fe(II)-dependent growth.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-1
  - source-2
- assessment_id: redox-assay-chemistry
  area: graph
  topic: Operational iron pool and isolated-protein capacity
  outcome: supported
  summary: photoferro_pioac_acceptance is an activity separate from the PioAC protein
    and native cell oxidation. Purified recombinant PioAC heme reduction by Fe(II)
    was detected only at pH 9-10; it does not establish steady-state pH 7 turnover
    or an O2-dependent ferroxidase reaction. Assayed Fe(II) is an operational pool
    rather than measured free-ion activity. No ferric mineral product, complete reaction
    balance, electron yield or electrode-to-Fe(II) flux equivalence is assigned.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-2
- assessment_id: reaction-center-donation
  area: graph
  topic: PioC and cytochrome c2 occupy distinct evidence branches
  outcome: supported
  summary: photoferro_pioc enables the distinct photoferro_pioc_rc_reduction activity;
    photoferro_cytochrome_c2 enables photoferro_c2_rc_reduction. Membrane EPR/flash
    experiments support light-associated PioC donation with ascorbate and bc1 inhibition.
    The observed relaxation is equilibration rather than intrinsic electron-transfer
    rate, and the 450 mV midpoint is a pH 9 result. CycA loss impairs acetate/H2 phototrophic
    growth, while its Fe(II)-growth result was inconclusive. The reaction-center-to-growth
    edge is a qualified physiological synthesis; no direct PioA-to-PioC handoff is
    asserted.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-3
  - source-1
  - source-2
- assessment_id: protein-and-grounding
  area: grounding
  topic: Native identity, structural construct and allowed example
  outcome: supported
  summary: All six protein roles remain reviewed taxon-agnostic labels rather than
    organism-specific protein groundings. The one A1EBT4 example is explicitly UNREVIEWED,
    entry 111/sequence 1, TIE-1 taxon 395960. Native UniProt links NMR 6XYV to the
    same structural DOI; together with direct functional evidence it qualifies under
    the existing experimental-structure rule. The 94-aa precursor is distinct from
    the 54-aa structured fragment at residues 41-94 and the E. coli BL21(DE3) fusion-expression/tag-removal
    system. No proteome, experimental native signal cleavage or PioC/RC atomic interface
    is invented. A1EBT2 is identity context only, not a qualifying example. CO2 and
    carbon-fixation groundings match the inspected native registry records.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-5
  - source-4
  - source-3
  - source-6
  - source-8
  - source-7
- assessment_id: evidence-and-open-steps
  area: evidence
  topic: Inspection limits and unresolved mechanisms
  outcome: supported
  summary: Jiao 2007 was assessed through the complete native abstract. Gupta 2019
    main text, Methods and captions were read without figure pixels or SI. Bird 2014
    publisher HTML supplies excerpt anchors; web-tool PDF text has encoding and original-file
    limitations and no inspected figure pixels. The licensed NMR PDF supplied visually
    inspected Results/figures and all main Methods, but not SI or raw NMR. Processing
    protease, PioA-to-PioC transfer, assembly order and quantitative native carbon/energy
    budgets remain open in the record discussion.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded curation and exact-source checks
  outcome: supported
  summary: Eight source objects and 25 exact excerpt occurrences were verified. The
    guarded writer and per-record event, append-only repository history, 18 maintained
    validation/regeneration commands, live native protein audit and exact-source QC
    passed. Rendered graph fields and search data agree with the maintained record,
    definition text is unchanged and unrelated protein-audit uses are preserved. Drive
    publication is pending; this review is author self-review.
  target_ids:
  - traitmech:000193
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
findings: []
actions: []
links:
- research/photoferrotrophy-causal-research-2026-12-12.md
- research/photoferrotrophy-causal-sources-2026-12-12.json
- history/records/photoferrotrophy/2026-12-12T150059Z-codex-3a6039.yaml
limitations:
- Author self-review; no independent or human scientific sign-off and no mapping-status
  promotion.
- Native TIE-1 processing/growth, recombinant alkaline PioAC redox capacity, and reconstituted
  PioC/cytochrome c2 membrane assays are distinct experimental contexts.
- No complete PioA-to-PioC handoff, atomic conduit/interface, identified processing
  protease, native assembly chronology or experimentally measured native PioC cleavage
  site.
- The2007/2019 PioB activity difference is retained; its cause is unresolved. CycA
  loss on FeII did not give a conclusive growth result in Bird2014.
- PioC450mV is a pH9 measurement and the observed relaxation is equilibration; no
  intrinsic electron-transfer rate or complete cell energy/carbon budget is assigned.
- Assayed FeII preparations are not measured free-ion activities, ferric mineral phases
  or complete product balances. Electrode uptake is not FeII flux.
- Jiao2007 was reviewed as a complete native abstract; Bird2014 as publisher HTML
  and web-tool PDF text with encoding and original-file limits. Neither source provided
  inspected figure pixels or supplements.
- Gupta2019 native main text/captions were inspected without figure pixels or SI.
  Trindade2021 original licensed PDF had selected scientific pages/figures and all
  main Methods inspected, but not SI or raw NMR data.
- Existing synonym citations and broader parent-record claims were retained without
  renewed full-source authentication. Other lineages are outside this representative
  mechanism.
- Eight source objects and local library records are verified; Drive publication remains
  pending. Existing CBORG budget and publication failures were retained without bypass.
tags:
- microbiology
- photoferrotrophy
- electron-transfer
- primary-evidence
```
