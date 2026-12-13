# Caseinase: PrtP hydrolysis, preparation-specific products and protein identity

- Review: 20261213T014300Z-caseinase-prtp-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T00:56:11Z
- Finished UTC: 2026-12-13T01:43:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess representative SK11-derived PrtP casein hydrolysis, exact protein-reference scope and measured peptide products, while preserving independent RC6 phenotype evidence and its unresolved protein assignments.

## Scope And Provenance

Complete record, all six nodes and five edges, source evidence, protein example, discussions, history and affected generated products.

Selection: One complete microbial enzyme-activity record with a representative mechanism; no whole-family or whole-corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0c3cf6d4184a8a58c0dafae72e4c59d93f2e02bc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000137 | data/traits/physiology/caseinase_activity.yaml | maintained | caseinase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000137 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000137 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000137 | Public inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000137 | Rendered scientific fields agree; unrelated protein uses, mapping owners and ontology lock remain unchanged. |
| source-integrity | passed | True | traitmech:000137 | Eight source objects and ten exact evidence occurrences verify; library publication remains pending. |
| candidate-science | passed | True | traitmech:000137 | Maintained graph, predicate, snippet, anchor, schema and grounding checks passed after repairing one unsupported discussion anchor. |
| focused-uniprot | passed | True | traitmech:000137 | P15292 primary accession, taxon, reviewed status and entry/sequence versions passed the live audit. |

## Scientific And Domain Assessments

### Substrate-defined phenotype and retained hierarchy

identity: supported. Targets: traitmech:000137.

The record denotes production of active casein-hydrolyzing protease, retaining its PROPOSED identifier, phenotype parent and B. cereus canonical example. RC6 hydrolysis and the Alves casein-agarose screen support that phenotype. Generic serine-type endopeptidase GO0004252 is broader than casein specificity and is not an equivalent organism-trait xref.

### PrtP activity and organism phenotype

graph: supported. Targets: traitmech:000137.

Graph prtp_caseinase_mechanism nodes casi_prtp_enzyme/casi_endopeptidase_function/casi_activity_phenotype and edges0/4 connect identified SK11-derived PrtP to hydrolysis and representative caseinolytic production. Prt-negative GF100 and enzyme-omission controls support dependence on the proteinase. The serine-proteinase class is corroborated by reviewed P15292, without claiming directly tested catalytic residues.

### Beta-casein input, hydrolytic water and peptide output

graph: supported. Targets: traitmech:000137.

Edges1-3 represent supplied bovine beta-casein A2, inferred water input and measured mixed oligopeptides. LC-MS supports peptide products; free amino acids in controls were attributed to leakage. Transport controls did not support detectable di/tripeptide release. One water per cleaved bond is chemical interpretation; neither solvent consumption nor a single complete mixture balance was measured. Protein and exact substrate remain reviewed label-only after bounded grounding checks.

### Source strain, engineered host and released enzyme

graph: supported. Targets: traitmech:000137.

The SK11 source protein, Opp/AcmA-deficient MG1363-derived GF1004 carrying pNZ521 prtP/prtM, autoproteolyzed SK11 enzyme and GF1005 anchor-truncated secretion construct remain distinct. Similar total hydrolysis does not imply the same peptide profile. At least three repetitions, matched starting activity and replenishment of unstable released enzyme qualify the comparison. Final mixed-reaction pH was not separately reported; the secreted-truncation comparison includes data-not-shown.

### Reviewed P15292 and historical allele limits

grounding: supported. Targets: traitmech:000137.

P15292 entry156/sequence2 is the 1962-residue reviewed SK11 prtP/LACR_C42 reference, taxon272622, with native protein-level evidence. Native single-entry and search objects agree. Twenty-four conflict features against the original AAA03533 sequence preclude claiming complete historical assay-allele authentication. Broad S8/S53 and anchor domains do not establish exact lactocepinIII identity. Native citation metadata were checked, without claiming to inspect those separate full primary papers.

### Measured RC6 phenotype versus modeled protein assignments

evidence: supported. Targets: traitmech:000137.

RC6 colonies, supernatant and active fractions support caseinolysis; YPVEPF was identified as a casein-derived peptide. bac4240/P1 and bac3135/P2 are structural-model/docking assignments, not direct identities of the active enzymes. Combining fractions does not establish gene-level essentiality or individual purity. RC6 species assignment used 16S similarity; diffusion assays do not establish community fitness. Revised notes preserve these boundaries and an open protein-identity discussion.

### Sampling, assay limits and unresolved mechanism

completeness: supported. Targets: traitmech:000137.

All five represented relationships have bounded support. Alves2014 sampled morphology-selected cultivable isolates and does not establish environmental prevalence or protease genes. The representative graph gap is resolved while RC6 identity, PrtP historical allele and direct atomic mechanism remain open. Calcium/conformation explanations and exact cleavage preferences are not elevated into universal causal steps. Original figure pixels and raw measurements were outside the inspection.

### Guarded mutation and exact-source validation

provenance: supported. Targets: traitmech:000137.

Eight distinct source objects and immutable library records verify, with ten case-sensitive evidence occurrences. One unsupported discussion anchor in the first private draft was repaired before the guarded write. The curation event, append-only history, maintained regeneration, live protein audit, rendered-product checks and exact committed-source QC passed. Failed XML acquisition remains explicit, and Juillard1995 is not graph evidence. Drive publication is pending; no paid research, independent sign-off or status promotion is implied.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fmicb.2018.01148; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5994558/fullTextXML | supports | Native JATS identifiers, license, abstract, complete scientific Introduction/Methods/Results/Discussion/Conclusion, three tables and seven figure captions read. Original figure pixels, raw chromatograms, sequence deposits and unpublished genome work not inspected. The native response contains no supplementary-material element; this is not an exhaustive external supplement search. |
| source-2 | doi:10.2174/1874285801408010025; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4021205/fullTextXML | supports | Native JATS identity/license/abstract and complete scientific body, one table and three figure captions read. Original figure pixels and raw isolate-level data were not inspected. No supplementary-material element in the response; no exhaustive external supplement-absence claim. |
| source-3 | source:uniprot:caseinase-prtP-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AprtP%29+AND+%28organism_name%3ALactococcus%29&amp;format=json&amp;size=100 | context_only | All six returned accession/status/taxon/length/version rows read; full P15292 identity, references, annotations, cross-references and features inspected. Other returned entries were not assessed as exact protein examples. Pagination/total-result headers were not captured; no exhaustive coverage claim. Requested page size: 100. |
| source-4 | source:web:casi-flambard2000-publisher-extraction; https://journals.asm.org/doi/10.1128/AEM.66.12.5134-5140.2000 | supports | Two actual publisher-page tool responses cover all scientific article text lines74–213: abstract/introduction, Methods, Results, Discussion, strain/plasmid table and three figure captions. Original HTML, PDF, figure pixels and raw LC-MS traces were not acquired. Native Europe PMC XML returnedHTTP500. This extraction is retained as a tool artifact, not native fulltext bytes. |
| source-5 | source:uniprot:P15292-json; https://rest.uniprot.org/uniprotkb/P15292.json | context_only | Complete native entry identity, protein-existence level, gene/locus, source taxon, entry/sequence versions, references, sequence, features and relevant cross-references inspected. Entry exactly equals the P15292 object in the separately frozen search response. No independent source-sequence or historical experimental-stock verification claimed. |
| source-6 | source:ols:GO0004252-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004252 | context_only | Native exact term identifier, defining ontology, label, nonobsolete status, definition and selected synonyms inspected; no claim of checking every unrelated cross-reference. |
| source-7 | source:ols:CHEBI25676-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:25676 | context_only | Native exact term identifier, defining ontology, label, nonobsolete status, definition and selected synonyms inspected; no claim of checking every unrelated cross-reference. |
| source-8 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, definition, H2O formula, zero formal charge and full InChI read. Water is the chemically inferred input for peptide-bond hydrolysis, not independently measured consumption in the PrtP casein assay. The original provider retrieval timestamp remains unknown. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, agents, PRs, merges or status promotion.
- Flambard2000 was assessed through two actual publisher-page tool responses covering the full scientific text, strain/plasmid table and three figure captions. Native Europe PMC XML failed with HTTP500. Original HTML/PDF, figure pixels and raw spectra were not acquired. The extraction is a tool artifact rather than original full-text bytes.
- GF1004 is an Opp/AcmA-deficient MG1363-derived host carrying SK11 prtP/prtM, not strain SK11. The released autoproteolyzed SK11 enzyme and the GF1005 C-terminally truncated secreted enzyme are distinct preparations. The latter comparison includes data-not-shown; earlier purified-enzyme peptide identities are secondary citations rather than newly measured by this study.
- The substrate was purified bovine beta-casein A2. Cells washed in MES-KOH pH6.5/2mM CaCl2 were added to0.4%substrate in5mM Tris-HCl pH9 at30C. The final mixed-reaction pH was not separately reported. Results describe3h hydrolysis and at least three repetitions, with matched initial activity and replenishment of the less stable autoproteolyzed enzyme. These conditions are not culture growth measurements.
- Peptide products were identified by LC-MS, with negative-enzyme, Prt-negative, substrate-omission and lysis/background controls. The reported mixture and cleavage profile are condition-dependent. Water input is hydrolysis-class interpretation, one water per cleaved bond; solvent consumption and a unique complete product-mixture balance were not measured. Free amino acids in controls were attributed to leakage. No amino-acid endpoint, growth, calcium-activation, transport or fitness edge is inferred.
- Reviewed P15292 is the current SK11 prtP/LACR_C42 reference, entry156/sequence2,1962residues, taxon272622 and native protein-level evidence. Single-entry and search objects agree. Its24sequence-conflict features against the1989AAA03533 reference prevent claiming full historical assay-allele identity. Domain/GO and active-site annotations include inferred evidence; no directly tested catalytic-residue or autoproteolysis-site graph is asserted.
- RC6 caseinolytic fractions and the YPVEPF product are primary phenotype/product evidence. The bac4240/P1 and bac3135/P2 identities, triads and docking sites are computational assignments, without direct sequence identification of the active enzymes in the inspected paper. Fraction-combination activity does not establish gene-level essentiality. The author species assignment relies on16S similarity. Antimicrobial diffusion is not a measured community-fitness outcome.
- Alves2014 sampled morphology-selected cultivable isolates using LB and casein-agarose screening. Its frequencies do not estimate environmental abundance, and the study does not identify protease genes. Original figure pixels and raw isolate-level results were not inspected. No separate assay replication count or halo uncertainty was reported in the inspected text.
- An ignored-inclusive search of the locked ChEBI name/synonym fields did not establish an exact bovine beta-caseinA2 term; the substrate remains explicitly reviewed label-only. The PrtP node also remains label-only because inspected broadS8/S53 and anchor domains do not establish exact lactocepinIII identity. This is a bounded search, not a claim that no external term exists.
- Eight selected source objects and immutable library records verify; current receipts remain pending rather than confirmed sharing. Empty catalog results and failed gets do not establish remote absence. Reused water retains its unknown original provider acquisition time. Juillard1995 native XML failed with HTTP500 and is not graph evidence. CBORG budget failures and Elsevier429 remained respected.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T014300Z-caseinase-prtp-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Caseinase: PrtP hydrolysis, preparation-specific products and protein identity'
started_at: '2026-12-13T00:56:11Z'
finished_at: '2026-12-13T01:43:00Z'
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
summary: Assess representative SK11-derived PrtP casein hydrolysis, exact protein-reference
  scope and measured peptide products, while preserving independent RC6 phenotype
  evidence and its unresolved protein assignments.
source:
  git_revision: 0c3cf6d4184a8a58c0dafae72e4c59d93f2e02bc
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: e850468414a1c559d20dfbc207bccd281bf31197838562adae66de753ea3406a
    role: context
  - path: app/dashboard/priority.json
    sha256: 6c9a13604523eb9d716177cde50878555f3375fef408a594f9bdae0441bc4eae
    role: context
  - path: app/discussions/data.js
    sha256: 2e385623509630931a13e88b67aa84794b2ec3267e504b35b812b1e0daaceb95
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/caseinase_activity.yaml
    sha256: 6f1ffac10b5c40d5d0d507566edee4dba194c3665bdb30ed31880718d969329f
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
  - path: history/records/caseinase_activity/2026-12-13T012242Z-codex-d6b914.yaml
    sha256: 1cdc4f0030de3fa67e0adacf81a0e1ddd2a29eb3558ec2a66a3df5cd80bf59ce
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: bd5b546f6669ae06e26828eece92950cfc8b05cc7af20275e0afb3d535525fb2
    role: context
  - path: pages/category/physiology.html
    sha256: 966bd6088e5d85e9aa60df1a02ef23b2f9caecf50e8b2d8c2bf69bf1e229c599
    role: context
  - path: pages/data/traits.json
    sha256: 421997fe67687bf68c9f1844d5ec9a29975486a1e5e818376571fcbc9945c79f
    role: context
  - path: pages/traits/physiology/caseinase_activity.html
    sha256: 56e68d76e24ddb59c7e69bec2b37249eea75876b24d167140535ac850fa444e3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c9b5eccb704cc546b37d5187f53f30dd78127a80a0c1ee593ae3f569a5479305
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e035c0707045af2e0e7a5bab90e284ded2b8ca748dc1abaa52255e014a782d0e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 522419fb3e806adf7cdc1e9ee2b58ad4c6701c26e9a97da3abbe1e02bd2598b7
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 91aa632e9dd916ad296134baaf1008f4510d027d789f820ff141779373c43a87
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 1c45e115fd649c32207cdcdbf786c15ba9fa805f0d95f63bd7cc5a459a5bf74d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b88e6e6f2a57bac16f71d06bd902b1da03b2b3cd767d02626d94ada7466a03a9
    role: context
  - path: research/caseinase_activity-causal-research-2026-12-13.md
    sha256: 06a14d9b5cbc1258f69bd7f1928cc79b92229c9b3ff9efe4f3822ab32b915365
    role: context
  - path: research/caseinase_activity-causal-sources-2026-12-13.json
    sha256: 1d3ee0b6388f30d086df0f65f408bd5433eb87efd268adf88897c4bdbb45a1e7
    role: context
  - path: research/traits/metabolism/proteolysis-deep-research-falcon.md
    sha256: 240c11b1e19fbeb69f54d279ef2fb4438faf743a97a62e92ddd5abfea41ad028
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
- target_id: traitmech:000137
  path: data/traits/physiology/caseinase_activity.yaml
  label: caseinase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record; definition, identifier,
    parent, canonical example and PROPOSED status retained.
scope:
  description: Complete record, all six nodes and five edges, source evidence, protein
    example, discussions, history and affected generated products.
  selection: One complete microbial enzyme-activity record with a representative mechanism;
    no whole-family or whole-corpus completion claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000137
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged from the initial inventory.
  - target: Uninspected source material
    reason: Original publisher HTML/PDF, figure pixels, raw spectra and independent
      historical deposited-sequence comparison were not acquired. Flambard2000 scientific
      text and captions were assessed through actual publisher-page tool responses.
  - target: Other caseinases and parent phenotype mechanism
    reason: PrtP is not assigned to RC6; no universal product profile or independent
      reassessment of the parent graph is claimed.
  - target: Atomic, growth and community mechanisms
    reason: No catalytic-residue, calcium-activation, uptake, growth, antimicrobial
      or community-fitness edge is inferred from the selected hydrolysis experiments.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000137
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000137
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000137
  command: uv run --offline python .temp/causal-20261210/inspect_casi_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unrelated protein uses, mapping owners
    and ontology lock remain unchanged.
  target_ids:
  - traitmech:000137
  command: uv run --offline python .temp/causal-20261210/verify_casi_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eight source objects and ten exact evidence occurrences verify; library
    publication remains pending.
  target_ids:
  - traitmech:000137
  command: uv run --offline python .temp/causal-20261210/verify_casi_sources_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Maintained graph, predicate, snippet, anchor, schema and grounding checks
    passed after repairing one unsupported discussion anchor.
  target_ids:
  - traitmech:000137
  command: uv run --offline python .temp/causal-20261210/check_casi_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P15292 primary accession, taxon, reviewed status and entry/sequence versions
    passed the live audit.
  target_ids:
  - traitmech:000137
  command: uv run --offline python .temp/causal-20261210/run_casi_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3389/fmicb.2018.01148
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5994558/fullTextXML
  accessed_at: '2026-12-13T01:00:14.517508Z'
  support: supports
  summary: Native JATS identifiers, license, abstract, complete scientific Introduction/Methods/Results/Discussion/Conclusion,
    three tables and seven figure captions read. Original figure pixels, raw chromatograms,
    sequence deposits and unpublished genome work not inspected. The native response
    contains no supplementary-material element; this is not an exhaustive external
    supplement search.
  snapshot_sha256: 887ec3b4a45f40881ddd4c91c280cde4e38308e40b2f924d0c4689073b138c20
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.2174/1874285801408010025
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4021205/fullTextXML
  accessed_at: '2026-12-13T01:08:47.700389Z'
  support: supports
  summary: Native JATS identity/license/abstract and complete scientific body, one
    table and three figure captions read. Original figure pixels and raw isolate-level
    data were not inspected. No supplementary-material element in the response; no
    exhaustive external supplement-absence claim.
  snapshot_sha256: 08574a5a69a848b83b36ccf612021f555ff55f804fe95dbd51be0bcd205ab955
- evidence_id: source-3
  kind: database
  reference: source:uniprot:caseinase-prtP-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AprtP%29+AND+%28organism_name%3ALactococcus%29&format=json&size=100
  accessed_at: '2026-12-13T01:08:48.260476Z'
  support: context_only
  summary: 'All six returned accession/status/taxon/length/version rows read; full
    P15292 identity, references, annotations, cross-references and features inspected.
    Other returned entries were not assessed as exact protein examples. Pagination/total-result
    headers were not captured; no exhaustive coverage claim. Requested page size:
    100.'
  snapshot_sha256: 83b203b7668cd7ab69597cea1d062ff087db651e0944c264b9036fd56bf34cbe
- evidence_id: source-4
  kind: primary_source
  reference: source:web:casi-flambard2000-publisher-extraction
  locator: https://journals.asm.org/doi/10.1128/AEM.66.12.5134-5140.2000
  accessed_at: '2026-12-13T01:09:37.724289Z'
  support: supports
  summary: 'Two actual publisher-page tool responses cover all scientific article
    text lines74–213: abstract/introduction, Methods, Results, Discussion, strain/plasmid
    table and three figure captions. Original HTML, PDF, figure pixels and raw LC-MS
    traces were not acquired. Native Europe PMC XML returnedHTTP500. This extraction
    is retained as a tool artifact, not native fulltext bytes.'
  snapshot_sha256: 84a9606018719340c1e1eefe880df1031f39eab2ceb5d02c211abb6d2cfcc067
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P15292-json
  locator: https://rest.uniprot.org/uniprotkb/P15292.json
  accessed_at: '2026-12-13T01:11:14.472805Z'
  support: context_only
  summary: Complete native entry identity, protein-existence level, gene/locus, source
    taxon, entry/sequence versions, references, sequence, features and relevant cross-references
    inspected. Entry exactly equals the P15292 object in the separately frozen search
    response. No independent source-sequence or historical experimental-stock verification
    claimed.
  snapshot_sha256: f00901558b725f314e0ebd46cb9a3dff262214dc054d5d774b138ee0b59a0428
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0004252-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004252
  accessed_at: '2026-12-13T01:11:15.005315Z'
  support: context_only
  summary: Native exact term identifier, defining ontology, label, nonobsolete status,
    definition and selected synonyms inspected; no claim of checking every unrelated
    cross-reference.
  snapshot_sha256: a0cd84ccbad27f2b613b59f2c79bc8f177440f5b7c4a600be5b8f13912c174a7
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI25676-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:25676
  accessed_at: '2026-12-13T01:11:15.709424Z'
  support: context_only
  summary: Native exact term identifier, defining ontology, label, nonobsolete status,
    definition and selected synonyms inspected; no claim of checking every unrelated
    cross-reference.
  snapshot_sha256: 79fca0300305bd44413f4943a9f15eafa91e612c280b6204d78b14568aa41a25
- evidence_id: source-8
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T01:11:05.003156Z'
  support: context_only
  summary: Native water identity, definition, H2O formula, zero formal charge and
    full InChI read. Water is the chemically inferred input for peptide-bond hydrolysis,
    not independently measured consumption in the PrtP casein assay. The original
    provider retrieval timestamp remains unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Substrate-defined phenotype and retained hierarchy
  outcome: supported
  summary: The record denotes production of active casein-hydrolyzing protease, retaining
    its PROPOSED identifier, phenotype parent and B. cereus canonical example. RC6
    hydrolysis and the Alves casein-agarose screen support that phenotype. Generic
    serine-type endopeptidase GO0004252 is broader than casein specificity and is
    not an equivalent organism-trait xref.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-1
  - source-2
  - source-6
- assessment_id: catalysis
  area: graph
  topic: PrtP activity and organism phenotype
  outcome: supported
  summary: Graph prtp_caseinase_mechanism nodes casi_prtp_enzyme/casi_endopeptidase_function/casi_activity_phenotype
    and edges0/4 connect identified SK11-derived PrtP to hydrolysis and representative
    caseinolytic production. Prt-negative GF100 and enzyme-omission controls support
    dependence on the proteinase. The serine-proteinase class is corroborated by reviewed
    P15292, without claiming directly tested catalytic residues.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-4
  - source-5
  - source-6
- assessment_id: chemistry
  area: graph
  topic: Beta-casein input, hydrolytic water and peptide output
  outcome: supported
  summary: Edges1-3 represent supplied bovine beta-casein A2, inferred water input
    and measured mixed oligopeptides. LC-MS supports peptide products; free amino
    acids in controls were attributed to leakage. Transport controls did not support
    detectable di/tripeptide release. One water per cleaved bond is chemical interpretation;
    neither solvent consumption nor a single complete mixture balance was measured.
    Protein and exact substrate remain reviewed label-only after bounded grounding
    checks.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-4
  - source-6
  - source-7
  - source-8
- assessment_id: preparation-scope
  area: graph
  topic: Source strain, engineered host and released enzyme
  outcome: supported
  summary: The SK11 source protein, Opp/AcmA-deficient MG1363-derived GF1004 carrying
    pNZ521 prtP/prtM, autoproteolyzed SK11 enzyme and GF1005 anchor-truncated secretion
    construct remain distinct. Similar total hydrolysis does not imply the same peptide
    profile. At least three repetitions, matched starting activity and replenishment
    of unstable released enzyme qualify the comparison. Final mixed-reaction pH was
    not separately reported; the secreted-truncation comparison includes data-not-shown.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-4
- assessment_id: protein-identity
  area: grounding
  topic: Reviewed P15292 and historical allele limits
  outcome: supported
  summary: P15292 entry156/sequence2 is the 1962-residue reviewed SK11 prtP/LACR_C42
    reference, taxon272622, with native protein-level evidence. Native single-entry
    and search objects agree. Twenty-four conflict features against the original AAA03533
    sequence preclude claiming complete historical assay-allele authentication. Broad
    S8/S53 and anchor domains do not establish exact lactocepinIII identity. Native
    citation metadata were checked, without claiming to inspect those separate full
    primary papers.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-5
  - source-3
  - source-4
- assessment_id: rc6-evidence
  area: evidence
  topic: Measured RC6 phenotype versus modeled protein assignments
  outcome: supported
  summary: RC6 colonies, supernatant and active fractions support caseinolysis; YPVEPF
    was identified as a casein-derived peptide. bac4240/P1 and bac3135/P2 are structural-model/docking
    assignments, not direct identities of the active enzymes. Combining fractions
    does not establish gene-level essentiality or individual purity. RC6 species assignment
    used 16S similarity; diffusion assays do not establish community fitness. Revised
    notes preserve these boundaries and an open protein-identity discussion.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-1
- assessment_id: scope-and-gaps
  area: completeness
  topic: Sampling, assay limits and unresolved mechanism
  outcome: supported
  summary: All five represented relationships have bounded support. Alves2014 sampled
    morphology-selected cultivable isolates and does not establish environmental prevalence
    or protease genes. The representative graph gap is resolved while RC6 identity,
    PrtP historical allele and direct atomic mechanism remain open. Calcium/conformation
    explanations and exact cleavage preferences are not elevated into universal causal
    steps. Original figure pixels and raw measurements were outside the inspection.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-2
  - source-1
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Guarded mutation and exact-source validation
  outcome: supported
  summary: Eight distinct source objects and immutable library records verify, with
    ten case-sensitive evidence occurrences. One unsupported discussion anchor in
    the first private draft was repaired before the guarded write. The curation event,
    append-only history, maintained regeneration, live protein audit, rendered-product
    checks and exact committed-source QC passed. Failed XML acquisition remains explicit,
    and Juillard1995 is not graph evidence. Drive publication is pending; no paid
    research, independent sign-off or status promotion is implied.
  target_ids:
  - traitmech:000137
  evidence_ids:
  - source-4
  - source-5
  - source-1
  - source-2
findings: []
actions: []
links:
- research/caseinase_activity-causal-sources-2026-12-13.json
- research/caseinase_activity-causal-research-2026-12-13.md
- history/records/caseinase_activity/2026-12-13T012242Z-codex-d6b914.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  agents, PRs, merges or status promotion.
- Flambard2000 was assessed through two actual publisher-page tool responses covering
  the full scientific text, strain/plasmid table and three figure captions. Native
  Europe PMC XML failed with HTTP500. Original HTML/PDF, figure pixels and raw spectra
  were not acquired. The extraction is a tool artifact rather than original full-text
  bytes.
- GF1004 is an Opp/AcmA-deficient MG1363-derived host carrying SK11 prtP/prtM, not
  strain SK11. The released autoproteolyzed SK11 enzyme and the GF1005 C-terminally
  truncated secreted enzyme are distinct preparations. The latter comparison includes
  data-not-shown; earlier purified-enzyme peptide identities are secondary citations
  rather than newly measured by this study.
- The substrate was purified bovine beta-casein A2. Cells washed in MES-KOH pH6.5/2mM
  CaCl2 were added to0.4%substrate in5mM Tris-HCl pH9 at30C. The final mixed-reaction
  pH was not separately reported. Results describe3h hydrolysis and at least three
  repetitions, with matched initial activity and replenishment of the less stable
  autoproteolyzed enzyme. These conditions are not culture growth measurements.
- Peptide products were identified by LC-MS, with negative-enzyme, Prt-negative, substrate-omission
  and lysis/background controls. The reported mixture and cleavage profile are condition-dependent.
  Water input is hydrolysis-class interpretation, one water per cleaved bond; solvent
  consumption and a unique complete product-mixture balance were not measured. Free
  amino acids in controls were attributed to leakage. No amino-acid endpoint, growth,
  calcium-activation, transport or fitness edge is inferred.
- Reviewed P15292 is the current SK11 prtP/LACR_C42 reference, entry156/sequence2,1962residues,
  taxon272622 and native protein-level evidence. Single-entry and search objects agree.
  Its24sequence-conflict features against the1989AAA03533 reference prevent claiming
  full historical assay-allele identity. Domain/GO and active-site annotations include
  inferred evidence; no directly tested catalytic-residue or autoproteolysis-site
  graph is asserted.
- RC6 caseinolytic fractions and the YPVEPF product are primary phenotype/product
  evidence. The bac4240/P1 and bac3135/P2 identities, triads and docking sites are
  computational assignments, without direct sequence identification of the active
  enzymes in the inspected paper. Fraction-combination activity does not establish
  gene-level essentiality. The author species assignment relies on16S similarity.
  Antimicrobial diffusion is not a measured community-fitness outcome.
- Alves2014 sampled morphology-selected cultivable isolates using LB and casein-agarose
  screening. Its frequencies do not estimate environmental abundance, and the study
  does not identify protease genes. Original figure pixels and raw isolate-level results
  were not inspected. No separate assay replication count or halo uncertainty was
  reported in the inspected text.
- An ignored-inclusive search of the locked ChEBI name/synonym fields did not establish
  an exact bovine beta-caseinA2 term; the substrate remains explicitly reviewed label-only.
  The PrtP node also remains label-only because inspected broadS8/S53 and anchor domains
  do not establish exact lactocepinIII identity. This is a bounded search, not a claim
  that no external term exists.
- Eight selected source objects and immutable library records verify; current receipts
  remain pending rather than confirmed sharing. Empty catalog results and failed gets
  do not establish remote absence. Reused water retains its unknown original provider
  acquisition time. Juillard1995 native XML failed with HTTP500 and is not graph evidence.
  CBORG budget failures and Elsevier429 remained respected.
tags:
- microbiology
- caseinase
- prtp
- protein-identity
- assay-scope
```
