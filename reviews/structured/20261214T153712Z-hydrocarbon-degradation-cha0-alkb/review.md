# Hydrocarbon degradation: CHA0 AlkB nutritional contribution

- Review: 20261214T153712Z-hydrocarbon-degradation-cha0-alkb
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T14:25:30Z
- Finished UTC: 2026-12-14T15:37:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the genetic AlkB contribution to nutritional alkane catabolism, with exact protein-reference mapping and explicit separation from the Fontimonas structural study.

## Scope And Provenance

Whole record, three nodes and two edges, one qualified protein reference and one strain canonical example, four fresh excerpts, two historical excerpts, discussions, history and products.

Selection: One whole microbial nutritional phenotype record; no graph or example sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 09fe2f69a374023dd5fad47ccdce3ac478ed9f11.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000128 | data/traits/metabolism/hydrocarbon_degradation.yaml | maintained | hydrocarbon degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000128 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000128 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000128 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000128 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000128 | Ten selected native objects, actual library receipts and four fresh excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000128 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000128 | One unreviewed proteome-linked CHA0 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Nutritional hydrocarbon catabolism and aromatic boundaries

identity: supported. Targets: traitmech:000128.

Definition, identifier, hierarchy and PROPOSED status remain unchanged. Aerobic growth on n-alkanes supplies a representative carbon/energy-utilization phenotype. This does not equate a partial oxidation assay with the full nutritional trait or extend an alkane mechanism to all aromatic/anaerobic routes. The canonical example is the unperturbed CHA0 parent, under current strain taxonomy.

### Conditional native-genetic contribution; edge0

graph: supported. Targets: traitmech:000128.

Disruption of alkB removes C12-C16 growth, and the native gene restores it. Terminator removal reduces but may not eliminate polar effects, and lag times differ. Reported rates lack replicate allocation and uncertainty, so restored growth is not a demonstrated equality of kinetics. Retained longer-chain growth prevents universal necessity claims. No specific PraAB transport mechanism or unidentified second enzyme is invented.

### Catabolic process realizes the trait; edge1

graph: supported. Targets: traitmech:000128.

Minimal-medium growth with alkanes as carbon sources establishes the nutritional context for GO0043448. This edge states a representative realization, without full carbon balance, mineralization fraction, ATP yield or every biochemical intermediary. The compact mechanism remains an experimentally supported protein contribution rather than a complete chemical pathway.

### Exact sequence bridge and qualified strain example

grounding: supported. Targets: traitmech:000128.

Current A0A2C9EMA3 entry29/sequence1 is an unreviewed430-residue reference with proteome UP000013940 and tax1124983. Its sequence exactly equals historical Q9XAV1/CAB51045.2, associated with AJ009579 and the primary functional study. The native current entry remains homology-level protein-existence metadata; the experimental role comes from the paper. No assay-stock resequencing or promoter equivalence is claimed. Historical camphor EC/GO annotation is rejected.

### Whole protein versus exact reaction and process terms

grounding: supported. Targets: traitmech:000128.

The whole AlkB protein remains reviewed label-only because inspected domains/families are broader. GO0018685 explicitly specifies octane chemistry and is not forced onto the C12-C16 growth range or used as a whole-protein identity. GO0043448 denotes the process, while GO0120253 is broader than nutritional utilization. The review inspected only the three complete stanzas of the pinned ontology, without an exhaustive term-absence claim.

### Fontimonas structure, coupled assay and construct boundaries

evidence: supported. Targets: traitmech:000128.

All20 Chai PDF pages, native XML and every activity-workbook cell were inspected. The natural fusion maps to UniProt and PDB with an explicit SNA expression artifact. Structural and activity preparations, PoAlkT activity partner and PaAlkT structural comparison remain distinct. Modeled ligand density, proposed chemistry and NADH loss do not establish direct product identity, native Fontimonas growth or CHA0 mediation. Workbook mean/SD/time arithmetic was checked without rerunning formulas or treating longitudinal points as replicates. The corrected map-resolution wording is retained.

### Truthful source scope, registrations and exact-commit checks

provenance: supported. Targets: traitmech:000128.

Ten selected native objects include nine new registrations and one verified ontology reuse. Four fresh literal occurrences total16 words from Smits; two historical review occurrences retain their old scope. Duplicate representations are not independent experiments. Actual publication statuses are {'pending': 9, 'shared': 1}; pending is not shared. Guarded curation, append-only history, regeneration, scoped product checks, live protein audit and exact-source QC passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41594-023-00958-0; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10113152/fullTextXML | context_only | Complete scientific main narrative: both abstracts, Main, Results, Discussion, all Methods, Table1, all four main and ten extended-data figure captions, source-data inventory and native article identity/license. Original figure pixels, reporting summary, source-data files, coordinates/maps, exact native protein identity and strain-level growth evidence remain to be inspected. No whole source-reference list or correction surveillance is claimed. |
| source-2 | doi:10.1038/s41594-023-00958-0; https://www.nature.com/articles/s41594-023-00958-0.pdf | context_only | All twenty publisher PDF pages visually inspected: main text, Table1, four main figures, ten Extended Data figures, Methods, reference pages, and two appended reporting-summary pages. Separate source-data XLSX files and coordinate/map reanalysis not yet inspected. Full XML scientific narrative was assessed separately. |
| source-3 | source:uniprot:A0A1I2I8Z9-json; https://rest.uniprot.org/uniprotkb/A0A1I2I8Z9.json | context_only | Entire native UniProt entry read: identity, organism/strain attribution, gene, audit versions, sequence, comments, features, evidence codes, references and cross-references. Database annotations are distinguished from the primary experimental paper. |
| source-4 | source:rcsb:8F6T-polymer-entity-1; https://data.rcsb.org/rest/v1/core/polymer_entity/8F6T/1 | context_only | Native polymer entity identity, source/host organism, deposited sequence, exact SIFTS alignment, accession references, EC, family annotations and expression-tag feature inspected. Predicted hydropathy/disorder arrays and sequence-cluster memberships are not experimental evidence and were not interpreted. Coordinates/maps and entry-wide validation not reanalyzed. |
| source-5 | source:hydroc-chai2023:extended-data-9; https://static-content.springer.com/esm/art%3A10.1038%2Fs41594-023-00958-0/MediaObjects/41594_2023_958_MOESM5_ESM.xlsx | context_only | All744 nonempty cells in the one-sheet original workbook inspected read-only, including305 formulas/shared-formula records;61 time points and six raw fluorescence traces. All122 mean/sample-SD pairs and61 time conversions independently checked with arithmetic without Excel formula evaluation, recalculation, editing or external-link access. The complete ZIP entry inventory contains no xl/charts/chart XML parts; curve labeling uses the already viewed original PDF figure, with workbook a/d trace initials retained. |
| source-6 | doi:10.1128/jb.184.6.1733-1742.2002; https://pmc.ncbi.nlm.nih.gov/articles/PMC134907/ | supports | Native HTML title/DOI/PMID/copyright, complete Abstract/Introduction/Methods/Results/Discussion, all four tables and both figure captions read. Original figure pixels, unpublished data, exact historical clone resequencing and comprehensive citation/notice surveillance not performed. Scientific graph selection concerns environmental strain CHA0 and its native AlkB contribution; pathogen-homolog engineering and substrate-range optimization are outside the curation scope. |
| source-7 | source:hydroc:uniprot-AJ009579-query; https://rest.uniprot.org/uniprotkb/search?query=AJ009579&amp;format=json&amp;size=500 | context_only | All six result accessions, gene names and taxa inspected, with complete Q9XAV1 identity/sequence/version/features/comments/references/cross-references read. Other neighboring proteins were not functionally reviewed. This is a bounded native AJ009579 text query, not a global search proving protein absence. |
| source-8 | source:hydroc:uniprot-CHA0-alkane-query; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A1124983+AND+alkane&amp;format=json&amp;size=500 | context_only | All15 returned accession/length pairs inspected; complete A0A2C9EMA3 entry read, including sequence, versions, organism/strain, genes, features, evidence codes, references and all cross-references. Exact equality with the separately acquired historical Q9XAV1 sequence computed. Other returned proteins are not mechanism claims; this bounded query does not establish absence of alternative enzymes. |
| source-9 | source:ncbi:taxonomy-1124983; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1124983&amp;retmode=xml | context_only | Complete native NCBI taxonomy XML for1124983 read: current name, rank, parent, alternate names with their native classifications, lineage, genetic codes and dates. Genome/strain provenance is not re-derived from taxonomy alone. |
| source-10 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Only complete GO0018685, GO0043448 and GO0120253 stanzas newly inspected in the previously acquired native GO-basic object: data-version2026-07-26 from the2026-08-05 release archive. No whole-ontology manual review or latest-release claim. |

## Limits And Additional Notes

- The graph represents a conditional whole-protein contribution to nutritional alkane catabolism in an environmental bacterial strain. Three nodes and two edges avoid inventing unmeasured chemical intermediates. It is mechanistic genetic evidence, not a complete pathway or a generic sequence-association prediction. Hydrocarbon degradation is broader than this alkane route and does not require AlkB universally.
- Smits2002 was inspected as native PMC HTML: complete scientific narrative, all four tables and both figure captions. Original figure pixels and publisher PDF were not inspected. The experiment reports C12-C16 growth loss and native-gene complementation, with residual polar-effect concerns and unequal lag times. Tables report growth rates without replicate counts or uncertainty; similar rates are not an equivalence test. Plate scores, liquid growth and solvent/rhamnolipid conditions remain distinct. The source explicitly uses growth as the functional assay without a direct long-chain in-vitro assay. Retained mutant growth on longer substrates motivates an unidentified second system, not a named enzyme.
- The canonical example is unperturbed CHA0. Current NCBI taxonomy identifies Pseudomonas protegens CHA0, rank strain, tax1124983; the historical paper uses P. fluorescens CHA0. Native taxonomy classifies that alternate wording under misspelling, which is retained as source history rather than silently replacing the citation. Taxonomic continuity does not establish exact laboratory-stock genomes.
- Current unreviewed A0A2C9EMA3 entry29/sequence1 belongs to proteome UP000013940 and is430 residues. Its complete sequence exactly matches historical Q9XAV1/CAB51045.2 associated with AJ009579 and the functional study. The current AGL84751.1/CP003190 mapping is a reference-protein bridge, not direct resequencing of the2002 material or promoter identity. Native protein-existence metadata remains inferred from homology; eligibility uses the verified proteome. The historical erroneous camphor EC/GO annotation is rejected.
- The separate Chai2023 Fontimonas study was read as native XML and all20 original PDF pages, including all main/extended figures, Table1 and appended reporting summary. Its recombinant AlkB-AlkG fusion, structural preparation and membrane-pellet activity preparation are distinct. P. oleovorans PoAlkT used in the activity assay differs from the P. aeruginosa partner used for structural comparison. Modeled dodecane was not deliberately added during structural preparation, and density is not independent chemical identification. Proposed oxygen intermediates and electron-transfer movements remain hypotheses. This work is contextual research, not a CHA0 edge or proof of native Fontimonas growth.
- Chai activity evidence is coupled NADH fluorescence loss, not direct dodecanol identification, coupling efficiency or carbon utilization. All744 nonempty cells of the single-sheet extended-data workbook were read;122 mean/SD pairs and61 time conversions match the cached arithmetic. No spreadsheet recalculation or external links were executed. The61 longitudinal points are not independent replicates; reported triplicates do not resolve biological culture allocation. Other uncropped-gel, SEC and FSC source files were not acquired. Original Table1 says map resolution range341-2.72 and its FSC plot begins at341.0; the early XML assessment local-resolution wording is superseded by this PDF check, without silently changing341 to3.41.
- Native UniProt A0A1I2I8Z9 and PDB8F6T entity1 establish the natural468-residue fusion and the deposited471-residue construct with SNA at positions1-3. The remaining sequence exactly matches, and SIFTS maps entity4-471 to native1-468. Predicted membrane counts differ from the structural account; broad domains do not identify the whole fusion. No coordinate/map reanalysis or exact assay-stock sequence claim is made. This qualified structural identity remains outside the final graph.
- Only complete GO0018685, GO0043448 and GO0120253 stanzas were reviewed in the verified reused ontology, data-version2026-07-26 from the August5 archive. GO0018685 explicitly names octane chemistry and is not forced onto C12-C16 nutritional evidence. GO0043448 identifies the alkane process, while GO0120253 remains broader than nutritional hydrocarbon utilization. No whole-ontology review or latest-release claim is made.
- The definition, its FAPROTAX source, hierarchy, identifier, PROPOSED status and earlier history remain unchanged. The two historical Leahy/Colwell snippet occurrences are retained without fresh full-text verification; the definition-source abstract was only a discovery check. Four fresh Smits quotations total16 words across the record. No catalytic stoichiometry, complete carbon or energy balance, native redox-partner identity, transport mechanism, or anaerobic/aromatic pathway is asserted.
- Ten selected native objects comprise nine newly acquired registrations and one verified ontology reuse. Original object, library record and receipt hashes were checked. Pending publication is not shared; failed catalog/get requests do not prove remote absence. Prior CBORG Tavily, Valency and Context7 quota failures remain documented without redundant retries. Bounded web discovery is not exhaustive literature or correction clearance. No author contact, independent scientific sign-off, paid research, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T153712Z-hydrocarbon-degradation-cha0-alkb
kind: record
repository: culturebotai/TraitMech
title: 'Hydrocarbon degradation: CHA0 AlkB nutritional contribution'
started_at: '2026-12-14T14:25:30Z'
finished_at: '2026-12-14T15:37:12Z'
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
summary: Assess the genetic AlkB contribution to nutritional alkane catabolism, with
  exact protein-reference mapping and explicit separation from the Fontimonas structural
  study.
source:
  git_revision: 09fe2f69a374023dd5fad47ccdce3ac478ed9f11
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
    sha256: 3d4328e77697545ecad3ef8434c78025e562bc9ec6ceea95b393a0490c4f2a59
    role: context
  - path: app/dashboard/priority.json
    sha256: 41de4f46eecc5ff9d216852a30d223f824f12783eef4653742948c4b75b6008c
    role: context
  - path: app/discussions/data.js
    sha256: 44030d38adbb071a60db9a9eb0b681525bc618875f1423c69c886e83d9e2a12f
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/aromatic_compound_degradation.yaml
    sha256: 81522ef5cff224909007aad549a1f043df3d2f518248b282c520114e5748aad7
    role: context
  - path: data/traits/metabolism/aromatic_hydrocarbon_degradation.yaml
    sha256: 500484fa875e8e1c1bf1d6d150ee378b57494cbc6791db71aeb6f5cca4ed67a9
    role: context
  - path: data/traits/metabolism/hydrocarbon_degradation.yaml
    sha256: 9fbee5b9a17e203301df11faf8dcc37e96961b1b60115c4ff69c01711f49f94a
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
  - path: history/records/hydrocarbon_degradation/2026-12-14T151310Z-codex-b8b1a6.yaml
    sha256: e4f5638e869367bb92511ee7a894c07a6ef04e77864f9f53afde619b59b9b50a
    role: context
  - path: pages/browse.html
    sha256: c295a525f23f065cf2ab178b38b82fc4f94ef7f85e1a9cca6581fef553c9e49d
    role: context
  - path: pages/category/metabolism.html
    sha256: e89d5b83b1c3c39b9e0b64bfaddc58028c80feb95e0bb6ecfdeb5f8c06effde4
    role: context
  - path: pages/data/traits.json
    sha256: 39a3a66e4fe6293b673e4e311b6b0a57af1258520da2a09a6cbdb7ad593c7273
    role: context
  - path: pages/traits/metabolism/hydrocarbon_degradation.html
    sha256: c581bffe8406a0099a99968d00b5e5c8a83e4b149834fa0cbe47fc4b1d9ac9d3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ec63535b24febf6c2fe026689de97e28b18e1270776866710c830b228688b2f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ebf17c8dc91d84876b3339ad680050a486c8115c4df2bf8107d8740b0dacf1c1
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8811ab4abe3f82a571ed3955cc6c2442318b52538d31513df547702ec2065d2e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 33fade56a2ed55b19bdfe1285b50fe6e4f00bfa3af0e8b9d3a651c4f1435fc33
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: e983be3a6e9ad368e715161bcff4afacb876223d5e38f3cea2356dbf98b813d2
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 306ed293e89f00f1e9ab9e8658512f7bb9b58d7bfc5dc1f39a5ed6d39548ac0c
    role: context
  - path: research/hydrocarbon_degradation-causal-research-2026-12-14.md
    sha256: 5828921f20ad1983d290c369b71626d6cedf45a4b1562711115307cf99a04a20
    role: context
  - path: research/hydrocarbon_degradation-causal-sources-2026-12-14.json
    sha256: fbbb00383d6f14f3f63d87511c6569ab0f39ca776a4068fce2dd51731e0aa18f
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
- target_id: traitmech:000128
  path: data/traits/metabolism/hydrocarbon_degradation.yaml
  label: hydrocarbon degradation
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, three nodes and two edges, one qualified protein reference
    and one strain canonical example, four fresh excerpts, two historical excerpts,
    discussions, history and products.
  selection: One whole microbial nutritional phenotype record; no graph or example
    sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000128
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Smits original figure pixels and publisher PDF were not inspected; complete
      native scientific text, four tables and figure captions were read. Chai other
      source-data supplements and raw structural coordinates/maps were not reanalyzed.
  - target: Historical sources
    reason: Leahy/Colwell full text and FAPROTAX definition source retain historical
      scope; discovery metadata is not fresh full-text verification.
  - target: Complete or universal mechanism
    reason: No exact CHA0 catalytic products, native electron-transfer partners, downstream
      oxidation/assimilation or universal hydrocarbon route is asserted.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and recorded CBORG quota failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000128
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000128
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000128
  command: uv run --offline python .temp/causal-20261210/inspect_hydroc_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000128
  command: uv run --offline python .temp/causal-20261210/verify_hydroc_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Ten selected native objects, actual library receipts and four fresh excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000128
  command: uv run --offline python .temp/causal-20261210/verify_hydroc_sources.py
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
  - traitmech:000128
  command: uv run --offline python .temp/causal-20261210/check_hydroc_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One unreviewed proteome-linked CHA0 reference passed the live audit with
    explicit historical construct limits.
  target_ids:
  - traitmech:000128
  command: uv run --offline python .temp/causal-20261210/run_hydroc_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41594-023-00958-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10113152/fullTextXML
  accessed_at: '2026-12-14T15:12:32.034819Z'
  support: context_only
  summary: 'Complete scientific main narrative: both abstracts, Main, Results, Discussion,
    all Methods, Table1, all four main and ten extended-data figure captions, source-data
    inventory and native article identity/license. Original figure pixels, reporting
    summary, source-data files, coordinates/maps, exact native protein identity and
    strain-level growth evidence remain to be inspected. No whole source-reference
    list or correction surveillance is claimed.'
  snapshot_sha256: 3cca920a7369ec000e39e211b6d746104c3194cb51db2191088a6e5013e82d25
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41594-023-00958-0
  locator: https://www.nature.com/articles/s41594-023-00958-0.pdf
  accessed_at: '2026-12-14T15:12:32.087375Z'
  support: context_only
  summary: 'All twenty publisher PDF pages visually inspected: main text, Table1,
    four main figures, ten Extended Data figures, Methods, reference pages, and two
    appended reporting-summary pages. Separate source-data XLSX files and coordinate/map
    reanalysis not yet inspected. Full XML scientific narrative was assessed separately.'
  snapshot_sha256: 524956505558b8b750bf9eb972acf93c24a242be2d4acdf6eb3165668d0e1c67
- evidence_id: source-3
  kind: database
  reference: source:uniprot:A0A1I2I8Z9-json
  locator: https://rest.uniprot.org/uniprotkb/A0A1I2I8Z9.json
  accessed_at: '2026-12-14T15:12:32.088446Z'
  support: context_only
  summary: 'Entire native UniProt entry read: identity, organism/strain attribution,
    gene, audit versions, sequence, comments, features, evidence codes, references
    and cross-references. Database annotations are distinguished from the primary
    experimental paper.'
  snapshot_sha256: af92663ed0171bae07307ce5d2bd7ce80f851e5277730e8758348c768d6ef0c2
- evidence_id: source-4
  kind: database
  reference: source:rcsb:8F6T-polymer-entity-1
  locator: https://data.rcsb.org/rest/v1/core/polymer_entity/8F6T/1
  accessed_at: '2026-12-14T15:12:32.089582Z'
  support: context_only
  summary: Native polymer entity identity, source/host organism, deposited sequence,
    exact SIFTS alignment, accession references, EC, family annotations and expression-tag
    feature inspected. Predicted hydropathy/disorder arrays and sequence-cluster memberships
    are not experimental evidence and were not interpreted. Coordinates/maps and entry-wide
    validation not reanalyzed.
  snapshot_sha256: 45d4cb5d379aac7e0bd5c136eee3c3708905cd48ac9bbb1755f7da84f512d2ff
- evidence_id: source-5
  kind: primary_source
  reference: source:hydroc-chai2023:extended-data-9
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41594-023-00958-0/MediaObjects/41594_2023_958_MOESM5_ESM.xlsx
  accessed_at: '2026-12-14T15:12:32.090556Z'
  support: context_only
  summary: All744 nonempty cells in the one-sheet original workbook inspected read-only,
    including305 formulas/shared-formula records;61 time points and six raw fluorescence
    traces. All122 mean/sample-SD pairs and61 time conversions independently checked
    with arithmetic without Excel formula evaluation, recalculation, editing or external-link
    access. The complete ZIP entry inventory contains no xl/charts/chart XML parts;
    curve labeling uses the already viewed original PDF figure, with workbook a/d
    trace initials retained.
  snapshot_sha256: fd0368a435438fbb6040865db425530c5f78638c26f10cd4469b9d3ef0c4a40a
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jb.184.6.1733-1742.2002
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC134907/
  accessed_at: '2026-12-14T15:12:32.092985Z'
  support: supports
  summary: Native HTML title/DOI/PMID/copyright, complete Abstract/Introduction/Methods/Results/Discussion,
    all four tables and both figure captions read. Original figure pixels, unpublished
    data, exact historical clone resequencing and comprehensive citation/notice surveillance
    not performed. Scientific graph selection concerns environmental strain CHA0 and
    its native AlkB contribution; pathogen-homolog engineering and substrate-range
    optimization are outside the curation scope.
  snapshot_sha256: 2f4ed22a56582479a3627dd800e520346df9cb70a5224c68b2c37393ce7ed995
- evidence_id: source-7
  kind: database
  reference: source:hydroc:uniprot-AJ009579-query
  locator: https://rest.uniprot.org/uniprotkb/search?query=AJ009579&format=json&size=500
  accessed_at: '2026-12-14T15:12:32.094332Z'
  support: context_only
  summary: All six result accessions, gene names and taxa inspected, with complete
    Q9XAV1 identity/sequence/version/features/comments/references/cross-references
    read. Other neighboring proteins were not functionally reviewed. This is a bounded
    native AJ009579 text query, not a global search proving protein absence.
  snapshot_sha256: 82fb941a750fc7ceffeded1e89c74aa66d513ef0188f7d3a8d32c11e8577d183
- evidence_id: source-8
  kind: database
  reference: source:hydroc:uniprot-CHA0-alkane-query
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A1124983+AND+alkane&format=json&size=500
  accessed_at: '2026-12-14T15:12:32.096264Z'
  support: context_only
  summary: All15 returned accession/length pairs inspected; complete A0A2C9EMA3 entry
    read, including sequence, versions, organism/strain, genes, features, evidence
    codes, references and all cross-references. Exact equality with the separately
    acquired historical Q9XAV1 sequence computed. Other returned proteins are not
    mechanism claims; this bounded query does not establish absence of alternative
    enzymes.
  snapshot_sha256: 6bd90f16f22ae5fbd1d7433dcdfaf3c14d533300231fa51f8ee71b74b8f75b99
- evidence_id: source-9
  kind: database
  reference: source:ncbi:taxonomy-1124983
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1124983&retmode=xml
  accessed_at: '2026-12-14T15:12:32.097219Z'
  support: context_only
  summary: 'Complete native NCBI taxonomy XML for1124983 read: current name, rank,
    parent, alternate names with their native classifications, lineage, genetic codes
    and dates. Genome/strain provenance is not re-derived from taxonomy alone.'
  snapshot_sha256: bd2097920630ba43c105fa2281313030500fcbbd9fa091a1980fc6c864a661de
- evidence_id: source-10
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-14T15:12:32.286426Z'
  support: context_only
  summary: 'Only complete GO0018685, GO0043448 and GO0120253 stanzas newly inspected
    in the previously acquired native GO-basic object: data-version2026-07-26 from
    the2026-08-05 release archive. No whole-ontology manual review or latest-release
    claim.'
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Nutritional hydrocarbon catabolism and aromatic boundaries
  outcome: supported
  summary: Definition, identifier, hierarchy and PROPOSED status remain unchanged.
    Aerobic growth on n-alkanes supplies a representative carbon/energy-utilization
    phenotype. This does not equate a partial oxidation assay with the full nutritional
    trait or extend an alkane mechanism to all aromatic/anaerobic routes. The canonical
    example is the unperturbed CHA0 parent, under current strain taxonomy.
  target_ids:
  - traitmech:000128
  evidence_ids:
  - source-6
  - source-9
- assessment_id: alkb-contribution
  area: graph
  topic: Conditional native-genetic contribution; edge0
  outcome: supported
  summary: Disruption of alkB removes C12-C16 growth, and the native gene restores
    it. Terminator removal reduces but may not eliminate polar effects, and lag times
    differ. Reported rates lack replicate allocation and uncertainty, so restored
    growth is not a demonstrated equality of kinetics. Retained longer-chain growth
    prevents universal necessity claims. No specific PraAB transport mechanism or
    unidentified second enzyme is invented.
  target_ids:
  - traitmech:000128
  evidence_ids:
  - source-6
- assessment_id: nutritional-context
  area: graph
  topic: Catabolic process realizes the trait; edge1
  outcome: supported
  summary: Minimal-medium growth with alkanes as carbon sources establishes the nutritional
    context for GO0043448. This edge states a representative realization, without
    full carbon balance, mineralization fraction, ATP yield or every biochemical intermediary.
    The compact mechanism remains an experimentally supported protein contribution
    rather than a complete chemical pathway.
  target_ids:
  - traitmech:000128
  evidence_ids:
  - source-6
  - source-10
- assessment_id: reference-protein
  area: grounding
  topic: Exact sequence bridge and qualified strain example
  outcome: supported
  summary: Current A0A2C9EMA3 entry29/sequence1 is an unreviewed430-residue reference
    with proteome UP000013940 and tax1124983. Its sequence exactly equals historical
    Q9XAV1/CAB51045.2, associated with AJ009579 and the primary functional study.
    The native current entry remains homology-level protein-existence metadata; the
    experimental role comes from the paper. No assay-stock resequencing or promoter
    equivalence is claimed. Historical camphor EC/GO annotation is rejected.
  target_ids:
  - traitmech:000128
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-6
- assessment_id: semantic-grounding
  area: grounding
  topic: Whole protein versus exact reaction and process terms
  outcome: supported
  summary: The whole AlkB protein remains reviewed label-only because inspected domains/families
    are broader. GO0018685 explicitly specifies octane chemistry and is not forced
    onto the C12-C16 growth range or used as a whole-protein identity. GO0043448 denotes
    the process, while GO0120253 is broader than nutritional utilization. The review
    inspected only the three complete stanzas of the pinned ontology, without an exhaustive
    term-absence claim.
  target_ids:
  - traitmech:000128
  evidence_ids:
  - source-10
  - source-7
  - source-8
- assessment_id: separate-structural-context
  area: evidence
  topic: Fontimonas structure, coupled assay and construct boundaries
  outcome: supported
  summary: All20 Chai PDF pages, native XML and every activity-workbook cell were
    inspected. The natural fusion maps to UniProt and PDB with an explicit SNA expression
    artifact. Structural and activity preparations, PoAlkT activity partner and PaAlkT
    structural comparison remain distinct. Modeled ligand density, proposed chemistry
    and NADH loss do not establish direct product identity, native Fontimonas growth
    or CHA0 mediation. Workbook mean/SD/time arithmetic was checked without rerunning
    formulas or treating longitudinal points as replicates. The corrected map-resolution
    wording is retained.
  target_ids:
  - traitmech:000128
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-3
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Truthful source scope, registrations and exact-commit checks
  outcome: supported
  summary: 'Ten selected native objects include nine new registrations and one verified
    ontology reuse. Four fresh literal occurrences total16 words from Smits; two historical
    review occurrences retain their old scope. Duplicate representations are not independent
    experiments. Actual publication statuses are {''pending'': 9, ''shared'': 1};
    pending is not shared. Guarded curation, append-only history, regeneration, scoped
    product checks, live protein audit and exact-source QC passed. This is author
    self-review.'
  target_ids:
  - traitmech:000128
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
  - source-10
findings: []
actions: []
links:
- research/hydrocarbon_degradation-causal-sources-2026-12-14.json
- research/hydrocarbon_degradation-causal-research-2026-12-14.md
- history/records/hydrocarbon_degradation/2026-12-14T151310Z-codex-b8b1a6.yaml
limitations:
- The graph represents a conditional whole-protein contribution to nutritional alkane
  catabolism in an environmental bacterial strain. Three nodes and two edges avoid
  inventing unmeasured chemical intermediates. It is mechanistic genetic evidence,
  not a complete pathway or a generic sequence-association prediction. Hydrocarbon
  degradation is broader than this alkane route and does not require AlkB universally.
- 'Smits2002 was inspected as native PMC HTML: complete scientific narrative, all
  four tables and both figure captions. Original figure pixels and publisher PDF were
  not inspected. The experiment reports C12-C16 growth loss and native-gene complementation,
  with residual polar-effect concerns and unequal lag times. Tables report growth
  rates without replicate counts or uncertainty; similar rates are not an equivalence
  test. Plate scores, liquid growth and solvent/rhamnolipid conditions remain distinct.
  The source explicitly uses growth as the functional assay without a direct long-chain
  in-vitro assay. Retained mutant growth on longer substrates motivates an unidentified
  second system, not a named enzyme.'
- The canonical example is unperturbed CHA0. Current NCBI taxonomy identifies Pseudomonas
  protegens CHA0, rank strain, tax1124983; the historical paper uses P. fluorescens
  CHA0. Native taxonomy classifies that alternate wording under misspelling, which
  is retained as source history rather than silently replacing the citation. Taxonomic
  continuity does not establish exact laboratory-stock genomes.
- Current unreviewed A0A2C9EMA3 entry29/sequence1 belongs to proteome UP000013940
  and is430 residues. Its complete sequence exactly matches historical Q9XAV1/CAB51045.2
  associated with AJ009579 and the functional study. The current AGL84751.1/CP003190
  mapping is a reference-protein bridge, not direct resequencing of the2002 material
  or promoter identity. Native protein-existence metadata remains inferred from homology;
  eligibility uses the verified proteome. The historical erroneous camphor EC/GO annotation
  is rejected.
- The separate Chai2023 Fontimonas study was read as native XML and all20 original
  PDF pages, including all main/extended figures, Table1 and appended reporting summary.
  Its recombinant AlkB-AlkG fusion, structural preparation and membrane-pellet activity
  preparation are distinct. P. oleovorans PoAlkT used in the activity assay differs
  from the P. aeruginosa partner used for structural comparison. Modeled dodecane
  was not deliberately added during structural preparation, and density is not independent
  chemical identification. Proposed oxygen intermediates and electron-transfer movements
  remain hypotheses. This work is contextual research, not a CHA0 edge or proof of
  native Fontimonas growth.
- Chai activity evidence is coupled NADH fluorescence loss, not direct dodecanol identification,
  coupling efficiency or carbon utilization. All744 nonempty cells of the single-sheet
  extended-data workbook were read;122 mean/SD pairs and61 time conversions match
  the cached arithmetic. No spreadsheet recalculation or external links were executed.
  The61 longitudinal points are not independent replicates; reported triplicates do
  not resolve biological culture allocation. Other uncropped-gel, SEC and FSC source
  files were not acquired. Original Table1 says map resolution range341-2.72 and its
  FSC plot begins at341.0; the early XML assessment local-resolution wording is superseded
  by this PDF check, without silently changing341 to3.41.
- Native UniProt A0A1I2I8Z9 and PDB8F6T entity1 establish the natural468-residue fusion
  and the deposited471-residue construct with SNA at positions1-3. The remaining sequence
  exactly matches, and SIFTS maps entity4-471 to native1-468. Predicted membrane counts
  differ from the structural account; broad domains do not identify the whole fusion.
  No coordinate/map reanalysis or exact assay-stock sequence claim is made. This qualified
  structural identity remains outside the final graph.
- Only complete GO0018685, GO0043448 and GO0120253 stanzas were reviewed in the verified
  reused ontology, data-version2026-07-26 from the August5 archive. GO0018685 explicitly
  names octane chemistry and is not forced onto C12-C16 nutritional evidence. GO0043448
  identifies the alkane process, while GO0120253 remains broader than nutritional
  hydrocarbon utilization. No whole-ontology review or latest-release claim is made.
- The definition, its FAPROTAX source, hierarchy, identifier, PROPOSED status and
  earlier history remain unchanged. The two historical Leahy/Colwell snippet occurrences
  are retained without fresh full-text verification; the definition-source abstract
  was only a discovery check. Four fresh Smits quotations total16 words across the
  record. No catalytic stoichiometry, complete carbon or energy balance, native redox-partner
  identity, transport mechanism, or anaerobic/aromatic pathway is asserted.
- Ten selected native objects comprise nine newly acquired registrations and one verified
  ontology reuse. Original object, library record and receipt hashes were checked.
  Pending publication is not shared; failed catalog/get requests do not prove remote
  absence. Prior CBORG Tavily, Valency and Context7 quota failures remain documented
  without redundant retries. Bounded web discovery is not exhaustive literature or
  correction clearance. No author contact, independent scientific sign-off, paid research,
  PR or merge is claimed.
tags:
- microbiology
- hydrocarbon-degradation
- alkB
- primary-evidence
```
