# Extracellular membrane vesicles: representative Lys-associated lysis

- Review: 20261213T174713Z-membrane-vesicle-lys-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T16:28:30Z
- Finished UTC: 2026-12-13T17:47:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative route separating Lys chemistry, peptidoglycan breakdown, explosive lysis, released fragments and closed extracellular membrane vesicles.

## Scope And Provenance

Whole record, all seven nodes and six edges, two protein examples, two canonical examples, definition, evidence, discussions, history and affected products. Earlier collection-origin and detailed cargo notes retain historical provenance where not freshly reverified.

Selection: One whole microbial vesicle-production record; no edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b387810824d23418872148c01222988fc27dc617.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000649 | data/traits/physiology/extracellular_membrane_vesicle_production.yaml | maintained | extracellular membrane vesicle production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000649 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000649 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000649 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000649 | Graph and search entries agree; unrelated protein uses, mappings and ontology lock remain intact; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000649 | Eleven native objects, actual library receipts, reading derivatives and thirteen short excerpts verified. Corrected assessment attribution and source defects remain preserved. |
| candidate-science | passed | True | traitmech:000649 | Closed schema, directed graph, predicate semantics, evidence snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000649 | Separate PAO1 and PA14 reference declarations passed the live audit without status or construct conflation. |

## Scientific And Domain Assessments

### Closed extracellular membrane particles

identity: supported. Targets: traitmech:000649.

The preserved definition includes formation following producer lysis and other microbial release routes. Fragments, bulk dye, protein gas vesicles, intracellular organelles and virions are not substituted for closed extracellular membrane particles. Cargo DNA does not establish a virion, functional transfer or ecological benefit. Identifier, definition source, hierarchy and PROPOSED status remain unchanged.

### Separate reference proteins and reviewed label

grounding: supported. Targets: traitmech:000649.

PAO1 G3XD75 and PA14 A0A0H2ZLP8 are unreviewed 209-residue references with explicit taxa, proteomes and versions. They differ at residue 41 and are not the same experimental sequence. Primary loci and accession declarations bridge function, while native computational protein names remain distinguishable. IPR023346 is too broad for exact Lys identity, so the protein remains reviewed label only; no experimental structure is inferred from a database cross-reference.

### Muramidase activity and peptidoglycan breakdown

graph: supported. Targets: traitmech:000649.

Purified PA14-derived His-tagged protein and reducing-end UPLC-MS support MurNAc-to-GlcNAc beta-1,4 hydrolysis, grounded separately to GO:0003796 and GO:0009253. E60Q retains residual activity at higher concentration; unproduced E51Q is not a negative activity result. The figure/prose mass discrepancy and omitted species names in native XML remain explicit. Treated-cell lysis is not intact-cell antibacterial efficacy or a turnover constant.

### Activity-dependent lysis within envelope context

graph: supported. Targets: traitmech:000649.

PAO1/PAK deletion and PAO1 wild-type/E51V rescue support activity-dependent lysis. Native supplementary westerns support similar detected abundance, not equal folding or stability. The upstream edge from wall breakdown preserves substrate-access and envelope requirements. Heterologous Hol coexpression does not identify the uniquely necessary endogenous holin, and predicted spanins are not established graph components.

### Fragments precede closed vesicles

graph: supported. Targets: traitmech:000649.

Native Figure 6 frames and live-imaging text support rupture, membrane fragmentation and slower fragment curling/closure at the available resolution. The graph distinguishes fragments from the trait endpoint and does not assert all fragments close. Lys dependence in biofilm/anoxic/stress assays does not apply universally to normal oxic planktonic output. Fields, particles and individual events are not independent culture replicates.

### Bounded laboratory examples and broader routes

evidence: supported. Targets: traitmech:000649.

The PAO1 canonical example is laboratory MPAO1, distinct from PAO1_Nott in pqsA tests. Figure 5d and Figure 7 supply PAO1 endpoints; other Figure 5 images use PAK. The existing archaeal culture example is retained with its historical collection-provenance boundary. Bacillus extrusion, yeast trafficking perturbations and static archaeal wall passage do not establish the same protein machinery or universal necessity.

### Native objects, controlled mutation and validation

provenance: supported. Targets: traitmech:000649.

Eleven native source objects represent five primary publications and three database objects, with duplicate representations of studies kept explicit. The complete 2016 supplement is an exact archive member; other members were not selected as inspected evidence. Thirteen excerpts, actual library receipts, acquisition failures, source defects and corrected assessment attribution are preserved. Guarded writer, both history layers, maintained regeneration, focused protein audit and exact-source QC passed. This is a self-review of a representative mechanism.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/ncomms11220; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4834629/fullTextXML | supports | Complete native abstract, Introduction, all five Results subsections, Discussion, all ten Methods subsections, eight main-figure legends and supplementary descriptions read. Original figure pixels, supplemental PDF and tables, movies, sequencing files and raw microscopy were not yet inspected. |
| source-2 | source:ethz:turnbull2016-original-pdf; https://www.research-collection.ethz.ch/server/api/core/bitstreams/d2f42ea2-3db5-4585-bb93-77a155dd9b52/content | supports | Visually inspected PDF pages 1, 2, 6, 8, 9 and 10: repository cover, article title/license, and Figures 3, 5, 6 and 7 with adjacent text. Complete native JATS was separately read. Other PDF pages, supplementary PDF and movies were not visually inspected. |
| source-3 | source:europepmc:ncomms11220-supplement1-pdf; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4834629/supplementaryFiles | supports | All ten native supplementary PDF pages visually inspected; seven figure legends, both tables and references read. Exact archive member and SHA256 verified. Other archive members and raw data not inspected. |
| source-4 | source:uniprot:pa0629-lys-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3APA0629&amp;format=json | context_only | Complete native entry read for accession, ordered locus, species/strain, status, sequence, versions, proteome, family cross-references and cited sources. PAO1 and PA14 reference sequences directly compared without conflating their experimental contexts. |
| source-5 | source:uniprot:A0A0H2ZLP8-json; https://rest.uniprot.org/uniprotkb/A0A0H2ZLP8.json | context_only | Complete native entry read for accession, ordered locus, species/strain, status, sequence, versions, proteome, family cross-references and cited sources. PAO1 and PA14 reference sequences directly compared without conflating their experimental contexts. |
| source-6 | doi:10.1021/acs.biochem.5c00142; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12329726/fullTextXML | supports | Complete native JATS abstract, Introduction, all eight Results subsections, Discussion, Conclusions and all ten Methods subsections including tables and main-figure captions read. XML omits some organism names and reference link text; those claims are checked against the separately acquired native institutional PDF. No correction is made to the original XML. |
| source-7 | source:whiterose:edvardsen2025-muramidase-pdf; https://eprints.whiterose.ac.uk/id/eprint/230156/1/thor%C3%A9n-edvardsen-et-al-2025-pseudomonas-aeruginosa-cryptic-prophage-endolysin-is-a-highly-active-muramidase.pdf | supports | Native institutional PDF pages 1, 2, 6, 7 and 9 visually inspected: cover, title/license/abstract, catalytic-mutant Figure 4, bond-specificity Figure 5 and construct Tables 1–2/Methods. Additional extracted text from article pages 3447–3449 and 3452 and selected Methods checked against the complete JATS science text. Other PDF pages and supplementary figures/data were not visually reviewed. |
| source-8 | source:interpro:IPR023346-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023346/ | context_only | Complete native entry inspected: type, hierarchy, member signature, descriptions, overlapping families and cited structural paper. Both selected Lys references carry this domain superfamily, whose broad semantics are unsuitable for exact full-length Lys identity. |
| source-9 | doi:10.1038/s41467-017-00492-w; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5589764/fullTextXML | supports | Native identity, license and complete scientific abstract read, then all six Results subsections Sec3–Sec8 with embedded legends, growth conditions Sec11, MV isolation/quantification Sec14 and cryotomography Methods Sec17. Remaining detailed construction, microscopy, supplementary and raw-data sections were not re-reviewed; original pixels and movies were not viewed. |
| source-10 | doi:10.1371/journal.pone.0011113; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2885426/fullTextXML | supports | Native identity, license and complete scientific abstract read, Methods s2a–s2c including Table 1, Results s3a and s3d including Figures 1, 6 and 7 legends. Detailed proteomics, other Results, complete Discussion and raw data were not re-reviewed; original figure pixels and supplements were not viewed. |
| source-11 | doi:10.1038/s41467-025-60272-9; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12134362/fullTextXML | supports | Native identity, license and complete scientific abstract read, Results Sec3 and Sec7 including Figures 1 and 4 legends, and Methods Sec10–Sec12 for PS culture, vesicle purification and particle characterization. Detailed DNA/proteomics Results, remaining Methods and raw data were not re-reviewed; original pixels and movies were not viewed. |

## Limits And Additional Notes

- One representative seven-node/six-edge lytic route is added. Closed extracellular membrane particles define the phenotype; the producing cell need not survive. Fragments, dye fluorescence, intracellular organelles, virions and proteinaceous gas vesicles are not substituted for that endpoint.
- PAO1 genetic rescue, PAK single-cell imaging and PA14 purified-enzyme chemistry are separate contexts. Native PAO1 in the 2016 strain table is MPAO1 from the Manoil collection; PAO1_Nott is a distinct Nottingham pqsA comparison background. The graph does not conflate them or claim new strain resequencing.
- G3XD75 is an unreviewed PAO1 reference, entry 63/sequence 1, taxon 208964, UP000002438. A0A0H2ZLP8 is an unreviewed PA14 reference, entry 34/sequence 1, taxon 208963, UP000000653. Both have 209 residues and differ at position 41, Arg versus Cys. Native computational names and primary functional interpretations remain distinguishable.
- Primary PA0629 loss/rescue identifies the PAO1 Lys role, whereas the biochemical study explicitly names PA14_08160/A0A0H2ZLP8 and uses a codon-optimized His-tagged recombinant protein. Reference sequences are not mutant or tagged constructs. A PAO1 database citation to the 2025 paper does not establish the crystallized sequence as PAO1; no experimental-structure annotation is added.
- IPR023346 is a Lysozyme-like homologous superfamily that includes multiple activities and peptidoglycan-polymerizing proteins. It is not asserted as an exact Lys identity. Reviewed-label-only protein status records this bounded result without an exhaustive family-absence claim. GO:0003796 identifies muramidase activity and GO:0009253 peptidoglycan catabolism.
- Purified PA14 peptidoglycan digests, reducing-end derivatization and UPLC-MS support MurNAc-to-GlcNAc beta-1,4 cleavage. This is a 24-hour in-vitro substrate endpoint, not direct living-cell kinetics, complete polymer mass balance or a cellular energy budget. Rare or modification-specific products without confirming fragmentation are not asserted.
- The native 2025 spectrum labels the diagnostic mass 739.34 while prose/scheme state 739.32; no silent correction or raw mass reanalysis is claimed. Its native XML omits some species names and bibliographic text, so the native PDF supplies organism and construct context. Original source bytes are preserved.
- The PA14 E60Q variant retains measurable lytic activity at higher concentration and is not called absolutely inactive. E51Q could not be expressed/purified and supplies no direct activity measurement. The 2016 PAO1 E51V rescue comparison is a separate allele and assay. Supplementary anti-His panels support similar detected abundance, not equal folding, localization or stability.
- Chloroform-treated bacterial suspensions measure substrate-accessible lytic activity, not intact-cell antibacterial efficacy. An enzyme-concentration comparison with hen lysozyme is not a turnover-constant ratio or clinical potency. Failure to detect activity on tested chitin-related substrates is bounded by the assay.
- Wall breakdown is causally upstream of observed lysis within the supported envelope context. The 2016 paper did not directly establish the endogenous necessity of Hol; its E. coli coexpression experiment is heterologous. Putative spanins in the 2025 study remain predictions. The native 2016 XML spells an alternative holin AplB while 2025 uses AlpB; the discrepancy and corrected assessment attribution remain explicit.
- Live f3D-SIM and inspected published Figure 6 frames support rupture, fragmentation and slower curling/closure events at the reported resolution. Not every event is temporally resolved and not every fragment is asserted to close. Fluorescence excitation can affect event frequency; nonfluorescent controls support occurrence independently of illumination. Original movies and raw three-dimensional stacks were not replayed.
- Lys-dependent vesicle output is condition-qualified: biofilm, anoxic and genotoxic-stress phenotypes differ from ordinary oxic planktonic output, which persists after lys loss. Bulk membrane fluorescence is a proxy complemented by particle imaging. Counts of fields, particles or individual lysis events are not independent-culture replicate counts.
- The qualified PAO1 canonical example is a wild-type laboratory reference, not a newly authenticated natural isolate. Figure 5d compares PAO1/lys-mutant biofilms; the other Figure 5 imaging panels use PAK. Figure 7 uses PAO1 and isogenic derivatives. The existing M. smithii PS culture example is retained; its earlier collection-origin and detailed cargo notes are historical where not freshly reverified.
- Bacillus subtilis PBSX holin/endolysin-associated membrane extrusion is a distinct route, with strong stress-dependent effects and residual unstressed production. Skinny ponA mutants enable static tomography; different cells are not a direct time sequence. Effects of supernatants on fixed recipients do not prove purified XlyA sufficiency or live-cell communication. Shared investigators do not constitute independent-laboratory replication.
- Yeast SEC/GRASP perturbations and SNF7 composition effects do not establish universal individual necessity or a single common trafficking route. Sterol-release kinetics are not direct particle counts. Laboratory WT parents and temperature-sensitive assay conditions remain explicit; no new yeast protein graph is inferred here.
- M. smithii PS vesicle isolation and particle assays support the existing culture phenotype. Static wall openings and budding interpretations do not identify a bacterial Lys-like mechanism in archaeal pseudomurein. The large-particle lysis route is hypothesized; responsible wall-remodeling components remain unresolved. Cargo annotations do not demonstrate methane effects, functional transfer or infectious virions.
- Eleven selected native objects represent five primary publications plus three database objects; multiple representations of one study are not independent studies. The complete 2016 ten-page supplementary PDF was extracted byte-for-byte from the native archive. Its other members, movies and RNA spreadsheet were not inspected or selected as separate evidence. Local PDF text and PNG renders are reading derivatives, not additional primary objects.
- All thirteen short excerpt occurrences match native JATS text. Selected 2016 main PDF pages 1,2,6,8,9,10 and 2025 pages 1,2,6,7,9 were visually reviewed, plus all ten 2016 supplement pages. Other figure pixels, the 2025 supplement and raw data are not claimed inspected. Separate supplement and database rights remain unknown where no independent license was verified.
- Actual library receipts determine shared versus pending status. A failed catalog get is not proof of remote absence. Direct-supplement HTTP failure, the JATS timeout/retry, native source defects, preserved assessment correction and CBORG budget failures remain documented. No paid research, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T174713Z-membrane-vesicle-lys-mechanism
kind: record
repository: culturebotai/TraitMech
title: 'Extracellular membrane vesicles: representative Lys-associated lysis'
started_at: '2026-12-13T16:28:30Z'
finished_at: '2026-12-13T17:47:13Z'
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
summary: Assess a representative route separating Lys chemistry, peptidoglycan breakdown,
  explosive lysis, released fragments and closed extracellular membrane vesicles.
source:
  git_revision: b387810824d23418872148c01222988fc27dc617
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
    sha256: e3b818cba70c2a3bb8cf3ea17e8a2874349d47c8d345f7bc56af371285cf0e6d
    role: context
  - path: app/dashboard/priority.json
    sha256: 1b2ee9a6cf63e9c3c90196ff2d4f6d30db6bb2f8fa85f9ff34121e9f16ae3177
    role: context
  - path: app/discussions/data.js
    sha256: 3465a291860b3e70edc6be899f849c1b7461f2e7b23b9c2520c0f2936c894601
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/extracellular_membrane_vesicle_production.yaml
    sha256: 339a8718b450eb343140cde5c88b758c6e3e2049c230a5ae13bf76611fe6c722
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
  - path: history/records/extracellular_membrane_vesicle_production/2026-12-13T172508Z-codex-357092.yaml
    sha256: 994c9efe61b215570acc6173a6c3133276ca1e97abd5c086b6beb35923cbbdeb
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f05875939001c0a65e475ccb5ead1b9bbfc2db5a17af4191fab4fcb98a21dfbb
    role: context
  - path: pages/category/physiology.html
    sha256: 73a1df523b33a302b1ee5c7d4c024185da66c98a1dfcbd64bea4af6847a68753
    role: context
  - path: pages/data/traits.json
    sha256: d48640815e6cba56165b08b877543aee405ff22a4aa90a36530a50c343524a31
    role: context
  - path: pages/traits/physiology/extracellular_membrane_vesicle_production.html
    sha256: d3906eac2af0d3f0119ff7b26a334af697b818f6334b1a065ee4abf44c456b75
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bcf1029d0c16186c8b67c22a624266fb78684437e93108d44f3c785118afd648
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 317d3a8055819f66aced56a5268998c14a66c84d968a011358e3b9596a07e94a
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 15eeda84beed6bfede0ea0100c1b86c5fa64f7274780d6dbbeecea4eb6cf5f97
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 0ce9e5fa89437f49d517771b51ad4dd22330dc74d16e839f55144331c67695ef
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 32fed336c4ec5214cef8dfc4ee8d4c13ead4e8840d5d075b283a52c3650dac29
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: eeb769796b4a7a3fdeda7805f37bd66df93c41ec6c8a66f9097be495b00609ca
    role: context
  - path: research/extracellular_membrane_vesicle_production-causal-research-2026-12-13.md
    sha256: 51ef9054db22e0714e097c4058b3c35f8009c25c3e949732a9b99dc6d2a62ba5
    role: context
  - path: research/extracellular_membrane_vesicle_production-causal-sources-2026-12-13.json
    sha256: cae703f5fc60716c52b7dfdf97944f1a2e463ea382d2306611ac8783138aeebb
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
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000649
  path: data/traits/physiology/extracellular_membrane_vesicle_production.yaml
  label: extracellular membrane vesicle production
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, all seven nodes and six edges, two protein examples,
    two canonical examples, definition, evidence, discussions, history and affected
    products. Earlier collection-origin and detailed cargo notes retain historical
    provenance where not freshly reverified.
  selection: One whole microbial vesicle-production record; no edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000649
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original data and representations
    reason: Selected main PDF pages and all ten 2016 supplement pages were inspected;
      other original figure pixels, movies, raw microscopy/biochemical data, the RNA
      spreadsheet and the 2025 supplement were not.
  - target: Additional protein-specific biogenesis pathways
    reason: The Bacillus, yeast and archaeal routes retain bounded evidence and open
      machinery questions; no universal apparatus, native holin identity or predicted
      spanin role is asserted.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000649
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000649
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000649
  command: uv run --offline python .temp/causal-20261210/inspect_vesicle_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Graph and search entries agree; unrelated protein uses, mappings and ontology
    lock remain intact; exactness changes are target-only.
  target_ids:
  - traitmech:000649
  command: uv run --offline python .temp/causal-20261210/verify_vesicle_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eleven native objects, actual library receipts, reading derivatives and
    thirteen short excerpts verified. Corrected assessment attribution and source
    defects remain preserved.
  target_ids:
  - traitmech:000649
  command: uv run --offline python .temp/causal-20261210/verify_vesicle_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, directed graph, predicate semantics, evidence snippets,
    grounding, anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000649
  command: uv run --offline python .temp/causal-20261210/check_vesicle_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Separate PAO1 and PA14 reference declarations passed the live audit without
    status or construct conflation.
  target_ids:
  - traitmech:000649
  command: uv run --offline python .temp/causal-20261210/run_vesicle_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/ncomms11220
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4834629/fullTextXML
  accessed_at: '2026-12-13T17:14:04.204066Z'
  support: supports
  summary: Complete native abstract, Introduction, all five Results subsections, Discussion,
    all ten Methods subsections, eight main-figure legends and supplementary descriptions
    read. Original figure pixels, supplemental PDF and tables, movies, sequencing
    files and raw microscopy were not yet inspected.
  snapshot_sha256: 59e92ae601d876e7a7a472c21471d97d13c3c1c2de71d1a234a8e31a0daf7b7f
- evidence_id: source-2
  kind: primary_source
  reference: source:ethz:turnbull2016-original-pdf
  locator: https://www.research-collection.ethz.ch/server/api/core/bitstreams/d2f42ea2-3db5-4585-bb93-77a155dd9b52/content
  accessed_at: '2026-12-13T17:14:04.222894Z'
  support: supports
  summary: 'Visually inspected PDF pages 1, 2, 6, 8, 9 and 10: repository cover, article
    title/license, and Figures 3, 5, 6 and 7 with adjacent text. Complete native JATS
    was separately read. Other PDF pages, supplementary PDF and movies were not visually
    inspected.'
  snapshot_sha256: cf8141721077b25e6138097aa2dc1dd80a903602fdd9d259c97117f09613d490
- evidence_id: source-3
  kind: primary_source
  reference: source:europepmc:ncomms11220-supplement1-pdf
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4834629/supplementaryFiles
  accessed_at: '2026-12-13T17:14:04.243029Z'
  support: supports
  summary: All ten native supplementary PDF pages visually inspected; seven figure
    legends, both tables and references read. Exact archive member and SHA256 verified.
    Other archive members and raw data not inspected.
  snapshot_sha256: d12c9f9736c6d23682cec5e56837d409d0863606e1c6d7f48fbaf929d7af6c20
- evidence_id: source-4
  kind: database
  reference: source:uniprot:pa0629-lys-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3APA0629&format=json
  accessed_at: '2026-12-13T17:14:04.243929Z'
  support: context_only
  summary: Complete native entry read for accession, ordered locus, species/strain,
    status, sequence, versions, proteome, family cross-references and cited sources.
    PAO1 and PA14 reference sequences directly compared without conflating their experimental
    contexts.
  snapshot_sha256: 6dd272d5160e04317501549ec50a60af72f9e8db8b95de7bff7ec1718382fb96
- evidence_id: source-5
  kind: database
  reference: source:uniprot:A0A0H2ZLP8-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H2ZLP8.json
  accessed_at: '2026-12-13T17:14:04.244883Z'
  support: context_only
  summary: Complete native entry read for accession, ordered locus, species/strain,
    status, sequence, versions, proteome, family cross-references and cited sources.
    PAO1 and PA14 reference sequences directly compared without conflating their experimental
    contexts.
  snapshot_sha256: aa2673b50f3fa162bd38ee396d448f35b61c5bb77aeb87c60f0e29628157007a
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1021/acs.biochem.5c00142
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12329726/fullTextXML
  accessed_at: '2026-12-13T17:14:04.246766Z'
  support: supports
  summary: Complete native JATS abstract, Introduction, all eight Results subsections,
    Discussion, Conclusions and all ten Methods subsections including tables and main-figure
    captions read. XML omits some organism names and reference link text; those claims
    are checked against the separately acquired native institutional PDF. No correction
    is made to the original XML.
  snapshot_sha256: 6021498fc5977808752b0fddb7578567761476a8163b2fc82af34bf510d76d6b
- evidence_id: source-7
  kind: primary_source
  reference: source:whiterose:edvardsen2025-muramidase-pdf
  locator: https://eprints.whiterose.ac.uk/id/eprint/230156/1/thor%C3%A9n-edvardsen-et-al-2025-pseudomonas-aeruginosa-cryptic-prophage-endolysin-is-a-highly-active-muramidase.pdf
  accessed_at: '2026-12-13T17:14:04.266199Z'
  support: supports
  summary: 'Native institutional PDF pages 1, 2, 6, 7 and 9 visually inspected: cover,
    title/license/abstract, catalytic-mutant Figure 4, bond-specificity Figure 5 and
    construct Tables 1–2/Methods. Additional extracted text from article pages 3447–3449
    and 3452 and selected Methods checked against the complete JATS science text.
    Other PDF pages and supplementary figures/data were not visually reviewed.'
  snapshot_sha256: 29c25c874ce57d802e9bc1733cc6a8504563676ae0cd5bba001ab4f23c0ed273
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR023346-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023346/
  accessed_at: '2026-12-13T17:14:04.267265Z'
  support: context_only
  summary: 'Complete native entry inspected: type, hierarchy, member signature, descriptions,
    overlapping families and cited structural paper. Both selected Lys references
    carry this domain superfamily, whose broad semantics are unsuitable for exact
    full-length Lys identity.'
  snapshot_sha256: 1e915a0d7e8b548c314a0aadcaff9b0b663e0ba9f5245d4f542d3a6938922ec7
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1038/s41467-017-00492-w
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5589764/fullTextXML
  accessed_at: '2026-12-13T17:14:04.269133Z'
  support: supports
  summary: Native identity, license and complete scientific abstract read, then all
    six Results subsections Sec3–Sec8 with embedded legends, growth conditions Sec11,
    MV isolation/quantification Sec14 and cryotomography Methods Sec17. Remaining
    detailed construction, microscopy, supplementary and raw-data sections were not
    re-reviewed; original pixels and movies were not viewed.
  snapshot_sha256: cada1978fceeb33d1770239b1a61f97ea44b12258938ee598d0f6e3b06b49c82
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1371/journal.pone.0011113
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2885426/fullTextXML
  accessed_at: '2026-12-13T17:14:04.280690Z'
  support: supports
  summary: Native identity, license and complete scientific abstract read, Methods
    s2a–s2c including Table 1, Results s3a and s3d including Figures 1, 6 and 7 legends.
    Detailed proteomics, other Results, complete Discussion and raw data were not
    re-reviewed; original figure pixels and supplements were not viewed.
  snapshot_sha256: 44bcf2da652d746aaac47ba89c7a8bbb61e7dfce15017ff0edb236b50faa0492
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1038/s41467-025-60272-9
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12134362/fullTextXML
  accessed_at: '2026-12-13T17:14:04.288040Z'
  support: supports
  summary: Native identity, license and complete scientific abstract read, Results
    Sec3 and Sec7 including Figures 1 and 4 legends, and Methods Sec10–Sec12 for PS
    culture, vesicle purification and particle characterization. Detailed DNA/proteomics
    Results, remaining Methods and raw data were not re-reviewed; original pixels
    and movies were not viewed.
  snapshot_sha256: 0b8f74f747a83b4efc156142220c85cd09e5a405712ce434157ff2548b82e1af
assessments:
- assessment_id: identity
  area: identity
  topic: Closed extracellular membrane particles
  outcome: supported
  summary: The preserved definition includes formation following producer lysis and
    other microbial release routes. Fragments, bulk dye, protein gas vesicles, intracellular
    organelles and virions are not substituted for closed extracellular membrane particles.
    Cargo DNA does not establish a virion, functional transfer or ecological benefit.
    Identifier, definition source, hierarchy and PROPOSED status remain unchanged.
  target_ids:
  - traitmech:000649
  evidence_ids:
  - source-1
  - source-9
  - source-10
  - source-11
- assessment_id: sequence
  area: grounding
  topic: Separate reference proteins and reviewed label
  outcome: supported
  summary: PAO1 G3XD75 and PA14 A0A0H2ZLP8 are unreviewed 209-residue references with
    explicit taxa, proteomes and versions. They differ at residue 41 and are not the
    same experimental sequence. Primary loci and accession declarations bridge function,
    while native computational protein names remain distinguishable. IPR023346 is
    too broad for exact Lys identity, so the protein remains reviewed label only;
    no experimental structure is inferred from a database cross-reference.
  target_ids:
  - traitmech:000649
  evidence_ids:
  - source-1
  - source-7
  - source-4
  - source-5
  - source-8
- assessment_id: chemistry
  area: graph
  topic: Muramidase activity and peptidoglycan breakdown
  outcome: supported
  summary: Purified PA14-derived His-tagged protein and reducing-end UPLC-MS support
    MurNAc-to-GlcNAc beta-1,4 hydrolysis, grounded separately to GO:0003796 and GO:0009253.
    E60Q retains residual activity at higher concentration; unproduced E51Q is not
    a negative activity result. The figure/prose mass discrepancy and omitted species
    names in native XML remain explicit. Treated-cell lysis is not intact-cell antibacterial
    efficacy or a turnover constant.
  target_ids:
  - traitmech:000649
  evidence_ids:
  - source-6
  - source-7
- assessment_id: lysis
  area: graph
  topic: Activity-dependent lysis within envelope context
  outcome: supported
  summary: PAO1/PAK deletion and PAO1 wild-type/E51V rescue support activity-dependent
    lysis. Native supplementary westerns support similar detected abundance, not equal
    folding or stability. The upstream edge from wall breakdown preserves substrate-access
    and envelope requirements. Heterologous Hol coexpression does not identify the
    uniquely necessary endogenous holin, and predicted spanins are not established
    graph components.
  target_ids:
  - traitmech:000649
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-6
- assessment_id: closure
  area: graph
  topic: Fragments precede closed vesicles
  outcome: supported
  summary: Native Figure 6 frames and live-imaging text support rupture, membrane
    fragmentation and slower fragment curling/closure at the available resolution.
    The graph distinguishes fragments from the trait endpoint and does not assert
    all fragments close. Lys dependence in biofilm/anoxic/stress assays does not apply
    universally to normal oxic planktonic output. Fields, particles and individual
    events are not independent culture replicates.
  target_ids:
  - traitmech:000649
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: examples-and-routes
  area: evidence
  topic: Bounded laboratory examples and broader routes
  outcome: supported
  summary: The PAO1 canonical example is laboratory MPAO1, distinct from PAO1_Nott
    in pqsA tests. Figure 5d and Figure 7 supply PAO1 endpoints; other Figure 5 images
    use PAK. The existing archaeal culture example is retained with its historical
    collection-provenance boundary. Bacillus extrusion, yeast trafficking perturbations
    and static archaeal wall passage do not establish the same protein machinery or
    universal necessity.
  target_ids:
  - traitmech:000649
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-9
  - source-10
  - source-11
- assessment_id: provenance
  area: provenance
  topic: Native objects, controlled mutation and validation
  outcome: supported
  summary: Eleven native source objects represent five primary publications and three
    database objects, with duplicate representations of studies kept explicit. The
    complete 2016 supplement is an exact archive member; other members were not selected
    as inspected evidence. Thirteen excerpts, actual library receipts, acquisition
    failures, source defects and corrected assessment attribution are preserved. Guarded
    writer, both history layers, maintained regeneration, focused protein audit and
    exact-source QC passed. This is a self-review of a representative mechanism.
  target_ids:
  - traitmech:000649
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
  - source-11
findings: []
actions: []
links:
- research/extracellular_membrane_vesicle_production-causal-sources-2026-12-13.json
- research/extracellular_membrane_vesicle_production-causal-research-2026-12-13.md
- history/records/extracellular_membrane_vesicle_production/2026-12-13T172508Z-codex-357092.yaml
limitations:
- One representative seven-node/six-edge lytic route is added. Closed extracellular
  membrane particles define the phenotype; the producing cell need not survive. Fragments,
  dye fluorescence, intracellular organelles, virions and proteinaceous gas vesicles
  are not substituted for that endpoint.
- PAO1 genetic rescue, PAK single-cell imaging and PA14 purified-enzyme chemistry
  are separate contexts. Native PAO1 in the 2016 strain table is MPAO1 from the Manoil
  collection; PAO1_Nott is a distinct Nottingham pqsA comparison background. The graph
  does not conflate them or claim new strain resequencing.
- G3XD75 is an unreviewed PAO1 reference, entry 63/sequence 1, taxon 208964, UP000002438.
  A0A0H2ZLP8 is an unreviewed PA14 reference, entry 34/sequence 1, taxon 208963, UP000000653.
  Both have 209 residues and differ at position 41, Arg versus Cys. Native computational
  names and primary functional interpretations remain distinguishable.
- Primary PA0629 loss/rescue identifies the PAO1 Lys role, whereas the biochemical
  study explicitly names PA14_08160/A0A0H2ZLP8 and uses a codon-optimized His-tagged
  recombinant protein. Reference sequences are not mutant or tagged constructs. A
  PAO1 database citation to the 2025 paper does not establish the crystallized sequence
  as PAO1; no experimental-structure annotation is added.
- IPR023346 is a Lysozyme-like homologous superfamily that includes multiple activities
  and peptidoglycan-polymerizing proteins. It is not asserted as an exact Lys identity.
  Reviewed-label-only protein status records this bounded result without an exhaustive
  family-absence claim. GO:0003796 identifies muramidase activity and GO:0009253 peptidoglycan
  catabolism.
- Purified PA14 peptidoglycan digests, reducing-end derivatization and UPLC-MS support
  MurNAc-to-GlcNAc beta-1,4 cleavage. This is a 24-hour in-vitro substrate endpoint,
  not direct living-cell kinetics, complete polymer mass balance or a cellular energy
  budget. Rare or modification-specific products without confirming fragmentation
  are not asserted.
- The native 2025 spectrum labels the diagnostic mass 739.34 while prose/scheme state
  739.32; no silent correction or raw mass reanalysis is claimed. Its native XML omits
  some species names and bibliographic text, so the native PDF supplies organism and
  construct context. Original source bytes are preserved.
- The PA14 E60Q variant retains measurable lytic activity at higher concentration
  and is not called absolutely inactive. E51Q could not be expressed/purified and
  supplies no direct activity measurement. The 2016 PAO1 E51V rescue comparison is
  a separate allele and assay. Supplementary anti-His panels support similar detected
  abundance, not equal folding, localization or stability.
- Chloroform-treated bacterial suspensions measure substrate-accessible lytic activity,
  not intact-cell antibacterial efficacy. An enzyme-concentration comparison with
  hen lysozyme is not a turnover-constant ratio or clinical potency. Failure to detect
  activity on tested chitin-related substrates is bounded by the assay.
- Wall breakdown is causally upstream of observed lysis within the supported envelope
  context. The 2016 paper did not directly establish the endogenous necessity of Hol;
  its E. coli coexpression experiment is heterologous. Putative spanins in the 2025
  study remain predictions. The native 2016 XML spells an alternative holin AplB while
  2025 uses AlpB; the discrepancy and corrected assessment attribution remain explicit.
- Live f3D-SIM and inspected published Figure 6 frames support rupture, fragmentation
  and slower curling/closure events at the reported resolution. Not every event is
  temporally resolved and not every fragment is asserted to close. Fluorescence excitation
  can affect event frequency; nonfluorescent controls support occurrence independently
  of illumination. Original movies and raw three-dimensional stacks were not replayed.
- 'Lys-dependent vesicle output is condition-qualified: biofilm, anoxic and genotoxic-stress
  phenotypes differ from ordinary oxic planktonic output, which persists after lys
  loss. Bulk membrane fluorescence is a proxy complemented by particle imaging. Counts
  of fields, particles or individual lysis events are not independent-culture replicate
  counts.'
- The qualified PAO1 canonical example is a wild-type laboratory reference, not a
  newly authenticated natural isolate. Figure 5d compares PAO1/lys-mutant biofilms;
  the other Figure 5 imaging panels use PAK. Figure 7 uses PAO1 and isogenic derivatives.
  The existing M. smithii PS culture example is retained; its earlier collection-origin
  and detailed cargo notes are historical where not freshly reverified.
- Bacillus subtilis PBSX holin/endolysin-associated membrane extrusion is a distinct
  route, with strong stress-dependent effects and residual unstressed production.
  Skinny ponA mutants enable static tomography; different cells are not a direct time
  sequence. Effects of supernatants on fixed recipients do not prove purified XlyA
  sufficiency or live-cell communication. Shared investigators do not constitute independent-laboratory
  replication.
- Yeast SEC/GRASP perturbations and SNF7 composition effects do not establish universal
  individual necessity or a single common trafficking route. Sterol-release kinetics
  are not direct particle counts. Laboratory WT parents and temperature-sensitive
  assay conditions remain explicit; no new yeast protein graph is inferred here.
- M. smithii PS vesicle isolation and particle assays support the existing culture
  phenotype. Static wall openings and budding interpretations do not identify a bacterial
  Lys-like mechanism in archaeal pseudomurein. The large-particle lysis route is hypothesized;
  responsible wall-remodeling components remain unresolved. Cargo annotations do not
  demonstrate methane effects, functional transfer or infectious virions.
- Eleven selected native objects represent five primary publications plus three database
  objects; multiple representations of one study are not independent studies. The
  complete 2016 ten-page supplementary PDF was extracted byte-for-byte from the native
  archive. Its other members, movies and RNA spreadsheet were not inspected or selected
  as separate evidence. Local PDF text and PNG renders are reading derivatives, not
  additional primary objects.
- All thirteen short excerpt occurrences match native JATS text. Selected 2016 main
  PDF pages 1,2,6,8,9,10 and 2025 pages 1,2,6,7,9 were visually reviewed, plus all
  ten 2016 supplement pages. Other figure pixels, the 2025 supplement and raw data
  are not claimed inspected. Separate supplement and database rights remain unknown
  where no independent license was verified.
- Actual library receipts determine shared versus pending status. A failed catalog
  get is not proof of remote absence. Direct-supplement HTTP failure, the JATS timeout/retry,
  native source defects, preserved assessment correction and CBORG budget failures
  remain documented. No paid research, independent scientific sign-off, PR or merge
  is claimed.
tags:
- microbiology
- membrane-vesicles
- endolysin
- primary-evidence
```
