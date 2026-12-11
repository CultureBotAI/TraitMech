# Manganese oxidation: distinct Mnx, exosporium and MnP assays

- Review: 20261211T180751Z-manganese-oxidation-preparation-and-intermediate-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T17:04:46Z
- Finished UTC: 2026-12-11T18:07:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Distinct recombinant PL-12 Mnx, SG-1 exosporium and fungal MnP1 experiments support a representative oxidation graph. The graph separates operational manganese pools, component identities and molecular activities, while retaining proposed binuclear chemistry, stock identity and physiological benefits as unresolved scope.

## Scope And Provenance

One graph with16 nodes,24 edges and two bounded protein examples, refreshed fungal canonical evidence, four primary record-evidence entries, an OPEN gap, history and affected generated products.

Selection: One existing microbiology manganese-oxidation record selected after iron oxidation. Three primary articles, the actual Youngs thesis chapter, native protein/structure/ontology objects and selected main figures were assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 57e5ad3e57aedf282063efcba7272b2764e8d180.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000032 | data/traits/metabolism/manganese_oxidation.yaml | maintained | manganese oxidation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000032 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000032 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000032 | Every declared public input matches its committed blob. |
| derived-products | passed | True | traitmech:000032 | Rendered scientific fields and the search entry equal the curated record; other changed pages are timestamp-only. |
| source-canary | passed | True | traitmech:000032 | No new graph, predicate, snippet or grounding findings. All31 excerpt occurrences match native text case-sensitively after Unicode/whitespace normalization; total quoted words per source are at most25. One unchanged definition-context reference retains a missing-snippet warning. |
| protein-identity | passed | True | traitmech:000032 | Native Q02567 precursor/mature positions and A7KBU7/PDB9BXA complete reference equality, H340A difference and citation linkage were verified. Experimental-stock authentication remains explicitly false. |

## Scientific And Domain Assessments

### Edge0 and MnxG example: component versus whole complex

grounding: supported. Targets: traitmech:000032.

Partial MS identifies MnxE/F/G in the active2013 preparation; MnxF initially had a relatively high FDR requiring manual validation. SEC did not establish exact subunit stoichiometry. Native A7KBU7/PDB linkage supports a component reference; its complete reference matches, while the2024 construct is inactive H340A with ten terminal residues unmodeled. The1G/3E/3F assembly is separately scoped. Neither source proves isolated wild-type MnxG sufficiency or every historical stock sequence.

### Edges1–8: MnII/MnIII oxidation by recombinant PL-12 Mnx

graph: supported. Targets: traitmech:000032.

Purified preparation assays under oxygenated PP conditions distinguish MnII-initiated transient MnIII accumulation and MnIII-initiated oxide formation. XANES indicates predominantly MnIV with20–30% lower-valence Mn; EXAFS varies with concentration. Fitted spectral pools are operational and the product is not a universal pure mineral. Separate XAS and kinetic preparations, partial component coverage and lack of native growth/ATP measurements remain explicit.

### Edges9–18: SG-1 exosporium activities and O2 dependence

graph: supported. Targets: traitmech:000032.

Room-temperature pH7.5 PP assays, native Figures2–5 and component fitting support the two oxidation-state routes. Initial fitted oxide/background is nonzero. Oxygen exclusion and10mM azide inhibit the reported reactions; MnII controls are data-not-shown and MnIII controls are plotted. This establishes an assay requirement, not a unique inhibited enzyme/site, complete oxygen-reduction stoichiometry or a perturbation result for recombinant PL-12.

### Edges19–23: separate MnP1 protein and peroxide-dependent activity

graph: supported. Targets: traitmech:000032.

The actual thesis chapter5 supports MnP1 assays with MnSO4, malonate and peroxide at pH4.5, with MnIII-malonate detection and transient kinetic comparisons. Mutant structural illustrations are models, not new structures. The table really prints0.1M peroxide; that discrepancy is retained rather than silently corrected. Source-stock, expression host and variant contexts are distinguished. No manganese-supported fungal growth or bacterial oxide output is inferred.

### MnP1 example and fungal canonical context

grounding: supported. Targets: traitmech:000032.

Reviewed Q02567 has a378-residue precursor and21-residue signal peptide. Mature E35/E39/D179 map to precursor56/60/200. Current Phanerodontia nomenclature is retained alongside the source historical name; native metadata retain a residue75S/L conflict. OGC101 and OGC107-1 are distinct experimental contexts. Current reference and site correspondence are not full experimental-stock authentication.

### Removed universal family and directly observed binuclear-intermediate claims

graph: supported. Targets: traitmech:000032.

The2024 inactive H340A structure rationalizes proposed tunnel transit, cooperative/binuclear chemistry and condensation. Mn substrate was absent; the atomic model started from AlphaFold and metal assignments include alignment-based inference. Earlier exosporium site/shuttle models remain alternatives. The broad multicopper-oxidase family does not confer this function on every member. These uncertainties are retained as an OPEN gap, not declared disproven biology.

### Protein/activity separation and operational chemical pools

grounding: supported. Targets: traitmech:000032.

GO0016689 identifies manganese-peroxidase activity, separate from the MnP1 protein. Reviewed label-only Mnx complex/MnxG/MnP1 nodes avoid treating an organism-specific accession or broad family as universal identity. Exact oxygen and peroxide groundings are checked. PP/malonate substrate and product pools are not exact free ions or a single mineral species.

### Twelve sources, guarded history and generated products

provenance: supported. Targets: traitmech:000032.

Eleven newly registered objects plus a verified reused dioxygen object retain original/object/record hashes and pending local receipts. The native Soldatova figure ZIP is task-created packaging, not a publisher supplement. Assessed pixels and chapter boundaries are declared; failed retrievals are excluded. Guarded writer/history, maintained regeneration, exact product comparisons and source-commit QC passed. Pending publication, account budget errors and author self-review are represented truthfully.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.1303677110; https://www.osti.gov/servlets/purl/1128890 | supports | Main results,methods and Figures1–3 including pixels assessed. Recombinant PL-12 MnxE/F/G preparation oxidizes MnII and MnIII-PP and makes predominantly MnIV oxide with residual MnII/III and variable mineral structure. Partial MS identification and2013 unresolved subunit stoichiometry are retained. No native growth,ATP or exact stock/construct certification; supplements/raw spectra unassessed. |
| source-2 | doi:10.1021/jacs.3c06537; https://www.osti.gov/servlets/purl/2480717 | supports | Main author-manuscript text and Figures1–4 pixels assessed. H340A cryo-EM density constrains an AlphaFold-initialized model; metal assignments,substrate sites and tunnel transit are partly inferred. No Mn-substrate density is present. The biochemical intermediate cascade is a mechanistic rationale,not directly visualized chemistry. Supplements,raw maps/MS and prior kinetic papers remain unassessed. This is the OSTI author manuscript,not the journal version of record. |
| source-3 | doi:10.1007/s00775-012-0928-6; https://pmc.ncbi.nlm.nih.gov/articles/PMC3743667/ | supports | Native HTML identity verified. Methods,Results,Discussion,Conclusions and corresponding captions assessed. SG-1 exosporium assay oxygen/azide controls and PP-trapped pools support bounded chemistry; specific inhibited sites,alternative paths and intermediates remain unresolved. Figure pixels and published supplements are not included in this initial source assessment. |
| source-4 | source:uniprot:Q02567-json; https://rest.uniprot.org/uniprotkb/Q02567.json | context_only | Native reviewed PE1 MnP1 reference,entry152/sequence1,taxon2822231,378aa precursor;signal1–21 and mature22–378. Residue75S/L historical sequence conflict retained. This metadata snapshot does not authenticate the Youngs experimental stock or mutant numbering. |
| source-5 | source:interpro:IPR045087-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045087/ | context_only | Native multicopper-oxidase family identity and description checked. Broad family includes non-manganese functions and cannot identify a specific Mnx multiprotein complex. |
| source-6 | source:ols:GO0016689-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016689 | context_only | Native active manganese-peroxidase molecular activity; H2O2-dependent MnII-to-MnIII reaction. A function label must match activity semantics; this is not an organism-specific sequence identity. |
| source-7 | source:ols:CHEBI16240-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16240 | context_only | Native active hydrogen-peroxide identity,neutralH2O2 and structural identifiers checked; suitable for the peroxide cosubstrate,not an unspecified oxidant pool. |
| source-8 | source:ohsu:record2413-thesis-pdf; https://digitalcollections.ohsu.edu/record/2413/files/3150_etd.pdf | supports | Youngs2003 thesis chapter5,PDF139–159/printed122–142,complete text and all chapter figures/tables assessed,plus title/permission notice. Declared this or similar form of2001 Biochemistry study; not asserted identical to journal text. Malonate/H2O2 assays support MnP1 chemistry and altered Mn oxidation by variants. Printed0.1M peroxide footnote remains unresolved; no full-stock identity,growth or remaining-thesis assessment is inferred. |
| source-9 | source:pdb:9BXA-mmcif; https://files.rcsb.org/download/9BXA.cif | context_only | Native experimental EM3.37A deposition for DOI10.1021/jacs.3c06537. MnxG reference exactly matches currentA7KBU7; complete construct differs only atH340A and coordinates omit the finalten residues.1G/3E/3F assembly and generic source taxon1409 retained. No raw-map reprocessing,structural independent validation or direct Mn intermediate localization is claimed. |
| source-10 | source:uniprot:mnxG-PL12-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AmnxG%29+AND+%28organism_name%3A%22Bacillus+sp.+PL-12%22%29&amp;format=json&amp;size=100 | context_only | Bounded native gene/PL-12 search returns full-lengthA7KBU7 and predicted fragmentQ93F68. A7KBU7 is unreviewedPE1,entry38/sequence1,taxon161537,and its native PDB9BXA evidence is linked to the same2024 primary citation. Whole-reference/construct comparison retainsH340A and missing terminal coordinates. Fragment not substituted; no isolated wild-type catalysis or database-wide absence inferred. |
| source-11 | source:traitmech:manganese-oxidation-soldatova2012-main-assets-20261211; https://pmc.ncbi.nlm.nih.gov/articles/PMC3743667/ | supports | Task-created ZIP of unchanged native Soldatova2012 main figures2–5,all visually assessed. PP-trapped substrate/product time courses and O2/azide controls support assay-bounded oxidation. Initial fitted oxide/background fraction,method-specific speciation and unresolved inhibited sites retained. Not a publisher supplement or raw-data archive; other figure pixels unassessed. |
| source-12 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Active dioxygen identity O2; oxygen exclusion is supported specifically for the SG-1 exosporium assays by Soldatova2012. |

## Limits And Additional Notes

- Representative preparations establish chemistry, not native growth, ATP yield, genetic necessity, universal homolog function or a complete cross-taxon electron-transfer chain.
- PP- and malonate-bound operational manganese pools are not free-ion identities or directly observed protein-bound binuclear intermediates. Oxide products are not one universal pure mineral phase.
- MnxG H340A is inactive; the cryo-EM model used an AlphaFold starting model, lacks Mn substrate and omits ten terminal residues. Metal assignments and proposed transit/disproportionation/condensation include inference.
- Complete original-stock and historical expression-construct authentication remains unresolved. Current reference equality is a narrower statement. Native PDB and UniProt taxonomy retain different resolution.
- The inspected Youngs chapter is declared this or similar form of the journal publication; quotations cite the actual thesis. The printed0.1M peroxide footnote and historical MnP residue75 conflict remain unresolved.
- Assessed text/pixels are enumerated in the accompanying report. Soldatova figure pixels1,6–8, raw datasets, supplements and the remaining thesis were not assessed.
- All twelve source objects are locally durable with pending publication receipts. No Drive publication, inferred license, paid call, author message or independent review is claimed.
- Inherited definition, hierarchy, REVIEWED status, Leptothrix example and two definition-context references were preserved without new full review; one inherited reference still lacks a snippet.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T180751Z-manganese-oxidation-preparation-and-intermediate-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Manganese oxidation: distinct Mnx, exosporium and MnP assays'
started_at: '2026-12-11T17:04:46Z'
finished_at: '2026-12-11T18:07:51Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Distinct recombinant PL-12 Mnx, SG-1 exosporium and fungal MnP1 experiments
  support a representative oxidation graph. The graph separates operational manganese
  pools, component identities and molecular activities, while retaining proposed binuclear
  chemistry, stock identity and physiological benefits as unresolved scope.
source:
  git_revision: 57e5ad3e57aedf282063efcba7272b2764e8d180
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 183ede8e2fdcd37b5cd7ad1bc086d05850e58dfaf4c777abe6402a23954470d7
    role: context
  - path: app/dashboard/priority.json
    sha256: d0e992ff89eef81e62a815bf70000f2bbc3835688a89a51a08b3d01a5ddc4ab2
    role: context
  - path: app/discussions/data.js
    sha256: 312360c45f075b4857f6c0073d8e2bf17e5471f664a978b9458eab58ccc387fd
    role: context
  - path: data/traits/metabolism/manganese_oxidation.yaml
    sha256: 50267856c85597c527747a2509c9df969f4eea914e30edcd1b766a8ca8722cb6
    role: target
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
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
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: history/records/manganese_oxidation/2026-12-11T174538Z-codex-3bb2b8.yaml
    sha256: dd0826ad5cec5af6a749c05e0418865fafb2771424715c3290aa95795f13226b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: d5b67330f41e3461403511e602e8e3805d9551fbab1a795697efae221d4ac8c8
    role: context
  - path: pages/traits/metabolism/manganese_oxidation.html
    sha256: 25bb27fc6ce5448353b83818d8e8423882c17659c9599e41687be59abac57c2d
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 4fc15d1989498b5b7f38e9ef1c7a5f0b9caede176f682effd464742a4366a941
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 7254210018c503d39a03f966205951c74c874cec7077632d3a9b27d0d7736d31
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e90c18e0aca75efff377f4aef2fe118ab3c5d22d85e6a4cf1cc2f6391743d2db
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1d5c96002958f058093f813c6ea4e493539079a80ea12608e4d1f4a0ef66b9b8
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4ee6568dc98855bc46fb77c5a9da129624beee9f619126eecdfd133871eb5854
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b610ace03459e71fb2fa299240d0f0f389739ceab37889ae2e766761d7c48251
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1b1b514305e0e0890d283c90c54d1297cc76608cad946e36ed34cad17bcd7bb3
    role: context
  - path: research/manganese-oxidation-causal-research-2026-12-11.md
    sha256: d902479253d129407e2a51240a8e6923eabe649df3e1a407cfc6c8f368e87196
    role: context
  - path: research/manganese-oxidation-causal-sources-2026-12-11.json
    sha256: 0e4c1f48a18b3e83ef20592675000c1d6f812fbf3d018b3b81dec7c72d8a172c
    role: context
  - path: research/traits/metabolism/manganese_oxidation-deep-research-falcon.md
    sha256: c4546861f931cb10bf1d842dedd8327790079c8b5c93d22f12d6d0553ec48a76
    role: context
  - path: research/traits/metabolism/manganese_oxidation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: 0d284529871f7d217189e64c07f0a312537d5f8c87df77dee8c8d83f31a4a0ae
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000032
  path: data/traits/metabolism/manganese_oxidation.yaml
  label: manganese oxidation
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with16 nodes,24 edges and two bounded protein examples, refreshed
    fungal canonical evidence, four primary record-evidence entries, an OPEN gap,
    history and affected generated products.
  selection: One existing microbiology manganese-oxidation record selected after iron
    oxidation. Three primary articles, the actual Youngs thesis chapter, native protein/structure/ontology
    objects and selected main figures were assessed. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000032
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, REVIEWED status, inherited Leptothrix example and
      two definition-context references
    reason: Preserved without a new full evidence review; the unchanged missing snippet
      remains explicitly inherited.
  - target: Complete stock/construct authentication, native growth/ATP yield, other
      oxidation lineages and protein-bound intermediates
    reason: Not established by the representative assays; an OPEN discussion remains.
  - target: Raw datasets, published supplements, Soldatova figure pixels1,6–8 and
      the remaining Youngs thesis
    reason: Outside the declared main-source assessment.
  - target: Exact Youngs journal wording and printed peroxide concentration
    reason: The actual thesis chapter is cited. Its declared similar-form publication
      and unresolved table footnote are not converted to exact journal or quantitative
      equivalence.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just audit-uniprot --merge-existing --accession A7KBU7 --accession Q02567
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000032
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000032
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its committed blob.
  target_ids:
  - traitmech:000032
  command: uv run --offline python .temp/causal-20261210/inspect_manganese_oxidation_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the curated record;
    other changed pages are timestamp-only.
  target_ids:
  - traitmech:000032
  command: uv run --offline python .temp/causal-20261210/verify_manganese_oxidation_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: No new graph, predicate, snippet or grounding findings. All31 excerpt occurrences
    match native text case-sensitively after Unicode/whitespace normalization; total
    quoted words per source are at most25. One unchanged definition-context reference
    retains a missing-snippet warning.
  target_ids:
  - traitmech:000032
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_manganese_oxidation_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-identity
  name: protein-identity
  status: passed
  required: true
  summary: Native Q02567 precursor/mature positions and A7KBU7/PDB9BXA complete reference
    equality, H340A difference and citation linkage were verified. Experimental-stock
    authentication remains explicitly false.
  target_ids:
  - traitmech:000032
  command: uv run --offline --with biopython==1.88 python .temp/causal-20261210/verify_manganese_oxidation_protein_identities.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.1303677110
  locator: https://www.osti.gov/servlets/purl/1128890
  accessed_at: '2026-12-11T17:20:54.167574Z'
  support: supports
  summary: Main results,methods and Figures1–3 including pixels assessed. Recombinant
    PL-12 MnxE/F/G preparation oxidizes MnII and MnIII-PP and makes predominantly
    MnIV oxide with residual MnII/III and variable mineral structure. Partial MS identification
    and2013 unresolved subunit stoichiometry are retained. No native growth,ATP or
    exact stock/construct certification; supplements/raw spectra unassessed.
  snapshot_sha256: 2f5ea765bf93c939954050b3425c71f20b1f43eb3c116ac07ce9b226dd7bf79b
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1021/jacs.3c06537
  locator: https://www.osti.gov/servlets/purl/2480717
  accessed_at: '2026-12-11T17:20:40.887374Z'
  support: supports
  summary: Main author-manuscript text and Figures1–4 pixels assessed. H340A cryo-EM
    density constrains an AlphaFold-initialized model; metal assignments,substrate
    sites and tunnel transit are partly inferred. No Mn-substrate density is present.
    The biochemical intermediate cascade is a mechanistic rationale,not directly visualized
    chemistry. Supplements,raw maps/MS and prior kinetic papers remain unassessed.
    This is the OSTI author manuscript,not the journal version of record.
  snapshot_sha256: 46430607dfdba7ea14036c0a502b1e47dae78a9cfadcb0e84eedd1338698328c
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1007/s00775-012-0928-6
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3743667/
  accessed_at: '2026-12-11T17:20:54.650575Z'
  support: supports
  summary: Native HTML identity verified. Methods,Results,Discussion,Conclusions and
    corresponding captions assessed. SG-1 exosporium assay oxygen/azide controls and
    PP-trapped pools support bounded chemistry; specific inhibited sites,alternative
    paths and intermediates remain unresolved. Figure pixels and published supplements
    are not included in this initial source assessment.
  snapshot_sha256: f1ab5057c6146c9343523f7cb90b51933d16968a3be9b1e8ed0787362a383d51
- evidence_id: source-4
  kind: database
  reference: source:uniprot:Q02567-json
  locator: https://rest.uniprot.org/uniprotkb/Q02567.json
  accessed_at: '2026-12-11T17:21:23.193818Z'
  support: context_only
  summary: Native reviewed PE1 MnP1 reference,entry152/sequence1,taxon2822231,378aa
    precursor;signal1–21 and mature22–378. Residue75S/L historical sequence conflict
    retained. This metadata snapshot does not authenticate the Youngs experimental
    stock or mutant numbering.
  snapshot_sha256: ecf95e2c1693199b369ab2802cca47dfbf25e3390a079a9c1eca8d10220758f1
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR045087-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045087/
  accessed_at: '2026-12-11T17:22:25.069592Z'
  support: context_only
  summary: Native multicopper-oxidase family identity and description checked. Broad
    family includes non-manganese functions and cannot identify a specific Mnx multiprotein
    complex.
  snapshot_sha256: 693cbf2b92a4dbec7bcff3e92aa9500a34694e6132e9ea280ccffba8151ba142
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0016689-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016689
  accessed_at: '2026-12-11T17:23:27.094734Z'
  support: context_only
  summary: Native active manganese-peroxidase molecular activity; H2O2-dependent MnII-to-MnIII
    reaction. A function label must match activity semantics; this is not an organism-specific
    sequence identity.
  snapshot_sha256: c7cba4d9cfb0c17a2f664f4286fb568c4bcac6d949c82cd0e82f6261391fb233
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI16240-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16240
  accessed_at: '2026-12-11T17:25:30.438005Z'
  support: context_only
  summary: Native active hydrogen-peroxide identity,neutralH2O2 and structural identifiers
    checked; suitable for the peroxide cosubstrate,not an unspecified oxidant pool.
  snapshot_sha256: a07d6680d81479dbaf64acf63dd7dbbde3b085671d11e8390c6638d7dc0648e7
- evidence_id: source-8
  kind: primary_source
  reference: source:ohsu:record2413-thesis-pdf
  locator: https://digitalcollections.ohsu.edu/record/2413/files/3150_etd.pdf
  accessed_at: '2026-12-11T17:27:13.670271Z'
  support: supports
  summary: Youngs2003 thesis chapter5,PDF139–159/printed122–142,complete text and
    all chapter figures/tables assessed,plus title/permission notice. Declared this
    or similar form of2001 Biochemistry study; not asserted identical to journal text.
    Malonate/H2O2 assays support MnP1 chemistry and altered Mn oxidation by variants.
    Printed0.1M peroxide footnote remains unresolved; no full-stock identity,growth
    or remaining-thesis assessment is inferred.
  snapshot_sha256: 5fbe89b6d3f8365087372b626cca7627d00cd1cb8805dde085e72f462d146bd3
- evidence_id: source-9
  kind: database
  reference: source:pdb:9BXA-mmcif
  locator: https://files.rcsb.org/download/9BXA.cif
  accessed_at: '2026-12-11T17:28:47.157709Z'
  support: context_only
  summary: Native experimental EM3.37A deposition for DOI10.1021/jacs.3c06537. MnxG
    reference exactly matches currentA7KBU7; complete construct differs only atH340A
    and coordinates omit the finalten residues.1G/3E/3F assembly and generic source
    taxon1409 retained. No raw-map reprocessing,structural independent validation
    or direct Mn intermediate localization is claimed.
  snapshot_sha256: 365839caac1479f1683d6bf2648c01c1b5a035740f82a161336baf3129d0f3a5
- evidence_id: source-10
  kind: database
  reference: source:uniprot:mnxG-PL12-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AmnxG%29+AND+%28organism_name%3A%22Bacillus+sp.+PL-12%22%29&format=json&size=100
  accessed_at: '2026-12-11T17:30:25.753813Z'
  support: context_only
  summary: Bounded native gene/PL-12 search returns full-lengthA7KBU7 and predicted
    fragmentQ93F68. A7KBU7 is unreviewedPE1,entry38/sequence1,taxon161537,and its
    native PDB9BXA evidence is linked to the same2024 primary citation. Whole-reference/construct
    comparison retainsH340A and missing terminal coordinates. Fragment not substituted;
    no isolated wild-type catalysis or database-wide absence inferred.
  snapshot_sha256: 9d1754fe940d9544cbc568996a4ee17726975f2bee16859b1d295edb45677c9f
- evidence_id: source-11
  kind: primary_source
  reference: source:traitmech:manganese-oxidation-soldatova2012-main-assets-20261211
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3743667/
  accessed_at: '2026-12-11T17:30:40.297809Z'
  support: supports
  summary: Task-created ZIP of unchanged native Soldatova2012 main figures2–5,all
    visually assessed. PP-trapped substrate/product time courses and O2/azide controls
    support assay-bounded oxidation. Initial fitted oxide/background fraction,method-specific
    speciation and unresolved inhibited sites retained. Not a publisher supplement
    or raw-data archive; other figure pixels unassessed.
  snapshot_sha256: a8d138f041ff809acc9874028f57338a5b747abcb0e8c1d755b6f92fc52179da
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-11T13:02:13.205165Z'
  support: context_only
  summary: Active dioxygen identity O2; oxygen exclusion is supported specifically
    for the SG-1 exosporium assays by Soldatova2012.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
assessments:
- assessment_id: mnx-component
  area: grounding
  topic: 'Edge0 and MnxG example: component versus whole complex'
  outcome: supported
  summary: Partial MS identifies MnxE/F/G in the active2013 preparation; MnxF initially
    had a relatively high FDR requiring manual validation. SEC did not establish exact
    subunit stoichiometry. Native A7KBU7/PDB linkage supports a component reference;
    its complete reference matches, while the2024 construct is inactive H340A with
    ten terminal residues unmodeled. The1G/3E/3F assembly is separately scoped. Neither
    source proves isolated wild-type MnxG sufficiency or every historical stock sequence.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-1
  - source-2
  - source-10
  - source-9
- assessment_id: mnx-chemistry
  area: graph
  topic: 'Edges1–8: MnII/MnIII oxidation by recombinant PL-12 Mnx'
  outcome: supported
  summary: Purified preparation assays under oxygenated PP conditions distinguish
    MnII-initiated transient MnIII accumulation and MnIII-initiated oxide formation.
    XANES indicates predominantly MnIV with20–30% lower-valence Mn; EXAFS varies with
    concentration. Fitted spectral pools are operational and the product is not a
    universal pure mineral. Separate XAS and kinetic preparations, partial component
    coverage and lack of native growth/ATP measurements remain explicit.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-1
- assessment_id: exosporium-chemistry
  area: graph
  topic: 'Edges9–18: SG-1 exosporium activities and O2 dependence'
  outcome: supported
  summary: Room-temperature pH7.5 PP assays, native Figures2–5 and component fitting
    support the two oxidation-state routes. Initial fitted oxide/background is nonzero.
    Oxygen exclusion and10mM azide inhibit the reported reactions; MnII controls are
    data-not-shown and MnIII controls are plotted. This establishes an assay requirement,
    not a unique inhibited enzyme/site, complete oxygen-reduction stoichiometry or
    a perturbation result for recombinant PL-12.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-3
  - source-11
  - source-12
- assessment_id: fungal-chemistry
  area: graph
  topic: 'Edges19–23: separate MnP1 protein and peroxide-dependent activity'
  outcome: supported
  summary: The actual thesis chapter5 supports MnP1 assays with MnSO4, malonate and
    peroxide at pH4.5, with MnIII-malonate detection and transient kinetic comparisons.
    Mutant structural illustrations are models, not new structures. The table really
    prints0.1M peroxide; that discrepancy is retained rather than silently corrected.
    Source-stock, expression host and variant contexts are distinguished. No manganese-supported
    fungal growth or bacterial oxide output is inferred.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-8
  - source-7
  - source-6
- assessment_id: mnp-reference
  area: grounding
  topic: MnP1 example and fungal canonical context
  outcome: supported
  summary: Reviewed Q02567 has a378-residue precursor and21-residue signal peptide.
    Mature E35/E39/D179 map to precursor56/60/200. Current Phanerodontia nomenclature
    is retained alongside the source historical name; native metadata retain a residue75S/L
    conflict. OGC101 and OGC107-1 are distinct experimental contexts. Current reference
    and site correspondence are not full experimental-stock authentication.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-8
  - source-4
- assessment_id: hypothesis-boundaries
  area: graph
  topic: Removed universal family and directly observed binuclear-intermediate claims
  outcome: supported
  summary: The2024 inactive H340A structure rationalizes proposed tunnel transit,
    cooperative/binuclear chemistry and condensation. Mn substrate was absent; the
    atomic model started from AlphaFold and metal assignments include alignment-based
    inference. Earlier exosporium site/shuttle models remain alternatives. The broad
    multicopper-oxidase family does not confer this function on every member. These
    uncertainties are retained as an OPEN gap, not declared disproven biology.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-1
  - source-3
  - source-2
  - source-9
  - source-5
- assessment_id: ontology-boundaries
  area: grounding
  topic: Protein/activity separation and operational chemical pools
  outcome: supported
  summary: GO0016689 identifies manganese-peroxidase activity, separate from the MnP1
    protein. Reviewed label-only Mnx complex/MnxG/MnP1 nodes avoid treating an organism-specific
    accession or broad family as universal identity. Exact oxygen and peroxide groundings
    are checked. PP/malonate substrate and product pools are not exact free ions or
    a single mineral species.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-6
  - source-5
  - source-12
  - source-7
  - source-4
  - source-10
- assessment_id: provenance-products
  area: provenance
  topic: Twelve sources, guarded history and generated products
  outcome: supported
  summary: Eleven newly registered objects plus a verified reused dioxygen object
    retain original/object/record hashes and pending local receipts. The native Soldatova
    figure ZIP is task-created packaging, not a publisher supplement. Assessed pixels
    and chapter boundaries are declared; failed retrievals are excluded. Guarded writer/history,
    maintained regeneration, exact product comparisons and source-commit QC passed.
    Pending publication, account budget errors and author self-review are represented
    truthfully.
  target_ids:
  - traitmech:000032
  evidence_ids:
  - source-1
  - source-3
  - source-2
  - source-8
  - source-11
  - source-4
  - source-10
  - source-9
findings: []
actions: []
links:
- research/manganese-oxidation-causal-research-2026-12-11.md
- research/manganese-oxidation-causal-sources-2026-12-11.json
- history/records/manganese_oxidation/2026-12-11T174538Z-codex-3bb2b8.yaml
limitations:
- Representative preparations establish chemistry, not native growth, ATP yield, genetic
  necessity, universal homolog function or a complete cross-taxon electron-transfer
  chain.
- PP- and malonate-bound operational manganese pools are not free-ion identities or
  directly observed protein-bound binuclear intermediates. Oxide products are not
  one universal pure mineral phase.
- MnxG H340A is inactive; the cryo-EM model used an AlphaFold starting model, lacks
  Mn substrate and omits ten terminal residues. Metal assignments and proposed transit/disproportionation/condensation
  include inference.
- Complete original-stock and historical expression-construct authentication remains
  unresolved. Current reference equality is a narrower statement. Native PDB and UniProt
  taxonomy retain different resolution.
- The inspected Youngs chapter is declared this or similar form of the journal publication;
  quotations cite the actual thesis. The printed0.1M peroxide footnote and historical
  MnP residue75 conflict remain unresolved.
- Assessed text/pixels are enumerated in the accompanying report. Soldatova figure
  pixels1,6–8, raw datasets, supplements and the remaining thesis were not assessed.
- All twelve source objects are locally durable with pending publication receipts.
  No Drive publication, inferred license, paid call, author message or independent
  review is claimed.
- Inherited definition, hierarchy, REVIEWED status, Leptothrix example and two definition-context
  references were preserved without new full review; one inherited reference still
  lacks a snippet.
tags:
- microbiology
- manganese-oxidation
- mnx
- peroxidase
- primary-evidence
```
