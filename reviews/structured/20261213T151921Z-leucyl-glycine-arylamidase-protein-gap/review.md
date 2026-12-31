# Leucyl glycine arylamidase: direct reporter evidence and unresolved protein assignment

- Review: 20261213T151921Z-leucyl-glycine-arylamidase-protein-gap
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T14:29:21Z
- Finished UTC: 2026-12-13T15:19:21Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain directly observed Leu-Gly reporter turnover in a partially purified yeast preparation and a distinct whole-cell assay, alongside diagnostic positives. No graph is added because exact protein identity and the supported cleavage route remain unresolved.

## Scope And Provenance

Complete maintained graphless record and evidence, canonical example, discussions, history and products; bounded direct-biochemical and diagnostic literature assessment.

Selection: One microbial reporter-activity record. This evidence-limited review is separate from completed graph coverage.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1ba490506167eb147a2b6193f6198097b3cdc924.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000178 | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml | maintained | leucyl glycine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| report-exact-synonyms | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-pathway-links | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| apply-pathway-context-links | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graphs | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graph-protein-taxa | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-predicate-domains | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-snippets | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-uniprot | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-nodes | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-predicates | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-proposals | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-biolink-coverage | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-pages | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-priority-dashboard | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-discussions-data | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-history | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-products | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-writers | passed | True | traitmech:000178 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| qc | passed | True | traitmech:000178 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000178 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000178 | Corrected evidence and gaps render accurately; unchanged definitions, protein uses, mappings and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000178 | Nine selected objects and seven short evidence occurrences verify locally; two objects are shared and seven remain pending. Visual versus text verification is explicit. |
| candidate-science | passed | True | traitmech:000178 | Focused maintained schema, graph, grounding, snippet and discussion checks passed for the graphless correction. |

## Scientific And Domain Assessments

### Cellular dipeptidyl-reporter phenotype

identity: supported. Targets: traitmech:000178.

The definition retains production of enzymes capable of hydrolyzing leucyl-glycine arylamides. Free Leu-Gly dipeptidase activity and mono-Leu reporter cleavage are distinct reactions. The external-xref discussion states an unresolved match without asserting global ontology absence.

### Original yeast reporter activity and assay conditions

evidence: supported. Targets: traitmech:000178.

Watanabe original Table III gives Leu-Gly-betaNA activity at 30.8% of Arg-Arg-betaNA in the partially purified S. cerevisiae IFO1466 preparation. The described assay used 1 mM reporter, 20 mM Tris-HCl pH 8.0, a 0.2 mL reaction and sixty minutes at 37 C, with the cited Goldbarg-Rutenburg method. Purification of 91-fold and yield of 18.7% are Arg-Arg measurements. Single-protein purity, Leu-Gly kinetics, replicates and error bars were not established.

### Distinct oral-bacterial reporter assay and derived-text limits

evidence: supported. Targets: traitmech:000178.

Suido uploaded primary text describes L-leucyl-glycine naphthylamide among eighteen reporters in a 63-strain survey using standardized bacterial suspensions. The stated 1 mM substrate is a stock mixed into the reaction, not the final concentration. The one-hour, 37 C Tris assay and 525 nm Garnet GBC detection are separate from the yeast and commercial-panel conditions. Interleaved extracted tables do not support quantitative isolate-specific rates. No purified protein or unique cleavage route is identified.

### Source-specific positive isolates

evidence: supported. Targets: traitmech:000178.

Amygdalobacter native Table 3 gives both A. indicium and both A. nucleatus isolates and F. sanguinis positive under API Rapid32A, with duplicated biochemical testing. Hall original page 3428 gives all eight historical A. cardiffensis isolates positive for Leu-Gly but negative for Glu-Glu. Olleya CAM030T is positive in the original species description; Methods specify Rapid ID32A at 20 C for 24 h with 3.2% sea salts. Exact kit reagents and causal genes remain unassigned.

### Historical preparation cannot be assigned a modern sequence

completeness: concern. Targets: traitmech:000178.

Watanabe leaves molecular identity unresolved and confirms coproducts by TLC only for Arg-Arg reporter. Q08225 is a modern reviewed S288c DPP III reference without a verified bridge to IFO1466. The complete 2012 BY4741 YOL057W study uses Arg-Arg reporter and valorphin binding. These observations do not identify the Leu-Gly catalyst or directly prove intact Leu-Gly release. Family membership and later DPP7 hypotheses are insufficient to assign an exact protein.

### Visual and textual verification remain distinct

evidence: supported. Targets: traitmech:000178.

Nine source objects comprise eight native originals and one explicit uploaded-primary-text extraction. Watanabe page 247 was rechecked visually; its two substrate-and-value occurrences are not claimed as PDF-text-search verified. Five other occurrences verify against retained XML, original-PDF text or the explicitly derived Suido capture. Winkelhoff names the historical Leu-Gly reporter but omission from its variable-results table leaves outcome polarity unresolved. Suzuki assays concern other substrates.

### Evidence correction with incomplete graph coverage

provenance: supported. Targets: traitmech:000178.

Watanabe and Q08225 have verified shared Drive receipts and seven selected sources remain pending. Local objects, immutable records and evidence representations were verified. LBNL discovery recovered the Olleya original from Ifremer. Retained CBORG budget failures and unsuccessful original-access attempts remain explicit. Guarded writer/history, maintained regeneration and exact-source QC passed. No unsupported sequence substitution, independent sign-off or completed graph coverage is claimed.

## Findings

### protein-and-cleavage-gap: Exact microbial protein and supported cleavage route remain unresolved

major / open / confirmed; issue key: leucyl-glycine-arylamidase-protein-and-cleavage-gap.

Direct Leu-Gly reporter activity is supported, but the historical partially purified yeast preparation is not sequence-identified, whole-cell assays do not identify a unique catalyst, and Arg-Arg product confirmation does not directly establish intact Leu-Gly release. This is an unresolved graph requirement within the inspected evidence, not a claim that the activity or mechanism is absent.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-cleavage

Establish an eligible exact experimentally assayed microbial protein and a defensible Leu-Gly arylamide reaction before adding a graph.

- Verify the assayed protein and a current qualifying reference sequence, including a primary experimental bridge to the exact Leu-Gly reporter; do not infer identity from a shared enzyme name or another substrate.
- Authenticate the reporter and distinguish direct dipeptide removal from sequential cleavage. Identify which products are measured and which are chemically inferred.
- Preserve preparation purity, strain, assay, replicate and diagnostic-kit boundaries. Do not transfer the protein to diagnostic isolates or infer native growth effects without evidence.
- Use the guarded writer, per-record and repository history, maintained product generation and full QC, followed by a new linked scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/srep04292; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3944710/fullTextXML | context_only | Read native article identity, abstract, Results, Discussion, Methods and all three tables. Supplementary files and original figure pixels not inspected. Assess as contextual evidence, not direct turnover evidence for either target reporter. |
| source-2 | source:web:suido1986-oral-arylaminopeptidase-uploaded-primary-text; https://www.academia.edu/61522648/Arylaminopeptidase_Activities_of_Oral_Bacteria | supports | Read captured primary identity, abstract, Methods, substrate Table 2, Results, Discussion and rendered Tables 3/4. Interleaved columns and encoding artifacts prevent reliable numerical table transcription. Native PDF, original table/figure pixels and full reference list are uninspected. |
| source-3 | doi:10.1248/cpb.38.246; https://www.jstage.jst.go.jp/article/cpb1958/38/1/38_1_246/_pdf | supports | All three original pages, 246–248, visually read, including Methods, Tables I–III, Figure 1, Discussion and references. Native PDF text extraction contains only watermarks; accepted findings derive from the rendered original pages, not automated OCR. |
| source-4 | doi:10.1007/bf00429320; https://link.springer.com/content/pdf/10.1007/BF00429320.pdf | context_only | Complete nine-page original PDF, all extracted text and all nine original rendered pages, including Methods, Tables 1–4, Results, Discussion and references. |
| source-5 | source:uniprot:Q08225-json; https://rest.uniprot.org/uniprotkb/Q08225.json | context_only | Native identity, annotation and sequence versions, organism, ordered locus, complete comments, literature references, GO evidence, experimental structure, family/proteome cross-references and catalytic/binding-site evidence; bounded exact-reference and reporter-name search across the complete native JSON. |
| source-6 | doi:10.5562/cca2107; https://hrcak.srce.hr/file/139005 | context_only | Complete original six-page PDF, extracted text and all six rendered pages, including Methods, Tables 1–4, Figures 1–4, conclusion and references; direct visual verification of kinetic-table units and reporter identity. |
| source-7 | doi:10.1099/ijs.0.63642-0; https://archimer.ifremer.fr/doc/00000/457/149.pdf | supports | Complete original five-page IJSEM PDF and all rendered pages; assay conditions on p1558, Table1 on p1559, species-description positives on p1560, and references. The fatty-acid supplement was not acquired. |
| source-8 | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML | supports | Exact two dipeptide diagnostic rows and their different comparator polarity rechecked; earlier full-source inspection scope and limitations retained. |
| source-9 | doi:10.1128/jcm.40.9.3427-3431.2002; https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf | supports | Exact two dipeptide diagnostic rows and their different comparator polarity rechecked; earlier full-source inspection scope and limitations retained. |

## Limits And Additional Notes

- No causal graph is added. Direct reporter turnover is retained, but exact protein identity and the supported Leu-Gly cleavage route remain unresolved. This is a bounded evidence-limited review, not proof of absent literature.
- Watanabe original pages 246–248 were read visually. Table III gives Leu-Gly-betaNA activity at 30.8% of Arg-Arg-betaNA. The IFO1466 preparation was partially purified, not demonstrated homogeneous. Its 91-fold purification and 18.7% yield use Arg-Arg activity. No Leu-Gly replicate count, error bars or kinetic constants are reported. Original text extraction contains watermarks only; two short substrate-and-value occurrences are manually verified against page 247, not text-search or automated-OCR verified.
- Watanabe describes a 1 mM reporter, 20 mM Tris-HCl pH 8.0, 0.2 mL reaction, sixty minutes at 37 C and the Goldbarg-Rutenburg reporter-detection method without an explicit wavelength. Thirty-hour, 28 C aerobic growth is preculture. TLC coproduct and metal/inhibitor studies use Arg-Arg reporter; they do not authenticate intact Leu-Gly release or its exact catalytic mechanism.
- The current reviewed Q08225 S288c reference lacks a verified sequence bridge to the historical IFO1466 preparation. The complete 2012 BY4741 YOL057W paper reports Arg-Arg hydrolysis and valorphin binding. These sources do not independently establish Leu-Gly reporter specificity. Broad activity, family membership and database page-level co-occurrence are not substituted for experimental linkage.
- Suido is an uploaded-primary-text extraction, not an authenticated original PDF or original table pixels. Its exact retrieval time is unknown and its capture time is explicit. Corrected immutable library metadata preserves the earlier record and original bytes. The 1 mM substrate refers to the stock mixed into the assay. Interleaved tables are not used for numerical strain rates. The literal p glyph in the excerpt is preserved from the extraction; the original PDF glyph is unverified. Whole-cell release does not identify a unique peptidase or exclude sequential cleavage; later DPP7 attribution remains hypothetical.
- Amygdalobacter native Table 3 gives both A. indicium and both A. nucleatus isolates and F. sanguinis positive for Leu-Gly, with duplicate biochemical testing. Original PDF and supplements were not inspected. Separate seven-day growth assays are not used as panel-reaction incubation. Original Hall page 3428 gives all eight historical A. cardiffensis isolates positive for Leu-Gly but negative for Glu-Glu. Other Hall page pixels were not inspected, though the full PDF text was read.
- The complete five-page Olleya original was read and visually checked. CAM030T is positive in the species-description list; Methods specify Rapid ID32A for 24 hours at 20 C with 3.2% sea salts. Exact reporter, enzyme, replicate count and threshold remain unreported. The fatty-acid supplement was not acquired.
- Winkelhoff original Table 2 names the Leu-Gly naphthylamide reagent in an experimental panel, but its column is omitted from the variable-results table. Uniform positivity versus negativity cannot be resolved from that omission. Suzuki experiments concern other substrates. Neither source supplies an exact sequence-defined Leu-Gly mechanism.
- Nine selected objects comprise eight native originals and one tool-derived extraction, with four linked local PDF text extractions. Seven short evidence occurrences have explicit visual or text-verification methods. Watanabe and Q08225 have verified shared Drive receipts; seven objects remain pending. Failed catalog retrievals do not prove remote absence. Complete publication texts remain private.
- Retained CBORG Tavily/Valency and Context7 budget failures and unselected original-PDF access failures remain limitations. LBNL discovery recovered the Olleya original from Ifremer. No paid research, independent scientific sign-off, outbound author request, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T151921Z-leucyl-glycine-arylamidase-protein-gap
kind: record
repository: culturebotai/TraitMech
title: 'Leucyl glycine arylamidase: direct reporter evidence and unresolved protein
  assignment'
started_at: '2026-12-13T14:29:21Z'
finished_at: '2026-12-13T15:19:21Z'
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
summary: Retain directly observed Leu-Gly reporter turnover in a partially purified
  yeast preparation and a distinct whole-cell assay, alongside diagnostic positives.
  No graph is added because exact protein identity and the supported cleavage route
  remain unresolved.
source:
  git_revision: 1ba490506167eb147a2b6193f6198097b3cdc924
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
    sha256: 2951e08b899623122c39bc6e212cb221f040733a3e7d2e12abff6c25972bdd1e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 59ed91b5c4af2f0bec161a96cbca696789887cbb28ecd89a5b3416274bffd5f1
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
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-13T150055Z-codex-66c5a7.yaml
    sha256: 8ca7db375f35ca79ed7a763730eb120c825b86269e3d80958ff3fbd20d297e38
    role: context
  - path: pages/browse.html
    sha256: d1e4b67d9a9fe96230f20942c5b3a0edc59670be007c2b2131ea50121f363ece
    role: context
  - path: pages/category/physiology.html
    sha256: 70db1d5eae51c7ea53de298158dd7170d5d65069b1a6d4f0d50dab43a736a8de
    role: context
  - path: pages/data/traits.json
    sha256: 3a48527ccfb1a00fd2f5e41bc58a24084a69b76fd6504f0af5a84c5a9b2b075d
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: 43850a0ac760ed743321b9643f082e1e2df9f72e76a625c4e672b76ac780a83e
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
    sha256: c60dac67c6cc0a2021f1ad45a05b4e45161ad5fbdc6ac9e75ce658a339e68a59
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
  - path: research/leucyl_glycine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: ccc1dfbc8ef30e3ef2ae4cb52538a7c3925a5dc5899ce1630b4f1255de686527
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: e5beb3716f47ea66e31adcb3ab21323d42f03725bb443bb874acdb636624d726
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
- target_id: traitmech:000178
  path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  label: leucyl glycine arylamidase activity
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
  ownership_note: Guarded evidence, canonical-example and discussion correction with
    append-only history and regenerated products. Definition, hierarchy, identifier,
    synonyms and PROPOSED disposition are retained.
scope:
  description: Complete maintained graphless record and evidence, canonical example,
    discussions, history and products; bounded direct-biochemical and diagnostic literature
    assessment.
  selection: One microbial reporter-activity record. This evidence-limited review
    is separate from completed graph coverage.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Suido original PDF and table pixels, Amygdalobacter original PDF and supplements,
      Olleya fatty-acid supplement and complete Atlan original paper. Hall pages outside
      the diagnostic page were read as extracted text.
  - target: Unestablished molecular scope
    reason: Sequence identity of the IFO1466 preparation, exact diagnostic-kit chemistry,
      Leu-Gly coproduct confirmation and direct-versus-sequential cleavage, diagnostic-isolate
      gene assignment and native growth role.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000178
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000178
  command: uv run --offline python .temp/causal-20261210/inspect_leugly_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Corrected evidence and gaps render accurately; unchanged definitions, protein
    uses, mappings and ontology lock are preserved.
  target_ids:
  - traitmech:000178
  command: uv run --offline python .temp/causal-20261210/verify_leugly_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine selected objects and seven short evidence occurrences verify locally;
    two objects are shared and seven remain pending. Visual versus text verification
    is explicit.
  target_ids:
  - traitmech:000178
  command: uv run --offline python .temp/causal-20261210/verify_leugly_sources_v2.py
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
  - traitmech:000178
  command: uv run --offline python .temp/causal-20261210/check_leugly_candidate_v2.py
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
  support: supports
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
  support: supports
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
  support: context_only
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
  topic: Cellular dipeptidyl-reporter phenotype
  outcome: supported
  summary: The definition retains production of enzymes capable of hydrolyzing leucyl-glycine
    arylamides. Free Leu-Gly dipeptidase activity and mono-Leu reporter cleavage are
    distinct reactions. The external-xref discussion states an unresolved match without
    asserting global ontology absence.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - source-8
  - source-3
  - source-2
- assessment_id: direct-biochemistry
  area: evidence
  topic: Original yeast reporter activity and assay conditions
  outcome: supported
  summary: Watanabe original Table III gives Leu-Gly-betaNA activity at 30.8% of Arg-Arg-betaNA
    in the partially purified S. cerevisiae IFO1466 preparation. The described assay
    used 1 mM reporter, 20 mM Tris-HCl pH 8.0, a 0.2 mL reaction and sixty minutes
    at 37 C, with the cited Goldbarg-Rutenburg method. Purification of 91-fold and
    yield of 18.7% are Arg-Arg measurements. Single-protein purity, Leu-Gly kinetics,
    replicates and error bars were not established.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - source-3
- assessment_id: whole-cell-assay
  area: evidence
  topic: Distinct oral-bacterial reporter assay and derived-text limits
  outcome: supported
  summary: Suido uploaded primary text describes L-leucyl-glycine naphthylamide among
    eighteen reporters in a 63-strain survey using standardized bacterial suspensions.
    The stated 1 mM substrate is a stock mixed into the reaction, not the final concentration.
    The one-hour, 37 C Tris assay and 525 nm Garnet GBC detection are separate from
    the yeast and commercial-panel conditions. Interleaved extracted tables do not
    support quantitative isolate-specific rates. No purified protein or unique cleavage
    route is identified.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - source-2
- assessment_id: diagnostic-phenotypes
  area: evidence
  topic: Source-specific positive isolates
  outcome: supported
  summary: Amygdalobacter native Table 3 gives both A. indicium and both A. nucleatus
    isolates and F. sanguinis positive under API Rapid32A, with duplicated biochemical
    testing. Hall original page 3428 gives all eight historical A. cardiffensis isolates
    positive for Leu-Gly but negative for Glu-Glu. Olleya CAM030T is positive in the
    original species description; Methods specify Rapid ID32A at 20 C for 24 h with
    3.2% sea salts. Exact kit reagents and causal genes remain unassigned.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - source-8
  - source-9
  - source-7
- assessment_id: protein-and-route
  area: completeness
  topic: Historical preparation cannot be assigned a modern sequence
  outcome: concern
  summary: Watanabe leaves molecular identity unresolved and confirms coproducts by
    TLC only for Arg-Arg reporter. Q08225 is a modern reviewed S288c DPP III reference
    without a verified bridge to IFO1466. The complete 2012 BY4741 YOL057W study uses
    Arg-Arg reporter and valorphin binding. These observations do not identify the
    Leu-Gly catalyst or directly prove intact Leu-Gly release. Family membership and
    later DPP7 hypotheses are insufficient to assign an exact protein.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - source-3
  - source-5
  - source-6
  - source-2
- assessment_id: source-boundaries
  area: evidence
  topic: Visual and textual verification remain distinct
  outcome: supported
  summary: Nine source objects comprise eight native originals and one explicit uploaded-primary-text
    extraction. Watanabe page 247 was rechecked visually; its two substrate-and-value
    occurrences are not claimed as PDF-text-search verified. Five other occurrences
    verify against retained XML, original-PDF text or the explicitly derived Suido
    capture. Winkelhoff names the historical Leu-Gly reporter but omission from its
    variable-results table leaves outcome polarity unresolved. Suzuki assays concern
    other substrates.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - source-3
  - source-2
  - source-4
  - source-1
- assessment_id: provenance
  area: provenance
  topic: Evidence correction with incomplete graph coverage
  outcome: supported
  summary: Watanabe and Q08225 have verified shared Drive receipts and seven selected
    sources remain pending. Local objects, immutable records and evidence representations
    were verified. LBNL discovery recovered the Olleya original from Ifremer. Retained
    CBORG budget failures and unsuccessful original-access attempts remain explicit.
    Guarded writer/history, maintained regeneration and exact-source QC passed. No
    unsupported sequence substitution, independent sign-off or completed graph coverage
    is claimed.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - source-3
  - source-5
  - source-7
findings:
- finding_id: protein-and-cleavage-gap
  issue_key: leucyl-glycine-arylamidase-protein-and-cleavage-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Exact microbial protein and supported cleavage route remain unresolved
  description: Direct Leu-Gly reporter activity is supported, but the historical partially
    purified yeast preparation is not sequence-identified, whole-cell assays do not
    identify a unique catalyst, and Arg-Arg product confirmation does not directly
    establish intact Leu-Gly release. This is an unresolved graph requirement within
    the inspected evidence, not a claim that the activity or mechanism is absent.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - source-3
  - source-2
  - source-5
  - source-6
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-cleavage
  description: Establish an eligible exact experimentally assayed microbial protein
    and a defensible Leu-Gly arylamide reaction before adding a graph.
  finding_ids:
  - protein-and-cleavage-gap
  target_ids:
  - traitmech:000178
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the assayed protein and a current qualifying reference sequence, including
    a primary experimental bridge to the exact Leu-Gly reporter; do not infer identity
    from a shared enzyme name or another substrate.
  - Authenticate the reporter and distinguish direct dipeptide removal from sequential
    cleavage. Identify which products are measured and which are chemically inferred.
  - Preserve preparation purity, strain, assay, replicate and diagnostic-kit boundaries.
    Do not transfer the protein to diagnostic isolates or infer native growth effects
    without evidence.
  - Use the guarded writer, per-record and repository history, maintained product
    generation and full QC, followed by a new linked scientific review.
links:
- research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
- research/leucyl_glycine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/leucyl_glycine_arylamidase_activity/2026-12-13T150055Z-codex-66c5a7.yaml
limitations:
- No causal graph is added. Direct reporter turnover is retained, but exact protein
  identity and the supported Leu-Gly cleavage route remain unresolved. This is a bounded
  evidence-limited review, not proof of absent literature.
- Watanabe original pages 246–248 were read visually. Table III gives Leu-Gly-betaNA
  activity at 30.8% of Arg-Arg-betaNA. The IFO1466 preparation was partially purified,
  not demonstrated homogeneous. Its 91-fold purification and 18.7% yield use Arg-Arg
  activity. No Leu-Gly replicate count, error bars or kinetic constants are reported.
  Original text extraction contains watermarks only; two short substrate-and-value
  occurrences are manually verified against page 247, not text-search or automated-OCR
  verified.
- Watanabe describes a 1 mM reporter, 20 mM Tris-HCl pH 8.0, 0.2 mL reaction, sixty
  minutes at 37 C and the Goldbarg-Rutenburg reporter-detection method without an
  explicit wavelength. Thirty-hour, 28 C aerobic growth is preculture. TLC coproduct
  and metal/inhibitor studies use Arg-Arg reporter; they do not authenticate intact
  Leu-Gly release or its exact catalytic mechanism.
- The current reviewed Q08225 S288c reference lacks a verified sequence bridge to
  the historical IFO1466 preparation. The complete 2012 BY4741 YOL057W paper reports
  Arg-Arg hydrolysis and valorphin binding. These sources do not independently establish
  Leu-Gly reporter specificity. Broad activity, family membership and database page-level
  co-occurrence are not substituted for experimental linkage.
- Suido is an uploaded-primary-text extraction, not an authenticated original PDF
  or original table pixels. Its exact retrieval time is unknown and its capture time
  is explicit. Corrected immutable library metadata preserves the earlier record and
  original bytes. The 1 mM substrate refers to the stock mixed into the assay. Interleaved
  tables are not used for numerical strain rates. The literal p glyph in the excerpt
  is preserved from the extraction; the original PDF glyph is unverified. Whole-cell
  release does not identify a unique peptidase or exclude sequential cleavage; later
  DPP7 attribution remains hypothetical.
- Amygdalobacter native Table 3 gives both A. indicium and both A. nucleatus isolates
  and F. sanguinis positive for Leu-Gly, with duplicate biochemical testing. Original
  PDF and supplements were not inspected. Separate seven-day growth assays are not
  used as panel-reaction incubation. Original Hall page 3428 gives all eight historical
  A. cardiffensis isolates positive for Leu-Gly but negative for Glu-Glu. Other Hall
  page pixels were not inspected, though the full PDF text was read.
- The complete five-page Olleya original was read and visually checked. CAM030T is
  positive in the species-description list; Methods specify Rapid ID32A for 24 hours
  at 20 C with 3.2% sea salts. Exact reporter, enzyme, replicate count and threshold
  remain unreported. The fatty-acid supplement was not acquired.
- Winkelhoff original Table 2 names the Leu-Gly naphthylamide reagent in an experimental
  panel, but its column is omitted from the variable-results table. Uniform positivity
  versus negativity cannot be resolved from that omission. Suzuki experiments concern
  other substrates. Neither source supplies an exact sequence-defined Leu-Gly mechanism.
- Nine selected objects comprise eight native originals and one tool-derived extraction,
  with four linked local PDF text extractions. Seven short evidence occurrences have
  explicit visual or text-verification methods. Watanabe and Q08225 have verified
  shared Drive receipts; seven objects remain pending. Failed catalog retrievals do
  not prove remote absence. Complete publication texts remain private.
- Retained CBORG Tavily/Valency and Context7 budget failures and unselected original-PDF
  access failures remain limitations. LBNL discovery recovered the Olleya original
  from Ifremer. No paid research, independent scientific sign-off, outbound author
  request, PR or merge is claimed.
tags:
- microbiology
- leucyl-glycine-arylamidase
- reporter-assay
- evidence-gap
```
