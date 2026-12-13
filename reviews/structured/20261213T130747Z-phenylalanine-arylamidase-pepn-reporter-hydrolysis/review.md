# Phenylalanine arylamidase: representative bacterial PepN reporter hydrolysis

- Review: 20261213T130747Z-phenylalanine-arylamidase-pepn-reporter-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T12:01:11Z
- Finished UTC: 2026-12-13T13:07:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess seven nodes and six edges connecting recombinant ES114 PepN, directly measured Phe-AMC turnover, inferred coproducts and cellular enzyme-production capacity. Keep reporter stereochemistry, historical constructs, source representations and diagnostic phenotypes within their verified bounds.

## Scope And Provenance

Complete maintained record, all graph nodes and edges, definition, versioned protein example, canonical example, evidence, discussions, history and affected products.

Selection: One microbial phenylalanine arylamidase record. Shared aminopeptidase sources do not merge substrate-specific traits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a9e7ae7ace7389c20022dc70792428851f375c62.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000168 | data/traits/physiology/phenylalanine_arylamidase_activity.yaml | maintained | phenylalanine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000168 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000168 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000168 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000168 | Rendered scientific fields agree; clarified definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000168 | Ten objects, including one derived primary-text representation, and eleven exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000168 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000168 | Current Q5E5B9 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular phenylalanyl-reporter capacity and broad molecular function

identity: supported. Targets: traitmech:000168.

The clarified definition concerns production of enzymes capable of phenylalanyl arylamide hydrolysis. IPR012779 supplies a taxon-agnostic M1 PepN family and GO:0004177 a broad aminopeptidase function. Neither is an exact organism-level phenotype equivalent. Identifier, hierarchy, related synonym, PROPOSED status and open external-xref gap are retained.

### Versioned ES114 reference and historical recombinant preparation

graph: supported. Targets: traitmech:000168.

Edge 0 uses primary recombinant PepN activity. Unreviewed Q5E5B9 entry 112/sequence 1 is an 867-residue ES114 VF_1282/pepN reference, taxon 312309 and UP000000537. Native GO evidence cites PMID22636772. The paper reports seven MALDI peptides covering 17% of the protein, not full independent historical-clone authentication. The reference is a protein example, not the family node grounding.

### Direct Phe-AMC kinetics and bounded assay conditions

evidence: supported. Targets: traitmech:000168.

The paper expressed ES114 PepN in E. coli BL21(DE3) with pET26b(+) and purified it to greater than 95% purity. Table 1 gives Phe-AMC Km 60 +/- 13 micromolar and kcat 6.5 +/- 1.6 per second, three trials with standard errors. Conditions were 24 C, 20 mM Tris-Cl pH 7.5, 1.1 nM enzyme, 3 mL and 1 cm cuvette, excitation 365 nm/emission 440 nm, free-AMC standards and pre-enzyme background. The Leu-specific concentration range and inconsistent prose substrate ranking are excluded.

### Reporter connectivity without unsupported stereochemical assignment

graph: supported. Targets: traitmech:000168.

Edges 1–4 use neutral PubChem:4121733 plus water, free phenylalanine CHEBI:28044 and AMC CHEBI:51771. The balanced equation totals C19H20N2O4 and zero formal charge. Native structure contains no trifluoroacetate despite a web display title. Stereochemistry remains unspecified without a claim of racemate or dual-enantiomer activity. Optical AMC release is measured, while free amino acid and net water are inferred; reagent lot, salt and assay-pH speciation are not authenticated.

### Representative capacity with no transfer of Leu-specific genetics

graph: supported. Targets: traitmech:000168.

Edge 5 uses production and purified activity of a microbial protein to explain a representative cellular capacity. Native knockout, complementation, localization, fractionation and colonization assays used Leu-AMC and do not establish Phe-specific native necessity. No universal family specificity, atomic mechanism, required metal, native nutritional or growth edge is inferred.

### Distinct panels and isolate observations

evidence: supported. Targets: traitmech:000168.

Native Amygdalobacter Table 3 reports phenylalanine positivity under API Rapid32A with duplicate biochemical tests. Original Hall page 3428 confirms all eight historical A. cardiffensis isolates positive under API rapid ID32A. Its separate rapid32S combined arylamidase assay is not the individual row. Preculture conditions are distinct from reaction conditions; exact kit substrate, threshold and causal enzyme remain unidentified. The retained A. indicium example is separate from the ES114 enzyme assay.

### Publisher text, native diagnostic sources and original-material limits

completeness: supported. Targets: traitmech:000168.

The primary kinetic evidence is an archived publisher-text extraction with Methods, Results and Tables 1 and 2; native PDF and original figure pixels were unavailable. The linked correction concerns funding. Hall was read as complete extracted PDF text with its diagnostic page visually checked; Amygdalobacter native full text and Table 3 were inspected. The graph claims only the bounded findings available in these representations.

### Verified sources and exact-commit validation

provenance: supported. Targets: traitmech:000168.

Ten objects comprise nine native originals and one derived publisher-text representation, plus a linked local Hall PDF extraction. Eleven short exact evidence occurrences verify locally. Five registrations and five reuses remain pending Drive publication; failed lookups do not prove remote absence. Guarded writer/history, maintained regeneration, focused live Q5E5B9 audit and full exact-source QC passed. Retained CBORG and Context7 failures are reported honestly; no paid research or independent sign-off is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:web:fidopiastis2012-pepn-publisher-fulltext; https://journals.asm.org/doi/10.1128/jb.00108-12 | supports | Read captured main-body publisher text, Methods, Results, Discussion, Tables1/2 and the linked funding-only correction. Native PDF, original figure pixels and full historical construct sequence are unavailable. |
| source-2 | source:uniprot:Q5E5B9-json; https://rest.uniprot.org/uniprotkb/Q5E5B9.json | context_only | Native accession, status, versions, complete sequence, organism, gene/locus, references, comments, features and relevant proteome/EMBL/RefSeq/GO/InterPro cross-references inspected. |
| source-3 | source:pubchem:CID4121733-properties-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/4121733/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON | context_only | Complete native identity, active status where supplied, formula, formal charge, chemical connectivity and unspecified stereochemistry inspected. |
| source-4 | source:ols:CHEBI:28044-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28044 | context_only | Complete native identity, active status where supplied, formula, formal charge, chemical connectivity and unspecified stereochemistry inspected. |
| source-5 | doi:10.1128/jcm.40.9.3427-3431.2002; https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf | supports | Read all five pages of local Poppler text and visually inspected original page2 containing the diagnostic result. Figure pixels on pages3/4 and table pixels on page5 were not inspected or used as graph evidence. |
| source-6 | source:interpro:IPR012779-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/ | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-7 | source:ols:GO:0004177-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177 | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-8 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-9 | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML | supports | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-10 | source:ols:CHEBI:51771-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A51771 | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, status promotion, PR, merge or outbound message.
- Fidopiastis2012 was inspected as archived publisher-text extraction covering Methods, Results and Tables 1 and 2. Native PDF and original figure pixels were unavailable. The linked 2013 correction concerns funding. No raw assays or full historical construct sequence were inspected.
- The recombinant ES114 VF_1282 PepN preparation was expressed in E. coli BL21(DE3) with pET26b(+) and purified to greater than 95% purity. Table 1 reports Phe-AMC Km 60 +/- 13 micromolar and kcat 6.5 +/- 1.6 per second, three trials with standard errors. These are the explicit Phe row, not a reconstructed substrate ranking. The prose ranking conflicts with the table and is excluded.
- AMC kinetics used 24 C, 20 mM Tris-Cl pH 7.5, 1.1 nM enzyme, 3 mL and a 1 cm cuvette, excitation 365 nm/emission 440 nm, free-AMC calibration and pre-enzyme background. The stated 3.33–600 micromolar concentration range is for Leu-AMC and is not assigned to Phe. Native knockout, complementation, localization and colonization assays used Leu-AMC; no Phe-specific native necessity or colonization edge is asserted.
- Unreviewed Q5E5B9 entry 112/sequence 1 is the 867-residue ES114 VF_1282/pepN reference, taxon 312309, proteome UP000000537. Native GO evidence cites PMID22636772. The source reports seven MALDI peptides covering 17% of the protein; full historical-clone identity is not independently authenticated. IPR012779 is a family and GO:0004177 is broad function, not universal reporter specificity or exact cellular-phenotype equivalence.
- PubChem:4121733 plus water balances to free phenylalanine CHEBI:28044 and AMC CHEBI:51771. The native neutral formula and InChI contain no trifluoroacetate despite a misleading web display title. Stereochemistry remains unspecified because the paper does not authenticate a reagent stereoisomer; this does not assert a racemate or activity on both enantiomers. Reporter release is measured; free amino acid and water consumption are inferred. Exact lot, salt formulation, assay-pH speciation and diagnostic-kit equivalence remain unverified.
- Native Amygdalobacter Table 3 reports phenylalanine positivity under API Rapid32A, with duplicate biochemical testing. Hall2002 original page 3428 confirms all eight historical A. cardiffensis isolates positive under API rapid ID32A. Preculture conditions and the separate rapid32S combined arylamidase result are not transferred to this row. Exact kit reporter, incubation, threshold and causal enzyme remain unidentified.
- Ten selected source objects comprise nine native originals and one derived publisher-text representation, plus a linked local Hall PDF text extraction. Eleven short evidence occurrences verify locally. Five registrations and five reuses remain pending Drive publication. Failed retrievals do not establish remote absence, and the original water retrieval time remains unknown.
- Cohort Valency and Tavily probes returned budget failures. Historical Context7 probes for the reused APIs, including the parent-component query, also failed; primary API documentation and native responses supply the relevant implementation evidence. No library pin, timeout, allowlist or credential was changed.
- No atomic catalytic cycle, obligatory metal, homolog-wide specificity, native nutritional benefit or growth effect is inferred. The external ontology xref gap and PROPOSED disposition remain unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T130747Z-phenylalanine-arylamidase-pepn-reporter-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Phenylalanine arylamidase: representative bacterial PepN reporter hydrolysis'
started_at: '2026-12-13T12:01:11Z'
finished_at: '2026-12-13T13:07:47Z'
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
summary: Assess seven nodes and six edges connecting recombinant ES114 PepN, directly
  measured Phe-AMC turnover, inferred coproducts and cellular enzyme-production capacity.
  Keep reporter stereochemistry, historical constructs, source representations and
  diagnostic phenotypes within their verified bounds.
source:
  git_revision: a9e7ae7ace7389c20022dc70792428851f375c62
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
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: fafa98c94eaaa7fd628e263ef4dc194b95a7b2ec31594b78b2c75b6c42db3f3e
    role: context
  - path: app/dashboard/priority.json
    sha256: 34a301ce30b10752c5b037dc3fb74fba0f7cd33a7725f1c0bc0bc0adfb2888cd
    role: context
  - path: app/discussions/data.js
    sha256: ee1b095605d849a21e3ac3afdd2f72dc2a11ffcbaf1a4305303afe56158c2b8b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/phenylalanine_arylamidase_activity.yaml
    sha256: 13df390a7be7f8faa62ac29c28aa329be3f5aacd6b9a7691c9adad5fd7290b26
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
  - path: history/records/phenylalanine_arylamidase_activity/2026-12-13T124338Z-codex-c7b807.yaml
    sha256: ea695081e6195fc6314f015fadb54eb094bc34e5c75c8856e861012e1c3c19c5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 9dfd588355b098de1096cdc72e0454bfecc7577802a46cd7bb9bac7d19a1ffd4
    role: context
  - path: pages/category/physiology.html
    sha256: ed0512672e84e157032a75c0900d5d12a0c724b17ddaf457eecc6f40b9fdb844
    role: context
  - path: pages/data/traits.json
    sha256: a317fcf577c591d839db5fb34884f90dca4d1fa471346e5c17730d27f66e08c0
    role: context
  - path: pages/traits/physiology/phenylalanine_arylamidase_activity.html
    sha256: c78396211400be1833541876a5da424857ec757afaccf8e50b76e11eb0407213
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8ab931795c107435f77f53b27c3c9e29298a9af085fdb025a4c789e132091d01
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 779ea2108db21f709350eacefe28b441206805c0af4ca355c3d4cf4be39e84a5
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b9ddbeac32f05b6dd144d20115e66a25970a4f508ada1dd29baa92fe1f5dfa39
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2bfe8f7235719c2d486988ecd8249cc358ebb4e399b5eca510b8a7958b1ba17
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 27105db1094f0acd5eb6dde20fb0b57e468d91ec354bbce333b9251b65113dd6
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: ca9c89e08c8b1accf7bdd22688e2340c6f3a881278a8c078b9c7a457d776b0dc
    role: context
  - path: research/phenylalanine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 432be17883bb2f26d8f680ea34d2540c08ca1cca4f97654b65f8ee95b5191d62
    role: context
  - path: research/phenylalanine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 861d6d3a133810b46a105d19b4988d341186a07fe88d8f4c33b9f8a4bd4c05c0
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
- target_id: traitmech:000168
  path: data/traits/physiology/phenylalanine_arylamidase_activity.yaml
  label: phenylalanine arylamidase activity
  kind: maintained
  ownership_note: Guarded curation and append-only history. Definition clarified without
    changing identifier, hierarchy, synonyms, prior history or PROPOSED disposition.
scope:
  description: Complete maintained record, all graph nodes and edges, definition,
    versioned protein example, canonical example, evidence, discussions, history and
    affected products.
  selection: One microbial phenylalanine arylamidase record. Shared aminopeptidase
    sources do not merge substrate-specific traits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000168
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Fidopiastis native PDF and original figure pixels, raw assays and full
      historical clone; Hall original pages other than the diagnostic page were read
      as extracted text; Amygdalobacter original PDF and supplements.
  - target: Unestablished physiology
    reason: Phe-specific native knockout effects, universal homolog specificity, exact
      reagent stereoisomer, causal enzyme in diagnostic isolates, atomic catalysis,
      obligatory metal, native nutrition, colonization or growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000168
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000168
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000168
  command: uv run --offline python .temp/causal-20261210/inspect_phe_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; clarified definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000168
  command: uv run --offline python .temp/causal-20261210/verify_phe_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Ten objects, including one derived primary-text representation, and eleven
    exact evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000168
  command: uv run --offline python .temp/causal-20261210/verify_phe_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000168
  command: uv run --offline python .temp/causal-20261210/check_phe_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current Q5E5B9 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000168
  command: uv run --offline python .temp/causal-20261210/run_phe_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:web:fidopiastis2012-pepn-publisher-fulltext
  locator: https://journals.asm.org/doi/10.1128/jb.00108-12
  accessed_at: '2026-12-13T11:38:28.205184Z'
  support: supports
  summary: Read captured main-body publisher text, Methods, Results, Discussion, Tables1/2
    and the linked funding-only correction. Native PDF, original figure pixels and
    full historical construct sequence are unavailable.
  snapshot_sha256: 59d7715750d6e262a70c91a693289727eb6ff843ae171dafdb6f85cdd55e74fd
- evidence_id: source-2
  kind: database
  reference: source:uniprot:Q5E5B9-json
  locator: https://rest.uniprot.org/uniprotkb/Q5E5B9.json
  accessed_at: '2026-12-13T11:31:48.804060Z'
  support: context_only
  summary: Native accession, status, versions, complete sequence, organism, gene/locus,
    references, comments, features and relevant proteome/EMBL/RefSeq/GO/InterPro cross-references
    inspected.
  snapshot_sha256: 85c21dd7738f014a411abc8680a5bb41230ad80ca69d011f028dd7b813691609
- evidence_id: source-3
  kind: database
  reference: source:pubchem:CID4121733-properties-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/4121733/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  accessed_at: '2026-12-13T12:00:23.180079Z'
  support: context_only
  summary: Complete native identity, active status where supplied, formula, formal
    charge, chemical connectivity and unspecified stereochemistry inspected.
  snapshot_sha256: e8ae44333384a2f6ce12148e4f1a4d59215a429dbca08db77e5e73c9cf8ef393
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI:28044-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28044
  accessed_at: '2026-12-13T12:00:24.383608Z'
  support: context_only
  summary: Complete native identity, active status where supplied, formula, formal
    charge, chemical connectivity and unspecified stereochemistry inspected.
  snapshot_sha256: 86adc061d2ee94f4f98186ea7ec7e2afc6f4aac9059b7ad6c604254e94a3d503
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/jcm.40.9.3427-3431.2002
  locator: https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf
  accessed_at: '2026-12-13T11:42:09.464660Z'
  support: supports
  summary: Read all five pages of local Poppler text and visually inspected original
    page2 containing the diagnostic result. Figure pixels on pages3/4 and table pixels
    on page5 were not inspected or used as graph evidence.
  snapshot_sha256: d36954c65c0f8f12729d10a87be9517848bffc7df4bbade9d37394724f55b0ec
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR012779-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 618e8f2177d3ba687e51655ed4743a8312f47ad90ee54604bccbcbbba58eeb6e
- evidence_id: source-7
  kind: database
  reference: source:ols:GO:0004177-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 61b8c055c6409d97031fc35187adff238bd9155561a4a4e8355f62af11b23605
- evidence_id: source-8
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: supports
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI:51771-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A51771
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 75c39b49d3800297bbd3213782764a61c153d8a19e9522d1f911659d173bc864
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular phenylalanyl-reporter capacity and broad molecular function
  outcome: supported
  summary: The clarified definition concerns production of enzymes capable of phenylalanyl
    arylamide hydrolysis. IPR012779 supplies a taxon-agnostic M1 PepN family and GO:0004177
    a broad aminopeptidase function. Neither is an exact organism-level phenotype
    equivalent. Identifier, hierarchy, related synonym, PROPOSED status and open external-xref
    gap are retained.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-1
  - source-6
  - source-7
  - source-9
- assessment_id: protein
  area: graph
  topic: Versioned ES114 reference and historical recombinant preparation
  outcome: supported
  summary: Edge 0 uses primary recombinant PepN activity. Unreviewed Q5E5B9 entry
    112/sequence 1 is an 867-residue ES114 VF_1282/pepN reference, taxon 312309 and
    UP000000537. Native GO evidence cites PMID22636772. The paper reports seven MALDI
    peptides covering 17% of the protein, not full independent historical-clone authentication.
    The reference is a protein example, not the family node grounding.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-1
  - source-2
  - source-6
- assessment_id: assay
  area: evidence
  topic: Direct Phe-AMC kinetics and bounded assay conditions
  outcome: supported
  summary: The paper expressed ES114 PepN in E. coli BL21(DE3) with pET26b(+) and
    purified it to greater than 95% purity. Table 1 gives Phe-AMC Km 60 +/- 13 micromolar
    and kcat 6.5 +/- 1.6 per second, three trials with standard errors. Conditions
    were 24 C, 20 mM Tris-Cl pH 7.5, 1.1 nM enzyme, 3 mL and 1 cm cuvette, excitation
    365 nm/emission 440 nm, free-AMC standards and pre-enzyme background. The Leu-specific
    concentration range and inconsistent prose substrate ranking are excluded.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-1
- assessment_id: chemistry
  area: graph
  topic: Reporter connectivity without unsupported stereochemical assignment
  outcome: supported
  summary: Edges 1–4 use neutral PubChem:4121733 plus water, free phenylalanine CHEBI:28044
    and AMC CHEBI:51771. The balanced equation totals C19H20N2O4 and zero formal charge.
    Native structure contains no trifluoroacetate despite a web display title. Stereochemistry
    remains unspecified without a claim of racemate or dual-enantiomer activity. Optical
    AMC release is measured, while free amino acid and net water are inferred; reagent
    lot, salt and assay-pH speciation are not authenticated.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-8
  - source-10
- assessment_id: phenotype
  area: graph
  topic: Representative capacity with no transfer of Leu-specific genetics
  outcome: supported
  summary: Edge 5 uses production and purified activity of a microbial protein to
    explain a representative cellular capacity. Native knockout, complementation,
    localization, fractionation and colonization assays used Leu-AMC and do not establish
    Phe-specific native necessity. No universal family specificity, atomic mechanism,
    required metal, native nutritional or growth edge is inferred.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-1
  - source-2
- assessment_id: diagnostics
  area: evidence
  topic: Distinct panels and isolate observations
  outcome: supported
  summary: Native Amygdalobacter Table 3 reports phenylalanine positivity under API
    Rapid32A with duplicate biochemical tests. Original Hall page 3428 confirms all
    eight historical A. cardiffensis isolates positive under API rapid ID32A. Its
    separate rapid32S combined arylamidase assay is not the individual row. Preculture
    conditions are distinct from reaction conditions; exact kit substrate, threshold
    and causal enzyme remain unidentified. The retained A. indicium example is separate
    from the ES114 enzyme assay.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-9
  - source-5
- assessment_id: source-boundaries
  area: completeness
  topic: Publisher text, native diagnostic sources and original-material limits
  outcome: supported
  summary: The primary kinetic evidence is an archived publisher-text extraction with
    Methods, Results and Tables 1 and 2; native PDF and original figure pixels were
    unavailable. The linked correction concerns funding. Hall was read as complete
    extracted PDF text with its diagnostic page visually checked; Amygdalobacter native
    full text and Table 3 were inspected. The graph claims only the bounded findings
    available in these representations.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-1
  - source-5
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Verified sources and exact-commit validation
  outcome: supported
  summary: Ten objects comprise nine native originals and one derived publisher-text
    representation, plus a linked local Hall PDF extraction. Eleven short exact evidence
    occurrences verify locally. Five registrations and five reuses remain pending
    Drive publication; failed lookups do not prove remote absence. Guarded writer/history,
    maintained regeneration, focused live Q5E5B9 audit and full exact-source QC passed.
    Retained CBORG and Context7 failures are reported honestly; no paid research or
    independent sign-off is claimed.
  target_ids:
  - traitmech:000168
  evidence_ids:
  - source-1
  - source-5
  - source-2
  - source-8
findings: []
actions: []
links:
- research/phenylalanine_arylamidase_activity-causal-sources-2026-12-13.json
- research/phenylalanine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/phenylalanine_arylamidase_activity/2026-12-13T124338Z-codex-c7b807.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  status promotion, PR, merge or outbound message.
- Fidopiastis2012 was inspected as archived publisher-text extraction covering Methods,
  Results and Tables 1 and 2. Native PDF and original figure pixels were unavailable.
  The linked 2013 correction concerns funding. No raw assays or full historical construct
  sequence were inspected.
- The recombinant ES114 VF_1282 PepN preparation was expressed in E. coli BL21(DE3)
  with pET26b(+) and purified to greater than 95% purity. Table 1 reports Phe-AMC
  Km 60 +/- 13 micromolar and kcat 6.5 +/- 1.6 per second, three trials with standard
  errors. These are the explicit Phe row, not a reconstructed substrate ranking. The
  prose ranking conflicts with the table and is excluded.
- AMC kinetics used 24 C, 20 mM Tris-Cl pH 7.5, 1.1 nM enzyme, 3 mL and a 1 cm cuvette,
  excitation 365 nm/emission 440 nm, free-AMC calibration and pre-enzyme background.
  The stated 3.33–600 micromolar concentration range is for Leu-AMC and is not assigned
  to Phe. Native knockout, complementation, localization and colonization assays used
  Leu-AMC; no Phe-specific native necessity or colonization edge is asserted.
- Unreviewed Q5E5B9 entry 112/sequence 1 is the 867-residue ES114 VF_1282/pepN reference,
  taxon 312309, proteome UP000000537. Native GO evidence cites PMID22636772. The source
  reports seven MALDI peptides covering 17% of the protein; full historical-clone
  identity is not independently authenticated. IPR012779 is a family and GO:0004177
  is broad function, not universal reporter specificity or exact cellular-phenotype
  equivalence.
- PubChem:4121733 plus water balances to free phenylalanine CHEBI:28044 and AMC CHEBI:51771.
  The native neutral formula and InChI contain no trifluoroacetate despite a misleading
  web display title. Stereochemistry remains unspecified because the paper does not
  authenticate a reagent stereoisomer; this does not assert a racemate or activity
  on both enantiomers. Reporter release is measured; free amino acid and water consumption
  are inferred. Exact lot, salt formulation, assay-pH speciation and diagnostic-kit
  equivalence remain unverified.
- Native Amygdalobacter Table 3 reports phenylalanine positivity under API Rapid32A,
  with duplicate biochemical testing. Hall2002 original page 3428 confirms all eight
  historical A. cardiffensis isolates positive under API rapid ID32A. Preculture conditions
  and the separate rapid32S combined arylamidase result are not transferred to this
  row. Exact kit reporter, incubation, threshold and causal enzyme remain unidentified.
- Ten selected source objects comprise nine native originals and one derived publisher-text
  representation, plus a linked local Hall PDF text extraction. Eleven short evidence
  occurrences verify locally. Five registrations and five reuses remain pending Drive
  publication. Failed retrievals do not establish remote absence, and the original
  water retrieval time remains unknown.
- Cohort Valency and Tavily probes returned budget failures. Historical Context7 probes
  for the reused APIs, including the parent-component query, also failed; primary
  API documentation and native responses supply the relevant implementation evidence.
  No library pin, timeout, allowlist or credential was changed.
- No atomic catalytic cycle, obligatory metal, homolog-wide specificity, native nutritional
  benefit or growth effect is inferred. The external ontology xref gap and PROPOSED
  disposition remain unchanged.
tags:
- microbiology
- phenylalanine-arylamidase
- pepn
- reporter-hydrolysis
```
