# Serine arylamidase: representative fungal An-APa reporter hydrolysis

- Review: 20261213T142300Z-serine-arylamidase-anapa-reporter-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T12:24:37Z
- Finished UTC: 2026-12-13T14:23:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess seven nodes and six edges connecting the fungal aminopeptidase family, directly measured Ser-pNA turnover, inferred coproducts and cellular enzyme-production capacity. Separate the historical recombinant preparation, current protein reference, reporter stereochemistry and diagnostic phenotypes.

## Scope And Provenance

Complete maintained record, all graph nodes and edges, definition, versioned protein example, canonical example, evidence, discussions, history and affected products.

Selection: One microbial serine arylamidase record; shared aminopeptidase sources do not merge substrate-specific traits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0f7fc2f70e056ff5dc115e7839aa35c3b7877055.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000172 | data/traits/physiology/serine_arylamidase_activity.yaml | maintained | serine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000172 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000172 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000172 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000172 | Rendered scientific fields agree; clarified definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000172 | Ten native source objects, two linked local PDF text extractions, and eleven exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000172 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000172 | Current A2QUU3 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular seryl-reporter capacity and broad molecular function

identity: supported. Targets: traitmech:000172.

The clarified definition concerns cellular production of enzymes capable of seryl arylamide hydrolysis. IPR034016 supplies a taxon-agnostic N-type aminopeptidase family and GO:0004177 a broad molecular function. Neither is an exact organism-level phenotype equivalent. Identifier, hierarchy, related synonym, PROPOSED status and open external-xref gap are retained.

### Versioned reference and historical fungal preparation

graph: supported. Targets: traitmech:000172.

Edge 0 uses activity of the published F0215-derived recombinant An-APa preparation. A2QUU3 entry 102/sequence 1 is the unreviewed 882-residue CBS513.88 An09g06800 reference, taxon 425011 and UP000006706. The paper reports an 881-residue clone and 100% locus identity. The primer matches reference residues 2–10, consistent with initiator omission, while the complete clone remains unverified. UniProt cites a genome paper rather than Song2020 and does not independently establish Ser-pNA turnover.

### Direct Ser-pNA activity with bounded assay conditions

evidence: supported. Targets: traitmech:000172.

Song2020 cloned An-APa from A. niger CICIM F0215 cDNA, expressed it in Pichia pastoris GS115 with pPIC9K, and purified it by ammonium-sulfate precipitation and size-exclusion chromatography. The panel used 2 mM substrate in 50 mM Tris-HCl pH 7.0, 40 C for ten minutes, monitoring p-nitroaniline at 405 nm. Original Figure 4 gives Ser-pNA activity at 31.2% of Arg-pNA, means and standard errors of three independent experiments. This is not kcat or catalytic efficiency; numerical error bars and enzyme concentration are not inferred.

### Neutral reporter connectivity and inferred coproduct

graph: supported. Targets: traitmech:000172.

Edges 1–4 use the reported seryl-pNA connectivity plus water, free serine CHEBI:17822 and p-nitroaniline CHEBI:17064. Reported connectivity and verified coproduct structures balance C9H13N3O5 and zero formal charge. Stereochemistry is unspecified without implying a racemate or dual-enantiomer activity. Optical reporter release is measured; water consumption and free amino acid are inferred. The chemical reporter node is deliberately ungrounded, with an OPEN graph-anchored identifier discussion. PubChem53371953 is an L-specific connectivity comparator, not the node grounding. A bounded same-connectivity query returned only that candidate; no global absence claim is made. Exact reagent lot, salt, assay-pH speciation and kit equivalence remain unverified.

### Representative capacity without transferring engineered export

graph: supported. Targets: traitmech:000172.

Edge 5 uses microbial enzyme production and direct purified activity to explain cellular capacity. Engineered alpha-factor export in Pichia does not establish native fungal secretion. Inconsistent original-signal wording, predicted metal sites, chelator effects and empty-vector SDS-PAGE do not establish native localization, atomic zinc requirements or Ser-specific negative controls. Separate hydrolysate analyses and proposed debittering do not establish sensory outcomes, native nutrition or growth.

### Distinct diagnostic isolates and commercial panels

evidence: supported. Targets: traitmech:000172.

Amygdalobacter native Table 3 reports serine positivity under API Rapid32A with duplicate biochemical tests. Original Hall page 3428 confirms all eight historical A. cardiffensis isolates positive under API rapid ID32A. Preculture and the separate rapid32S combined assay are distinct from the individual reporter reaction. Exact kit substrate, reaction incubation, threshold and causal enzyme remain unidentified. The retained A. indicium example is separate from fungal An-APa.

### Original PDF evidence and limited identity transfer

completeness: supported. Targets: traitmech:000172.

All nine Song2020 PDF pages were read and visually inspected, including Methods and original Figure 4. The Hall PDF was read in full extracted text and its diagnostic page visually checked; Amygdalobacter native full text and Table 3 were inspected. The present graph remains within those observations. Mammalian APN or ERAP localization, receptor and antigen-processing descriptions are not transferred from the broad family entry to fungal An-APa.

### Verified native sources and exact-commit validation

provenance: supported. Targets: traitmech:000172.

Ten native source objects, two linked local PDF text extractions and eleven short evidence occurrences verify locally. Two registrations and eight reuses remain pending Drive publication; a fresh separate publication canary also failed. Failed retrievals do not prove remote absence. Guarded writer/history, maintained regeneration, focused live A2QUU3 audit and exact-source full QC passed. Recorded CBORG and Context7 budget failures remain explicit; no paid research or independent sign-off is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1007/s10068-020-00813-8; https://link.springer.com/content/pdf/10.1007/s10068-020-00813-8.pdf | supports | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-2 | source:uniprot:A2QUU3-json; https://rest.uniprot.org/uniprotkb/A2QUU3.json | context_only | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-3 | doi:10.1128/jcm.40.9.3427-3431.2002; https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf | supports | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-4 | source:interpro:IPR034016-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034016/ | context_only | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-5 | source:ols:GO:0004177-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177 | context_only | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-6 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-7 | source:ols:CHEBI:17064-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064 | context_only | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-8 | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML | supports | Selected His/Ser assay and diagnostic claims, current-reference metadata and native chemical/family identities rechecked; earlier full-source inspection scope and limitations are retained. |
| source-9 | source:pubchem:CID53371953-properties-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/53371953/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON | context_only | Complete native formula, formal charge, IUPAC name, InChI and stereochemistry inspected for all returned candidates. |
| source-10 | source:ols:CHEBI:17822-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17822 | context_only | Complete native active identity, formula, formal charge, chemical connectivity and unspecified stereochemistry inspected. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, status promotion, PR, merge or outbound message.
- Song2020 was inspected as the complete original nine-page PDF, extracted text and all nine rendered pages. Methods and original Figure 4 directly support Ser-pNA activity at 31.2% of Arg-pNA, means and standard errors of three independent experiments. This relative activity is not kcat or catalytic efficiency; numerical error bars and enzyme concentration are not inferred.
- An-APa was cloned from Aspergillus niger CICIM F0215 cDNA and produced in Pichia pastoris GS115 with pPIC9K, then purified by ammonium-sulfate precipitation and size-exclusion chromatography. The reporter panel used 2 mM substrate, 50 mM Tris-HCl pH 7.0, 40 C for ten minutes and 405 nm absorbance. Exact catalog, salt formulation and reagent stereochemistry were not authenticated.
- Unreviewed A2QUU3 entry 102/sequence 1 is the 882-residue CBS513.88 An09g06800 reference, taxon 425011 and UP000006706. The paper reports an 881-residue F0215 clone with 100% locus identity. The published primer matches reference residues 2–10, consistent with initiator omission, but the full historical clone remains unverified. Native UniProt cites the genome paper rather than Song2020 and is not experimentally reviewed evidence for Ser-pNA turnover.
- IPR034016 is a broad aminopeptidase N-type family, and GO:0004177 is broad function. Neither establishes universal reporter specificity or an exact cellular-trait equivalence. Mammalian APN/ERAP localization, receptor and antigen-processing prose is not transferred to the fungal reference.
- The neutral reported seryl-pNA connectivity plus water balances to free serine CHEBI:17822 and p-nitroaniline CHEBI:17064. The graph leaves reporter stereochemistry unspecified, without claiming a racemate or activity on both enantiomers. Reporter release is measured; net water and free serine are inferred. The reporter node deliberately has no grounding. PubChem53371953 is a stereospecific L-form used only as a connectivity comparator. The bounded same-connectivity query returned that candidate, not a verified exact unspecified-stereochemistry identifier; this does not prove global database absence. An OPEN graph-anchored identifier discussion is retained. Assay-pH speciation and diagnostic-kit equivalence remain unverified.
- Engineered alpha-factor export in Pichia does not establish native fungal secretion. The source has inconsistent original-signal-peptide wording. Empty-vector SDS-PAGE is not a Ser-specific activity control, and predicted metal sites or chelator effects do not establish an atomic mechanism or obligatory zinc loading. Protein-hydrolysate amino-acid analyses are separate from reporter hydrolysis; proposed debittering is not a sensory result. Native knockout necessity, nutrition and growth benefits are not inferred.
- Amygdalobacter native Table 3 places serine positivity under API Rapid32A, with duplicate biochemical tests. Original Hall page 3428 confirms all eight historical A. cardiffensis isolates positive under API rapid ID32A. Preculture conditions and the separate rapid32S combined assay are not assigned to the individual reporter reaction. Exact kit chemistry, incubation, threshold and causal enzyme remain unidentified.
- Ten selected source objects are native originals, with two linked local PDF text extractions. Eleven short evidence occurrences verify locally. Two registrations and eight reuses remain pending Drive publication. Failed retrievals do not establish remote absence, and original water retrieval time remains unknown. Raw licensed or full publication texts are not copied into public Git.
- Retained cohort Valency and Tavily probes and the fresh histidine/serine Context7 probe failed with budget errors; native public sources, web discovery, primary API documentation and the configured literature workflow supplied the evidence. The later single-source Drive retry also failed and left its receipt pending. No library pin, timeout, allowlist or credential was changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T142300Z-serine-arylamidase-anapa-reporter-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Serine arylamidase: representative fungal An-APa reporter hydrolysis'
started_at: '2026-12-13T12:24:37Z'
finished_at: '2026-12-13T14:23:00Z'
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
summary: Assess seven nodes and six edges connecting the fungal aminopeptidase family,
  directly measured Ser-pNA turnover, inferred coproducts and cellular enzyme-production
  capacity. Separate the historical recombinant preparation, current protein reference,
  reporter stereochemistry and diagnostic phenotypes.
source:
  git_revision: 0f7fc2f70e056ff5dc115e7839aa35c3b7877055
  state: git_commit
  inputs:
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
    sha256: 2af28ad8cbad0a360178d960910486e0bca4d7445346e11c183a9d3c52549af0
    role: context
  - path: app/dashboard/priority.json
    sha256: 75fffe8dd073224b0ad71614f564b10c76333583a51252cb88a366c1c02d3489
    role: context
  - path: app/discussions/data.js
    sha256: 4ce158ead60e017f56f4afed903f72c2e30e2b92c5d69182368e50b230211029
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/histidine_arylamidase_activity.yaml
    sha256: def33671082a88fe71a20101a354f61c6be553ea0ccd58c57cb9dd4dbd7bc68a
    role: context
  - path: data/traits/physiology/serine_arylamidase_activity.yaml
    sha256: 141b085c1e2a853b5c8887639b78a43df8f93188429ce364c4038510b84b5f68
    role: target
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
  - path: history/records/serine_arylamidase_activity/2026-12-13T140423Z-codex-264e01.yaml
    sha256: 7218f0a95441cc6860aaaa27d52074982ae9a6a2e5f8a28608f055e7e20a5e61
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: d198d3d62629ea257a5604ff5aaeaa0386c1b8a3e228ffbc8d4ff0d43f2e1bb8
    role: context
  - path: pages/category/physiology.html
    sha256: 0f15a49968d896ef65cb195e919323dfbed28e6eb8e4705c2e51dd48160191a5
    role: context
  - path: pages/data/traits.json
    sha256: 4841d74cb7d701b29d85f2b736c27baa1e0aed318cf7ae33fb5c1d903d6e012f
    role: context
  - path: pages/traits/physiology/serine_arylamidase_activity.html
    sha256: 5d9e817ab532ad041628b70139be9765a80f18aebe22e98d456cfbf335564ede
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9f7c69b773f83b6b261a7502bfb878b84576704a51ec26c8fab87b89d3153706
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a9300b6f43facee7b62441087dda89021e7793ecd15ab8edb80d9075133e5760
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c7a1678fa9b69d73dd80ff3c0ac339cfe9978011e044c0f3a5bd0b7e4851ad37
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 053e9d1f8f778605fc152f5d35a1abc48d5c0a3c0e122adaa1f8579e58d1f97b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 6bfc7576a26f35ae26e6e0eb17fc5345ab837605d1b91f97ac9199175248a0ff
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d55cebdcd1b1829d3f52fada06c813766db9dba3e9eb30f368c5c99d4d11a8f5
    role: context
  - path: research/serine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 1465bed19ac3bcbf0a91b8a0a120afb4b477374a3a3ecf43fb5e4c1c53817e18
    role: context
  - path: research/serine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 1d48cc07b454500a68d109d41b9d84c2347d9e92f6e66bd46b94fe0df8a252b9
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
- target_id: traitmech:000172
  path: data/traits/physiology/serine_arylamidase_activity.yaml
  label: serine arylamidase activity
  kind: maintained
  ownership_note: Guarded curation and append-only history. Definition clarified without
    changing identifier, hierarchy, synonym, prior history or PROPOSED disposition.
scope:
  description: Complete maintained record, all graph nodes and edges, definition,
    versioned protein example, canonical example, evidence, discussions, history and
    affected products.
  selection: One microbial serine arylamidase record; shared aminopeptidase sources
    do not merge substrate-specific traits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000172
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Raw assay measurements and complete historical F0215 clone; Hall pages
      other than the diagnostic page were read as extracted text; Amygdalobacter original
      PDF and supplements.
  - target: Unestablished physiology
    reason: Exact reporter stereoisomer, native fungal export or knockout necessity,
      universal homolog specificity, diagnostic-isolate causal genes, atomic metal
      mechanism, sensory debittering, native nutrition or growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000172
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000172
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000172
  command: uv run --offline python .temp/causal-20261210/inspect_ser_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; clarified definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000172
  command: uv run --offline python .temp/causal-20261210/verify_ser_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Ten native source objects, two linked local PDF text extractions, and eleven
    exact evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000172
  command: uv run --offline python .temp/causal-20261210/verify_ser_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000172
  command: uv run --offline python .temp/causal-20261210/check_ser_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current A2QUU3 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000172
  command: uv run --offline python .temp/causal-20261210/run_ser_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1007/s10068-020-00813-8
  locator: https://link.springer.com/content/pdf/10.1007/s10068-020-00813-8.pdf
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: supports
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: 17b5a9ea0c318723ceeb82b9335392112e522cfab2435ab0373d77f5e633d060
- evidence_id: source-2
  kind: database
  reference: source:uniprot:A2QUU3-json
  locator: https://rest.uniprot.org/uniprotkb/A2QUU3.json
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: context_only
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: e93e40ea9fc99d775cb6d1f60b353c5c616a5ab573e4edbfef6e7b65f14dc75c
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/jcm.40.9.3427-3431.2002
  locator: https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: supports
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: d36954c65c0f8f12729d10a87be9517848bffc7df4bbade9d37394724f55b0ec
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR034016-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034016/
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: context_only
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: cfcf2033b2fbc63082d6fe0eae4046446110027a63eaa93294ec45ffd4113b9d
- evidence_id: source-5
  kind: database
  reference: source:ols:GO:0004177-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: context_only
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: 61b8c055c6409d97031fc35187adff238bd9155561a4a4e8355f62af11b23605
- evidence_id: source-6
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: context_only
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI:17064-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: context_only
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: 81a91307e2ec25be14d8068188d5d630f7900de3accdec6027eecd56a35ad50a
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
  accessed_at: '2026-12-13T12:24:06.085802Z'
  support: supports
  summary: Selected His/Ser assay and diagnostic claims, current-reference metadata
    and native chemical/family identities rechecked; earlier full-source inspection
    scope and limitations are retained.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: source-9
  kind: database
  reference: source:pubchem:CID53371953-properties-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/53371953/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  accessed_at: '2026-12-13T12:19:40.143723Z'
  support: context_only
  summary: Complete native formula, formal charge, IUPAC name, InChI and stereochemistry
    inspected for all returned candidates.
  snapshot_sha256: 2d912934d90034b46b850b7eb0479bd76c1e21ce9a1d6cea36c5cb4f3b746b25
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI:17822-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17822
  accessed_at: '2026-12-13T12:14:29.701381Z'
  support: context_only
  summary: Complete native active identity, formula, formal charge, chemical connectivity
    and unspecified stereochemistry inspected.
  snapshot_sha256: c4eb055992405f8e8c03eb6d4ecee1578a734e96e41d71c3e137e509e4484d56
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular seryl-reporter capacity and broad molecular function
  outcome: supported
  summary: The clarified definition concerns cellular production of enzymes capable
    of seryl arylamide hydrolysis. IPR034016 supplies a taxon-agnostic N-type aminopeptidase
    family and GO:0004177 a broad molecular function. Neither is an exact organism-level
    phenotype equivalent. Identifier, hierarchy, related synonym, PROPOSED status
    and open external-xref gap are retained.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-1
  - source-4
  - source-5
  - source-8
- assessment_id: protein
  area: graph
  topic: Versioned reference and historical fungal preparation
  outcome: supported
  summary: Edge 0 uses activity of the published F0215-derived recombinant An-APa
    preparation. A2QUU3 entry 102/sequence 1 is the unreviewed 882-residue CBS513.88
    An09g06800 reference, taxon 425011 and UP000006706. The paper reports an 881-residue
    clone and 100% locus identity. The primer matches reference residues 2–10, consistent
    with initiator omission, while the complete clone remains unverified. UniProt
    cites a genome paper rather than Song2020 and does not independently establish
    Ser-pNA turnover.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-1
  - source-2
  - source-4
- assessment_id: assay
  area: evidence
  topic: Direct Ser-pNA activity with bounded assay conditions
  outcome: supported
  summary: Song2020 cloned An-APa from A. niger CICIM F0215 cDNA, expressed it in
    Pichia pastoris GS115 with pPIC9K, and purified it by ammonium-sulfate precipitation
    and size-exclusion chromatography. The panel used 2 mM substrate in 50 mM Tris-HCl
    pH 7.0, 40 C for ten minutes, monitoring p-nitroaniline at 405 nm. Original Figure
    4 gives Ser-pNA activity at 31.2% of Arg-pNA, means and standard errors of three
    independent experiments. This is not kcat or catalytic efficiency; numerical error
    bars and enzyme concentration are not inferred.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-1
- assessment_id: chemistry
  area: graph
  topic: Neutral reporter connectivity and inferred coproduct
  outcome: supported
  summary: Edges 1–4 use the reported seryl-pNA connectivity plus water, free serine
    CHEBI:17822 and p-nitroaniline CHEBI:17064. Reported connectivity and verified
    coproduct structures balance C9H13N3O5 and zero formal charge. Stereochemistry
    is unspecified without implying a racemate or dual-enantiomer activity. Optical
    reporter release is measured; water consumption and free amino acid are inferred.
    The chemical reporter node is deliberately ungrounded, with an OPEN graph-anchored
    identifier discussion. PubChem53371953 is an L-specific connectivity comparator,
    not the node grounding. A bounded same-connectivity query returned only that candidate;
    no global absence claim is made. Exact reagent lot, salt, assay-pH speciation
    and kit equivalence remain unverified.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-1
  - source-9
  - source-10
  - source-6
  - source-7
- assessment_id: phenotype
  area: graph
  topic: Representative capacity without transferring engineered export
  outcome: supported
  summary: Edge 5 uses microbial enzyme production and direct purified activity to
    explain cellular capacity. Engineered alpha-factor export in Pichia does not establish
    native fungal secretion. Inconsistent original-signal wording, predicted metal
    sites, chelator effects and empty-vector SDS-PAGE do not establish native localization,
    atomic zinc requirements or Ser-specific negative controls. Separate hydrolysate
    analyses and proposed debittering do not establish sensory outcomes, native nutrition
    or growth.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-1
  - source-2
- assessment_id: diagnostics
  area: evidence
  topic: Distinct diagnostic isolates and commercial panels
  outcome: supported
  summary: Amygdalobacter native Table 3 reports serine positivity under API Rapid32A
    with duplicate biochemical tests. Original Hall page 3428 confirms all eight historical
    A. cardiffensis isolates positive under API rapid ID32A. Preculture and the separate
    rapid32S combined assay are distinct from the individual reporter reaction. Exact
    kit substrate, reaction incubation, threshold and causal enzyme remain unidentified.
    The retained A. indicium example is separate from fungal An-APa.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-8
  - source-3
- assessment_id: source-boundaries
  area: completeness
  topic: Original PDF evidence and limited identity transfer
  outcome: supported
  summary: All nine Song2020 PDF pages were read and visually inspected, including
    Methods and original Figure 4. The Hall PDF was read in full extracted text and
    its diagnostic page visually checked; Amygdalobacter native full text and Table
    3 were inspected. The present graph remains within those observations. Mammalian
    APN or ERAP localization, receptor and antigen-processing descriptions are not
    transferred from the broad family entry to fungal An-APa.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-1
  - source-3
  - source-8
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Verified native sources and exact-commit validation
  outcome: supported
  summary: Ten native source objects, two linked local PDF text extractions and eleven
    short evidence occurrences verify locally. Two registrations and eight reuses
    remain pending Drive publication; a fresh separate publication canary also failed.
    Failed retrievals do not prove remote absence. Guarded writer/history, maintained
    regeneration, focused live A2QUU3 audit and exact-source full QC passed. Recorded
    CBORG and Context7 budget failures remain explicit; no paid research or independent
    sign-off is claimed.
  target_ids:
  - traitmech:000172
  evidence_ids:
  - source-1
  - source-3
  - source-2
  - source-6
findings: []
actions: []
links:
- research/serine_arylamidase_activity-causal-sources-2026-12-13.json
- research/serine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/serine_arylamidase_activity/2026-12-13T140423Z-codex-264e01.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  status promotion, PR, merge or outbound message.
- Song2020 was inspected as the complete original nine-page PDF, extracted text and
  all nine rendered pages. Methods and original Figure 4 directly support Ser-pNA
  activity at 31.2% of Arg-pNA, means and standard errors of three independent experiments.
  This relative activity is not kcat or catalytic efficiency; numerical error bars
  and enzyme concentration are not inferred.
- An-APa was cloned from Aspergillus niger CICIM F0215 cDNA and produced in Pichia
  pastoris GS115 with pPIC9K, then purified by ammonium-sulfate precipitation and
  size-exclusion chromatography. The reporter panel used 2 mM substrate, 50 mM Tris-HCl
  pH 7.0, 40 C for ten minutes and 405 nm absorbance. Exact catalog, salt formulation
  and reagent stereochemistry were not authenticated.
- Unreviewed A2QUU3 entry 102/sequence 1 is the 882-residue CBS513.88 An09g06800 reference,
  taxon 425011 and UP000006706. The paper reports an 881-residue F0215 clone with
  100% locus identity. The published primer matches reference residues 2–10, consistent
  with initiator omission, but the full historical clone remains unverified. Native
  UniProt cites the genome paper rather than Song2020 and is not experimentally reviewed
  evidence for Ser-pNA turnover.
- IPR034016 is a broad aminopeptidase N-type family, and GO:0004177 is broad function.
  Neither establishes universal reporter specificity or an exact cellular-trait equivalence.
  Mammalian APN/ERAP localization, receptor and antigen-processing prose is not transferred
  to the fungal reference.
- The neutral reported seryl-pNA connectivity plus water balances to free serine CHEBI:17822
  and p-nitroaniline CHEBI:17064. The graph leaves reporter stereochemistry unspecified,
  without claiming a racemate or activity on both enantiomers. Reporter release is
  measured; net water and free serine are inferred. The reporter node deliberately
  has no grounding. PubChem53371953 is a stereospecific L-form used only as a connectivity
  comparator. The bounded same-connectivity query returned that candidate, not a verified
  exact unspecified-stereochemistry identifier; this does not prove global database
  absence. An OPEN graph-anchored identifier discussion is retained. Assay-pH speciation
  and diagnostic-kit equivalence remain unverified.
- Engineered alpha-factor export in Pichia does not establish native fungal secretion.
  The source has inconsistent original-signal-peptide wording. Empty-vector SDS-PAGE
  is not a Ser-specific activity control, and predicted metal sites or chelator effects
  do not establish an atomic mechanism or obligatory zinc loading. Protein-hydrolysate
  amino-acid analyses are separate from reporter hydrolysis; proposed debittering
  is not a sensory result. Native knockout necessity, nutrition and growth benefits
  are not inferred.
- Amygdalobacter native Table 3 places serine positivity under API Rapid32A, with
  duplicate biochemical tests. Original Hall page 3428 confirms all eight historical
  A. cardiffensis isolates positive under API rapid ID32A. Preculture conditions and
  the separate rapid32S combined assay are not assigned to the individual reporter
  reaction. Exact kit chemistry, incubation, threshold and causal enzyme remain unidentified.
- Ten selected source objects are native originals, with two linked local PDF text
  extractions. Eleven short evidence occurrences verify locally. Two registrations
  and eight reuses remain pending Drive publication. Failed retrievals do not establish
  remote absence, and original water retrieval time remains unknown. Raw licensed
  or full publication texts are not copied into public Git.
- Retained cohort Valency and Tavily probes and the fresh histidine/serine Context7
  probe failed with budget errors; native public sources, web discovery, primary API
  documentation and the configured literature workflow supplied the evidence. The
  later single-source Drive retry also failed and left its receipt pending. No library
  pin, timeout, allowlist or credential was changed.
tags:
- microbiology
- serine-arylamidase
- aminopeptidase
- reporter-hydrolysis
```
