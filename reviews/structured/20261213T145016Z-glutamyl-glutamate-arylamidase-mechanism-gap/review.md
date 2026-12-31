# Glutamyl glutamic acid arylamidase: diagnostic evidence and unresolved molecular mechanism

- Review: 20261213T145016Z-glutamyl-glutamate-arylamidase-mechanism-gap
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T13:57:32Z
- Finished UTC: 2026-12-13T14:50:16Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Clarify direct positive and negative diagnostic observations and the historical Glu-Glu reporter assay. No causal graph is added: the selected sources do not identify its catalytic protein, exact inter-residue linkage or direct-versus-sequential cleavage route.

## Scope And Provenance

Complete maintained graphless record and its evidence, canonical example, discussions, history and products; bounded diagnostic and peptidase literature assessment.

Selection: One microbial reporter-activity record. An evidence-limited review is recorded separately from completed graph coverage.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base daf8be01bcd76a85e24dd6fb37ab0cc1741e97ca.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000173 | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml | maintained | glutamyl glutamic acid arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| report-exact-synonyms | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-pathway-links | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| apply-pathway-context-links | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graphs | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graph-protein-taxa | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-predicate-domains | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-snippets | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-uniprot | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-nodes | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-predicates | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-proposals | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-biolink-coverage | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-pages | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-priority-dashboard | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-discussions-data | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-history | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-products | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-writers | passed | True | traitmech:000173 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| qc | passed | True | traitmech:000173 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000173 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000173 | Corrected evidence and gaps render accurately; unchanged definitions, protein uses, mappings and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000173 | Nine selected objects and six short evidence occurrences verify locally; two objects are shared and seven remain pending. |
| candidate-science | passed | True | traitmech:000173 | Focused maintained schema, graph, grounding, snippet and discussion checks passed for the graphless correction. |

## Scientific And Domain Assessments

### Cellular reporter phenotype without enzyme-class substitution

identity: supported. Targets: traitmech:000173.

The retained definition concerns cellular capacity to hydrolyze glutamyl-glutamic-acid arylamides. A broad peptidase function or free Glu-Glu dipeptidase reaction does not establish an exact molecular mechanism. The external-xref discussion states an unresolved match without claiming exhaustive ontology absence.

### Positive isolates and negative comparators

evidence: supported. Targets: traitmech:000173.

Native Amygdalobacter Table 3 gives both A. indicium and both A. nucleatus isolates positive, with F. sanguinis negative; biochemical testing was duplicated. The original Olleya species description gives CAM030T positive, while Methods specify Rapid ID32A at 20 C for 24 h with 3.2% sea salts. Hall original page 3428 gives all eight historical A. cardiffensis isolates negative for Glu-Glu despite Leu-Gly positivity. No causal gene or exact kit reagent is identified.

### Named substrate, conditional scoring and assay denominator

evidence: supported. Targets: traitmech:000173.

Winkelhoff original Table 2 row 57 names L-glutamyl-L-glutamic beta-naphthylamide in an experimental 40-substrate API panel. Table 4 column 57 spans 53 isolates across positive, weak and negative groups. Overall 74/78 counts are inconsistent and are not used as this denominator. The duplicated aerobic four-hour, 37 C assay with Fast blue BB and a 5 nmol strong-positive threshold is distinct from later commercial panels. Alpha versus gamma inter-residue linkage and the cleavage route are not established by the reagent name.

### Reporter activity does not identify a causal protein

completeness: concern. Targets: traitmech:000173.

The inspected direct sources report whole-cell diagnostic outcomes rather than a sequence-defined enzyme acting on an authenticated Glu-Glu arylamide. The prior EC 3.4.11.7 suggestion was unsupported for this exact reporter. Other substrate results, broad acidic-residue specificity and free-dipeptide hydrolysis cannot close this gap. No surrogate protein or causal graph is introduced.

### Sequence-defined peptidases and distinct reporters

graph: supported. Targets: traitmech:000173.

Suzuki S46 data concern other substrates. Suido uploaded text supplies a Leu-Gly assay, while Watanabe reports Leu-Gly turnover by a partially purified IFO1466 preparation without sequence identity. Current Q08225 is a reviewed S288c probable DPP III reference, not a verified bridge to that preparation. The complete 2012 yeast paper studies BY4741 YOL057W using Arg-Arg reporter hydrolysis and valorphin binding. These observations do not establish Glu-Glu reporter activity or assign diagnostic-isolate genes.

### Native originals and one explicitly derived extraction

evidence: supported. Targets: traitmech:000173.

Nine selected objects comprise eight native originals and one uploaded-primary-text extraction. Complete Winkelhoff, Watanabe, Olleya and 2012 yeast PDFs were read visually; Watanabe extraction contains watermarks only. Hall page 3428 was visually rechecked and its full text read. Suido interleaved tables are not used for quantitative isolate-specific rates. Source representation and uninspected material remain explicit.

### Guarded correction and incomplete graph coverage

provenance: supported. Targets: traitmech:000173.

Six short evidence occurrences verify against retained original XML/PDF text. Watanabe and Q08225 have verified shared Drive receipts; seven selected objects remain pending. Local objects and immutable records were checked. LBNL access discovery recovered the Olleya original from Ifremer. Retained CBORG budget failures and unselected failed original-PDF attempts remain explicit. Guarded writer/history, maintained regeneration and exact-source QC passed; no independent sign-off or completed graph coverage is claimed.

## Findings

### exact-reporter-mechanism-gap: Exact reporter chemistry and causal protein remain unresolved

major / open / confirmed; issue key: glutamyl-glutamate-arylamidase-exact-reporter-mechanism-gap.

Source-backed diagnostic outcomes and a named historical Glu-Glu naphthylamide are available, but the selected evidence does not identify the causal protein, establish alpha versus gamma linkage or distinguish direct dipeptide removal from sequential cleavage. This is a bounded unresolved curation requirement, not proof that the activity or a discoverable mechanism is absent.

## Recommended Actions And Acceptance Checks

### resolve-exact-reporter-mechanism

Find primary experiments assigning an authenticated Glu-Glu arylamide reaction to an eligible microbial protein and establish the supported reaction route before adding a causal graph.

- Verify the exact reporter structure and inter-residue linkage, measured released chromophore, and any directly established coproducts. Distinguish direct dipeptide removal from sequential cleavage.
- Verify the assayed microbial protein and a current qualifying sequence reference; do not substitute broad family specificity, an ortholog or an unrelated reporter assay.
- Preserve strain, assay, replicate and positive/weak/negative boundaries. Do not infer a diagnostic-isolate gene or native growth benefit from purified or heterologous experiments.
- Use the guarded writer, per-record and repository history, maintained product generation and full QC, followed by a new linked scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/srep04292; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3944710/fullTextXML | context_only | Read native article identity, abstract, Results, Discussion, Methods and all three tables. Supplementary files and original figure pixels not inspected. Assess as contextual evidence, not direct turnover evidence for either target reporter. |
| source-2 | source:web:suido1986-oral-arylaminopeptidase-uploaded-primary-text; https://www.academia.edu/61522648/Arylaminopeptidase_Activities_of_Oral_Bacteria | context_only | Read captured primary identity, abstract, Methods, substrate Table 2, Results, Discussion and rendered Tables 3/4. Interleaved columns and encoding artifacts prevent reliable numerical table transcription. Native PDF, original table/figure pixels and full reference list are uninspected. |
| source-3 | doi:10.1248/cpb.38.246; https://www.jstage.jst.go.jp/article/cpb1958/38/1/38_1_246/_pdf | context_only | All three original pages, 246–248, visually read, including Methods, Tables I–III, Figure 1, Discussion and references. Native PDF text extraction contains only watermarks; accepted findings derive from the rendered original pages, not automated OCR. |
| source-4 | doi:10.1007/bf00429320; https://link.springer.com/content/pdf/10.1007/BF00429320.pdf | supports | Complete nine-page original PDF, all extracted text and all nine original rendered pages, including Methods, Tables 1–4, Results, Discussion and references. |
| source-5 | source:uniprot:Q08225-json; https://rest.uniprot.org/uniprotkb/Q08225.json | context_only | Native identity, annotation and sequence versions, organism, ordered locus, complete comments, literature references, GO evidence, experimental structure, family/proteome cross-references and catalytic/binding-site evidence; bounded exact-reference and reporter-name search across the complete native JSON. |
| source-6 | doi:10.5562/cca2107; https://hrcak.srce.hr/file/139005 | context_only | Complete original six-page PDF, extracted text and all six rendered pages, including Methods, Tables 1–4, Figures 1–4, conclusion and references; direct visual verification of kinetic-table units and reporter identity. |
| source-7 | doi:10.1099/ijs.0.63642-0; https://archimer.ifremer.fr/doc/00000/457/149.pdf | supports | Complete original five-page IJSEM PDF and all rendered pages; assay conditions on p1558, Table1 on p1559, species-description positives on p1560, and references. The fatty-acid supplement was not acquired. |
| source-8 | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML | supports | Exact two dipeptide diagnostic rows and their different comparator polarity rechecked; earlier full-source inspection scope and limitations retained. |
| source-9 | doi:10.1128/jcm.40.9.3427-3431.2002; https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf | supports | Exact two dipeptide diagnostic rows and their different comparator polarity rechecked; earlier full-source inspection scope and limitations retained. |

## Limits And Additional Notes

- No causal graph is added. The exact reporter-to-protein assignment, reporter linkage and direct-versus-sequential cleavage remain unresolved. The OPEN mechanism gap and PROPOSED disposition are retained. This is a bounded evidence-limited assessment, not proof of absent literature.
- The earlier EC 3.4.11.7 suggestion was unsupported for this dipeptidyl arylamide. Free dipeptide hydrolysis, broad acidic-residue specificity and other reporter assays are not substituted for the exact reaction.
- Amygdalobacter native Table 3 distinguishes four positive novel isolates from the negative F. sanguinis comparator. All biochemical tests were duplicated. Original PDF and supplements were not inspected, and separate seven-day growth assays are not used as Rapid32A incubation conditions.
- The complete five-page original Olleya paper was read and visually checked. CAM030T is positive in the species-description list; Methods specify Rapid ID32A for 24 hours at 20 C and 3.2% sea salts in inoculating or suspension medium. Exact reporter, enzyme, replication count and threshold are unreported. The fatty-acid supplement was not acquired.
- The complete nine-page Winkelhoff original was read and visually checked. Table 2 row 57 identifies the reported Glu-Glu naphthylamide; alpha versus gamma linkage is not stated there. Table 4 has 53 isolates across positive, weak and negative groups. The overall text/table 74/78 discrepancy is preserved without a pooled percentage. The experimental panel, aerobic four-hour incubation and strong-positive threshold are not transferred to later kits. The omitted Leu-Gly column does not establish its polarity.
- Hall original PDF text was read in full and page 3428 visually rechecked. All eight historical A. cardiffensis isolates were Glu-Glu negative despite Leu-Gly positivity. Other original page pixels were not inspected, and no modern taxonomic remapping or protein assignment is inferred.
- Suzuki, Suido, Watanabe, Q08225 and the 2012 yeast paper are retained as context. Watanabe reports Leu-Gly turnover by a partially purified IFO1466 preparation but no sequence bridge. Its original scanned pages were read visually; text extraction contains only watermarks. The 2012 BY4741 YOL057W study tests Arg-Arg reporter hydrolysis and valorphin binding. Neither supports Glu-Glu turnover or a diagnostic-isolate gene assignment.
- Suido is an uploaded primary-text extraction with interleaved table columns, not an authenticated original PDF or original figure pixels. Its exact retrieval time is unknown; the capture time is explicit. Corrected immutable library metadata preserves the earlier metadata record and source bytes. No quantitative strain-specific rates are exported from its interleaved tables.
- Nine selected source objects comprise eight native originals and one explicit tool-derived extraction, with four linked local PDF text extractions. Six short evidence occurrences verify against original XML/PDF text. Two selected objects have verified shared receipts and seven remain pending. Failed catalog retrievals do not establish remote absence; no complete copyrighted source text is committed.
- CBORG Tavily/Valency and Context7 budget failures are retained as acquisition limitations. LBNL legal-access discovery located the original Olleya PDF in Ifremer; attempted Atlan publisher and Europe PMC PDF retrievals returned 403 and remain unselected. No paid research, outbound author request, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T145016Z-glutamyl-glutamate-arylamidase-mechanism-gap
kind: record
repository: culturebotai/TraitMech
title: 'Glutamyl glutamic acid arylamidase: diagnostic evidence and unresolved molecular
  mechanism'
started_at: '2026-12-13T13:57:32Z'
finished_at: '2026-12-13T14:50:16Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'Clarify direct positive and negative diagnostic observations and the historical
  Glu-Glu reporter assay. No causal graph is added: the selected sources do not identify
  its catalytic protein, exact inter-residue linkage or direct-versus-sequential cleavage
  route.'
source:
  git_revision: daf8be01bcd76a85e24dd6fb37ab0cc1741e97ca
  state: git_commit
  inputs:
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
    sha256: 66b4b4d4b7a62d5650d42079691af6f57c07efcc6bb0e1d3a719699b0ac9e6b5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: a885f7b1a59cec65fa429816f3fd6fe6b6098850f3a6c497e8f974a5f85f6069
    role: target
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 6e901ab1e69bf3c74748fbb3da292726b4d46178d7ac1936c6723fc20b803cd4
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
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-13T142901Z-codex-1e46c3.yaml
    sha256: f87691b035bbe9e7c033aeacbab197ac9f698f0ea46ec20bb96a8b3e07371895
    role: context
  - path: pages/browse.html
    sha256: 96523025b98aff7547344e52f3dd605d87acf5d4b21b52c49159eb305fbb3f1f
    role: context
  - path: pages/category/physiology.html
    sha256: e83ddea1a37ef19feb249fce3fd936d8a52212c1582294ab32f4da453002ddbb
    role: context
  - path: pages/data/traits.json
    sha256: 59c550b1c5b58dff65ef26f95ecd4a5f6ba0a4de833a943169a2a66fbd0eec36
    role: context
  - path: pages/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.html
    sha256: 14b740f08dfd58ee3f1184d2efc07a5fff9d67b6670bcc316e09427ff29f2bc9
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
    sha256: 31e81e6e83103b643e6e685fda3dffe3bce3c57b847e4e3b8fb14cd849ad286f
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
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 48f55e2355887609c5e79d1a0be2850fa35fa195058bd4106baa591293ee09b9
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 2ca451dd746a07b6810782c32359b93ef18da60f73ce0601288ba62a7096d932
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
- target_id: traitmech:000173
  path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  label: glutamyl glutamic acid arylamidase activity
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
  ownership_note: Guarded evidence, canonical-example and discussion correction with
    append-only history and regenerated products. Definition, hierarchy, identifier
    and PROPOSED disposition remain unchanged.
scope:
  description: Complete maintained graphless record and its evidence, canonical example,
    discussions, history and products; bounded diagnostic and peptidase literature
    assessment.
  selection: One microbial reporter-activity record. An evidence-limited review is
    recorded separately from completed graph coverage.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000173
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected originals and supplements
    reason: Suido original PDF and figure pixels, Amygdalobacter original PDF and
      supplements, Olleya fatty-acid supplement, and full Atlan original paper. Hall
      pages outside the diagnostic page were read as extracted text.
  - target: Unestablished molecular scope
    reason: Exact Glu-Glu reporter linkage, causal enzyme or sequence, one-step versus
      sequential hydrolysis, and diagnostic-isolate gene assignment or native growth
      role.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000173
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000173
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000173
  command: uv run --offline python .temp/causal-20261210/inspect_gluglu_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Corrected evidence and gaps render accurately; unchanged definitions, protein
    uses, mappings and ontology lock are preserved.
  target_ids:
  - traitmech:000173
  command: uv run --offline python .temp/causal-20261210/verify_gluglu_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine selected objects and six short evidence occurrences verify locally;
    two objects are shared and seven remain pending.
  target_ids:
  - traitmech:000173
  command: uv run --offline python .temp/causal-20261210/verify_gluglu_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed for the graphless correction.
  target_ids:
  - traitmech:000173
  command: uv run --offline python .temp/causal-20261210/check_gluglu_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/srep04292
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3944710/fullTextXML
  accessed_at: '2026-12-13T13:00:18.368827Z'
  support: context_only
  summary: Read native article identity, abstract, Results, Discussion, Methods and
    all three tables. Supplementary files and original figure pixels not inspected.
    Assess as contextual evidence, not direct turnover evidence for either target
    reporter.
  snapshot_sha256: 3fd3a29e0b4c927cb15b1ca232bb0177c7ef48b6375944ba3a95f5cb8335d570
- evidence_id: source-2
  kind: primary_source
  reference: source:web:suido1986-oral-arylaminopeptidase-uploaded-primary-text
  locator: https://www.academia.edu/61522648/Arylaminopeptidase_Activities_of_Oral_Bacteria
  accessed_at: '2026-12-13T13:01:55.600796Z'
  support: context_only
  summary: Read captured primary identity, abstract, Methods, substrate Table 2, Results,
    Discussion and rendered Tables 3/4. Interleaved columns and encoding artifacts
    prevent reliable numerical table transcription. Native PDF, original table/figure
    pixels and full reference list are uninspected.
  snapshot_sha256: fdc6555c1f501f50e51c026ef945ad06ec40f27886e739bcdfa469bc95fae2f0
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1248/cpb.38.246
  locator: https://www.jstage.jst.go.jp/article/cpb1958/38/1/38_1_246/_pdf
  accessed_at: '2026-12-13T13:07:27.427910Z'
  support: context_only
  summary: All three original pages, 246–248, visually read, including Methods, Tables
    I–III, Figure 1, Discussion and references. Native PDF text extraction contains
    only watermarks; accepted findings derive from the rendered original pages, not
    automated OCR.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1007/bf00429320
  locator: https://link.springer.com/content/pdf/10.1007/BF00429320.pdf
  accessed_at: '2026-12-13T13:15:12.988216Z'
  support: supports
  summary: Complete nine-page original PDF, all extracted text and all nine original
    rendered pages, including Methods, Tables 1–4, Results, Discussion and references.
  snapshot_sha256: 086cc515ceea16795621aa685e8d90b42720ad180cb0e97d1ed7d1f9f925caa7
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q08225-json
  locator: https://rest.uniprot.org/uniprotkb/Q08225.json
  accessed_at: '2026-12-13T13:27:00.913024Z'
  support: context_only
  summary: Native identity, annotation and sequence versions, organism, ordered locus,
    complete comments, literature references, GO evidence, experimental structure,
    family/proteome cross-references and catalytic/binding-site evidence; bounded
    exact-reference and reporter-name search across the complete native JSON.
  snapshot_sha256: ec4fa096a8d38b37d45a64f3184ad32ae015b13fb31218b56333067cf397b3f9
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.5562/cca2107
  locator: https://hrcak.srce.hr/file/139005
  accessed_at: '2026-12-13T13:48:30.224422Z'
  support: context_only
  summary: Complete original six-page PDF, extracted text and all six rendered pages,
    including Methods, Tables 1–4, Figures 1–4, conclusion and references; direct
    visual verification of kinetic-table units and reporter identity.
  snapshot_sha256: b1e8e58e17054b9f0f86a90ae4ffc0dbd3d8f4ac91ee95b913d17d83dcafb122
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1099/ijs.0.63642-0
  locator: https://archimer.ifremer.fr/doc/00000/457/149.pdf
  accessed_at: '2026-12-13T13:51:21.385008Z'
  support: supports
  summary: Complete original five-page IJSEM PDF and all rendered pages; assay conditions
    on p1558, Table1 on p1559, species-description positives on p1560, and references.
    The fatty-acid supplement was not acquired.
  snapshot_sha256: b23ca3d4a4215d60cbe389c92dc7b9127c60dd92dee911547109133b5f5b0e17
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
  accessed_at: '2026-12-13T13:53:40.626879Z'
  support: supports
  summary: Exact two dipeptide diagnostic rows and their different comparator polarity
    rechecked; earlier full-source inspection scope and limitations retained.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/jcm.40.9.3427-3431.2002
  locator: https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf
  accessed_at: '2026-12-13T13:53:40.626879Z'
  support: supports
  summary: Exact two dipeptide diagnostic rows and their different comparator polarity
    rechecked; earlier full-source inspection scope and limitations retained.
  snapshot_sha256: d36954c65c0f8f12729d10a87be9517848bffc7df4bbade9d37394724f55b0ec
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular reporter phenotype without enzyme-class substitution
  outcome: supported
  summary: The retained definition concerns cellular capacity to hydrolyze glutamyl-glutamic-acid
    arylamides. A broad peptidase function or free Glu-Glu dipeptidase reaction does
    not establish an exact molecular mechanism. The external-xref discussion states
    an unresolved match without claiming exhaustive ontology absence.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - source-8
  - source-4
- assessment_id: diagnostic-phenotype
  area: evidence
  topic: Positive isolates and negative comparators
  outcome: supported
  summary: Native Amygdalobacter Table 3 gives both A. indicium and both A. nucleatus
    isolates positive, with F. sanguinis negative; biochemical testing was duplicated.
    The original Olleya species description gives CAM030T positive, while Methods
    specify Rapid ID32A at 20 C for 24 h with 3.2% sea salts. Hall original page 3428
    gives all eight historical A. cardiffensis isolates negative for Glu-Glu despite
    Leu-Gly positivity. No causal gene or exact kit reagent is identified.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - source-8
  - source-7
  - source-9
- assessment_id: historical-reporter
  area: evidence
  topic: Named substrate, conditional scoring and assay denominator
  outcome: supported
  summary: Winkelhoff original Table 2 row 57 names L-glutamyl-L-glutamic beta-naphthylamide
    in an experimental 40-substrate API panel. Table 4 column 57 spans 53 isolates
    across positive, weak and negative groups. Overall 74/78 counts are inconsistent
    and are not used as this denominator. The duplicated aerobic four-hour, 37 C assay
    with Fast blue BB and a 5 nmol strong-positive threshold is distinct from later
    commercial panels. Alpha versus gamma inter-residue linkage and the cleavage route
    are not established by the reagent name.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - source-4
- assessment_id: mechanism-gap
  area: completeness
  topic: Reporter activity does not identify a causal protein
  outcome: concern
  summary: The inspected direct sources report whole-cell diagnostic outcomes rather
    than a sequence-defined enzyme acting on an authenticated Glu-Glu arylamide. The
    prior EC 3.4.11.7 suggestion was unsupported for this exact reporter. Other substrate
    results, broad acidic-residue specificity and free-dipeptide hydrolysis cannot
    close this gap. No surrogate protein or causal graph is introduced.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - source-8
  - source-7
  - source-4
- assessment_id: context-boundaries
  area: graph
  topic: Sequence-defined peptidases and distinct reporters
  outcome: supported
  summary: Suzuki S46 data concern other substrates. Suido uploaded text supplies
    a Leu-Gly assay, while Watanabe reports Leu-Gly turnover by a partially purified
    IFO1466 preparation without sequence identity. Current Q08225 is a reviewed S288c
    probable DPP III reference, not a verified bridge to that preparation. The complete
    2012 yeast paper studies BY4741 YOL057W using Arg-Arg reporter hydrolysis and
    valorphin binding. These observations do not establish Glu-Glu reporter activity
    or assign diagnostic-isolate genes.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-5
  - source-6
- assessment_id: source-scope
  area: evidence
  topic: Native originals and one explicitly derived extraction
  outcome: supported
  summary: Nine selected objects comprise eight native originals and one uploaded-primary-text
    extraction. Complete Winkelhoff, Watanabe, Olleya and 2012 yeast PDFs were read
    visually; Watanabe extraction contains watermarks only. Hall page 3428 was visually
    rechecked and its full text read. Suido interleaved tables are not used for quantitative
    isolate-specific rates. Source representation and uninspected material remain
    explicit.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - source-4
  - source-3
  - source-7
  - source-6
  - source-9
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Guarded correction and incomplete graph coverage
  outcome: supported
  summary: Six short evidence occurrences verify against retained original XML/PDF
    text. Watanabe and Q08225 have verified shared Drive receipts; seven selected
    objects remain pending. Local objects and immutable records were checked. LBNL
    access discovery recovered the Olleya original from Ifremer. Retained CBORG budget
    failures and unselected failed original-PDF attempts remain explicit. Guarded
    writer/history, maintained regeneration and exact-source QC passed; no independent
    sign-off or completed graph coverage is claimed.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - source-3
  - source-5
  - source-7
  - source-8
findings:
- finding_id: exact-reporter-mechanism-gap
  issue_key: glutamyl-glutamate-arylamidase-exact-reporter-mechanism-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Exact reporter chemistry and causal protein remain unresolved
  description: Source-backed diagnostic outcomes and a named historical Glu-Glu naphthylamide
    are available, but the selected evidence does not identify the causal protein,
    establish alpha versus gamma linkage or distinguish direct dipeptide removal from
    sequential cleavage. This is a bounded unresolved curation requirement, not proof
    that the activity or a discoverable mechanism is absent.
  target_ids:
  - traitmech:000173
  field_paths:
  - causal_graphs
  - discussions#glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - source-8
  - source-7
  - source-4
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-exact-reporter-mechanism
  description: Find primary experiments assigning an authenticated Glu-Glu arylamide
    reaction to an eligible microbial protein and establish the supported reaction
    route before adding a causal graph.
  finding_ids:
  - exact-reporter-mechanism-gap
  target_ids:
  - traitmech:000173
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the exact reporter structure and inter-residue linkage, measured released
    chromophore, and any directly established coproducts. Distinguish direct dipeptide
    removal from sequential cleavage.
  - Verify the assayed microbial protein and a current qualifying sequence reference;
    do not substitute broad family specificity, an ortholog or an unrelated reporter
    assay.
  - Preserve strain, assay, replicate and positive/weak/negative boundaries. Do not
    infer a diagnostic-isolate gene or native growth benefit from purified or heterologous
    experiments.
  - Use the guarded writer, per-record and repository history, maintained product
    generation and full QC, followed by a new linked scientific review.
links:
- research/glutamyl_glutamic_acid_arylamidase_activity-causal-sources-2026-12-13.json
- research/glutamyl_glutamic_acid_arylamidase_activity-causal-research-2026-12-13.md
- history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-13T142901Z-codex-1e46c3.yaml
limitations:
- No causal graph is added. The exact reporter-to-protein assignment, reporter linkage
  and direct-versus-sequential cleavage remain unresolved. The OPEN mechanism gap
  and PROPOSED disposition are retained. This is a bounded evidence-limited assessment,
  not proof of absent literature.
- The earlier EC 3.4.11.7 suggestion was unsupported for this dipeptidyl arylamide.
  Free dipeptide hydrolysis, broad acidic-residue specificity and other reporter assays
  are not substituted for the exact reaction.
- Amygdalobacter native Table 3 distinguishes four positive novel isolates from the
  negative F. sanguinis comparator. All biochemical tests were duplicated. Original
  PDF and supplements were not inspected, and separate seven-day growth assays are
  not used as Rapid32A incubation conditions.
- The complete five-page original Olleya paper was read and visually checked. CAM030T
  is positive in the species-description list; Methods specify Rapid ID32A for 24
  hours at 20 C and 3.2% sea salts in inoculating or suspension medium. Exact reporter,
  enzyme, replication count and threshold are unreported. The fatty-acid supplement
  was not acquired.
- The complete nine-page Winkelhoff original was read and visually checked. Table
  2 row 57 identifies the reported Glu-Glu naphthylamide; alpha versus gamma linkage
  is not stated there. Table 4 has 53 isolates across positive, weak and negative
  groups. The overall text/table 74/78 discrepancy is preserved without a pooled percentage.
  The experimental panel, aerobic four-hour incubation and strong-positive threshold
  are not transferred to later kits. The omitted Leu-Gly column does not establish
  its polarity.
- Hall original PDF text was read in full and page 3428 visually rechecked. All eight
  historical A. cardiffensis isolates were Glu-Glu negative despite Leu-Gly positivity.
  Other original page pixels were not inspected, and no modern taxonomic remapping
  or protein assignment is inferred.
- Suzuki, Suido, Watanabe, Q08225 and the 2012 yeast paper are retained as context.
  Watanabe reports Leu-Gly turnover by a partially purified IFO1466 preparation but
  no sequence bridge. Its original scanned pages were read visually; text extraction
  contains only watermarks. The 2012 BY4741 YOL057W study tests Arg-Arg reporter hydrolysis
  and valorphin binding. Neither supports Glu-Glu turnover or a diagnostic-isolate
  gene assignment.
- Suido is an uploaded primary-text extraction with interleaved table columns, not
  an authenticated original PDF or original figure pixels. Its exact retrieval time
  is unknown; the capture time is explicit. Corrected immutable library metadata preserves
  the earlier metadata record and source bytes. No quantitative strain-specific rates
  are exported from its interleaved tables.
- Nine selected source objects comprise eight native originals and one explicit tool-derived
  extraction, with four linked local PDF text extractions. Six short evidence occurrences
  verify against original XML/PDF text. Two selected objects have verified shared
  receipts and seven remain pending. Failed catalog retrievals do not establish remote
  absence; no complete copyrighted source text is committed.
- CBORG Tavily/Valency and Context7 budget failures are retained as acquisition limitations.
  LBNL legal-access discovery located the original Olleya PDF in Ifremer; attempted
  Atlan publisher and Europe PMC PDF retrievals returned 403 and remain unselected.
  No paid research, outbound author request, independent scientific sign-off, PR or
  merge is claimed.
tags:
- microbiology
- glutamyl-glutamate-arylamidase
- diagnostic-assay
- evidence-gap
```
