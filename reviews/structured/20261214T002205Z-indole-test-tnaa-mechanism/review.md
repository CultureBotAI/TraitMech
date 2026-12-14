# Indole test positive: bounded TnaA catalysis and assay outcome

- Review: 20261214T002205Z-indole-test-tnaa-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T23:13:17Z
- Finished UTC: 2026-12-14T00:22:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative protein-to-catalysis-to-indole-test path, keeping primary perturbations, native protein identity, strain-specific phenotype evidence and assay chemistry distinct.

## Scope And Provenance

Whole maintained record, five nodes and four edges, one protein reference, one qualified phenotype example, definition/evidence, discussions, history and affected products.

Selection: One whole microbial assay-phenotype record; no graph node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ea73b0bac9f00ab0a79ba0bc4dbb616de08a0f5a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1005011 | data/traits/other/indole_test_positive.yaml | maintained | indole test positive |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1005011 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1005011 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1005011 | Public review inputs match committed blobs. |
| derived-products | passed | True | METPO:1005011 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | METPO:1005011 | Eight native objects, exact local library receipts and eight bounded excerpts verified with representation limits. |
| candidate-science | passed | True | METPO:1005011 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | METPO:1005011 | One reviewed K12 TnaA reference protein passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### A cellular assay phenotype with a qualified H10407 example

identity: supported. Targets: METPO:1005011.

The preserved definition concerns indole production and a positive test, distinct from molecular catalysis and external color chemistry. H10407/ATCC35401 produces measurable indole under BHI plus 5 mM L-tryptophan, 37 C, 250 rpm and 24 h conditions. HIA and Kovacs both detect the phenotype but give different estimates. The existing taxon identifier is preserved; no independent stock sequencing or species-wide constitutive phenotype is asserted.

### TnaA enables catalysis; edge 0

graph: supported. Targets: METPO:1005011.

Li and Young use MG1655 derivatives with chromosomal TnaA-sfGFP fusions. K270A retains polar localization while indole output falls to background; Table 3 reports 10.9 percent, not zero. The LB table values average two independent cultures at OD600 1.5. This supports a catalytic contribution without proving that localization controls activity, equating engineered constructs with native reference protein, or asserting purified-enzyme kinetics. The complete native main text and tables were inspected, with original figure pixels and earlier assay details explicitly outside scope.

### Catalysis uses tryptophan and yields indole; edges 1-2

graph: supported. Targets: METPO:1005011.

The primary Gaimster article describes TnaA conversion and a nonproducing BW25113 deletion; original Figure 1 shows the parental supernatant production time course with three independent repeats. Its knockout survival plots are not a direct production plot or genetic complementation. Native UniProt and selected GO terms specify reference chemistry. The zwitterionic substrate and specific 1H-indole are database reference forms, not measured culture microstates or a full stoichiometric network.

### Adequate production supports the test outcome; edge 3

graph: supported. Targets: METPO:1005011.

The terminal link is condition-dependent: sufficient catalytic production and suitable detection yield a positive assay. H10407 supplies an independent phenotype observation, not a TnaA intervention in that strain. Original Darkoh Figures 1 and 3 retain calibration and specificity limits: 1-methylindole also responds in HIA, proposed skatole interference was not identified, and high-concentration responses can be nonlinear. HIA/Kovacs measurements are not interchangeable concentrations.

### Protein family, exact reference and molecular function are separate

grounding: supported. Targets: METPO:1005011.

InterPro IPR013440 is the tryptophanase family, distinct from the broader beta-eliminating lyase parent and tyrosine phenol-lyase sibling. Reviewed P0A853 entry 164/sequence 1 is a 471-residue K12 native reference with explicit MG1655 chromosome and source-strain links; it is not an experimental fusion, mutant or authenticated H10407 allele. GO0009034 identifies catalytic function. CHEBI16881 refines the earlier indole-isomer class. Focused live protein validation supports the selected current reference; family membership alone is not experimental proof for every member.

### The supported path does not settle regulatory or survival models

completeness: supported. Targets: METPO:1005011.

Every represented node and edge has been assessed. Protein focus sequestration, loop occlusion, active oligomer populations, stationary-phase survival, exact H10407 protein identity and all microbial indole pathways remain outside the causal claim. Gaimster apparent cell-associated values differ from extracellular measurements; image equations and partitioning uncertainties are not silently incorporated. Li prose/table discrepancies and fragment instability limits are retained. The prior missing representative protein-path discussion is resolved, while these broader questions remain open.

### Native representations, actual publication receipts and reproducible checks

provenance: supported. Targets: METPO:1005011.

Eight native objects comprise three papers, three figures and two registries; figures are not independent experiments. Eight literal excerpts verify against retained views, and current selected-source publication counts are {'pending': 8}. Three text extractions are derived aids. Rhea access failure, the separate failed historical ChEBI registration and CBORG budget failures remain explicit. Guarded curation/history, maintained products, focused live protein audit and exact-source QC passed. This is author self-review with SEEDED status preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pone.0093168; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0093168 | supports | Complete scientific Abstract, Introduction, Materials and Methods, Results and Discussion, and captions 1-4 read from the native HTML text view. Original figure pixels and image-encoded equations have not yet been inspected. References inspected only for selected leads; no complete notice clearance claimed. |
| source-2 | doi:10.1186/s12866-015-0346-3; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4323232/fullTextXML | supports | Native metadata and complete scientific Abstract, Background, Results, Discussion, Conclusions, Methods, Tables 1-5 and captions 1-9 read. Original figure pixels and supplemental primer PDF have not yet been inspected; references read only for selected leads. |
| source-3 | doi:10.1128/aem.02787-15; https://pmc.ncbi.nlm.nih.gov/articles/PMC4651089/ | supports | Complete scientific Abstract, Introduction, Methods, Results, Discussion and captions 1-3 read from preserved native HTML. References inspected only for selected leads; original figure pixels remain a separate pending inspection. |
| source-4 | source:uniprot:P0A853-json; https://rest.uniprot.org/uniprotkb/P0A853.json | context_only | Native entry status, versions, sequence, organism, gene/locus, evidence level, comments, publication scopes/source-strain comments and selected EMBL/GO/InterPro/Proteomes/PDB cross-references read. No assertion that every unrelated annotation was scientifically revalidated. |
| source-5 | source:gaimster2014:figure1; https://journals.plos.org/plosone/article/figure/image?size=large&amp;id=10.1371/journal.pone.0093168.g001 | supports | Complete original publisher figure PNG visually inspected, including both axes, symbols, error bars, legend and time scale; parent caption and Methods read separately. |
| source-6 | source:interpro:IPR013440-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013440/ | context_only | Complete native JSON read, including family type, hierarchy, member signatures, molecular-function annotation, description and representative structure. |
| source-7 | source:darkoh2015:figure1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ac5d/4651089/2513fd04023a/zam9991167400001.jpg | supports | Complete original figure visually inspected; parent native Methods, Results, Discussion and caption read separately. |
| source-8 | source:darkoh2015:figure3; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ac5d/4651089/62354ce8f8c8/zam9991167400003.jpg | supports | Complete original figure visually inspected; parent native Methods, Results, Discussion and caption read separately. |

## Limits And Additional Notes

- One representative mechanism links TnaA protein to tryptophanase catalysis and a condition-dependent positive indole test. It does not cover every microbial indole pathway, all assay interferences or universal expression. Protein-source and phenotype-example strains remain distinct.
- Li and Young main native JATS text, Methods, Tables 1-5 and captions 1-9 were inspected. MG1655-derived chromosomal sfGFP fusions and mutants are distinct from native reference protein. K270A retains polar localization while lowering output to background; Table 3 gives 10.9 percent, not literal zero. The LB OD600 1.5 tables average two cultures; M9 Figure 1 uses three replicates with SD. Detailed assay chemistry refers to earlier work. Original figure pixels, the primer supplement and the earlier full protocol were not inspected.
- The Li paper describes sequencing the tnaA region, but no experimental stock sequence was independently resequenced or authenticated here. Unstable truncated proteins and data-not-shown production cannot establish clean domain requirements. The prose description of 43-78 percent decreases differs from Table 2 remaining values. Proposed focus sequestration, loop occlusion and localization-dependent regulation remain models rather than graph edges.
- Gaimster et al. principal production strain is BW25113; W3110 is separately used in the UV partitioning experiment. Complete scientific main text and captions were read, and original Figure 1 was inspected. The parental supernatant time course reaches approximately 0.7-0.8 mM in LB at 37 C, 120 rpm, with three independent repeats. The source describes the deletion as nonproducing, but its plotted knockout endpoints are survival, not a direct knockout production curve or genetic complementation.
- The approximately 60 mM Gaimster value is calculated cell-associated indole, not extracellular medium or measured cytosolic concentration. Image-encoded equations were not inspected; UV/Kovacs and lipid-partitioning uncertainties remain outside the represented mechanism. Exogenous 1 mM indole failing to restore survival is not genetic complementation or evidence against catalytic production.
- Darkoh et al. full scientific main text and original Figures 1 and 3 were inspected. H10407/ATCC35401 was grown in BHI plus 5 mM L-tryptophan at 37 C, 250 rpm for 24 h. HIA yielded 3.3 +/- 0.22 mM versus Kovacs 4.7 +/- 0.33 mM, with SD from three experiments assayed in triplicate. This independently supports the phenotype under those conditions; it does not identify or perturb a H10407 TnaA protein.
- HIA hydroxylamine/acid chemistry is external detection, not cellular catalysis. Native Figure 1 shows that 1-methylindole also reacts. The source category label nonbiological includes compounds that occur biologically and is not adopted as a biological assertion. Proposed skatole interference was not chemically identified. Calibration, medium blanks, high-concentration nonlinearity and dilution affect interpretation.
- Reviewed P0A853 entry 164/sequence 1 is a 471-residue K12 reference with b3708/JW3686 and UP000000625. Its native citations and chromosome cross-reference explicitly link MG1655; this supports the native reference identity without equating it to an engineered fusion, K270A mutant, exact experimental stock or H10407 allele. InterPro IPR013440 is the tryptophanase family, distinct from its broader beta-eliminating lyase parent and tyrosine phenol-lyase sibling. Family membership alone is not experimental validation of every member.
- GO0009034 and UniProt provide the reference reaction: L-tryptophan and water to 1H-indole, pyruvate and ammonium, with PLP as cofactor. CHEBI57912 is the reference zwitterion, not a measured culture microstate; CHEBI16881 is specific 1H-indole rather than the earlier CHEBI35581 isomer class. The graph draws only the focal substrate and product. No full flux, stoichiometric network or cellular energy budget is claimed. The native Rhea RXN request returned HTTP403, so no independent Rhea-file inspection is claimed.
- Locked GO, RO and ChEBI inputs were inspected for selected terms and used by maintained grounding reports; this is not a full ontology audit. Historical GO/RO library verification exists. The retained ChEBI selected-ingest attempt failed, so that ontology object is not claimed registered or shared. It is separate from the eight successfully registered selected objects in this manifest.
- Eight native originals comprise three paper representations, three original figure images and two registry responses; the figures are not additional independent experiments. Three text views are derived inspection aids. Eight literal excerpt occurrences are verified. Current selected-source library receipt counts are {'pending': 8}; pending publication is not shared status.
- The original Gaimster main-source canary preceded figure acquisition; its statement that pixels were not yet inspected is historical acquisition scope. The separate Figure 1 canary records the later inspection. The later Li perturbation and current protein metadata address the earlier canary request for a stronger enzyme source without resolving its unrelated survival models.
- Previously retained CBORG Tavily/Valency/Context7 budget failures are not presented as successful current calls. Web discovery and notice searches are bounded, not exhaustive correction/retraction clearance. ASM public access does not imply an open license. No paid research, independent scientific sign-off, diagnostic-performance certification, PR or merge is implied.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T002205Z-indole-test-tnaa-mechanism
kind: record
repository: culturebotai/TraitMech
title: 'Indole test positive: bounded TnaA catalysis and assay outcome'
started_at: '2026-12-13T23:13:17Z'
finished_at: '2026-12-14T00:22:05Z'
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
summary: Assess a representative protein-to-catalysis-to-indole-test path, keeping
  primary perturbations, native protein identity, strain-specific phenotype evidence
  and assay chemistry distinct.
source:
  git_revision: ea73b0bac9f00ab0a79ba0bc4dbb616de08a0f5a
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
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 50c3de97583a5998149436e80a89307bf9f52b806b79e16ccba9c682ff22937b
    role: context
  - path: app/dashboard/priority.json
    sha256: f9dba94e3252c7e5436ea1bc95c69c46f97bf38e53348d1dae7304987b95dbf4
    role: context
  - path: app/discussions/data.js
    sha256: eeb7f6e7f5cc31a2ca3bdc533e64711584200f3d376c784749e365e861bb679e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/other/indole_test_positive.yaml
    sha256: 70f181fad72562223f9222c3a3f5a1aa53dbab572a3a77140ded94d16c378c53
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
  - path: history/records/indole_test_positive/2026-12-13T235818Z-codex-85cac2.yaml
    sha256: 3726e09d8c56189adb8834ec99898fd5ef847707862eea839c8c547bf53c478e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 3d63549828a32cc886054cbf35c062394b5cea06134da7bb79b1ef151b83bd5f
    role: context
  - path: pages/category/other.html
    sha256: c19dbdccf4e4ebc749129ff288940f0a870e43f8c5c5fcd75b409c1ae3128bc4
    role: context
  - path: pages/data/traits.json
    sha256: f8950b941707670aa203466e013c22f2bba87fd456715bef4a63a66bec403536
    role: context
  - path: pages/traits/other/indole_test_positive.html
    sha256: 79cb7e9d149637fcb25bb50c7463133b8924983c20ebbbf8140b844add6761f1
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 617de2ddfccd6c10718710888ad2718d296fc1abd6bd2166135dece7b1de3160
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1e6cdc016235ff526d14daa0e2276b95eab9cfa2d643f6e9d398793e396a2f58
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8e7fd0a22a0d9a42dbd91f77a2d5734c119a78aabe37751290752a9209acf6c7
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 8cc44428b7ba10dca8305e74bc28bff75a49ba874fa35339c879490010d40744
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: cc58dcdb73887bb467bd294d8fc26580d1d61f4acdd118b55253c70cbd21899e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f2afc22eca8f1a6502f69bd2c476b598b9f1c3c747b0f2c2b4c369d360787754
    role: context
  - path: research/indole_test_positive-causal-research-2026-12-13.md
    sha256: d89a52f48949611dcca125fb61af663f1d2de6985d548b8cbd8d68bd3152f009
    role: context
  - path: research/indole_test_positive-causal-sources-2026-12-13.json
    sha256: 6e0eb3fdb4847e26daee70480e8989d5607ecdbbf083906d08996b556127b35b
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
- target_id: METPO:1005011
  path: data/traits/other/indole_test_positive.yaml
  label: indole test positive
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole maintained record, five nodes and four edges, one protein reference,
    one qualified phenotype example, definition/evidence, discussions, history and
    affected products.
  selection: One whole microbial assay-phenotype record; no graph node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1005011
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Original Li figure pixels, primer supplement and earlier detailed assay
      protocol; Gaimster image equations; independent raw-data reanalysis and experimental-stock
      resequencing.
  - target: Unestablished universal and regulatory claims
    reason: No universal indole-test sensitivity, comprehensive interference catalog,
      H10407 exact TnaA allele, deterministic focus-mediated regulation, literal zero
      mutant signal or full cellular reaction/energy network is asserted.
  - target: Independent Rhea object and exhaustive notice surveillance
    reason: The native Rhea RXN request returned HTTP403. GO/UniProt reference chemistry
      and bounded notice searches do not constitute independent Rhea-file inspection
      or exhaustive correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1005011
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - METPO:1005011
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - METPO:1005011
  command: uv run --offline python .temp/causal-20261210/inspect_indp_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - METPO:1005011
  command: uv run --offline python .temp/causal-20261210/verify_indp_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eight native objects, exact local library receipts and eight bounded excerpts
    verified with representation limits.
  target_ids:
  - METPO:1005011
  command: uv run --offline python .temp/causal-20261210/verify_indp_sources.py verify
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
  - METPO:1005011
  command: uv run --offline python .temp/causal-20261210/check_indp_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed K12 TnaA reference protein passed the live audit with explicit
    historical construct limits.
  target_ids:
  - METPO:1005011
  command: uv run --offline python .temp/causal-20261210/run_indp_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pone.0093168
  locator: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0093168
  accessed_at: '2026-12-13T23:32:36.148049Z'
  support: supports
  summary: Complete scientific Abstract, Introduction, Materials and Methods, Results
    and Discussion, and captions 1-4 read from the native HTML text view. Original
    figure pixels and image-encoded equations have not yet been inspected. References
    inspected only for selected leads; no complete notice clearance claimed.
  snapshot_sha256: 40f8962924ea240009c84b880c37ae79ea2250f6d6ef7fd7edc190bf74342de4
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1186/s12866-015-0346-3
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4323232/fullTextXML
  accessed_at: '2026-12-13T23:32:36.149952Z'
  support: supports
  summary: Native metadata and complete scientific Abstract, Background, Results,
    Discussion, Conclusions, Methods, Tables 1-5 and captions 1-9 read. Original figure
    pixels and supplemental primer PDF have not yet been inspected; references read
    only for selected leads.
  snapshot_sha256: dc39a6f25c916d3734b9ec877183da7fb6fcd07bba882ea2016570c3de4818cd
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/aem.02787-15
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4651089/
  accessed_at: '2026-12-13T23:32:36.151418Z'
  support: supports
  summary: Complete scientific Abstract, Introduction, Methods, Results, Discussion
    and captions 1-3 read from preserved native HTML. References inspected only for
    selected leads; original figure pixels remain a separate pending inspection.
  snapshot_sha256: d5d97c5714f492085b1d5f9bf49a6109c539c0bef961621916106894e6f18cf8
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P0A853-json
  locator: https://rest.uniprot.org/uniprotkb/P0A853.json
  accessed_at: '2026-12-13T23:32:36.152343Z'
  support: context_only
  summary: Native entry status, versions, sequence, organism, gene/locus, evidence
    level, comments, publication scopes/source-strain comments and selected EMBL/GO/InterPro/Proteomes/PDB
    cross-references read. No assertion that every unrelated annotation was scientifically
    revalidated.
  snapshot_sha256: ccc4c22d4b2ae36774155627eb85785b42707934a948def9fb8250730ea5f3a8
- evidence_id: source-5
  kind: primary_source
  reference: source:gaimster2014:figure1
  locator: https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0093168.g001
  accessed_at: '2026-12-13T23:32:36.153453Z'
  support: supports
  summary: Complete original publisher figure PNG visually inspected, including both
    axes, symbols, error bars, legend and time scale; parent caption and Methods read
    separately.
  snapshot_sha256: 13181138ca148506785cfca978166f1f45d9f709a8cf6cda3b1e112b49d8bed0
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR013440-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013440/
  accessed_at: '2026-12-13T23:32:36.154221Z'
  support: context_only
  summary: Complete native JSON read, including family type, hierarchy, member signatures,
    molecular-function annotation, description and representative structure.
  snapshot_sha256: 7a07664e846f5a87137adebb638ec3987d48661df4a70df6bf59b7a83591e818
- evidence_id: source-7
  kind: primary_source
  reference: source:darkoh2015:figure1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ac5d/4651089/2513fd04023a/zam9991167400001.jpg
  accessed_at: '2026-12-13T23:32:36.155201Z'
  support: supports
  summary: Complete original figure visually inspected; parent native Methods, Results,
    Discussion and caption read separately.
  snapshot_sha256: d411d1b869cecddc78290b00e02936e0fae12ec67e3216004c004f5074458071
- evidence_id: source-8
  kind: primary_source
  reference: source:darkoh2015:figure3
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ac5d/4651089/62354ce8f8c8/zam9991167400003.jpg
  accessed_at: '2026-12-13T23:32:36.156081Z'
  support: supports
  summary: Complete original figure visually inspected; parent native Methods, Results,
    Discussion and caption read separately.
  snapshot_sha256: 63eff7e4a681700f959c4820a18af6f66debc870abab06c6954f509e943407ed
assessments:
- assessment_id: identity
  area: identity
  topic: A cellular assay phenotype with a qualified H10407 example
  outcome: supported
  summary: The preserved definition concerns indole production and a positive test,
    distinct from molecular catalysis and external color chemistry. H10407/ATCC35401
    produces measurable indole under BHI plus 5 mM L-tryptophan, 37 C, 250 rpm and
    24 h conditions. HIA and Kovacs both detect the phenotype but give different estimates.
    The existing taxon identifier is preserved; no independent stock sequencing or
    species-wide constitutive phenotype is asserted.
  target_ids:
  - METPO:1005011
  evidence_ids:
  - source-3
  - source-8
- assessment_id: catalytic-role
  area: graph
  topic: TnaA enables catalysis; edge 0
  outcome: supported
  summary: Li and Young use MG1655 derivatives with chromosomal TnaA-sfGFP fusions.
    K270A retains polar localization while indole output falls to background; Table
    3 reports 10.9 percent, not zero. The LB table values average two independent
    cultures at OD600 1.5. This supports a catalytic contribution without proving
    that localization controls activity, equating engineered constructs with native
    reference protein, or asserting purified-enzyme kinetics. The complete native
    main text and tables were inspected, with original figure pixels and earlier assay
    details explicitly outside scope.
  target_ids:
  - METPO:1005011
  evidence_ids:
  - source-2
  - source-4
- assessment_id: conversion
  area: graph
  topic: Catalysis uses tryptophan and yields indole; edges 1-2
  outcome: supported
  summary: The primary Gaimster article describes TnaA conversion and a nonproducing
    BW25113 deletion; original Figure 1 shows the parental supernatant production
    time course with three independent repeats. Its knockout survival plots are not
    a direct production plot or genetic complementation. Native UniProt and selected
    GO terms specify reference chemistry. The zwitterionic substrate and specific
    1H-indole are database reference forms, not measured culture microstates or a
    full stoichiometric network.
  target_ids:
  - METPO:1005011
  evidence_ids:
  - source-1
  - source-5
  - source-4
- assessment_id: assay-bridge
  area: graph
  topic: Adequate production supports the test outcome; edge 3
  outcome: supported
  summary: 'The terminal link is condition-dependent: sufficient catalytic production
    and suitable detection yield a positive assay. H10407 supplies an independent
    phenotype observation, not a TnaA intervention in that strain. Original Darkoh
    Figures 1 and 3 retain calibration and specificity limits: 1-methylindole also
    responds in HIA, proposed skatole interference was not identified, and high-concentration
    responses can be nonlinear. HIA/Kovacs measurements are not interchangeable concentrations.'
  target_ids:
  - METPO:1005011
  evidence_ids:
  - source-3
  - source-7
  - source-8
- assessment_id: reference-grounding
  area: grounding
  topic: Protein family, exact reference and molecular function are separate
  outcome: supported
  summary: InterPro IPR013440 is the tryptophanase family, distinct from the broader
    beta-eliminating lyase parent and tyrosine phenol-lyase sibling. Reviewed P0A853
    entry 164/sequence 1 is a 471-residue K12 native reference with explicit MG1655
    chromosome and source-strain links; it is not an experimental fusion, mutant or
    authenticated H10407 allele. GO0009034 identifies catalytic function. CHEBI16881
    refines the earlier indole-isomer class. Focused live protein validation supports
    the selected current reference; family membership alone is not experimental proof
    for every member.
  target_ids:
  - METPO:1005011
  evidence_ids:
  - source-4
  - source-6
  - source-2
- assessment_id: scope
  area: completeness
  topic: The supported path does not settle regulatory or survival models
  outcome: supported
  summary: Every represented node and edge has been assessed. Protein focus sequestration,
    loop occlusion, active oligomer populations, stationary-phase survival, exact
    H10407 protein identity and all microbial indole pathways remain outside the causal
    claim. Gaimster apparent cell-associated values differ from extracellular measurements;
    image equations and partitioning uncertainties are not silently incorporated.
    Li prose/table discrepancies and fragment instability limits are retained. The
    prior missing representative protein-path discussion is resolved, while these
    broader questions remain open.
  target_ids:
  - METPO:1005011
  evidence_ids:
  - source-2
  - source-1
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Native representations, actual publication receipts and reproducible checks
  outcome: supported
  summary: 'Eight native objects comprise three papers, three figures and two registries;
    figures are not independent experiments. Eight literal excerpts verify against
    retained views, and current selected-source publication counts are {''pending'':
    8}. Three text extractions are derived aids. Rhea access failure, the separate
    failed historical ChEBI registration and CBORG budget failures remain explicit.
    Guarded curation/history, maintained products, focused live protein audit and
    exact-source QC passed. This is author self-review with SEEDED status preserved.'
  target_ids:
  - METPO:1005011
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
- research/indole_test_positive-causal-sources-2026-12-13.json
- research/indole_test_positive-causal-research-2026-12-13.md
- history/records/indole_test_positive/2026-12-13T235818Z-codex-85cac2.yaml
limitations:
- One representative mechanism links TnaA protein to tryptophanase catalysis and a
  condition-dependent positive indole test. It does not cover every microbial indole
  pathway, all assay interferences or universal expression. Protein-source and phenotype-example
  strains remain distinct.
- Li and Young main native JATS text, Methods, Tables 1-5 and captions 1-9 were inspected.
  MG1655-derived chromosomal sfGFP fusions and mutants are distinct from native reference
  protein. K270A retains polar localization while lowering output to background; Table
  3 gives 10.9 percent, not literal zero. The LB OD600 1.5 tables average two cultures;
  M9 Figure 1 uses three replicates with SD. Detailed assay chemistry refers to earlier
  work. Original figure pixels, the primer supplement and the earlier full protocol
  were not inspected.
- The Li paper describes sequencing the tnaA region, but no experimental stock sequence
  was independently resequenced or authenticated here. Unstable truncated proteins
  and data-not-shown production cannot establish clean domain requirements. The prose
  description of 43-78 percent decreases differs from Table 2 remaining values. Proposed
  focus sequestration, loop occlusion and localization-dependent regulation remain
  models rather than graph edges.
- Gaimster et al. principal production strain is BW25113; W3110 is separately used
  in the UV partitioning experiment. Complete scientific main text and captions were
  read, and original Figure 1 was inspected. The parental supernatant time course
  reaches approximately 0.7-0.8 mM in LB at 37 C, 120 rpm, with three independent
  repeats. The source describes the deletion as nonproducing, but its plotted knockout
  endpoints are survival, not a direct knockout production curve or genetic complementation.
- The approximately 60 mM Gaimster value is calculated cell-associated indole, not
  extracellular medium or measured cytosolic concentration. Image-encoded equations
  were not inspected; UV/Kovacs and lipid-partitioning uncertainties remain outside
  the represented mechanism. Exogenous 1 mM indole failing to restore survival is
  not genetic complementation or evidence against catalytic production.
- Darkoh et al. full scientific main text and original Figures 1 and 3 were inspected.
  H10407/ATCC35401 was grown in BHI plus 5 mM L-tryptophan at 37 C, 250 rpm for 24
  h. HIA yielded 3.3 +/- 0.22 mM versus Kovacs 4.7 +/- 0.33 mM, with SD from three
  experiments assayed in triplicate. This independently supports the phenotype under
  those conditions; it does not identify or perturb a H10407 TnaA protein.
- HIA hydroxylamine/acid chemistry is external detection, not cellular catalysis.
  Native Figure 1 shows that 1-methylindole also reacts. The source category label
  nonbiological includes compounds that occur biologically and is not adopted as a
  biological assertion. Proposed skatole interference was not chemically identified.
  Calibration, medium blanks, high-concentration nonlinearity and dilution affect
  interpretation.
- Reviewed P0A853 entry 164/sequence 1 is a 471-residue K12 reference with b3708/JW3686
  and UP000000625. Its native citations and chromosome cross-reference explicitly
  link MG1655; this supports the native reference identity without equating it to
  an engineered fusion, K270A mutant, exact experimental stock or H10407 allele. InterPro
  IPR013440 is the tryptophanase family, distinct from its broader beta-eliminating
  lyase parent and tyrosine phenol-lyase sibling. Family membership alone is not experimental
  validation of every member.
- 'GO0009034 and UniProt provide the reference reaction: L-tryptophan and water to
  1H-indole, pyruvate and ammonium, with PLP as cofactor. CHEBI57912 is the reference
  zwitterion, not a measured culture microstate; CHEBI16881 is specific 1H-indole
  rather than the earlier CHEBI35581 isomer class. The graph draws only the focal
  substrate and product. No full flux, stoichiometric network or cellular energy budget
  is claimed. The native Rhea RXN request returned HTTP403, so no independent Rhea-file
  inspection is claimed.'
- Locked GO, RO and ChEBI inputs were inspected for selected terms and used by maintained
  grounding reports; this is not a full ontology audit. Historical GO/RO library verification
  exists. The retained ChEBI selected-ingest attempt failed, so that ontology object
  is not claimed registered or shared. It is separate from the eight successfully
  registered selected objects in this manifest.
- 'Eight native originals comprise three paper representations, three original figure
  images and two registry responses; the figures are not additional independent experiments.
  Three text views are derived inspection aids. Eight literal excerpt occurrences
  are verified. Current selected-source library receipt counts are {''pending'': 8};
  pending publication is not shared status.'
- The original Gaimster main-source canary preceded figure acquisition; its statement
  that pixels were not yet inspected is historical acquisition scope. The separate
  Figure 1 canary records the later inspection. The later Li perturbation and current
  protein metadata address the earlier canary request for a stronger enzyme source
  without resolving its unrelated survival models.
- Previously retained CBORG Tavily/Valency/Context7 budget failures are not presented
  as successful current calls. Web discovery and notice searches are bounded, not
  exhaustive correction/retraction clearance. ASM public access does not imply an
  open license. No paid research, independent scientific sign-off, diagnostic-performance
  certification, PR or merge is implied.
tags:
- microbiology
- indole-test
- TnaA
- tryptophanase
- primary-evidence
```
