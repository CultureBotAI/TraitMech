# Phagotrophy: WASH contributions to digestion and nutritional growth

- Review: 20261214T105150Z-phagotrophy-wash-contributions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T09:37:17Z
- Finished UTC: 2026-12-14T10:51:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess separate WASH contributions to phagosomal proteolysis and prey-dependent growth while retaining BG-1 nutrient evidence and assay-specific limits.

## Scope And Provenance

Whole record, all four nodes and three edges, one protein reference, two qualified examples, five new and two retained excerpts, discussions, history and derived products.

Selection: One whole microbial phenotype record; no graph or example sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0af72c97dc492a764c83ab7bca899ec7638e00de.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000628 | data/traits/physiology/phagotrophy.yaml | maintained | phagotrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000628 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000628 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000628 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000628 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000628 | Eight native objects, actual publication receipts, five new and two retained excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000628 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000628 | One reviewed WASH reference with native proteome membership passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Particulate nutritional use is distinct from uptake alone

identity: supported. Targets: traitmech:000628.

The unchanged definition requires ingestion plus use of prey-derived nutrients. The retained BG-1 isotope/growth studies meet this nutritional scope. A qualified amoebal bacterial-lawn example supplies a separate model-specific branch. Neither particle internalization nor bead proteolysis alone is equated with phagotrophy. Hierarchy, identifier, PROPOSED status and the original canonical example are preserved.

### WASH contributes positively to phagosomal proteolysis; edge 0

graph: supported. Targets: traitmech:000628.

Figure 2A uses DQ-BSA dequenching normalized to Alexa Fluor 594 bead signal. WASH-null cells retain reduced degradation and GFP-WASH restores this endpoint. Figure 2 does not specify replicate number or error-bar meaning; three replicates from other panels are not transferred. Supplementary uptake controls are reported by the paper but were not newly inspected. GO:0006508 denotes peptide-bond cleavage without complete nutrient release or assimilation.

### WASH contributes to prey-dependent nutritional growth; edge 1

graph: supported. Targets: traitmech:000628.

Figure 2B–C compares growth on bacterial lawns across four inocula. The 0–4 score counts growth-positive dilution wells, not four replicate cultures or a growth rate. Growth remains possible on laboratory K. aerogenes and B. subtilis, while other prey expose defects; WT also fails on P. aeruginosa PT5. This supports a bounded positive contribution without direct growth rescue, universal necessity or an isolated proteolysis-to-growth mediation claim.

### Condition-qualified growth on bacterial food realizes a representative phenotype; edge 2

graph: supported. Targets: traitmech:000628.

The bacterial-food assay provides a physiological nutritional endpoint distinct from bead degradation. Its interpretation does not quantify nutrient routes or eliminate every soluble bacterial contribution. The process remains reviewed label-only because the composite prey-qualified endpoint has no accepted exact term in the bounded check. The graph is an amoebal example and does not import WASH into BG-1.

### Separate compartmental readouts and preserve reporting discrepancies

completeness: supported. Targets: traitmech:000628.

Methods assign Ax2 to nonproteomics assays and Ax3 to proteomics, while ratio and pH-panel labels conflict. Late-phagosome TMT ratios, selected protein sets, whole-cell cathepsin-D/E activity, fixed localization and secreted enzyme activity are distinct endpoints. Cathepsin-D/E substrate is not enzyme-specific. Figure 8 is a model, and starvation lipid/autophagy results do not establish nutritional mediation. Supplementary Figure S1/Table S1 and original constructs remain uninspected.

### Original isotope figures constrain BG-1 nutrient interpretation

evidence: supported. Targets: traitmech:000628.

All five main figures, Table 1 and four displayed equations were inspected. Triplicate cultures differ from the 33 nested NanoSIMS cells; the label/light design is not fully crossed. Native en dashes are restored in the retained Abstract quote and verified literally. Nutrient-source fractions differ from nitrogen retention, dark-treatment estimates and growth rate. Figure 3 labels differ from prose approximations. Fixation, calibration, labeling, pH/carbonate exchange and respiration/refixation limit routing inference. No raw-data recalculation or BG-1 protein mechanism is claimed.

### The Sanders experiment supports nutritional use with method-specific limits

evidence: supported. Targets: traitmech:000628.

All six original figures and three tables were read. Duplicate cultures with live Pasteurella sp. are distinct from the later heat-killed prey experiment. Natural-log cell-number growth and calculated spherical-cell biovolume are separate. Fluorescent tracer abundance likely inflates ingestion, while disappearance estimates omit prey growth. Table 3 timing and minus-MES rate ordering differ from prose. MES use, nutrient recycling and low-prey maintenance retain their inferential limits; no enzyme mechanism is inferred.

### Whole-protein family and separate versioned reference

grounding: supported. Targets: traitmech:000628.

Native IPR028290 defines the WASH1 family, distinct from its domains and the WASH complex. Reviewed Q54CK9 is the 472-residue DDB_G0292878 reference, entry 82/sequence 1, with UP000002195 chromosome-6 membership and a passing focused live audit. wshA is a dictyBase cross-reference name. Registry annotations are not independent replication or exact Ax2/Ax3 stock authentication. GO:0006508 is an active biological process; the nutritional growth process has explicit reviewed label-only scope.

### Verified originals, bounded excerpts and reproducible checks

provenance: supported. Targets: traitmech:000628.

Eight native objects represent three primary papers and four registry responses, with one reused taxonomy object. Five new excerpts total twenty-two words and two retained quotes are freshly verified. Original source rights and actual publication counts {'pending': 8} are preserved; pending is not shared. One Valency search succeeded and later CBORG quota failures are retained. Guarded writing, append-only history, maintained regeneration, exact-source QC and product checks passed. This is author self-review and PROPOSED status remains.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/ismej.2017.68; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5563956/fullTextXML | supports | Native identifiers, title, Abstract, complete Introduction/Results/Discussion and Methods prose, Table 1 and all five main figure captions read. The four displayed equations are JPEG references and were not visually read; plain-text extraction does not reproduce them. No original figure pixels, separate supplements, raw data, cited 2001 paper or stock/taxonomy authorities were newly inspected. |
| source-2 | doi:10.1038/ismej.2017.68; https://dornsife.usc.edu/heidelberg/wp-content/uploads/sites/282/2023/12/2017_Terrado_et_al_ISMEJ_Nanosims_FINAL_PUB.pdf | supports | Original published PDF, scientific pages 1–11 and reference/license page 13 read visually, including all five main figures, Table 1 and the four displayed equations on page 4. Reference page 12 was not read. No raw data, separate supplements, cited papers, exact stock sequence or fresh taxonomy authority was inspected in this assessment. |
| source-3 | doi:10.1007/s00248-001-1024-6; https://dornsife.usc.edu/caron/wp-content/uploads/sites/263/2023/11/2001_Sanders_etal_ME.pdf | supports | Native scientific text on PDF pages 1–10 and acknowledgments on page 11 read. Original page pixels 3 and 5–9 inspected, covering all six main figures and all three tables. References, cited studies, raw data, fresh taxonomic authorities and exact stock sequence were not reviewed; no exhaustive notice search or open license is claimed. |
| source-4 | doi:10.1091/mbc.e13-02-0092; https://eprints.whiterose.ac.uk/id/eprint/108209/1/WASH%20is%20required%20for%20lysosomal%20recycling%20and%20efficient%20autophagic%20and%20phagocytic%20digestion.pdf | supports | Native published PDF text covering the scientific results, discussion and Methods; original page pixels 1 and 3–9 inspected, including all eight main figures and the page-1 license. Figure 8 is a model. Other page pixels, separate supplements (Figure S1, Table S1, Movies S1–S2), raw data, cited construct papers and exact stock sequences were not inspected. No exhaustive correction or retraction search is claimed. |
| source-5 | source:uniprot:Q54CK9-json; https://rest.uniprot.org/uniprotkb/Q54CK9.json | context_only | Native reviewed accession, name, ORF, taxon, entry and sequence versions, full reference-sequence checksum, proteome component, functional annotations and cross-references read. No exact Ax2 or Ax3 experimental stock sequence, construct sequence or cited primary sequence paper was checked. |
| source-6 | source:interpro:IPR028290-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR028290/ | context_only | Native InterPro metadata, family type, identity, architecture description and cited-paper metadata read, alongside the independently inspected Q54CK9 cross-reference. Cited family-characterization papers and native member alignments were not read; the registry supplies identity, not independent evidence for the selected amoebal phenotype. |
| source-7 | source:ols:GO0006508-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0006508 | context_only | Native OLS GO term identifier, active status, label, biological-process namespace and definition/comment read. The ontology term supplies process identity; evidence for the phagosomal location and WASH contribution comes from the selected primary assay. |
| source-8 | source:uniprot-taxonomy:44689-json; https://rest.uniprot.org/taxonomy/44689.json | context_only | Native UniProt taxonomy active identity, rank, parent, names and strain list read. This is not a fresh NCBI EFetch authority check or a stock authentication. |

## Limits And Additional Notes

- The representative graph has four nodes and three edges. WASH contributes separately to phagosomal proteolysis and growth using bacterial food. No edge isolates proteolysis as the mediator of growth. The definition still requires nutritional use after ingestion; neither bead uptake nor bead degradation alone establishes phagotrophy. The BG-1 exemplar remains unchanged and an assay-qualified Dictyostelium example is added. Identifier, definition, hierarchy and PROPOSED status remain unchanged.
- The WASH primary PDF scientific text, Methods and all eight main figures were inspected. Figure 2A measures DQ-BSA dequenching normalized to Alexa Fluor 594 bead uptake and includes GFP-WASH rescue. The defect is partial. Figure 2B–C scores growth-positive wells across four amoebal inocula, not four culture replicates or a growth rate. The Figure 2 replicate count and error-bar definition are not inferred from other panels. Growth defects vary by prey; the laboratory K. aerogenes/B. subtilis exceptions and the WT failure on P. aeruginosa PT5 remain explicit. No direct growth rescue or nutrient-isotope experiment accompanies this WASH phenotype.
- WASH Methods state Ax2 for nonproteomics assays and Ax3 for proteomics, while some figure and ratio labels use Ax2 and the pH panel labels Ax3. These are retained as reporting discrepancies. TMT proteomics measures relative late-phagosome abundance after a 15-minute pulse and 2-hour-45-minute chase. The selected set of 85 reduced proteins is not the entire proteome. Whole-cell cathepsin-D/E substrate activity is not cathepsin-D-specific or phagosomal activity. Fixed localization supports abnormal enzyme distribution but does not directly measure recycling flux. Figure 8 is a model. Lipid-rich compartments have altered pH; a blanket unchanged-acidification claim is not adopted. Autophagy and starvation endpoints remain separate from prey nutrition. Supplementary Figure S1, Table S1, Movies S1–S2, original construct papers and raw data were not inspected.
- Native InterPro IPR028290 identifies the WASH1 whole-protein family rather than a domain or the WASH complex. Reviewed Q54CK9 is a 472-residue DDB_G0292878 reference, entry 82/sequence 1, assigned to UP000002195 chromosome 6. wshA appears in its dictyBase cross-reference. This does not authenticate Ax2/Ax3 stocks or rescue constructs. Registry annotations citing the selected paper are not independent replication. Active GO:0006508 denotes generic proteolysis and does not establish complete amino-acid release or assimilation. The prey-qualified growth process is explicitly reviewed label-only; the bounded GO:0040007 candidate check did not supply an accepted exact identity.
- The isotope study was reacquired as native XML and the published PDF. Scientific PDF pages 1–11 and license page 13, all five figures, Table 1 and four displayed equations were inspected; reference page 12, separate supplements and raw data were not. The earlier XML-only assessment remains a truthful earlier scope, superseded for figure/equation coverage by the PDF assessment. Native Abstract en dashes replace the historical ASCII representation, with a fresh literal XML match. Triplicate labeled/control cultures and 33 nested NanoSIMS cell observations are not interchangeable. The label/light design is not fully crossed. Light-grown nutrient-source fractions differ from nitrogen-retention fractions and the dark-treatment estimate. Figure 3 retention labels differ from prose approximations. Calibration, fixation, labeling, pH/carbonate exchange and prey-carbon respiration/refixation limit routing interpretation. Displayed formulas were viewed without raw-data recalculation; natural-log growth rate is not divisions per day. Dead prey do not establish consumer-mediated killing or exact prey taxonomy.
- The Sanders BG-1 paper was reacquired as an author-hosted published PDF, with original rights retained and no open license inferred. Scientific pages 1–10, all six figures and three tables were inspected. Duplicate culture treatments, individual-cell size sampling, abundance and spherical-cell biovolume are distinct. Live Pasteurella sp. prey are not transferred to the unassigned 2017 heat-killed isolates. Tracer prey exceeded intended abundance; disappearance estimates omit bacterial growth. Table 3 timing and the minus-MES rate ordering differ from prose. These discrepancies remain explicit. MES use, low-prey maintenance and bacterial nutrient recycling are interpretations with stated assumptions; no native protein perturbation identifies BG-1 machinery. Historical NCBI authority verification retains its original scope.
- Eight native objects comprise four representations of three primary papers and four registry responses, with one reused taxonomy object checked against exact hashes and receipts. Five new excerpts total twenty-two words; two retained source quotations are freshly verified. All original source files and extraction provenance are retained. Actual publication counts are taken from receipts; pending publication is not shared, and failed library retrieval does not prove remote absence. One CBORG Valency title search for the alternative AlyA study succeeded; later Tavily, Context7 and Valency requests returned budget failures. AlyA full text remained unavailable after publisher denial and bounded acquisition checks, so no AlyA mechanism is imported. Web discovery and this review do not establish exhaustive literature or correction/retraction clearance. No paid call, human contact, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T105150Z-phagotrophy-wash-contributions
kind: record
repository: culturebotai/TraitMech
title: 'Phagotrophy: WASH contributions to digestion and nutritional growth'
started_at: '2026-12-14T09:37:17Z'
finished_at: '2026-12-14T10:51:50Z'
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
summary: Assess separate WASH contributions to phagosomal proteolysis and prey-dependent
  growth while retaining BG-1 nutrient evidence and assay-specific limits.
source:
  git_revision: 0af72c97dc492a764c83ab7bca899ec7638e00de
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
    sha256: 8ed10faa2bfc0207ae62a59776c054036dd382a1ca8c7dbb4aac4c3933ab080e
    role: context
  - path: app/dashboard/priority.json
    sha256: 2866d36ca4310be0a03940765604281bd115d29088407cde444308511650a324
    role: context
  - path: app/discussions/data.js
    sha256: fe9e7d27412c399897786ccf170aebd02b1f1d1a55c80170a6507428c14c08f9
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/phagotrophy.yaml
    sha256: 18e485fd9bbadfd4331ae729ca7506b4e87f5bbbce1ca1e3376605616a54831a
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
  - path: history/records/phagotrophy/2026-12-14T102504Z-codex-4a411b.yaml
    sha256: cd4bedbdf08f76baff0a5b77ec7863afc0fa2b0a9e94c91d14ac03413e8f7d78
    role: context
  - path: pages/browse.html
    sha256: f22d52bb8ad8f59f9130cf1227bb0b15435eae8e7a8bf9b1541e5a7d5b3c1d40
    role: context
  - path: pages/category/physiology.html
    sha256: 18bb64ec35c8ff1b1973468ee05d6bcd85e33589e5fd42c8999a3b0b575ae786
    role: context
  - path: pages/data/traits.json
    sha256: 45ae3bc94218d5693af4cd4452e322917bf7e876642fed5268a215a29b7b6a1b
    role: context
  - path: pages/traits/physiology/phagotrophy.html
    sha256: f1339bbcf2d70b63abe224745f204df4536c72eb43763edeac792d2abaeaf33b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: fe56c2e7a966bc94524ef1e3f54d33509fd3f28b77f23c9e4ba8a40782cd5311
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 74f8eb0bbc4c7228fa9cf0c7930bbfeacdad3f1005133345e74a2f679b52021d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 9738359f4a3c4d0888a88f792810c705b191f320c75ded1b292ca15689a4343b
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7d9bad7dc1c3b8d98a0b248edb0b8548ce66ad3b06acf0550946ace5b2fbc3a8
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c906906596dd5efea3c440dde6a44b9dd0d511dad6d231d1f469098707de1da5
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdab4b217deaf3fcfca70a0045d027dbe8d9e220284f59d961e4ae1a8f1a337d
    role: context
  - path: research/phagotrophy-causal-research-2026-12-14.md
    sha256: 89d26060e7d365942b51d1dc14d29a6f8fd8b2df4ef1f0383828d0c88e7dfdd5
    role: context
  - path: research/phagotrophy-causal-sources-2026-12-14.json
    sha256: f4700a5dcbe73935002576f150db9052f482cbcb33d4b289330cb8a5c8f1205a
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
- target_id: traitmech:000628
  path: data/traits/physiology/phagotrophy.yaml
  label: phagotrophy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, all four nodes and three edges, one protein reference,
    two qualified examples, five new and two retained excerpts, discussions, history
    and derived products.
  selection: One whole microbial phenotype record; no graph or example sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000628
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Historical taxonomy and exact stocks
    reason: The BG-1 historical NCBI check retains its date and scope. The current
      Dictyostelium taxonomy response and protein reference do not authenticate experimental
      stock or rescue-construct sequences.
  - target: Uninspected material
    reason: All main figures of the three primary studies were read. WASH supplements
      and cited construct papers, isotope reference page 12 and separate supplements,
      raw data and independent isotope-model recalculation remain outside scope.
  - target: Universal and transferred mechanisms
    reason: No WASH transfer to BG-1, universal prey dependence, single-hydrolase
      mediation, direct recycling flux or complete nutrient-routing mechanism is asserted.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and recorded CBORG access failures do not establish
      exhaustive literature or notice clearance. AlyA remains an unresolved alternative
      source candidate.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000628
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000628
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000628
  command: uv run --offline python .temp/causal-20261210/inspect_phagt_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000628
  command: uv run --offline python .temp/causal-20261210/verify_phagt_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eight native objects, actual publication receipts, five new and two retained
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000628
  command: uv run --offline python .temp/causal-20261210/verify_phagt_sources.py verify
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000628
  command: uv run --offline python .temp/causal-20261210/check_phagt_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed WASH reference with native proteome membership passed the
    live audit with explicit historical construct limits.
  target_ids:
  - traitmech:000628
  command: uv run --offline python .temp/causal-20261210/run_phagt_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/ismej.2017.68
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5563956/fullTextXML
  accessed_at: '2026-12-14T10:23:03.568506Z'
  support: supports
  summary: Native identifiers, title, Abstract, complete Introduction/Results/Discussion
    and Methods prose, Table 1 and all five main figure captions read. The four displayed
    equations are JPEG references and were not visually read; plain-text extraction
    does not reproduce them. No original figure pixels, separate supplements, raw
    data, cited 2001 paper or stock/taxonomy authorities were newly inspected.
  snapshot_sha256: 11ec3ce99afe1eac929f0e901b68a91369016fdd3a6c769def08cb92cbe87149
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/ismej.2017.68
  locator: https://dornsife.usc.edu/heidelberg/wp-content/uploads/sites/282/2023/12/2017_Terrado_et_al_ISMEJ_Nanosims_FINAL_PUB.pdf
  accessed_at: '2026-12-14T10:23:03.583871Z'
  support: supports
  summary: Original published PDF, scientific pages 1–11 and reference/license page
    13 read visually, including all five main figures, Table 1 and the four displayed
    equations on page 4. Reference page 12 was not read. No raw data, separate supplements,
    cited papers, exact stock sequence or fresh taxonomy authority was inspected in
    this assessment.
  snapshot_sha256: 7064d7e021d2735413e5c7d811459eb83f0020d81b9060a0f2bf22cabb3d8999
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1007/s00248-001-1024-6
  locator: https://dornsife.usc.edu/caron/wp-content/uploads/sites/263/2023/11/2001_Sanders_etal_ME.pdf
  accessed_at: '2026-12-14T10:23:03.587904Z'
  support: supports
  summary: Native scientific text on PDF pages 1–10 and acknowledgments on page 11
    read. Original page pixels 3 and 5–9 inspected, covering all six main figures
    and all three tables. References, cited studies, raw data, fresh taxonomic authorities
    and exact stock sequence were not reviewed; no exhaustive notice search or open
    license is claimed.
  snapshot_sha256: dade826f891fe7b1e1b499f9c118de4ec1f8a076eb0bc2e0a616b3c5c5e82c45
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1091/mbc.e13-02-0092
  locator: https://eprints.whiterose.ac.uk/id/eprint/108209/1/WASH%20is%20required%20for%20lysosomal%20recycling%20and%20efficient%20autophagic%20and%20phagocytic%20digestion.pdf
  accessed_at: '2026-12-14T10:23:03.608930Z'
  support: supports
  summary: Native published PDF text covering the scientific results, discussion and
    Methods; original page pixels 1 and 3–9 inspected, including all eight main figures
    and the page-1 license. Figure 8 is a model. Other page pixels, separate supplements
    (Figure S1, Table S1, Movies S1–S2), raw data, cited construct papers and exact
    stock sequences were not inspected. No exhaustive correction or retraction search
    is claimed.
  snapshot_sha256: 383cee86a4c8e7310a67ce7e7665f2428859ff4c94e74d3e66fd3049d3686963
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q54CK9-json
  locator: https://rest.uniprot.org/uniprotkb/Q54CK9.json
  accessed_at: '2026-12-14T10:23:03.610059Z'
  support: context_only
  summary: Native reviewed accession, name, ORF, taxon, entry and sequence versions,
    full reference-sequence checksum, proteome component, functional annotations and
    cross-references read. No exact Ax2 or Ax3 experimental stock sequence, construct
    sequence or cited primary sequence paper was checked.
  snapshot_sha256: b2f0cfc877b1640fb92d7faec8380401601e7f98e81ab6e316999eef7123699e
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR028290-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR028290/
  accessed_at: '2026-12-14T10:23:03.611032Z'
  support: context_only
  summary: Native InterPro metadata, family type, identity, architecture description
    and cited-paper metadata read, alongside the independently inspected Q54CK9 cross-reference.
    Cited family-characterization papers and native member alignments were not read;
    the registry supplies identity, not independent evidence for the selected amoebal
    phenotype.
  snapshot_sha256: 7f6a0aaef4b05d5f7b741e2e9c74dd45b6198cfff2b0268ffe30704a969ccb2b
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0006508-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0006508
  accessed_at: '2026-12-14T10:23:03.611960Z'
  support: context_only
  summary: Native OLS GO term identifier, active status, label, biological-process
    namespace and definition/comment read. The ontology term supplies process identity;
    evidence for the phagosomal location and WASH contribution comes from the selected
    primary assay.
  snapshot_sha256: 8e24c4a87ffe26569e6b7c8ad0d46b98bb7dc98a5c156f55db700454755c45b6
- evidence_id: source-8
  kind: database
  reference: source:uniprot-taxonomy:44689-json
  locator: https://rest.uniprot.org/taxonomy/44689.json
  accessed_at: '2026-12-14T10:23:03.612989Z'
  support: context_only
  summary: Native UniProt taxonomy active identity, rank, parent, names and strain
    list read. This is not a fresh NCBI EFetch authority check or a stock authentication.
  snapshot_sha256: 56a9b648c9dc96841cf803e274d65992920ae5e2c9102d6452aea475dd716fa3
assessments:
- assessment_id: identity
  area: identity
  topic: Particulate nutritional use is distinct from uptake alone
  outcome: supported
  summary: The unchanged definition requires ingestion plus use of prey-derived nutrients.
    The retained BG-1 isotope/growth studies meet this nutritional scope. A qualified
    amoebal bacterial-lawn example supplies a separate model-specific branch. Neither
    particle internalization nor bead proteolysis alone is equated with phagotrophy.
    Hierarchy, identifier, PROPOSED status and the original canonical example are
    preserved.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: proteolysis
  area: graph
  topic: WASH contributes positively to phagosomal proteolysis; edge 0
  outcome: supported
  summary: Figure 2A uses DQ-BSA dequenching normalized to Alexa Fluor 594 bead signal.
    WASH-null cells retain reduced degradation and GFP-WASH restores this endpoint.
    Figure 2 does not specify replicate number or error-bar meaning; three replicates
    from other panels are not transferred. Supplementary uptake controls are reported
    by the paper but were not newly inspected. GO:0006508 denotes peptide-bond cleavage
    without complete nutrient release or assimilation.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-4
  - source-7
- assessment_id: prey-growth
  area: graph
  topic: WASH contributes to prey-dependent nutritional growth; edge 1
  outcome: supported
  summary: Figure 2B–C compares growth on bacterial lawns across four inocula. The
    0–4 score counts growth-positive dilution wells, not four replicate cultures or
    a growth rate. Growth remains possible on laboratory K. aerogenes and B. subtilis,
    while other prey expose defects; WT also fails on P. aeruginosa PT5. This supports
    a bounded positive contribution without direct growth rescue, universal necessity
    or an isolated proteolysis-to-growth mediation claim.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-4
- assessment_id: phenotype-edge
  area: graph
  topic: Condition-qualified growth on bacterial food realizes a representative phenotype;
    edge 2
  outcome: supported
  summary: The bacterial-food assay provides a physiological nutritional endpoint
    distinct from bead degradation. Its interpretation does not quantify nutrient
    routes or eliminate every soluble bacterial contribution. The process remains
    reviewed label-only because the composite prey-qualified endpoint has no accepted
    exact term in the bounded check. The graph is an amoebal example and does not
    import WASH into BG-1.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-4
  - source-2
  - source-8
- assessment_id: compartments-and-sampling
  area: completeness
  topic: Separate compartmental readouts and preserve reporting discrepancies
  outcome: supported
  summary: Methods assign Ax2 to nonproteomics assays and Ax3 to proteomics, while
    ratio and pH-panel labels conflict. Late-phagosome TMT ratios, selected protein
    sets, whole-cell cathepsin-D/E activity, fixed localization and secreted enzyme
    activity are distinct endpoints. Cathepsin-D/E substrate is not enzyme-specific.
    Figure 8 is a model, and starvation lipid/autophagy results do not establish nutritional
    mediation. Supplementary Figure S1/Table S1 and original constructs remain uninspected.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-4
- assessment_id: isotope-evidence
  area: evidence
  topic: Original isotope figures constrain BG-1 nutrient interpretation
  outcome: supported
  summary: All five main figures, Table 1 and four displayed equations were inspected.
    Triplicate cultures differ from the 33 nested NanoSIMS cells; the label/light
    design is not fully crossed. Native en dashes are restored in the retained Abstract
    quote and verified literally. Nutrient-source fractions differ from nitrogen retention,
    dark-treatment estimates and growth rate. Figure 3 labels differ from prose approximations.
    Fixation, calibration, labeling, pH/carbonate exchange and respiration/refixation
    limit routing inference. No raw-data recalculation or BG-1 protein mechanism is
    claimed.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-1
  - source-2
- assessment_id: bacterized-growth
  area: evidence
  topic: The Sanders experiment supports nutritional use with method-specific limits
  outcome: supported
  summary: All six original figures and three tables were read. Duplicate cultures
    with live Pasteurella sp. are distinct from the later heat-killed prey experiment.
    Natural-log cell-number growth and calculated spherical-cell biovolume are separate.
    Fluorescent tracer abundance likely inflates ingestion, while disappearance estimates
    omit prey growth. Table 3 timing and minus-MES rate ordering differ from prose.
    MES use, nutrient recycling and low-prey maintenance retain their inferential
    limits; no enzyme mechanism is inferred.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-3
- assessment_id: grounding
  area: grounding
  topic: Whole-protein family and separate versioned reference
  outcome: supported
  summary: Native IPR028290 defines the WASH1 family, distinct from its domains and
    the WASH complex. Reviewed Q54CK9 is the 472-residue DDB_G0292878 reference, entry
    82/sequence 1, with UP000002195 chromosome-6 membership and a passing focused
    live audit. wshA is a dictyBase cross-reference name. Registry annotations are
    not independent replication or exact Ax2/Ax3 stock authentication. GO:0006508
    is an active biological process; the nutritional growth process has explicit reviewed
    label-only scope.
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
- assessment_id: provenance
  area: provenance
  topic: Verified originals, bounded excerpts and reproducible checks
  outcome: supported
  summary: 'Eight native objects represent three primary papers and four registry
    responses, with one reused taxonomy object. Five new excerpts total twenty-two
    words and two retained quotes are freshly verified. Original source rights and
    actual publication counts {''pending'': 8} are preserved; pending is not shared.
    One Valency search succeeded and later CBORG quota failures are retained. Guarded
    writing, append-only history, maintained regeneration, exact-source QC and product
    checks passed. This is author self-review and PROPOSED status remains.'
  target_ids:
  - traitmech:000628
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
findings: []
actions: []
links:
- research/phagotrophy-causal-sources-2026-12-14.json
- research/phagotrophy-causal-research-2026-12-14.md
- history/records/phagotrophy/2026-12-14T102504Z-codex-4a411b.yaml
limitations:
- The representative graph has four nodes and three edges. WASH contributes separately
  to phagosomal proteolysis and growth using bacterial food. No edge isolates proteolysis
  as the mediator of growth. The definition still requires nutritional use after ingestion;
  neither bead uptake nor bead degradation alone establishes phagotrophy. The BG-1
  exemplar remains unchanged and an assay-qualified Dictyostelium example is added.
  Identifier, definition, hierarchy and PROPOSED status remain unchanged.
- The WASH primary PDF scientific text, Methods and all eight main figures were inspected.
  Figure 2A measures DQ-BSA dequenching normalized to Alexa Fluor 594 bead uptake
  and includes GFP-WASH rescue. The defect is partial. Figure 2B–C scores growth-positive
  wells across four amoebal inocula, not four culture replicates or a growth rate.
  The Figure 2 replicate count and error-bar definition are not inferred from other
  panels. Growth defects vary by prey; the laboratory K. aerogenes/B. subtilis exceptions
  and the WT failure on P. aeruginosa PT5 remain explicit. No direct growth rescue
  or nutrient-isotope experiment accompanies this WASH phenotype.
- WASH Methods state Ax2 for nonproteomics assays and Ax3 for proteomics, while some
  figure and ratio labels use Ax2 and the pH panel labels Ax3. These are retained
  as reporting discrepancies. TMT proteomics measures relative late-phagosome abundance
  after a 15-minute pulse and 2-hour-45-minute chase. The selected set of 85 reduced
  proteins is not the entire proteome. Whole-cell cathepsin-D/E substrate activity
  is not cathepsin-D-specific or phagosomal activity. Fixed localization supports
  abnormal enzyme distribution but does not directly measure recycling flux. Figure
  8 is a model. Lipid-rich compartments have altered pH; a blanket unchanged-acidification
  claim is not adopted. Autophagy and starvation endpoints remain separate from prey
  nutrition. Supplementary Figure S1, Table S1, Movies S1–S2, original construct papers
  and raw data were not inspected.
- Native InterPro IPR028290 identifies the WASH1 whole-protein family rather than
  a domain or the WASH complex. Reviewed Q54CK9 is a 472-residue DDB_G0292878 reference,
  entry 82/sequence 1, assigned to UP000002195 chromosome 6. wshA appears in its dictyBase
  cross-reference. This does not authenticate Ax2/Ax3 stocks or rescue constructs.
  Registry annotations citing the selected paper are not independent replication.
  Active GO:0006508 denotes generic proteolysis and does not establish complete amino-acid
  release or assimilation. The prey-qualified growth process is explicitly reviewed
  label-only; the bounded GO:0040007 candidate check did not supply an accepted exact
  identity.
- The isotope study was reacquired as native XML and the published PDF. Scientific
  PDF pages 1–11 and license page 13, all five figures, Table 1 and four displayed
  equations were inspected; reference page 12, separate supplements and raw data were
  not. The earlier XML-only assessment remains a truthful earlier scope, superseded
  for figure/equation coverage by the PDF assessment. Native Abstract en dashes replace
  the historical ASCII representation, with a fresh literal XML match. Triplicate
  labeled/control cultures and 33 nested NanoSIMS cell observations are not interchangeable.
  The label/light design is not fully crossed. Light-grown nutrient-source fractions
  differ from nitrogen-retention fractions and the dark-treatment estimate. Figure
  3 retention labels differ from prose approximations. Calibration, fixation, labeling,
  pH/carbonate exchange and prey-carbon respiration/refixation limit routing interpretation.
  Displayed formulas were viewed without raw-data recalculation; natural-log growth
  rate is not divisions per day. Dead prey do not establish consumer-mediated killing
  or exact prey taxonomy.
- The Sanders BG-1 paper was reacquired as an author-hosted published PDF, with original
  rights retained and no open license inferred. Scientific pages 1–10, all six figures
  and three tables were inspected. Duplicate culture treatments, individual-cell size
  sampling, abundance and spherical-cell biovolume are distinct. Live Pasteurella
  sp. prey are not transferred to the unassigned 2017 heat-killed isolates. Tracer
  prey exceeded intended abundance; disappearance estimates omit bacterial growth.
  Table 3 timing and the minus-MES rate ordering differ from prose. These discrepancies
  remain explicit. MES use, low-prey maintenance and bacterial nutrient recycling
  are interpretations with stated assumptions; no native protein perturbation identifies
  BG-1 machinery. Historical NCBI authority verification retains its original scope.
- Eight native objects comprise four representations of three primary papers and four
  registry responses, with one reused taxonomy object checked against exact hashes
  and receipts. Five new excerpts total twenty-two words; two retained source quotations
  are freshly verified. All original source files and extraction provenance are retained.
  Actual publication counts are taken from receipts; pending publication is not shared,
  and failed library retrieval does not prove remote absence. One CBORG Valency title
  search for the alternative AlyA study succeeded; later Tavily, Context7 and Valency
  requests returned budget failures. AlyA full text remained unavailable after publisher
  denial and bounded acquisition checks, so no AlyA mechanism is imported. Web discovery
  and this review do not establish exhaustive literature or correction/retraction
  clearance. No paid call, human contact, independent scientific sign-off, PR or merge
  is claimed.
tags:
- microbiology
- phagotrophy
- amoebae
- mixotrophs
- WASH
- primary-evidence
```
