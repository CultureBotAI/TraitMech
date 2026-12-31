# Filamentous colony: conditional Flo11 participation in yeast growth

- Review: 20261214T005759Z-filamentous-colony-flo11
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T23:37:29Z
- Finished UTC: 2026-12-14T00:57:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a conditional Flo11-to-pseudohyphal-colony path while preserving organism, strain, construct, assay and filamentous-versus-rhizoid boundaries.

## Scope And Provenance

Whole maintained record, three nodes and two edges, one native protein reference, one explicitly engineered phenotype exemplar, definition/evidence, discussions, history and affected products.

Selection: One whole microbial colony-form record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1b346bb9e22cf86829f49dc42f1a7021d3df3fa6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1007066 | data/traits/other/filamentous_colony.yaml | maintained | filamentous colony |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1007066 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1007066 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1007066 | Public review inputs match committed blobs. |
| derived-products | passed | True | METPO:1007066 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | METPO:1007066 | Nine native objects, actual local library receipts and six bounded excerpts verified with representation limits. |
| candidate-science | passed | True | METPO:1007066 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | METPO:1007066 | One reviewed S288c Flo11 reference protein passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### A scoped colony observation with an explicit category boundary

identity: supported. Targets: METPO:1007066.

The original colony-outline definition and OMP provenance remain unchanged. Native OMP distinguishes individual filamentous projections from thin branching rhizoid projections; the yeast experiments show peripheral pseudohyphal filamentous growth without resolving a universal category boundary. Kandi supplies vocabulary only and its donut-colony isolate is not a target exemplar. Microscopic cell chains, macroscopic outline and agar invasion are distinct concepts.

### Conditional genetic evidence for edge0

graph: supported. Targets: METPO:1007066.

Lo Figure2B-C compares matched Sigma1278b-derived pseudodiploids differing in FLO11; Fichtner Figure1B independently compares FLO8-restored S288c-derived diploids with FLO11/FLO1/FLO10 deletions. The colony filaments are lost with FLO11 deletion in these contexts. This supports participation in the growth process, not sufficiency, a direct protein interaction or a proven homotypic-adhesion mediator. The true diploid Lo confirmation is unpublished and invasion epistasis is not colony rescue.

### Observed peripheral growth supports edge1

graph: supported. Targets: METPO:1007066.

The inspected colony figures connect peripheral pseudohyphal chains to a filamentous growth outline in the represented cultures. The terminal edge states this scoped interpretation. Lo microscopy is from below at100x, without a universal macroscopic size or branching threshold; Fichtner supplies a separate SLAD colony comparison. The graph does not collapse pseudohyphal growth into all filamentous or rhizoid colony categories.

### Laboratory construction and culture context remain explicit

evidence: supported. Targets: METPO:1007066.

The added species-level yeast example is a S288c-derived BY4743 diploid with functional FLO8 integrated through pHL11, on SLAD for six days at30 C. Its engineered context is explicit, with no natural-isolate or unmodified S288c claim. Species taxonomy4932 is distinct from protein-reference strain559292. Table1 flocculation replication is not transferred to the colony comparison; no Figure1B replicate count is invented.

### Whole protein, domain, process and predicate are separated

grounding: supported. Targets: METPO:1007066.

Reviewed P08640 entry188/sequence2 supplies the native 1367-residue S288c reference, with direct primary BY-series/YIR019c evidence. The Fichtner citation source comment mentions Sigma1278b, while primary Methods/Table2 establish the S288c experiments; neither is silently equated to the other allele or an authenticated assay stock. IPR018789 is a domain, so the whole-protein identity remains reviewed label-only. GO0007124 names the growth process, and RO0002331 involved in avoids misusing GO contributes-to molecular-function annotation. The current focused protein audit passed.

### Every represented element has evidence with unresolved mechanisms retained

completeness: supported. Targets: METPO:1007066.

The Fichtner Y37106 flo11 label conflicts with its YKR102w genotype and is not used for FLO11 identity; Y35953 gives the appropriate YIR019c deletion. Haploid washing, flocculation, direct binding, transcriptional control and diploid colony growth are separate endpoints. The inherited broad mechanism request is narrowed after adding one supported route; other lineages, extracellular-matrix/motility mechanisms and the exact physical mediation remain open. No universal or exhaustive mechanism claim is made.

### Native originals, cached reuse and reproducible validation

provenance: supported. Targets: METPO:1007066.

Nine objects comprise three papers, two original figures and four registry/ontology responses; six are verified cached reuse and three newly acquired. Five article/table text views are derived aids. Six excerpt occurrences verify, with current publication counts {'pending': 9}. Unknown and restricted rights, original acquisition dates, bounded inspection scope and CBORG failures remain explicit. Guarded curation/history, maintained products, focused live protein audit and exact-source QC passed. This is author self-review with SEEDED status preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1091/mbc.9.1.161; https://pmc.ncbi.nlm.nih.gov/articles/PMC25236/ | supports | Fresh reading of complete retained native main text, Methods, all main captions and every Table 1 cell; original Figure 2 A-D visually inspected. Other main figure pixels, raw data and uninspected earlier references are outside this review. Original acquisition was 2026-12-10; this is a verified cached reuse, not a new publisher download. |
| source-2 | doi:10.1111/j.1365-2958.2007.06014.x; https://pmc.ncbi.nlm.nih.gov/articles/PMC2780560/ | supports | Fresh reading of complete scientific main text, Methods, Tables 1-2 and main captions; original Figure 1 A/B visually inspected. Supplemental Figures S1/S2, other original figure pixels and raw data are outside this review. Original acquisition date is retained. |
| source-3 | source:pmc:mk0180513002; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/78ea/25236/37b753f2cbc6/mk0180513002.jpg | supports | Complete native original figure visually inspected this target cycle, including every panel and its labels; native parent captions and Methods read separately. |
| source-4 | source:pmc:mmi0066-1276-f1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0100/2780560/4a18b2a85460/mmi0066-1276-f1.jpg | supports | Complete native original figure visually inspected this target cycle, including every panel and its labels; native parent captions and Methods read separately. |
| source-5 | doi:10.7759/cureus.374; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4671912/fullTextXML | supports | Complete native Abstract, Introduction, Methods, Results, Discussion, Conclusions, main captions and references read. Original figure pixels and prior referenced studies are outside this review. |
| source-6 | source:uniprot:P08640-json; https://rest.uniprot.org/uniprotkb/P08640.json | context_only | Native identity, versions, sequence, organism, all comments, citation titles/DOIs and source-strain comments, plus selected GO, EMBL, InterPro, Proteomes and PDB references read. Not every unrelated annotation was experimentally revalidated. |
| source-7 | source:interpro:IPR018789-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018789/ | context_only | Complete native entry JSON read, including domain type, hierarchy, description, integrated signatures, bibliography and representative structure. Bibliographic claims are database annotations, not newly inspected experiments. |
| source-8 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete native JSON read: species identity, active flag, lineage, alternate names, strain list and statistics. No phenotype or stock authentication is inferred from name membership. |
| source-9 | source:omp:stable-obo-20261213; https://raw.githubusercontent.com/microbialphenotypes/OMP-ontology/master/omp.obo | context_only | Native header and selected active OMP0000088, OMP0000103, OMP0000167 and OMP0000168 term stanzas inspected; not a semantic audit of the entire ontology. |

## Limits And Additional Notes

- One conditional genetic route links Flo11 participation in pseudohyphal growth to peripheral filamentous colony growth. The process-to-colony-form link is a scoped interpretation of observed colonies, not an equivalence of the microscopic growth form and every macroscopic colony shape. The original definition, OMP source, hierarchy and SEEDED status are preserved.
- OMP0000088 describes thin individual projections, while neighboring rhizoid OMP0000168 describes thin branching projections. These studies do not establish a universal discrimination rule, quantitative outline threshold or disjointness for every growth condition. The representative yeast route does not cover all true-hyphal, bacterial, matrix-associated or motility-dependent colonies.
- Lo1998 complete scientific main text, Methods, all main captions and Table1 were freshly read, and original Figure2A-D inspected. The matched B/C comparison uses Sigma1278b-derived MATalpha L5487 with a single-copy MATa1 plasmid and a flo11::URA3 derivative, on SLAD for one week at30 C. The separate YSL1012 diploid in A contains pRS426 and is not an unmodified natural isolate. YSL1015 is a different construction. Photomicroscopy was from below at100x total magnification; no exact macroscopic colony-size measurement is inferred.
- Lo1998 true homozygous diploid deletion confirmation is explicitly unpublished. Figures4-6 concern agar invasion; their overexpression/epistasis comparisons are not dedicated SLAD colony-growth rescue. STE12-dependent transcript loss is unpublished in the main account, and promoter sequence similarity does not demonstrate direct occupancy. Mother-daughter adhesion is a hypothesis; flocculation alone does not establish filamentation.
- Fichtner2007 complete scientific main text, Methods, Tables1-2 and main captions were freshly read; original Figure1A/B was inspected. Figure1B compares S288c-derived diploids with restored FLO8 on SLAD after six days at30 C. Peripheral pseudohyphae are lost with FLO11 deletion and retained in FLO1/FLO10 comparisons. BY4743 with integrated pHL11 is an explicitly engineered laboratory phenotype exemplar, not an unmodified S288c or natural isolate claim.
- Fichtner Table2 Y35953 identifies homozygous YIR019c::kanMX4. The Y37106 row is labeled flo11 deletion despite a YKR102w genotype; Figure1 uses FLO10 for that comparison. This discrepancy is retained without assigning the wrong gene. Table1 three independent flocculation measurements do not supply a Figure1B colony replicate count. No quantitative colony effect size or dedicated colony rescue is claimed.
- Haploid agar washing, flocculation, transcript regulation, diploid colony development and homotypic binding are distinct endpoints. Other original figure pixels, Fichtner supplementary sequence/repeat comparisons, raw experimental data and stock resequencing were not inspected. The source Figure6/body Sin4 wording is outside the represented graph. Data-not-shown adhesion complementation is not relabeled colony-growth rescue.
- Current reviewed P08640 entry188/sequence2 is a 1367-residue S288c taxon559292 reference, proteomeUP000002311, with protein-level evidence and native chromosome cross-links. Primary Methods/Table2 independently support its S288c/BY experimental context even though the native Fichtner citation source comment mentions Sigma1278b. The reference is not the distinct Sigma allele, a deletion construct or a resequenced assay stock. Species taxonomy4932 supplies species identity, not phenotype or stock authentication.
- Native InterPro IPR018789 is a domain, not exact whole-protein identity, so the taxon-agnostic protein node remains reviewed label-only. GO0007124 denotes the biological process. RO0002331 involved in is used for the protein/process relation; RO0002326 contributes to has a GO molecular-function restriction. The selected locked GO/RO terms and native ontology files were inspected, not the entire semantic content of those ontologies. The OMP download identifies release2024-03-25 despite acquisition in2026.
- Kandi2015 supplies descriptive colony terminology only; its actual experiment is an unspeciated diphtheroid with donut colonies. Native main text and captions were read, but original figure pixels were not required for that limited claim. Its inconsistent diagnostic inference and incorrect fungal classification of Ensifer medicae are not adopted.
- Nine native objects comprise three article representations, two original figures and four registry/ontology responses. Six are hash-verified cached reuse and three newly acquired. The figures are not independent experiments. Five retained article/table text views are derived reading aids, and six short excerpt occurrences verify. Actual selected-source publication counts are {'pending': 9}; pending publication is not shared status.
- Lo1998 reuse preserves unknown rights. Fichtner native wording names Creative Commons Attribution2.5 while explicitly excluding commercial exploitation; it is not relabeled unrestricted CC BY4.0. Kandi native XML names Creative Commons Attribution without a version. Native originals and their actual library metadata remain preserved.
- Previously retained CBORG Tavily, Valency and Context7 budget failures are not successful new calls. Web and notice discovery is bounded; no exhaustive literature or correction/retraction clearance is claimed. No paid research, independent scientific sign-off, PR or merge is implied.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T005759Z-filamentous-colony-flo11
kind: record
repository: culturebotai/TraitMech
title: 'Filamentous colony: conditional Flo11 participation in yeast growth'
started_at: '2026-12-13T23:37:29Z'
finished_at: '2026-12-14T00:57:59Z'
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
summary: Assess a conditional Flo11-to-pseudohyphal-colony path while preserving organism,
  strain, construct, assay and filamentous-versus-rhizoid boundaries.
source:
  git_revision: 1b346bb9e22cf86829f49dc42f1a7021d3df3fa6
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
    sha256: cd780c81a923cb29952f9710377b92121f621a8921a0a0ddadd230ad0e9e97c6
    role: context
  - path: app/dashboard/priority.json
    sha256: d797fff588417e21a313b62377ee06161f557f6d763382520123d7158db39bbb
    role: context
  - path: app/discussions/data.js
    sha256: c5de4193a667a2fcd788730c10ba6e56a117c3b33a61a0af17b7bc429169ff57
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/pseudohyphal_growth.yaml
    sha256: 3cbcdd1e0c96da738af4355279f9ec96db0e87d01ea555ebbb509abaa6f01df5
    role: context
  - path: data/traits/other/filamentous_colony.yaml
    sha256: cffa65f3e0a7cb6dbc33ec4a13f1c91d290da9eaea30f07d59549b551e175aa2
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
  - path: history/records/filamentous_colony/2026-12-14T003222Z-codex-03a833.yaml
    sha256: 939a3bc6434840c6253fa5d5156a85b60e85161088f24cc70b837053b26563a2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 2fec930d7543aeb56b2178833045392199707b6205f14e6d2ec9b6c7c9c379c5
    role: context
  - path: pages/category/other.html
    sha256: f6ab07d4f5ff9932921dd1bad688e38a770d75042696f8c4e9e53eb77039f984
    role: context
  - path: pages/data/traits.json
    sha256: 1a3a0e2df0a513a5b022b557b56726bd895cd2d41af55c1537a01c368425dde3
    role: context
  - path: pages/traits/other/filamentous_colony.html
    sha256: a949abb60e543e12b293eedaf562dea9ba03d157e80fbb7e999ffee187a62fd5
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 369a1e81ebf229898dd5d68eaab95d85d992f31bf7e065a1eb859c0c3fd3895f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d1acb426609e3f4e26393b5a195e4860b2e7e0316bc6f9b3397c075c9c4046ef
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e0e02c1bddf5e5b0ab52929213f96f1351cf1d1bd064b349dbc0208a8973435d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b9705bf61f521e53ca6fb59b83eb749d3fb14171027d59e9c146bfc17ece4b52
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
    sha256: 0a8170d071b86a04cffb69ebbfe2ab880718fdf4321f2b29403c3eed9433e62e
    role: context
  - path: research/filamentous_colony-causal-research-2026-12-13.md
    sha256: ada1cf0042eca13092ed53250101fb79b7ab14cb0bcce0dd1c4365b98bd44af9
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: research/pseudohyphal-causal-curation-2026-12-10.md
    sha256: e8e30e5e0606e767a45efa10b301d8fe04e15d69275aad4f146f5a2a03b29dce
    role: context
  - path: research/pseudohyphal-causal-sources-2026-12-10.json
    sha256: a5b3dec0a5f3eff9ba4a605f8523572e4871e0dfffd097f77f64ca8f78b37a0b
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
- target_id: METPO:1007066
  path: data/traits/other/filamentous_colony.yaml
  label: filamentous colony
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole maintained record, three nodes and two edges, one native protein
    reference, one explicitly engineered phenotype exemplar, definition/evidence,
    discussions, history and affected products.
  selection: One whole microbial colony-form record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1007066
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected material
    reason: Fichtner supplements, original main figures other than the relevant colony
      figures, raw-data reanalysis and independently resequenced assay stocks.
  - target: Broader biological and ontology claims
    reason: No universal filamentous-versus-rhizoid discrimination, morphological
      threshold, direct adhesion mediator, quantified colony effect size, dedicated
      colony rescue or constitutive species phenotype is asserted.
  - target: Exhaustive source surveillance
    reason: Web and notice searches are bounded, and retained CBORG budget failures
      are not successful current searches.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007066
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - METPO:1007066
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - METPO:1007066
  command: uv run --offline python .temp/causal-20261210/inspect_filcol_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - METPO:1007066
  command: uv run --offline python .temp/causal-20261210/verify_filcol_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine native objects, actual local library receipts and six bounded excerpts
    verified with representation limits.
  target_ids:
  - METPO:1007066
  command: uv run --offline python .temp/causal-20261210/verify_filcol_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - METPO:1007066
  command: uv run --offline python .temp/causal-20261210/check_filcol_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Flo11 reference protein passed the live audit with explicit
    historical construct limits.
  target_ids:
  - METPO:1007066
  command: uv run --offline python .temp/causal-20261210/run_filcol_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1091/mbc.9.1.161
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC25236/
  accessed_at: '2026-12-13T23:57:33.715700Z'
  support: supports
  summary: Fresh reading of complete retained native main text, Methods, all main
    captions and every Table 1 cell; original Figure 2 A-D visually inspected. Other
    main figure pixels, raw data and uninspected earlier references are outside this
    review. Original acquisition was 2026-12-10; this is a verified cached reuse,
    not a new publisher download.
  snapshot_sha256: 3d4cf6de19d74e954f02cfb82d8eb218dd1138fde06495fe51b032dd28cd3b35
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2007.06014.x
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2780560/
  accessed_at: '2026-12-13T23:57:33.719040Z'
  support: supports
  summary: Fresh reading of complete scientific main text, Methods, Tables 1-2 and
    main captions; original Figure 1 A/B visually inspected. Supplemental Figures
    S1/S2, other original figure pixels and raw data are outside this review. Original
    acquisition date is retained.
  snapshot_sha256: 62d3bc8c7929f493bdd6dc7d30613e09653d325883f949ceeaf85797b479d2e7
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:mk0180513002
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/78ea/25236/37b753f2cbc6/mk0180513002.jpg
  accessed_at: '2026-12-13T23:57:33.720229Z'
  support: supports
  summary: Complete native original figure visually inspected this target cycle, including
    every panel and its labels; native parent captions and Methods read separately.
  snapshot_sha256: 6a1ebba9b1da492bc94b3e00f53890653c074412cfa7e386304fcb00f9ad602a
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:mmi0066-1276-f1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0100/2780560/4a18b2a85460/mmi0066-1276-f1.jpg
  accessed_at: '2026-12-13T23:57:33.722123Z'
  support: supports
  summary: Complete native original figure visually inspected this target cycle, including
    every panel and its labels; native parent captions and Methods read separately.
  snapshot_sha256: 7f102e07e8f3ed46935c657bb5da4131230951a5e1c75ef220435f32320e009b
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.7759/cureus.374
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4671912/fullTextXML
  accessed_at: '2026-12-13T23:57:33.723354Z'
  support: supports
  summary: Complete native Abstract, Introduction, Methods, Results, Discussion, Conclusions,
    main captions and references read. Original figure pixels and prior referenced
    studies are outside this review.
  snapshot_sha256: a81ac6906cd29267a9d246fe14ca0cbcb5a77b6fe490d63ecee8d3172f30832a
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P08640-json
  locator: https://rest.uniprot.org/uniprotkb/P08640.json
  accessed_at: '2026-12-13T23:57:33.724659Z'
  support: context_only
  summary: Native identity, versions, sequence, organism, all comments, citation titles/DOIs
    and source-strain comments, plus selected GO, EMBL, InterPro, Proteomes and PDB
    references read. Not every unrelated annotation was experimentally revalidated.
  snapshot_sha256: 110f49eb32deee5eb70b6107609d471ea1200adb3153e7351c02c23d42322730
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR018789-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018789/
  accessed_at: '2026-12-13T23:57:33.725911Z'
  support: context_only
  summary: Complete native entry JSON read, including domain type, hierarchy, description,
    integrated signatures, bibliography and representative structure. Bibliographic
    claims are database annotations, not newly inspected experiments.
  snapshot_sha256: 63f8a3cb76b2e9b8127f6e1d6599c79d0c0e7c026964bf92c7b3f53d62fa4dc0
- evidence_id: source-8
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-13T23:57:33.727058Z'
  support: context_only
  summary: 'Complete native JSON read: species identity, active flag, lineage, alternate
    names, strain list and statistics. No phenotype or stock authentication is inferred
    from name membership.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: source-9
  kind: database
  reference: source:omp:stable-obo-20261213
  locator: https://raw.githubusercontent.com/microbialphenotypes/OMP-ontology/master/omp.obo
  accessed_at: '2026-12-13T23:57:33.733773Z'
  support: context_only
  summary: Native header and selected active OMP0000088, OMP0000103, OMP0000167 and
    OMP0000168 term stanzas inspected; not a semantic audit of the entire ontology.
  snapshot_sha256: d31f1a993c392ef038278b1f3ed98689d32e0c7b67db8591a238e7a927997061
assessments:
- assessment_id: identity
  area: identity
  topic: A scoped colony observation with an explicit category boundary
  outcome: supported
  summary: The original colony-outline definition and OMP provenance remain unchanged.
    Native OMP distinguishes individual filamentous projections from thin branching
    rhizoid projections; the yeast experiments show peripheral pseudohyphal filamentous
    growth without resolving a universal category boundary. Kandi supplies vocabulary
    only and its donut-colony isolate is not a target exemplar. Microscopic cell chains,
    macroscopic outline and agar invasion are distinct concepts.
  target_ids:
  - METPO:1007066
  evidence_ids:
  - source-9
  - source-5
  - source-1
  - source-3
- assessment_id: flo11-participation
  area: graph
  topic: Conditional genetic evidence for edge0
  outcome: supported
  summary: Lo Figure2B-C compares matched Sigma1278b-derived pseudodiploids differing
    in FLO11; Fichtner Figure1B independently compares FLO8-restored S288c-derived
    diploids with FLO11/FLO1/FLO10 deletions. The colony filaments are lost with FLO11
    deletion in these contexts. This supports participation in the growth process,
    not sufficiency, a direct protein interaction or a proven homotypic-adhesion mediator.
    The true diploid Lo confirmation is unpublished and invasion epistasis is not
    colony rescue.
  target_ids:
  - METPO:1007066
  evidence_ids:
  - source-1
  - source-3
  - source-2
  - source-4
- assessment_id: colony-outcome
  area: graph
  topic: Observed peripheral growth supports edge1
  outcome: supported
  summary: The inspected colony figures connect peripheral pseudohyphal chains to
    a filamentous growth outline in the represented cultures. The terminal edge states
    this scoped interpretation. Lo microscopy is from below at100x, without a universal
    macroscopic size or branching threshold; Fichtner supplies a separate SLAD colony
    comparison. The graph does not collapse pseudohyphal growth into all filamentous
    or rhizoid colony categories.
  target_ids:
  - METPO:1007066
  evidence_ids:
  - source-1
  - source-3
  - source-2
  - source-4
  - source-9
- assessment_id: phenotype-example
  area: evidence
  topic: Laboratory construction and culture context remain explicit
  outcome: supported
  summary: The added species-level yeast example is a S288c-derived BY4743 diploid
    with functional FLO8 integrated through pHL11, on SLAD for six days at30 C. Its
    engineered context is explicit, with no natural-isolate or unmodified S288c claim.
    Species taxonomy4932 is distinct from protein-reference strain559292. Table1 flocculation
    replication is not transferred to the colony comparison; no Figure1B replicate
    count is invented.
  target_ids:
  - METPO:1007066
  evidence_ids:
  - source-2
  - source-4
  - source-8
- assessment_id: protein-and-grounding
  area: grounding
  topic: Whole protein, domain, process and predicate are separated
  outcome: supported
  summary: Reviewed P08640 entry188/sequence2 supplies the native 1367-residue S288c
    reference, with direct primary BY-series/YIR019c evidence. The Fichtner citation
    source comment mentions Sigma1278b, while primary Methods/Table2 establish the
    S288c experiments; neither is silently equated to the other allele or an authenticated
    assay stock. IPR018789 is a domain, so the whole-protein identity remains reviewed
    label-only. GO0007124 names the growth process, and RO0002331 involved in avoids
    misusing GO contributes-to molecular-function annotation. The current focused
    protein audit passed.
  target_ids:
  - METPO:1007066
  evidence_ids:
  - source-6
  - source-7
  - source-2
  - source-8
- assessment_id: experimental-limits
  area: completeness
  topic: Every represented element has evidence with unresolved mechanisms retained
  outcome: supported
  summary: The Fichtner Y37106 flo11 label conflicts with its YKR102w genotype and
    is not used for FLO11 identity; Y35953 gives the appropriate YIR019c deletion.
    Haploid washing, flocculation, direct binding, transcriptional control and diploid
    colony growth are separate endpoints. The inherited broad mechanism request is
    narrowed after adding one supported route; other lineages, extracellular-matrix/motility
    mechanisms and the exact physical mediation remain open. No universal or exhaustive
    mechanism claim is made.
  target_ids:
  - METPO:1007066
  evidence_ids:
  - source-2
  - source-1
  - source-7
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Native originals, cached reuse and reproducible validation
  outcome: supported
  summary: 'Nine objects comprise three papers, two original figures and four registry/ontology
    responses; six are verified cached reuse and three newly acquired. Five article/table
    text views are derived aids. Six excerpt occurrences verify, with current publication
    counts {''pending'': 9}. Unknown and restricted rights, original acquisition dates,
    bounded inspection scope and CBORG failures remain explicit. Guarded curation/history,
    maintained products, focused live protein audit and exact-source QC passed. This
    is author self-review with SEEDED status preserved.'
  target_ids:
  - METPO:1007066
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
findings: []
actions: []
links:
- research/filamentous_colony-causal-sources-2026-12-13.json
- research/filamentous_colony-causal-research-2026-12-13.md
- history/records/filamentous_colony/2026-12-14T003222Z-codex-03a833.yaml
limitations:
- One conditional genetic route links Flo11 participation in pseudohyphal growth to
  peripheral filamentous colony growth. The process-to-colony-form link is a scoped
  interpretation of observed colonies, not an equivalence of the microscopic growth
  form and every macroscopic colony shape. The original definition, OMP source, hierarchy
  and SEEDED status are preserved.
- OMP0000088 describes thin individual projections, while neighboring rhizoid OMP0000168
  describes thin branching projections. These studies do not establish a universal
  discrimination rule, quantitative outline threshold or disjointness for every growth
  condition. The representative yeast route does not cover all true-hyphal, bacterial,
  matrix-associated or motility-dependent colonies.
- Lo1998 complete scientific main text, Methods, all main captions and Table1 were
  freshly read, and original Figure2A-D inspected. The matched B/C comparison uses
  Sigma1278b-derived MATalpha L5487 with a single-copy MATa1 plasmid and a flo11::URA3
  derivative, on SLAD for one week at30 C. The separate YSL1012 diploid in A contains
  pRS426 and is not an unmodified natural isolate. YSL1015 is a different construction.
  Photomicroscopy was from below at100x total magnification; no exact macroscopic
  colony-size measurement is inferred.
- Lo1998 true homozygous diploid deletion confirmation is explicitly unpublished.
  Figures4-6 concern agar invasion; their overexpression/epistasis comparisons are
  not dedicated SLAD colony-growth rescue. STE12-dependent transcript loss is unpublished
  in the main account, and promoter sequence similarity does not demonstrate direct
  occupancy. Mother-daughter adhesion is a hypothesis; flocculation alone does not
  establish filamentation.
- Fichtner2007 complete scientific main text, Methods, Tables1-2 and main captions
  were freshly read; original Figure1A/B was inspected. Figure1B compares S288c-derived
  diploids with restored FLO8 on SLAD after six days at30 C. Peripheral pseudohyphae
  are lost with FLO11 deletion and retained in FLO1/FLO10 comparisons. BY4743 with
  integrated pHL11 is an explicitly engineered laboratory phenotype exemplar, not
  an unmodified S288c or natural isolate claim.
- Fichtner Table2 Y35953 identifies homozygous YIR019c::kanMX4. The Y37106 row is
  labeled flo11 deletion despite a YKR102w genotype; Figure1 uses FLO10 for that comparison.
  This discrepancy is retained without assigning the wrong gene. Table1 three independent
  flocculation measurements do not supply a Figure1B colony replicate count. No quantitative
  colony effect size or dedicated colony rescue is claimed.
- Haploid agar washing, flocculation, transcript regulation, diploid colony development
  and homotypic binding are distinct endpoints. Other original figure pixels, Fichtner
  supplementary sequence/repeat comparisons, raw experimental data and stock resequencing
  were not inspected. The source Figure6/body Sin4 wording is outside the represented
  graph. Data-not-shown adhesion complementation is not relabeled colony-growth rescue.
- Current reviewed P08640 entry188/sequence2 is a 1367-residue S288c taxon559292 reference,
  proteomeUP000002311, with protein-level evidence and native chromosome cross-links.
  Primary Methods/Table2 independently support its S288c/BY experimental context even
  though the native Fichtner citation source comment mentions Sigma1278b. The reference
  is not the distinct Sigma allele, a deletion construct or a resequenced assay stock.
  Species taxonomy4932 supplies species identity, not phenotype or stock authentication.
- Native InterPro IPR018789 is a domain, not exact whole-protein identity, so the
  taxon-agnostic protein node remains reviewed label-only. GO0007124 denotes the biological
  process. RO0002331 involved in is used for the protein/process relation; RO0002326
  contributes to has a GO molecular-function restriction. The selected locked GO/RO
  terms and native ontology files were inspected, not the entire semantic content
  of those ontologies. The OMP download identifies release2024-03-25 despite acquisition
  in2026.
- Kandi2015 supplies descriptive colony terminology only; its actual experiment is
  an unspeciated diphtheroid with donut colonies. Native main text and captions were
  read, but original figure pixels were not required for that limited claim. Its inconsistent
  diagnostic inference and incorrect fungal classification of Ensifer medicae are
  not adopted.
- 'Nine native objects comprise three article representations, two original figures
  and four registry/ontology responses. Six are hash-verified cached reuse and three
  newly acquired. The figures are not independent experiments. Five retained article/table
  text views are derived reading aids, and six short excerpt occurrences verify. Actual
  selected-source publication counts are {''pending'': 9}; pending publication is
  not shared status.'
- Lo1998 reuse preserves unknown rights. Fichtner native wording names Creative Commons
  Attribution2.5 while explicitly excluding commercial exploitation; it is not relabeled
  unrestricted CC BY4.0. Kandi native XML names Creative Commons Attribution without
  a version. Native originals and their actual library metadata remain preserved.
- Previously retained CBORG Tavily, Valency and Context7 budget failures are not successful
  new calls. Web and notice discovery is bounded; no exhaustive literature or correction/retraction
  clearance is claimed. No paid research, independent scientific sign-off, PR or merge
  is implied.
tags:
- microbiology
- yeast
- filamentous-colony
- Flo11
- primary-evidence
```
