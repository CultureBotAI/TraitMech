# Polar flagellar ejection: PleD-dependent developmental route

- Review: 20261215T013703Z-polar-flagellar-ejection-pled-development
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T00:08:55Z
- Finished UTC: 2026-12-15T01:37:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess PleD-dependent developmental release while separating direct genetic contribution, purified enzyme output, inferred signaling, phenotype realization and post-release closure.

## Scope And Provenance

Whole record, five nodes, five edges, one qualified protein reference, one laboratory exemplar, three freshly rechecked historical excerpts, discussions, both histories and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6c129fb97cd5f3d539394b6c6782c32a7c905cd8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000732 | data/traits/physiology/bacterial_polar_flagellar_ejection.yaml | maintained | bacterial polar flagellar ejection |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000732 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000732 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000732 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000732 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000732 | Eighteen selected objects, actual library receipts and nine literal excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000732 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000732 | One reviewed NA1000 PleD reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Active basal release includes a bounded developmental route

identity: supported. Targets: traitmech:000732.

The retained definition covers basal ejection of previously assembled axial structures and is not restricted to nutrient depletion or one bacterial class. Assembly failure, passive breakage, motor arrest, dilution and resorption remain distinct. Three historical excerpts were freshly matched to native acquired sources; their historical inspection notes are preserved with current scope updates.

### Protein enables activity and activity has output; edges 0-1

graph: supported. Targets: traitmech:000732.

Paul2004 original Figure 5 contrasts purified PleD with no-protein controls and supports chemical product identity through the read chromatography/mass-spectrometry context. Original Figure 7 shows output-motif loss of activity and D53-dependent stimulation by DivJ plus ATP. Basal D53N/unphosphorylated activity precludes an absolute phosphorylation prerequisite. Tagged recombinant enzyme assays do not directly establish cellular release. The protein, molecular function and chemical species are separate nodes.

### The c-di-GMP connection remains inferred; edge 2

graph: supported. Targets: traitmech:000732.

The graph explicitly joins biochemical output loss in stable motif variants to genetic developmental phenotypes from the earlier primary study. This supports a coarse signaling model but does not identify a downstream receptor, prove c-di-GMP sufficiency or provide a selective chemical rescue. Stalk synthesis and FliF turnover are not substituted for direct ejection rates. No universal starvation mechanism is imported.

### Direct PleD perturbation supports release contribution; edge 3

graph: supported. Targets: traitmech:000732.

Aldridge1999 original Figure 4 and Results compare named NA1000 backgrounds, deficient/motif-mutant cells and wild-type-pleD complementation. Retained flagella at old poles support a contribution to efficient release without an absolute block in every cell. Kaplan2021 Figure 2 independently shows retained mutant structures and rare relics; sampled tomograms are not biological replicates. The inaccessible supplementary Methods prevent assigning exact wild-type/CapF composition.

### The represented process realizes the trait; edge 4

graph: supported. Targets: traitmech:000732.

Kaplan2021 original Figure 1 and Results associate residual PL subcomplexes with differentiated stalks. This anchors developmental basal release within the phenotype, not a separate molecular causal experiment. Static states can be assembly/disassembly ambiguous, and declared different-z composites do not form a time series. Relic shape or an unknown plug does not identify the cutting machinery.

### Proteolysis and closure are not promoted to release triggers

graph: supported. Targets: traitmech:000732.

Grunenfelder2004 reports release with stable functional FliF and qualifies the earlier proteolysis-first model. Central ejection microscopy is qualitative and partly data not shown, with minor Results/Discussion wording differences retained. Guo2026 structures and selected author responses support passive FlgI closure after release; mutant assembly/folding confounds and inconsistent mutation boundaries prevent an ejection-specific trigger claim.

### Qualified reference, distinct function and laboratory exemplar

grounding: supported. Targets: traitmech:000732.

B8GZM2 is a reviewed NA1000/CB15N PleD entry, version 97/sequence 1, with 454 residues and a direct Paul2004 function citation. Current equality to CB15 Q9A5I5 does not establish the cloning template or stock; the latter carries historical sequence conflicts. Current strain taxonomy independently matches the qualified NA1000 exemplar in the 1999 paper. Whole-protein and specific developmental-process labels remain reviewed rather than misgrounded to a domain or generic disassembly term; GO and ChEBI ground the separate activity and ion.

### Original representations, scoped checks and truthful publication status

provenance: supported. Targets: traitmech:000732.

Eighteen native source objects and nine literal occurrences were checked, including all three existing excerpts. Actual selected library states are {'pending': 17, 'shared': 1}; pending is not shared. Failed download gates and non-OA errors were rejected. Guarded curation, append-only histories, maintained products, focused protein audit and exact-source full QC passed. The record is assessed with source-specific limits and author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pbio.3000165; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6424402/fullTextXML | supports | Read native identity, license, three abstracts, all 135 extracted body paragraphs (including duplicated supplementary captions and administrative text), all six main-figure captions, seven distinct supplemental captions and filenames, and both native tables. Original figure pixels, six TIFF supplements and the underlying XLSX are not yet inspected. No raw-data or statistical reconstruction. |
| source-2 | source:pmc:PMC6424402:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6424402/supplementaryFiles | supports | Visually inspected all six original main JPEG figures and all six original TIFF supplements through documented PNG viewing derivatives. Original TIFFs and native XLSX are preserved. XLSX cells, raw tomograms, reconstruction software, image forensics and numerical reanalysis remain unassessed. |
| source-3 | doi:10.1111/mmi.14511; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fmmi.14511 | supports | Read all native article body text and Methods and visually inspected all thirteen original PDF pages, including all six main figures, captions, copyright and bibliography. Supplementary S1/S2 figures and raw microscopy data remain uninspected; cited papers are leads rather than independently assessed studies. |
| source-4 | doi:10.1038/s41467-026-75593-6; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13521929/fullTextXML | supports | Read native article identity and license, both abstracts, all 72 extracted body paragraphs, including all six main-figure captions and Methods. No original figure pixels, supplementary PDF, source-data workbook, videos, peer-review file, PDB coordinates or raw maps inspected at this canary. |
| source-5 | source:pmc:PMC13521929:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13521929/supplementaryFiles | supports | All six original main figure WebPs viewed through bounded PNGs. Read all 24 pages of Supplementary Information extracted text, all captions and four tables; viewed original PDF pages 1,2,6,7,8,9,10,20,21,22,23,24. Read and viewed all pages of additional-file descriptions and Reporting Summary. Read initial reviewer comments through Reviewer 4 point 1 and selected original author responses concerning FlgI, folding, disassembly and envelope integrity (peer-review text lines 397-555 and 695-771); other peer-review portions and its page pixels remain unassessed. Source-data XLSX cells, videos, other supplementary figure pixels, original maps/coordinates, raw micrographs, image forensics and statistical reanalysis were not assessed. |
| source-6 | doi:10.1046/j.1365-2958.1999.01358.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.1999.01358.x | supports | Read and visually inspected all 13 original PDF pages, all seven main figures and both tables. Extracted text used as a reading aid; originals retained. No raw microscopy, original immunoblots or statistical reanalysis inspected. |
| source-7 | doi:10.1101/gad.289504; https://pmc.ncbi.nlm.nih.gov/articles/PMC387245/ | supports | Read all 86 parsed title/heading/paragraph blocks, all eight main captions and three HTML tables (including the two-part strain/plasmid table). Original figure pixels, full experimental construct sequences, raw chromatography and biological reanalysis remain unassessed at this text canary. |
| source-8 | doi:10.1016/j.jmb.2021.167004; https://pmc.ncbi.nlm.nih.gov/articles/PMC9843737/ | supports | Read all 42 parsed blocks, both main captions and the native count table. Original main figure pixels, supplementary Methods and Figure S1, exact wild-type sample composition, raw tomograms and reanalysis remain unassessed at this text canary. |
| source-9 | doi:10.1128/jb.186.15.4960-4971.2004; https://pmc.ncbi.nlm.nih.gov/articles/PMC451599/ | supports | Read all 91 parsed blocks, all five main captions and both native strain/plasmid tables. No main or supplementary figure pixels, raw immunoblots, microscopy fields or statistical reanalysis assessed. The central ejection microscopy is described as data not shown. |
| source-10 | source:pmc:PMC387245:figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/928b/387245/c61991e0e32b/74742-04f5_1o.jpg | supports | Viewed complete original Figure 5 through its bounded PNG and read the native caption and article context. No raw image forensics, statistical reanalysis or other main figures claimed by this asset assessment. |
| source-11 | source:pmc:PMC387245:figure7-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/928b/387245/78c757d76d73/74742-04f7_1o.jpg | supports | Viewed complete original Figure 7 through its bounded PNG and read the native caption and article context. No raw image forensics, statistical reanalysis or other main figures claimed by this asset assessment. |
| source-12 | source:pmc:PMC9843737:figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f642/9843737/08b4743ce642/nihms-1862485-f0001.jpg | supports | Viewed complete original Figure 1 through its bounded PNG and read the native caption and article context. No raw image forensics, statistical reanalysis or other main figures claimed by this asset assessment. |
| source-13 | source:pmc:PMC9843737:figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f642/9843737/ce823da66fd3/nihms-1862485-f0002.jpg | supports | Viewed complete original Figure 2 through its bounded PNG and read the native caption and article context. No raw image forensics, statistical reanalysis or other main figures claimed by this asset assessment. |
| source-14 | source:uniprot:B8GZM2-json; https://rest.uniprot.org/uniprotkb/B8GZM2.json | context_only | Read current accession, reviewed status, gene/locus, organism, versions, full sequence, function evidence, cited references and sequence-conflict features. Compared both full 454-aa reference sequences; they are identical. Exact pCC2 template, tagged/activated experimental alleles and whole experimental-stock identity remain unverified. |
| source-15 | source:uniprot:Q9A5I5-json; https://rest.uniprot.org/uniprotkb/Q9A5I5.json | context_only | Read current accession, reviewed status, gene/locus, organism, versions, full sequence, function evidence, cited references and sequence-conflict features. Compared both full 454-aa reference sequences; they are identical. Exact pCC2 template, tagged/activated experimental alleles and whole experimental-stock identity remain unverified. |
| source-16 | source:ols:GO_0052621-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Read exact term identifier, preferred label, definition, namespace, obsolescence and associated annotations. Identity validation only; ontology membership is not primary mechanistic evidence. |
| source-17 | source:ols:CHEBI_58805-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Read exact term identifier, preferred label, definition, namespace, obsolescence and associated annotations. Identity validation only; ontology membership is not primary mechanistic evidence. |
| source-18 | source:ols:NCBITaxon_565050-json; https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms | context_only | Read exact term identifier, label, strain rank, synonym and obsolescence. The current name is Caulobacter vibrioides NA1000, with Caulobacter crescentus NA1000 as a synonym. Taxonomic identity does not establish phenotype or natural-isolate provenance. |

## Limits And Additional Notes

- The c-di-GMP-to-release edge is an explicit mechanistic inference across purified enzyme output and PleD/motif perturbation. The downstream receptor and release machinery, selective chemical rescue, sufficiency and precise basal cleavage site remain unresolved.
- PleD-deficient cells can retain old-pole flagella, but the effect is not an absolute block in every cell. Stalk ratios, motility arrest and FliF turnover are distinct endpoints, not ejection rates.
- Grunenfelder2004 supports release despite stable functional FliF and qualifies the 1999 proteolysis-first interpretation. Its central ejection microscopy is qualitative and partly data not shown, with a small-minority versus none wording discrepancy for clpA; normal kinetics are not established.
- Guo2026 gate-mutant results have assembly/folding confounds. FlgI closure after release is not an identified initiating mechanism. Mutation boundaries differ between figures and the strain table; no exact mutant sequence is reconstructed.
- Kaplan2021 supplementary Methods and Figure S1 were not acquired. Nominal PMC PDF bytes were HTML, Europe PMC returned non-OA error XML and the author-deposited Caltech DOCX returned HTTP403. No supplemental content or exact wild-type/CapF composition is inferred from these failures.
- The qualified exemplar is laboratory NA1000 in the 1999 developmental comparison, not an unmodified field isolate or every strain in the species. Current taxonomy is independently checked. CB15, NA1000, engineered derivatives and recombinant expression hosts remain distinct.
- Current B8GZM2 and Q9A5I5 sequences are identical, but only the NA1000 reference is added. Exact experimental cloning-template/stock identity is unverified; Q9A5I5 also records historical sequence conflicts. Database activity annotation alone is not the mechanism evidence.
- Static cryo-ET stages and relic counts are not longitudinal motor trajectories or independent biological replicates. VIO5 and tagged NMB344 comparisons have sampling and immobilization limits; nutrient-depletion media differ and are not all complete carbon starvation.
- All source-specific inspection limits, table/figure discrepancies and inaccessible supplements are retained. Source-data spreadsheet cells, raw micrographs, structure coordinates, videos and statistical reanalysis were not inspected unless specifically stated.
- Bounded correction/retraction searches are not exhaustive notice clearance. CBORG budget failures remain recorded; unchanged failing calls were not repeated. No paid research, independent human review or independent agent sign-off was performed.
- Library status is read from selected receipts. A durable import awaiting publication is reported as pending, not shared.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T013703Z-polar-flagellar-ejection-pled-development
kind: record
repository: culturebotai/TraitMech
title: 'Polar flagellar ejection: PleD-dependent developmental route'
started_at: '2026-12-15T00:08:55Z'
finished_at: '2026-12-15T01:37:03Z'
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
summary: Assess PleD-dependent developmental release while separating direct genetic
  contribution, purified enzyme output, inferred signaling, phenotype realization
  and post-release closure.
source:
  git_revision: 6c129fb97cd5f3d539394b6c6782c32a7c905cd8
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 838bdac702d6adb1a0df57f98428f97e688dc6b464fdf3543c004eac8f07fc4e
    role: context
  - path: app/dashboard/priority.json
    sha256: bca04183e6c9924ebe37ea94b60bf588201fd7c1c15bfedd7e66e4d4a39369c4
    role: context
  - path: app/discussions/data.js
    sha256: 96b9873d454463fc76976006a8f5df51d9dda79674c1710a62b049d86aeeb081
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
    sha256: 4dacddf7e26d00f13a00fe46665b566cf32791c1197477e84f1ed302b0a7c7b1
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
  - path: history/records/bacterial_polar_flagellar_ejection/2026-12-15T011659Z-codex-da9703.yaml
    sha256: 6decbc7db4ff7c1f88e87210f257e22e5d97f2569f8c425b82fa5964cbf8eee3
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 79d33a7bf158d5237cc7f8c390f77a5b886a6346bd66114f7ce52ff9994480c3
    role: context
  - path: pages/category/physiology.html
    sha256: f51f228216fd344b616e12f91d845c1a279d2b08a3f9735dd2e4100e3241c0f1
    role: context
  - path: pages/data/traits.json
    sha256: a5b55de50387b8640804edf8048b5f2b3432da8376f7cdf08ba928371876fa2d
    role: context
  - path: pages/traits/physiology/bacterial_polar_flagellar_ejection.html
    sha256: 4ad1e9f95a392e42ed34c30c67a285f2600c8c8fd95fd6507e6e5727cf3706f9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b2d33028e056e1f36f31d957dbb5b8bee0640cee010f78abb8370a83a64b5184
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0a8fd41dad7ea8c7ac351f093e47aca21b961d804dc67ade19a947b2ba095e42
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: eaa90b41292e42ee8b0c06e48af4c876fe7b98f8930dbec4d711c7a07fd505d3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ec02984c7626bb1c6cc0a94f6661baafac69c4c91b3f5d71e61063916ed96c6a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 46f2f68ca839c8e594cdb05114ef9245674f7bfefa354edf126e7e15e3729326
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5622c9fda3ef8e52cf86a8c9777a2f8cde3757a37306100fe20f4bafcf916b66
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-research-2026-12-15.md
    sha256: 45689427a77f7da8760cdf19ba241c2caaad8528f72a8dad71451175cbadbd0b
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
    sha256: 6a04d693baebbf84d22085f4959638860006075aba0087c358225a6678f26fc8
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
- target_id: traitmech:000732
  path: data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
  label: bacterial polar flagellar ejection
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes, five edges, one qualified protein reference,
    one laboratory exemplar, three freshly rechecked historical excerpts, discussions,
    both histories and affected products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000732
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Unavailable or uninspected source components
    reason: Kaplan2021 supplementary Methods/Figure S1 and Zhuang2020 supplements;
      Paul2004 figure pixels other than Figures 5/7; Grunenfelder2004 figure pixels
      and unpublished ejection fields; raw data, selected unviewed supplementary images,
      source-data cells, coordinates, videos, statistical reanalysis and experimental-stock
      resequencing.
  - target: Mechanistic extrapolation
    reason: No identified downstream c-di-GMP receptor or cutting machinery, chemical
      rescue/sufficiency, universal nutrient trigger, absolute PleD requirement in
      every cell, required FliF degradation or FlgI ejection-initiation role.
  - target: Comprehensive surveillance
    reason: Bounded notice searches and recorded CBORG budget failures do not establish
      exhaustive literature or correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000732
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000732
  command: uv run --offline python .temp/causal-20261210/inspect_polareject_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000732
  command: uv run --offline python .temp/causal-20261210/verify_polareject_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eighteen selected objects, actual library receipts and nine literal excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000732
  command: uv run --offline python .temp/causal-20261210/verify_polareject_sources.py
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
  - traitmech:000732
  command: uv run --offline python .temp/causal-20261210/check_polareject_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed NA1000 PleD reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000732
  command: uv run --offline python .temp/causal-20261210/run_polareject_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3000165
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6424402/fullTextXML
  accessed_at: '2026-12-15T01:14:54.887351Z'
  support: supports
  summary: Read native identity, license, three abstracts, all 135 extracted body
    paragraphs (including duplicated supplementary captions and administrative text),
    all six main-figure captions, seven distinct supplemental captions and filenames,
    and both native tables. Original figure pixels, six TIFF supplements and the underlying
    XLSX are not yet inspected. No raw-data or statistical reconstruction.
  snapshot_sha256: 1de509b6162e65fffb4fa2676c567c4627e0047405760ea2bb02b15969a76602
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC6424402:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6424402/supplementaryFiles
  accessed_at: '2026-12-15T01:14:55.045246Z'
  support: supports
  summary: Visually inspected all six original main JPEG figures and all six original
    TIFF supplements through documented PNG viewing derivatives. Original TIFFs and
    native XLSX are preserved. XLSX cells, raw tomograms, reconstruction software,
    image forensics and numerical reanalysis remain unassessed.
  snapshot_sha256: c04682e46fdac0624df53d84308c7a52bb2b6cc7d6058890d8b5e1bd4f2c8de3
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/mmi.14511
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fmmi.14511
  accessed_at: '2026-12-15T01:14:55.052678Z'
  support: supports
  summary: Read all native article body text and Methods and visually inspected all
    thirteen original PDF pages, including all six main figures, captions, copyright
    and bibliography. Supplementary S1/S2 figures and raw microscopy data remain uninspected;
    cited papers are leads rather than independently assessed studies.
  snapshot_sha256: 8e0ca4aa230bdd3f11ca48cc232652545218ff4cd1a0e641f411a54163980a5e
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/s41467-026-75593-6
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13521929/fullTextXML
  accessed_at: '2026-12-15T01:14:55.054450Z'
  support: supports
  summary: Read native article identity and license, both abstracts, all 72 extracted
    body paragraphs, including all six main-figure captions and Methods. No original
    figure pixels, supplementary PDF, source-data workbook, videos, peer-review file,
    PDB coordinates or raw maps inspected at this canary.
  snapshot_sha256: 0f4ef185dfeca2420817818579dfcfac5f78d637b16735ae136747c30352f81e
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC13521929:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13521929/supplementaryFiles
  accessed_at: '2026-12-15T01:14:56.452915Z'
  support: supports
  summary: All six original main figure WebPs viewed through bounded PNGs. Read all
    24 pages of Supplementary Information extracted text, all captions and four tables;
    viewed original PDF pages 1,2,6,7,8,9,10,20,21,22,23,24. Read and viewed all pages
    of additional-file descriptions and Reporting Summary. Read initial reviewer comments
    through Reviewer 4 point 1 and selected original author responses concerning FlgI,
    folding, disassembly and envelope integrity (peer-review text lines 397-555 and
    695-771); other peer-review portions and its page pixels remain unassessed. Source-data
    XLSX cells, videos, other supplementary figure pixels, original maps/coordinates,
    raw micrographs, image forensics and statistical reanalysis were not assessed.
  snapshot_sha256: afdbb8d8e4a088bc23346f550feac43b3af9300e7ca67e26684ae017cd779850
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.1999.01358.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.1999.01358.x
  accessed_at: '2026-12-15T01:14:56.455715Z'
  support: supports
  summary: Read and visually inspected all 13 original PDF pages, all seven main figures
    and both tables. Extracted text used as a reading aid; originals retained. No
    raw microscopy, original immunoblots or statistical reanalysis inspected.
  snapshot_sha256: 8e69bac2859d7f0c3200d87604a73e6b4501cf62250e087b6233f0ca36909c98
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1101/gad.289504
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC387245/
  accessed_at: '2026-12-15T01:14:56.458084Z'
  support: supports
  summary: Read all 86 parsed title/heading/paragraph blocks, all eight main captions
    and three HTML tables (including the two-part strain/plasmid table). Original
    figure pixels, full experimental construct sequences, raw chromatography and biological
    reanalysis remain unassessed at this text canary.
  snapshot_sha256: ff153f3181e163e1554be83371539bbe9892417a562f88d1462b9f1c96fbaa0c
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1016/j.jmb.2021.167004
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9843737/
  accessed_at: '2026-12-15T01:14:56.460071Z'
  support: supports
  summary: Read all 42 parsed blocks, both main captions and the native count table.
    Original main figure pixels, supplementary Methods and Figure S1, exact wild-type
    sample composition, raw tomograms and reanalysis remain unassessed at this text
    canary.
  snapshot_sha256: f649a12634655b8d94d38a8b84683e64c4b1096c53fa08963c929be14654b47d
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/jb.186.15.4960-4971.2004
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC451599/
  accessed_at: '2026-12-15T01:14:56.462353Z'
  support: supports
  summary: Read all 91 parsed blocks, all five main captions and both native strain/plasmid
    tables. No main or supplementary figure pixels, raw immunoblots, microscopy fields
    or statistical reanalysis assessed. The central ejection microscopy is described
    as data not shown.
  snapshot_sha256: 282d2990071a67362e83d91d25a8585b07caa61059365977acfa6dbdbeee4631
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC387245:figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/928b/387245/c61991e0e32b/74742-04f5_1o.jpg
  accessed_at: '2026-12-15T01:14:56.463607Z'
  support: supports
  summary: Viewed complete original Figure 5 through its bounded PNG and read the
    native caption and article context. No raw image forensics, statistical reanalysis
    or other main figures claimed by this asset assessment.
  snapshot_sha256: 384f6e739a54913539cd5c27801e9aede190cfddb848df7d80571103035d0b13
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:PMC387245:figure7-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/928b/387245/78c757d76d73/74742-04f7_1o.jpg
  accessed_at: '2026-12-15T01:14:56.464818Z'
  support: supports
  summary: Viewed complete original Figure 7 through its bounded PNG and read the
    native caption and article context. No raw image forensics, statistical reanalysis
    or other main figures claimed by this asset assessment.
  snapshot_sha256: 9ad19ff6d46b9d9df2ae36f75a9f8687fbaca177171022a6f42f0b4f3c11f8dd
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:PMC9843737:figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f642/9843737/08b4743ce642/nihms-1862485-f0001.jpg
  accessed_at: '2026-12-15T01:14:56.474755Z'
  support: supports
  summary: Viewed complete original Figure 1 through its bounded PNG and read the
    native caption and article context. No raw image forensics, statistical reanalysis
    or other main figures claimed by this asset assessment.
  snapshot_sha256: 57c5507ada175314ae7a71ac730e13890fd226767275d7bcb123a6f6ebb112ef
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC9843737:figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f642/9843737/ce823da66fd3/nihms-1862485-f0002.jpg
  accessed_at: '2026-12-15T01:14:56.482012Z'
  support: supports
  summary: Viewed complete original Figure 2 through its bounded PNG and read the
    native caption and article context. No raw image forensics, statistical reanalysis
    or other main figures claimed by this asset assessment.
  snapshot_sha256: e8ad9886577c8b7161bce5cbf58dca25ceafd7ad8a2fdd1607d3b3e58af023b1
- evidence_id: source-14
  kind: database
  reference: source:uniprot:B8GZM2-json
  locator: https://rest.uniprot.org/uniprotkb/B8GZM2.json
  accessed_at: '2026-12-15T01:14:56.483244Z'
  support: context_only
  summary: Read current accession, reviewed status, gene/locus, organism, versions,
    full sequence, function evidence, cited references and sequence-conflict features.
    Compared both full 454-aa reference sequences; they are identical. Exact pCC2
    template, tagged/activated experimental alleles and whole experimental-stock identity
    remain unverified.
  snapshot_sha256: 156ad952435b424e8f1e32d2a86fa2ff90fca9e336646cb90f8930eba9eb0fcb
- evidence_id: source-15
  kind: database
  reference: source:uniprot:Q9A5I5-json
  locator: https://rest.uniprot.org/uniprotkb/Q9A5I5.json
  accessed_at: '2026-12-15T01:14:56.484485Z'
  support: context_only
  summary: Read current accession, reviewed status, gene/locus, organism, versions,
    full sequence, function evidence, cited references and sequence-conflict features.
    Compared both full 454-aa reference sequences; they are identical. Exact pCC2
    template, tagged/activated experimental alleles and whole experimental-stock identity
    remain unverified.
  snapshot_sha256: d75e288444328c2d864a6ca7a66125d10d64f9be8876b6213839f6141fcba91e
- evidence_id: source-16
  kind: database
  reference: source:ols:GO_0052621-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-15T01:14:56.485587Z'
  support: context_only
  summary: Read exact term identifier, preferred label, definition, namespace, obsolescence
    and associated annotations. Identity validation only; ontology membership is not
    primary mechanistic evidence.
  snapshot_sha256: 4cc77ad325611d395cf9c26c63ba23adcbe809d0b4ba1b939345b33ba078d916
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI_58805-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-15T01:14:56.487192Z'
  support: context_only
  summary: Read exact term identifier, preferred label, definition, namespace, obsolescence
    and associated annotations. Identity validation only; ontology membership is not
    primary mechanistic evidence.
  snapshot_sha256: 2aff9463f18a0e5b6f1eeb8dfbef46fa86e4b96e93da340c96c5994a58e60dda
- evidence_id: source-18
  kind: database
  reference: source:ols:NCBITaxon_565050-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms
  accessed_at: '2026-12-15T01:14:56.488253Z'
  support: context_only
  summary: Read exact term identifier, label, strain rank, synonym and obsolescence.
    The current name is Caulobacter vibrioides NA1000, with Caulobacter crescentus
    NA1000 as a synonym. Taxonomic identity does not establish phenotype or natural-isolate
    provenance.
  snapshot_sha256: 08561fb1e0e5f5a2027b9777530ad660dced2ec19fd709e800e3ac2980ddb92b
assessments:
- assessment_id: identity
  area: identity
  topic: Active basal release includes a bounded developmental route
  outcome: supported
  summary: The retained definition covers basal ejection of previously assembled axial
    structures and is not restricted to nutrient depletion or one bacterial class.
    Assembly failure, passive breakage, motor arrest, dilution and resorption remain
    distinct. Three historical excerpts were freshly matched to native acquired sources;
    their historical inspection notes are preserved with current scope updates.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
- assessment_id: cyclase
  area: graph
  topic: Protein enables activity and activity has output; edges 0-1
  outcome: supported
  summary: Paul2004 original Figure 5 contrasts purified PleD with no-protein controls
    and supports chemical product identity through the read chromatography/mass-spectrometry
    context. Original Figure 7 shows output-motif loss of activity and D53-dependent
    stimulation by DivJ plus ATP. Basal D53N/unphosphorylated activity precludes an
    absolute phosphorylation prerequisite. Tagged recombinant enzyme assays do not
    directly establish cellular release. The protein, molecular function and chemical
    species are separate nodes.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - source-7
  - source-10
  - source-11
  - source-16
  - source-17
- assessment_id: signaling-inference
  area: graph
  topic: The c-di-GMP connection remains inferred; edge 2
  outcome: supported
  summary: The graph explicitly joins biochemical output loss in stable motif variants
    to genetic developmental phenotypes from the earlier primary study. This supports
    a coarse signaling model but does not identify a downstream receptor, prove c-di-GMP
    sufficiency or provide a selective chemical rescue. Stalk synthesis and FliF turnover
    are not substituted for direct ejection rates. No universal starvation mechanism
    is imported.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - source-7
  - source-11
  - source-6
- assessment_id: pled-contribution
  area: graph
  topic: Direct PleD perturbation supports release contribution; edge 3
  outcome: supported
  summary: Aldridge1999 original Figure 4 and Results compare named NA1000 backgrounds,
    deficient/motif-mutant cells and wild-type-pleD complementation. Retained flagella
    at old poles support a contribution to efficient release without an absolute block
    in every cell. Kaplan2021 Figure 2 independently shows retained mutant structures
    and rare relics; sampled tomograms are not biological replicates. The inaccessible
    supplementary Methods prevent assigning exact wild-type/CapF composition.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - source-6
  - source-8
  - source-13
- assessment_id: realization
  area: graph
  topic: The represented process realizes the trait; edge 4
  outcome: supported
  summary: Kaplan2021 original Figure 1 and Results associate residual PL subcomplexes
    with differentiated stalks. This anchors developmental basal release within the
    phenotype, not a separate molecular causal experiment. Static states can be assembly/disassembly
    ambiguous, and declared different-z composites do not form a time series. Relic
    shape or an unknown plug does not identify the cutting machinery.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - source-8
  - source-12
  - source-13
- assessment_id: counterevidence
  area: graph
  topic: Proteolysis and closure are not promoted to release triggers
  outcome: supported
  summary: Grunenfelder2004 reports release with stable functional FliF and qualifies
    the earlier proteolysis-first model. Central ejection microscopy is qualitative
    and partly data not shown, with minor Results/Discussion wording differences retained.
    Guo2026 structures and selected author responses support passive FlgI closure
    after release; mutant assembly/folding confounds and inconsistent mutation boundaries
    prevent an ejection-specific trigger claim.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - source-9
  - source-4
  - source-5
  - source-1
  - source-3
- assessment_id: identity-grounding
  area: grounding
  topic: Qualified reference, distinct function and laboratory exemplar
  outcome: supported
  summary: B8GZM2 is a reviewed NA1000/CB15N PleD entry, version 97/sequence 1, with
    454 residues and a direct Paul2004 function citation. Current equality to CB15
    Q9A5I5 does not establish the cloning template or stock; the latter carries historical
    sequence conflicts. Current strain taxonomy independently matches the qualified
    NA1000 exemplar in the 1999 paper. Whole-protein and specific developmental-process
    labels remain reviewed rather than misgrounded to a domain or generic disassembly
    term; GO and ChEBI ground the separate activity and ion.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Original representations, scoped checks and truthful publication status
  outcome: supported
  summary: 'Eighteen native source objects and nine literal occurrences were checked,
    including all three existing excerpts. Actual selected library states are {''pending'':
    17, ''shared'': 1}; pending is not shared. Failed download gates and non-OA errors
    were rejected. Guarded curation, append-only histories, maintained products, focused
    protein audit and exact-source full QC passed. The record is assessed with source-specific
    limits and author self-review.'
  target_ids:
  - traitmech:000732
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
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
findings: []
actions: []
links:
- research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
- research/bacterial-polar-flagellar-ejection-causal-research-2026-12-15.md
- history/records/bacterial_polar_flagellar_ejection/2026-12-15T011659Z-codex-da9703.yaml
limitations:
- The c-di-GMP-to-release edge is an explicit mechanistic inference across purified
  enzyme output and PleD/motif perturbation. The downstream receptor and release machinery,
  selective chemical rescue, sufficiency and precise basal cleavage site remain unresolved.
- PleD-deficient cells can retain old-pole flagella, but the effect is not an absolute
  block in every cell. Stalk ratios, motility arrest and FliF turnover are distinct
  endpoints, not ejection rates.
- Grunenfelder2004 supports release despite stable functional FliF and qualifies the
  1999 proteolysis-first interpretation. Its central ejection microscopy is qualitative
  and partly data not shown, with a small-minority versus none wording discrepancy
  for clpA; normal kinetics are not established.
- Guo2026 gate-mutant results have assembly/folding confounds. FlgI closure after
  release is not an identified initiating mechanism. Mutation boundaries differ between
  figures and the strain table; no exact mutant sequence is reconstructed.
- Kaplan2021 supplementary Methods and Figure S1 were not acquired. Nominal PMC PDF
  bytes were HTML, Europe PMC returned non-OA error XML and the author-deposited Caltech
  DOCX returned HTTP403. No supplemental content or exact wild-type/CapF composition
  is inferred from these failures.
- The qualified exemplar is laboratory NA1000 in the 1999 developmental comparison,
  not an unmodified field isolate or every strain in the species. Current taxonomy
  is independently checked. CB15, NA1000, engineered derivatives and recombinant expression
  hosts remain distinct.
- Current B8GZM2 and Q9A5I5 sequences are identical, but only the NA1000 reference
  is added. Exact experimental cloning-template/stock identity is unverified; Q9A5I5
  also records historical sequence conflicts. Database activity annotation alone is
  not the mechanism evidence.
- Static cryo-ET stages and relic counts are not longitudinal motor trajectories or
  independent biological replicates. VIO5 and tagged NMB344 comparisons have sampling
  and immobilization limits; nutrient-depletion media differ and are not all complete
  carbon starvation.
- All source-specific inspection limits, table/figure discrepancies and inaccessible
  supplements are retained. Source-data spreadsheet cells, raw micrographs, structure
  coordinates, videos and statistical reanalysis were not inspected unless specifically
  stated.
- Bounded correction/retraction searches are not exhaustive notice clearance. CBORG
  budget failures remain recorded; unchanged failing calls were not repeated. No paid
  research, independent human review or independent agent sign-off was performed.
- Library status is read from selected receipts. A durable import awaiting publication
  is reported as pending, not shared.
tags:
- microbiology
- polar-flagellar-ejection
- PleD
- primary-evidence
```
