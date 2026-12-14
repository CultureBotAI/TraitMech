# Fungal nematophagy: PII function and scoped proteolysis contributions

- Review: 20261214T144747Z-fungal-nematophagy-pii-and-proteolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T13:34:54Z
- Finished UTC: 2026-12-14T14:47:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess PII-associated hydrolysis and immobilization separately from the TWF154 protease contribution to internal colonization, with explicit feeding-stage, sequence and source-data limits.

## Scope And Provenance

Whole record, seven nodes and six edges, one reviewed protein example, unchanged canonical example, nine fresh evidence occurrences, three historical quotations, discussions, history and products.

Selection: One whole microbial nutritional phenotype record; no graph or example sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79791c3d81011222de88543742c5fa2dc99469c8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000719 | data/traits/ecology/fungal_nematophagy.yaml | maintained | fungal nematophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000719 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000719 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000719 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000719 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000719 | Fifteen selected objects, actual library receipts and nine fresh excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000719 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000719 | One reviewed PII reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Nematode consumption as food, distinct from capture or immobilization

identity: supported. Targets: traitmech:000719.

Definition, identifier, parent, PROPOSED status and the historical Pleurotus canonical example remain unchanged. Primary studies describe internal fungal growth and prey degradation within representative predatory feeding sequences. These observations support the scope without proving sole-nematode-carbon growth, quantified assimilation or universal adhesive-net machinery. Previously dead nematodes need not be immobilized.

### PII molecular function and recombinant hydrolysis; edge 0

graph: supported. Targets: traitmech:000719.

The source-named serine protease is expressed and purified in A. niger, with N-terminal identification and nematode-fraction hydrolysis. GO:0004252 denotes its molecular function, while the whole protein remains a distinct node. Matched Azocoll units, unequal fraction concentrations and chromatography endpoints do not supply molecular cleavage specificity or a newly measured catalytic triad. The molecular-function branch has no directed connection to the separate TWF154 colonization process.

### Preparation and native-genetic contributions to movement arrest; edge 1

graph: supported. Targets: traitmech:000719.

Recombinant PII increases movement arrest, with heat-treated preparation and comparator conditions interpreted against their actual buffer comparisons. These are not equivalence tests or all pairwise potency comparisons. Multicopy lines show faster immobilization but also insertion rearrangements and altered trap numbers; deletion retains much of the phenotype. No independent recovery/viability assay, clean rescue or catalytic-dead experiment proves universal necessity or all intermediaries.

### Class-level protease contribution in TWF154; edge 2

graph: supported. Targets: traitmech:000719.

Post-trap PIC treatment delays GFP-visible internal colonization most clearly at 12 hours, with residual colonization. Separate single-metallopeptidase deletions produce partial phenotypes. The S7 control demonstrates qualitative inhibition of a rich-broth mycelial extract, not direct isolated extracellular enzyme activity in vivo. Growth, penetration and internal expansion are not fully separated, and the evidence does not identify PII as mediator.

### Stage membership and the nutritional phenotype; edges 3–5

graph: supported. Targets: traitmech:000719.

Internal hyphal occupancy and immobilization are component stages in the respective living-prey models. Part-of links describe stage membership, not causal mediation or sufficiency for nutrition. The integrated consumption process realizes the trait in a bounded context, without a complete chemical pathway. Fig5C and Fig5D are separate experiments with different endpoint wording and controls; their values are not pooled into one trajectory.

### Source-data, assay and statistical boundaries

evidence: supported. Targets: traitmech:000719.

Original S4 and workbook trap counts disagree materially, Fig4H names differ, Fig3G values differ from the reported summary, and Fig2C timing differs from Methods. Missing cells are not zeros, and independent biological units are incompletely allocated. These constraints prevent clean quantitative claims of isolated adhesion or universal effect sizes. Ahman concentration-to-molarity inconsistency, figure uncertainty displays, processing and protein-preparation differences remain explicit.

### Mature PII reference identity and distinct molecular-function/process terms

grounding: supported. Targets: traitmech:000719.

Reviewed G1X8P8 is entry 60/sequence 1, taxon 756982, proteome UP000008784. Its current mature 286-residue chain matches historical CAA63841.1 residues 123–408; precursor and old mature-feature boundaries differ. Exact assay-stock resequencing and processing equivalence are not claimed. Native S8/I9 annotations are broader than whole-PII identity. GO:0004252 is molecular function; GO:0006508 is biological process. Native TWF154 loci are identified, while bounded UniProt misses and the mcp1/mep1 conflict remain gaps rather than global absence.

### Historical quotations and actual source representations

evidence: supported. Targets: traitmech:000719.

Three older Marlin/den Belder quotation occurrences and the canonical example retain historical scope. Ahman was read as native HTML with all seven original JPEGs, packaged locally without claiming a publisher ZIP or acquired PDF. Lin full scientific narrative, all main figures and both tables were inspected through the stated eight PDF pages and native XML, with selected workbook cells and original S4/S7 controls. Repeated representations are not independent experimental replication.

### Verified object reuse, bounded quotations and exact-source checks

provenance: supported. Targets: traitmech:000719.

Fifteen selected source objects include fourteen new acquisitions and one verified ontology reuse. Fourteen objects are native direct acquisitions and one is a local archive of seven unchanged native images. Nine fresh literal occurrences total Lin 21 and Ahman 16 words; three historical occurrences remain unchanged. Actual library statuses are {'pending': 15}, with pending never called shared. Guarded writing, append-only history, regeneration, focused protein audit, scoped products and exact-source QC passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pbio.3002400; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400&amp;type=manuscript | supports | Complete scientific main text: Abstract, Introduction, all Methods, all Results, Discussion, five main figure captions, Tables1-2, article-front DOI/title/license and supporting-file inventory. Original figure pixels, supporting files, movies, raw data and appended peer-review subarticles have not yet been read in this assessment. |
| source-2 | doi:10.1371/journal.pbio.3002400; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400&amp;type=printable | supports | Original 26-page publisher PDF identified by title, DOI and license. Eight pages were visually inspected:1,3,8,10,12,13,14,16, covering title/Abstract, both main tables and all five main figures. Complete scientific narrative was separately read in the matching native XML. Rendering all26 pages is not a claim of visual inspection of every page. |
| source-3 | source:fnema:uniprot-four-locus-query; https://rest.uniprot.org/uniprotkb/search?query=%28EYR41_003105+OR+EYR41_000055+OR+EYR41_005433+OR+EYR41_010712%29&amp;format=json&amp;size=500 | context_only | One native UniProt release2026_04 query for the four exact EYR41 loci named in the Lin study, size500, zero total results and no continuation. This is a bounded accession-discovery result, not genome/protein absence or an exhaustive sequence search. |
| source-4 | source:fnema:ncbi-four-locus-protein-search; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=protein&amp;term=EYR41_003105%5BAll+Fields%5D+OR+EYR41_000055%5BAll+Fields%5D+OR+EYR41_005433%5BAll+Fields%5D+OR+EYR41_010712%5BAll+Fields%5D&amp;retmode=json&amp;retmax=20 | context_only | Complete native NCBI protein ESearch response for the four exact EYR41 loci. Each translated term has count1; all four returned IDs were used for the separately acquired GenPept records. Retrieval identifies archive candidates, not enzymatic activity or unique whole-genome completeness. |
| source-5 | source:fnema:ncbi-four-locus-proteins; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&amp;id=1610175486%2C1610173666%2C1610171936%2C1610167210&amp;rettype=gp&amp;retmode=text | context_only | All four original GenPept records, including source/strain/taxon, BioProject/BioSample, CDS locus and genomic coordinates, region/IEA annotations, reference/version metadata and complete amino acid sequences. Records map exact experimental loci to the TWF154 genome, but are conceptual translations rather than direct functional assays or construct authentication. |
| source-6 | source:fnema:uniprot-four-genbank-accession-query; https://rest.uniprot.org/uniprotkb/search?query=%28TGJ72931+OR+TGJ71114+OR+TGJ69387+OR+TGJ64669%29&amp;format=json&amp;size=500 | context_only | One native UniProt query for TGJ72931, TGJ71114, TGJ69387 and TGJ64669, size500, zero total results and no continuation. Full response and native headers inspected. This is not an exhaustive sequence search or proof of global protein absence. |
| source-7 | source:fnema-lin2023:source-data; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s001&amp;type=supplementary | supports | All23 sheet names and dimensions inventoried; all cell values read in Fig2B,2C,2D,3F,3G,4H,5C,5D and S4Fig. Fig5AB headers and rows39/45 read for Amp1/Mcp1. Other cell contents, including most transcriptomic matrices, not reviewed. Read-only OOXML extraction, without workbook layout rendering, recalculation or following its one external reference. |
| source-8 | source:fnema-lin2023:primer-table; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s002&amp;type=supplementary | supports | All118 stored cells across TableS1 A1:C55 read from the original workbook. No formulas, external references, recalculation or layout-rendering assessment. Primer strings remain as published, including mixed-case adapter tails. |
| source-9 | source:fnema-lin2023:trap-count-control; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s010&amp;type=supplementary | supports | The complete native S4 TIFF was viewed through a hashed PNG display derivative; original bytes preserved. Axis, group labels, individual points, horizontal summaries and nonsignificance bracket inspected. No pixel digitization or raw-data reconciliation performed. |
| source-10 | source:fnema-lin2023:protease-inhibitor-control; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s013&amp;type=supplementary | supports | Complete native S7 TIFF visually read through its hashed PNG display derivative. Labels, clearing zones and plate context inspected; Methods/caption read in the original main XML. No densitometry, zone measurement, unseen replicate or purified-enzyme activity is claimed. |
| source-11 | source:fnema:uniprot-X94121-query; https://rest.uniprot.org/uniprotkb/search?query=X94121&amp;format=json&amp;size=500 | context_only | The complete single native entry returned by the X94121 query was inspected: accession and secondary IDs, strain/taxon, versions, precursor sequence, comments, features, both references and all cross-references. No continuation. Exact historical translation and experimental processing still require primary-source comparison. |
| source-12 | doi:10.1128/aem.68.7.3408-3415.2002; https://pmc.ncbi.nlm.nih.gov/articles/PMC126817/ | supports | Native PMC HTML identity and complete scientific narrative read: Abstract, Introduction, all Methods, Results and Discussion, both tables and all seven figure captions. Original figure pixels and underlying raw data not yet inspected. Europe PMC XML failed with HTTP500; this native HTML is a distinct successful acquisition. |
| source-13 | source:ncbi:CAA63841.1-genpept; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&amp;id=CAA63841.1&amp;rettype=gp&amp;retmode=text | context_only | Complete native CAA63841.1 GenPept record read, including source, historical reference, features, CDS mapping and all408 residues. Exact sequence comparison with native reviewed G1X8P8 performed. This verifies reference mapping, not resequencing or processing of the historical experimental stock. |
| source-14 | source:fnema-ahman2002:original-figures; https://pmc.ncbi.nlm.nih.gov/articles/PMC126817/ | supports | Seven original PMC-hosted JPEG figures, individually acquired, hashed, input-captured and visually inspected. Their bytes and per-image acquisition metadata are preserved in a locally assembled ZIP. The archive is not a publisher-supplied file or acquired PDF. Native HTML supplies the paired captions and Methods; raw experimental data were not acquired. |
| source-15 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Only the complete GO0006508 proteolysis stanza was newly inspected in the previously acquired native GO basic object: data-version2026-07-26 from the2026-08-05 release archive. Its process identity covers peptide-bond hydrolysis, including processing, without implying nutrition or complete amino-acid release. No whole-ontology manual review or latest-release claim. Additional function review: Native ID, label, namespace, definition, synonym/subset fields, parents and exact EC class were inspected. The lengthy individual EC/Reactome cross-reference inventory was not exhaustively read. The function denotes serine-mediated internal peptide-bond hydrolysis, not the whole PII protein, nutritional assimilation or a newly established catalytic-triad experiment. |

## Limits And Additional Notes

- The seven-node/six-edge graph describes a bounded PII contribution to prey damage and a separately tested class-level protease contribution to internal colonization. The recombinant PII molecular function and TWF154 proteolysis biological process use distinct nodes, so there is no directed PII-to-TWF154-colonization path. Two part-of edges provide representative feeding-stage context, not direct causal mediation or sufficiency for nutrition. Neither living-prey immobilization nor adhesive-net morphology is universal to the broader trait.
- Ahman et al. 2002 was inspected as native PMC HTML: complete scientific narrative, both tables and all seven original posted figure JPEGs. The seven unchanged JPEGs and per-image provenance were registered in a locally assembled ZIP; the ZIP is not a publisher-supplied supplement or PDF. Europe PMC XML returned an error, institutional PDF acquisition was denied, and a cached web PDF could not be visually rendered. No acquired or visually reviewed PDF is claimed. Copyright and unknown reuse rights remain explicit.
- The PII study uses ATCC 24927 and Panagrellus redivivus, with native disruption/multicopy derivatives and a recombinant A. niger expression host. Deletions remove a major activity peak but leave other proteolysis and limited infection effects. Multicopy lines have insertion rearrangements and increased trap abundance, so capture and immobilization changes do not isolate one adhesion mechanism. No clean allele-specific rescue or catalytic-dead control was inspected. Late PII expression is temporal association, not proof of direct regulation.
- Recombinant PII purification and N-terminal sequencing identify the preparation, with apparent mass and processing differences from the earlier native preparation. Glycosylation is an explanation rather than direct demonstrated equivalence. Figure 6 compares preparations at matched Azocoll units while fraction protein concentrations differ; low-molecular-weight chromatographic areas are not cleavage-site identities or molecular kinetic constants. Strong intracellular-fraction degradation and weak purified-cuticle degradation constrain the cuticle-degrading name. Intracellular delivery remains a hypothesis.
- Figure 7 measures movement arrest, without an independent recovery or viability endpoint. Boiled PII and comparator results are tests versus buffer, not equivalence tests or every enzyme-to-enzyme comparison. High-dose comparators are distinct conditions. Heat-sensitive activity supports the preparation-level contribution without proving all catalytic intermediates. The HTML mass-concentration/molarity statement has an approximately tenfold discrepancy; no precise molar potency is imported. Replicate allocation and figure uncertainty displays do not support a newly calculated biological effect size.
- Reviewed G1X8P8 is entry 60/sequence 1, taxon 756982, with native proteome UP000008784 and X94121/CAA63841.1 links. The 409-residue current precursor differs from the 408-residue historical protein in its propeptide; current mature residues 124-409 exactly equal historical residues 123-408. The old mature-peptide feature starts two residues earlier, and the recombinant N terminus differs from that annotation. This supports a mature reference identity, not exact precursor equivalence, stock resequencing or identity to a TWF154 peptidase. Broad S8/I9 domain and function annotations are not exact whole-PII identity.
- Lin et al. 2023 scientific XML narrative, both tables and all five main figure captions were read. Original PDF pages 1, 3, 8, 10, 12, 13, 14 and 16 were visually inspected, covering all five main figures and both tables. Original S4 and S7 images were fully inspected. Selected S1 Data sheets were read as OOXML, and the complete primer table was read; no workbook rendering, formula recalculation, external-link fetch or complete transcriptome reanalysis is claimed. Other supplements, movies and raw microscopy remain outside scope.
- In TWF154 and engineered ku70/GFP derivatives, PIC treatment delays internal occupancy most clearly at 12 hours, with residual growth and nonsignificant comparisons at other times. EYR41_010712 and EYR41_005433 deletions produce partial phenotypes without a complete enzyme reconstitution or clean complementation. General growth, penetration and internal expansion are not fully separated. The S7 control uses rich-broth mycelial extract and supplies qualitative inhibition evidence, not isolated extracellular enzyme action in the infection assay.
- The original S4 plot and its workbook table differ materially in WT values and mutant sample patterns. Fig4H workbook labels differ from article labels, Fig3G values differ from the reported summary, Fig2C timing differs from Methods, and Fig5C/Fig5D controls and endpoint wording concern separate experiments. Missing cells are not zeros; biological-replicate allocation is incomplete. These discrepancies prevent precise numerical pooling or a clean claim that unchanged trap counts isolate adhesion. Native GenPept and primers resolve the named TWF154 loci while the mcp1/mep1 text conflict remains. Bounded exact-locus and exact-accession UniProt queries returned no entries; this is not global protein absence.
- GO:0006508 was checked in a previously acquired, verified native GO object, data-version 2026-07-26 from the August 5 release archive. The proteolysis stanza was inspected completely, and GO:0004252 core definition, namespace, parent and EC-class fields were additionally checked for PII molecular function; its lengthy individual cross-reference inventory was not exhaustively read. Its biological-process identity covers peptide-bond hydrolysis, including processing, without proving nutritional use. Internal hyphal occupancy, prey degradation and the paper feeding interpretation do not supply a nutrient transporter, assimilation stoichiometry, exclusive nematode-carbon growth or fungal reproductive yield.
- Definition, definition source, hierarchy, identity, PROPOSED status and canonical example are unchanged. The first three Marlin/den Belder quotations and older source-notice checks remain historical; their full texts were not freshly reverified. The 2025 Update Article is not treated as a correction or independent replication. Fifteen selected source objects include fourteen new registrations and one verified ontology reuse; fourteen are directly acquired native objects and one is the local figure archive containing seven native images. Nine fresh quotation occurrences total 21 words for Lin and 16 for Ahman; three historical occurrences remain unchanged.
- Actual library object, record and receipt hashes were verified; pending publication is not shared. Catalog/get failures do not establish remote absence. Previous CBORG Tavily, Valency and Context7 quota failures remain documented, and no redundant retry or new paid research was launched. Bounded web discovery does not imply exhaustive literature or correction clearance. No author contact, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T144747Z-fungal-nematophagy-pii-and-proteolysis
kind: record
repository: culturebotai/TraitMech
title: 'Fungal nematophagy: PII function and scoped proteolysis contributions'
started_at: '2026-12-14T13:34:54Z'
finished_at: '2026-12-14T14:47:47Z'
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
summary: Assess PII-associated hydrolysis and immobilization separately from the TWF154
  protease contribution to internal colonization, with explicit feeding-stage, sequence
  and source-data limits.
source:
  git_revision: 79791c3d81011222de88543742c5fa2dc99469c8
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
    sha256: 58d7345a351c409e9a07cf89e20e4ef5b5c857ce18757b2e143a24cf6978c27b
    role: context
  - path: app/dashboard/priority.json
    sha256: 0d3cc48e821c4eb88ee506588c68e882b2898f390034487a34a22dcc68ae325c
    role: context
  - path: app/discussions/data.js
    sha256: d3afd6787e08fdb0a629e7da165795f4c4cefad584af39189259a8540c509d3b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/ecology/fungal_nematophagy.yaml
    sha256: 88f08ee48b19c205a409c7df01ef103aa08f6927f28575c5ec9c9c6713af9d0d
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
  - path: history/records/fungal_nematophagy/2026-12-14T142411Z-codex-424ccf.yaml
    sha256: 3498e619da568493c41b0f7d9e5b798e8b22069820fb16574eca95bfff244a63
    role: context
  - path: pages/browse.html
    sha256: d284d284b4b43766772f392bd5f1e2fd51988eba6625c49741c55b3225725aa3
    role: context
  - path: pages/category/ecology.html
    sha256: eadd57e588a3726af3b0ee600a6be019fc079b6af30837af93ceb9ab43c5391a
    role: context
  - path: pages/data/traits.json
    sha256: ef91daeac8cc6bd0cd647759327e93e4d6e1916b7eb0349581d67549e99220b4
    role: context
  - path: pages/traits/ecology/fungal_nematophagy.html
    sha256: 57cf741050a3849e4a8edc286d92400dd90dd9035a7386e5842a58531e735895
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bc62a4c32ff67be6ad84ed5d23bc5bb2e84f87ae43ff4008eee01c578a4bcca0
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 830347d0ba1965efbe200328a5a79bad87cc6fe5163ba45f2222a5bdb46f5d55
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 87d7befc99d7c47eeeeb336a82862bc52e06ef4e92f1ffb6d59dbfe7c85c4269
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 44841e9c8d281737b01583db260642efebaafb082a1c245695b3442706a83c7e
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: e353ff7c141d1ee3f3b3f1c721bd38edbabececa0ddfd0b691d75cc91bac20be
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9d80d8a967e7e4662e3803b47f85fb65b3994695aba50cd759a8340d08465614
    role: context
  - path: research/fungal_nematophagy-causal-research-2026-12-14.md
    sha256: 6477bb0e8681b98c1426cf6c7188c10bc4e932729d8ee772a7b1720ad0091f53
    role: context
  - path: research/fungal_nematophagy-causal-sources-2026-12-14.json
    sha256: 41203757f41e478caed2821f4d10ec5ea29aa91311fe1502b936ab56cae51e7f
    role: context
  - path: research/traits/ecology/fungal_nematophagy-source-verification.json
    sha256: 2272fc26a35846eb25fe5f15ec6e3f155e63fcab279ac9b63c19b112e3753ff5
    role: context
  - path: reviews/structured/20261013T160405Z-fungal-nematophagy/review.yaml
    sha256: aa42e1268d03f9230dab0a861f8ab4a0fa1aba2c488a45d637f0d067f6e8b8cc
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
- target_id: traitmech:000719
  path: data/traits/ecology/fungal_nematophagy.yaml
  label: fungal nematophagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, seven nodes and six edges, one reviewed protein example,
    unchanged canonical example, nine fresh evidence occurrences, three historical
    quotations, discussions, history and products.
  selection: One whole microbial nutritional phenotype record; no graph or example
    sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000719
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Ahman PDF was not acquired; native HTML and all seven original figure
      JPEGs were inspected. Lin workbook review was selected and read-only; other
      supplements, movies, raw microscopy and unselected source-data sheets remain
      outside scope.
  - target: Historical sources
    reason: Marlin and den Belder full-text/figure checks and older notice provenance
      retain their recorded dates and scopes; they were not freshly reverified.
  - target: Complete or universal mechanism
    reason: No cross-strain PII mediation, universal trapping requirement, exact physiological
      cleavage target, nutrient transporter, assimilation stoichiometry or fungal
      growth yield is asserted.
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
  - traitmech:000719
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000719
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000719
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000719
  command: uv run --offline python .temp/causal-20261210/inspect_fnema_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000719
  command: uv run --offline python .temp/causal-20261210/verify_fnema_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fifteen selected objects, actual library receipts and nine fresh excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000719
  command: uv run --offline python .temp/causal-20261210/verify_fnema_sources.py verify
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
  - traitmech:000719
  command: uv run --offline python .temp/causal-20261210/check_fnema_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed PII reference passed the live audit with explicit historical
    construct limits.
  target_ids:
  - traitmech:000719
  command: uv run --offline python .temp/causal-20261210/run_fnema_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002400
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400&type=manuscript
  accessed_at: '2026-12-14T14:23:18.762235Z'
  support: supports
  summary: 'Complete scientific main text: Abstract, Introduction, all Methods, all
    Results, Discussion, five main figure captions, Tables1-2, article-front DOI/title/license
    and supporting-file inventory. Original figure pixels, supporting files, movies,
    raw data and appended peer-review subarticles have not yet been read in this assessment.'
  snapshot_sha256: b3248b3dd4be8c3aa405882d0d530c28964bccee3156a2c48862be34fa5e1eee
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002400
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400&type=printable
  accessed_at: '2026-12-14T14:23:18.802623Z'
  support: supports
  summary: Original 26-page publisher PDF identified by title, DOI and license. Eight
    pages were visually inspected:1,3,8,10,12,13,14,16, covering title/Abstract, both
    main tables and all five main figures. Complete scientific narrative was separately
    read in the matching native XML. Rendering all26 pages is not a claim of visual
    inspection of every page.
  snapshot_sha256: 3d8acec14838dd2e2f32488debc0a649e5e8a7d43284a3952de4eaf8b6d69549
- evidence_id: source-3
  kind: database
  reference: source:fnema:uniprot-four-locus-query
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28EYR41_003105+OR+EYR41_000055+OR+EYR41_005433+OR+EYR41_010712%29&format=json&size=500
  accessed_at: '2026-12-14T14:23:18.803787Z'
  support: context_only
  summary: One native UniProt release2026_04 query for the four exact EYR41 loci named
    in the Lin study, size500, zero total results and no continuation. This is a bounded
    accession-discovery result, not genome/protein absence or an exhaustive sequence
    search.
  snapshot_sha256: 289ea6fb7eaa43b717e2d3c8452ac81be5d41b1df4dc26016a153b2c95c756da
- evidence_id: source-4
  kind: database
  reference: source:fnema:ncbi-four-locus-protein-search
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=protein&term=EYR41_003105%5BAll+Fields%5D+OR+EYR41_000055%5BAll+Fields%5D+OR+EYR41_005433%5BAll+Fields%5D+OR+EYR41_010712%5BAll+Fields%5D&retmode=json&retmax=20
  accessed_at: '2026-12-14T14:23:18.805194Z'
  support: context_only
  summary: Complete native NCBI protein ESearch response for the four exact EYR41
    loci. Each translated term has count1; all four returned IDs were used for the
    separately acquired GenPept records. Retrieval identifies archive candidates,
    not enzymatic activity or unique whole-genome completeness.
  snapshot_sha256: 8f65f42a0a8c5438e9a3367a7a9c9c06f281ea3ab755283e375aa2a61afa1043
- evidence_id: source-5
  kind: database
  reference: source:fnema:ncbi-four-locus-proteins
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=1610175486%2C1610173666%2C1610171936%2C1610167210&rettype=gp&retmode=text
  accessed_at: '2026-12-14T14:23:18.806884Z'
  support: context_only
  summary: All four original GenPept records, including source/strain/taxon, BioProject/BioSample,
    CDS locus and genomic coordinates, region/IEA annotations, reference/version metadata
    and complete amino acid sequences. Records map exact experimental loci to the
    TWF154 genome, but are conceptual translations rather than direct functional assays
    or construct authentication.
  snapshot_sha256: 36293c211cece9e3f3cb1beb30c69d15cc791bfe722730dfeaa397c70472fe00
- evidence_id: source-6
  kind: database
  reference: source:fnema:uniprot-four-genbank-accession-query
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28TGJ72931+OR+TGJ71114+OR+TGJ69387+OR+TGJ64669%29&format=json&size=500
  accessed_at: '2026-12-14T14:23:18.808199Z'
  support: context_only
  summary: One native UniProt query for TGJ72931, TGJ71114, TGJ69387 and TGJ64669,
    size500, zero total results and no continuation. Full response and native headers
    inspected. This is not an exhaustive sequence search or proof of global protein
    absence.
  snapshot_sha256: 7b11bc083c9e401b25fb6a1e4d40b8ee59ce19a20c2a625eafdca5ea2ce13cd2
- evidence_id: source-7
  kind: primary_source
  reference: source:fnema-lin2023:source-data
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s001&type=supplementary
  accessed_at: '2026-12-14T14:23:18.819483Z'
  support: supports
  summary: All23 sheet names and dimensions inventoried; all cell values read in Fig2B,2C,2D,3F,3G,4H,5C,5D
    and S4Fig. Fig5AB headers and rows39/45 read for Amp1/Mcp1. Other cell contents,
    including most transcriptomic matrices, not reviewed. Read-only OOXML extraction,
    without workbook layout rendering, recalculation or following its one external
    reference.
  snapshot_sha256: a26dd36bed0bd3b96e6d5969682eb11077e463bbfcf34b65168b58c72e095b21
- evidence_id: source-8
  kind: primary_source
  reference: source:fnema-lin2023:primer-table
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s002&type=supplementary
  accessed_at: '2026-12-14T14:23:18.821225Z'
  support: supports
  summary: All118 stored cells across TableS1 A1:C55 read from the original workbook.
    No formulas, external references, recalculation or layout-rendering assessment.
    Primer strings remain as published, including mixed-case adapter tails.
  snapshot_sha256: d4fea909fb80966bf967338226a1470d7c60b59f46a27f0be341844d13b76d62
- evidence_id: source-9
  kind: primary_source
  reference: source:fnema-lin2023:trap-count-control
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s010&type=supplementary
  accessed_at: '2026-12-14T14:23:18.823716Z'
  support: supports
  summary: The complete native S4 TIFF was viewed through a hashed PNG display derivative;
    original bytes preserved. Axis, group labels, individual points, horizontal summaries
    and nonsignificance bracket inspected. No pixel digitization or raw-data reconciliation
    performed.
  snapshot_sha256: ce11dbf0c03904d108c88e0ae492231dee44ff35384cd73665eb7112ce870b5e
- evidence_id: source-10
  kind: primary_source
  reference: source:fnema-lin2023:protease-inhibitor-control
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400.s013&type=supplementary
  accessed_at: '2026-12-14T14:23:18.843946Z'
  support: supports
  summary: Complete native S7 TIFF visually read through its hashed PNG display derivative.
    Labels, clearing zones and plate context inspected; Methods/caption read in the
    original main XML. No densitometry, zone measurement, unseen replicate or purified-enzyme
    activity is claimed.
  snapshot_sha256: 3a5217784bdb05bc5a66aa7d9e7ffa62526b7b5abe5cf84c4beb742cb95d34f6
- evidence_id: source-11
  kind: database
  reference: source:fnema:uniprot-X94121-query
  locator: https://rest.uniprot.org/uniprotkb/search?query=X94121&format=json&size=500
  accessed_at: '2026-12-14T14:23:18.844932Z'
  support: context_only
  summary: 'The complete single native entry returned by the X94121 query was inspected:
    accession and secondary IDs, strain/taxon, versions, precursor sequence, comments,
    features, both references and all cross-references. No continuation. Exact historical
    translation and experimental processing still require primary-source comparison.'
  snapshot_sha256: f144f4de5be0054497dba6ea36f805c14c4917e221afb550a569f9c2c26613b7
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/aem.68.7.3408-3415.2002
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC126817/
  accessed_at: '2026-12-14T14:23:18.846723Z'
  support: supports
  summary: 'Native PMC HTML identity and complete scientific narrative read: Abstract,
    Introduction, all Methods, Results and Discussion, both tables and all seven figure
    captions. Original figure pixels and underlying raw data not yet inspected. Europe
    PMC XML failed with HTTP500; this native HTML is a distinct successful acquisition.'
  snapshot_sha256: c4436d6c4240be3bf5512cc82dbd78f6b1eb7bcde2485e3d7a7adaf0e678d15b
- evidence_id: source-13
  kind: database
  reference: source:ncbi:CAA63841.1-genpept
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=CAA63841.1&rettype=gp&retmode=text
  accessed_at: '2026-12-14T14:23:18.847584Z'
  support: context_only
  summary: Complete native CAA63841.1 GenPept record read, including source, historical
    reference, features, CDS mapping and all408 residues. Exact sequence comparison
    with native reviewed G1X8P8 performed. This verifies reference mapping, not resequencing
    or processing of the historical experimental stock.
  snapshot_sha256: 982e4a3eac393dd3f06a3c1c5e9b9840a04a109d92db506b315a9e7295a514c3
- evidence_id: source-14
  kind: primary_source
  reference: source:fnema-ahman2002:original-figures
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC126817/
  accessed_at: '2026-12-14T14:23:18.849448Z'
  support: supports
  summary: Seven original PMC-hosted JPEG figures, individually acquired, hashed,
    input-captured and visually inspected. Their bytes and per-image acquisition metadata
    are preserved in a locally assembled ZIP. The archive is not a publisher-supplied
    file or acquired PDF. Native HTML supplies the paired captions and Methods; raw
    experimental data were not acquired.
  snapshot_sha256: 75bfa10a5e342b2050bce4fafc44a243e7fc7d0c0dd3d2c1c1a770735067e257
- evidence_id: source-15
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-14T14:23:19.035675Z'
  support: context_only
  summary: 'Only the complete GO0006508 proteolysis stanza was newly inspected in
    the previously acquired native GO basic object: data-version2026-07-26 from the2026-08-05
    release archive. Its process identity covers peptide-bond hydrolysis, including
    processing, without implying nutrition or complete amino-acid release. No whole-ontology
    manual review or latest-release claim. Additional function review: Native ID,
    label, namespace, definition, synonym/subset fields, parents and exact EC class
    were inspected. The lengthy individual EC/Reactome cross-reference inventory was
    not exhaustively read. The function denotes serine-mediated internal peptide-bond
    hydrolysis, not the whole PII protein, nutritional assimilation or a newly established
    catalytic-triad experiment.'
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Nematode consumption as food, distinct from capture or immobilization
  outcome: supported
  summary: Definition, identifier, parent, PROPOSED status and the historical Pleurotus
    canonical example remain unchanged. Primary studies describe internal fungal growth
    and prey degradation within representative predatory feeding sequences. These
    observations support the scope without proving sole-nematode-carbon growth, quantified
    assimilation or universal adhesive-net machinery. Previously dead nematodes need
    not be immobilized.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-1
  - source-2
  - source-12
- assessment_id: pii-function
  area: graph
  topic: PII molecular function and recombinant hydrolysis; edge 0
  outcome: supported
  summary: The source-named serine protease is expressed and purified in A. niger,
    with N-terminal identification and nematode-fraction hydrolysis. GO:0004252 denotes
    its molecular function, while the whole protein remains a distinct node. Matched
    Azocoll units, unequal fraction concentrations and chromatography endpoints do
    not supply molecular cleavage specificity or a newly measured catalytic triad.
    The molecular-function branch has no directed connection to the separate TWF154
    colonization process.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-12
  - source-14
  - source-15
- assessment_id: pii-immobilization
  area: graph
  topic: Preparation and native-genetic contributions to movement arrest; edge 1
  outcome: supported
  summary: Recombinant PII increases movement arrest, with heat-treated preparation
    and comparator conditions interpreted against their actual buffer comparisons.
    These are not equivalence tests or all pairwise potency comparisons. Multicopy
    lines show faster immobilization but also insertion rearrangements and altered
    trap numbers; deletion retains much of the phenotype. No independent recovery/viability
    assay, clean rescue or catalytic-dead experiment proves universal necessity or
    all intermediaries.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-12
  - source-14
- assessment_id: protease-colonization
  area: graph
  topic: Class-level protease contribution in TWF154; edge 2
  outcome: supported
  summary: Post-trap PIC treatment delays GFP-visible internal colonization most clearly
    at 12 hours, with residual colonization. Separate single-metallopeptidase deletions
    produce partial phenotypes. The S7 control demonstrates qualitative inhibition
    of a rich-broth mycelial extract, not direct isolated extracellular enzyme activity
    in vivo. Growth, penetration and internal expansion are not fully separated, and
    the evidence does not identify PII as mediator.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-1
  - source-2
  - source-10
  - source-7
- assessment_id: feeding-context
  area: graph
  topic: Stage membership and the nutritional phenotype; edges 3–5
  outcome: supported
  summary: Internal hyphal occupancy and immobilization are component stages in the
    respective living-prey models. Part-of links describe stage membership, not causal
    mediation or sufficiency for nutrition. The integrated consumption process realizes
    the trait in a bounded context, without a complete chemical pathway. Fig5C and
    Fig5D are separate experiments with different endpoint wording and controls; their
    values are not pooled into one trajectory.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-1
  - source-2
  - source-12
  - source-14
- assessment_id: data-conflicts
  area: evidence
  topic: Source-data, assay and statistical boundaries
  outcome: supported
  summary: Original S4 and workbook trap counts disagree materially, Fig4H names differ,
    Fig3G values differ from the reported summary, and Fig2C timing differs from Methods.
    Missing cells are not zeros, and independent biological units are incompletely
    allocated. These constraints prevent clean quantitative claims of isolated adhesion
    or universal effect sizes. Ahman concentration-to-molarity inconsistency, figure
    uncertainty displays, processing and protein-preparation differences remain explicit.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-10
  - source-12
  - source-14
- assessment_id: grounding
  area: grounding
  topic: Mature PII reference identity and distinct molecular-function/process terms
  outcome: supported
  summary: Reviewed G1X8P8 is entry 60/sequence 1, taxon 756982, proteome UP000008784.
    Its current mature 286-residue chain matches historical CAA63841.1 residues 123–408;
    precursor and old mature-feature boundaries differ. Exact assay-stock resequencing
    and processing equivalence are not claimed. Native S8/I9 annotations are broader
    than whole-PII identity. GO:0004252 is molecular function; GO:0006508 is biological
    process. Native TWF154 loci are identified, while bounded UniProt misses and the
    mcp1/mep1 conflict remain gaps rather than global absence.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-11
  - source-13
  - source-15
  - source-3
  - source-4
  - source-5
  - source-6
  - source-8
- assessment_id: historical-scope
  area: evidence
  topic: Historical quotations and actual source representations
  outcome: supported
  summary: Three older Marlin/den Belder quotation occurrences and the canonical example
    retain historical scope. Ahman was read as native HTML with all seven original
    JPEGs, packaged locally without claiming a publisher ZIP or acquired PDF. Lin
    full scientific narrative, all main figures and both tables were inspected through
    the stated eight PDF pages and native XML, with selected workbook cells and original
    S4/S7 controls. Repeated representations are not independent experimental replication.
  target_ids:
  - traitmech:000719
  evidence_ids:
  - source-12
  - source-14
  - source-1
  - source-2
  - source-7
- assessment_id: provenance
  area: provenance
  topic: Verified object reuse, bounded quotations and exact-source checks
  outcome: supported
  summary: 'Fifteen selected source objects include fourteen new acquisitions and
    one verified ontology reuse. Fourteen objects are native direct acquisitions and
    one is a local archive of seven unchanged native images. Nine fresh literal occurrences
    total Lin 21 and Ahman 16 words; three historical occurrences remain unchanged.
    Actual library statuses are {''pending'': 15}, with pending never called shared.
    Guarded writing, append-only history, regeneration, focused protein audit, scoped
    products and exact-source QC passed. This is author self-review.'
  target_ids:
  - traitmech:000719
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
findings: []
actions: []
links:
- research/fungal_nematophagy-causal-sources-2026-12-14.json
- research/fungal_nematophagy-causal-research-2026-12-14.md
- history/records/fungal_nematophagy/2026-12-14T142411Z-codex-424ccf.yaml
limitations:
- The seven-node/six-edge graph describes a bounded PII contribution to prey damage
  and a separately tested class-level protease contribution to internal colonization.
  The recombinant PII molecular function and TWF154 proteolysis biological process
  use distinct nodes, so there is no directed PII-to-TWF154-colonization path. Two
  part-of edges provide representative feeding-stage context, not direct causal mediation
  or sufficiency for nutrition. Neither living-prey immobilization nor adhesive-net
  morphology is universal to the broader trait.
- 'Ahman et al. 2002 was inspected as native PMC HTML: complete scientific narrative,
  both tables and all seven original posted figure JPEGs. The seven unchanged JPEGs
  and per-image provenance were registered in a locally assembled ZIP; the ZIP is
  not a publisher-supplied supplement or PDF. Europe PMC XML returned an error, institutional
  PDF acquisition was denied, and a cached web PDF could not be visually rendered.
  No acquired or visually reviewed PDF is claimed. Copyright and unknown reuse rights
  remain explicit.'
- The PII study uses ATCC 24927 and Panagrellus redivivus, with native disruption/multicopy
  derivatives and a recombinant A. niger expression host. Deletions remove a major
  activity peak but leave other proteolysis and limited infection effects. Multicopy
  lines have insertion rearrangements and increased trap abundance, so capture and
  immobilization changes do not isolate one adhesion mechanism. No clean allele-specific
  rescue or catalytic-dead control was inspected. Late PII expression is temporal
  association, not proof of direct regulation.
- Recombinant PII purification and N-terminal sequencing identify the preparation,
  with apparent mass and processing differences from the earlier native preparation.
  Glycosylation is an explanation rather than direct demonstrated equivalence. Figure
  6 compares preparations at matched Azocoll units while fraction protein concentrations
  differ; low-molecular-weight chromatographic areas are not cleavage-site identities
  or molecular kinetic constants. Strong intracellular-fraction degradation and weak
  purified-cuticle degradation constrain the cuticle-degrading name. Intracellular
  delivery remains a hypothesis.
- Figure 7 measures movement arrest, without an independent recovery or viability
  endpoint. Boiled PII and comparator results are tests versus buffer, not equivalence
  tests or every enzyme-to-enzyme comparison. High-dose comparators are distinct conditions.
  Heat-sensitive activity supports the preparation-level contribution without proving
  all catalytic intermediates. The HTML mass-concentration/molarity statement has
  an approximately tenfold discrepancy; no precise molar potency is imported. Replicate
  allocation and figure uncertainty displays do not support a newly calculated biological
  effect size.
- Reviewed G1X8P8 is entry 60/sequence 1, taxon 756982, with native proteome UP000008784
  and X94121/CAA63841.1 links. The 409-residue current precursor differs from the
  408-residue historical protein in its propeptide; current mature residues 124-409
  exactly equal historical residues 123-408. The old mature-peptide feature starts
  two residues earlier, and the recombinant N terminus differs from that annotation.
  This supports a mature reference identity, not exact precursor equivalence, stock
  resequencing or identity to a TWF154 peptidase. Broad S8/I9 domain and function
  annotations are not exact whole-PII identity.
- Lin et al. 2023 scientific XML narrative, both tables and all five main figure captions
  were read. Original PDF pages 1, 3, 8, 10, 12, 13, 14 and 16 were visually inspected,
  covering all five main figures and both tables. Original S4 and S7 images were fully
  inspected. Selected S1 Data sheets were read as OOXML, and the complete primer table
  was read; no workbook rendering, formula recalculation, external-link fetch or complete
  transcriptome reanalysis is claimed. Other supplements, movies and raw microscopy
  remain outside scope.
- In TWF154 and engineered ku70/GFP derivatives, PIC treatment delays internal occupancy
  most clearly at 12 hours, with residual growth and nonsignificant comparisons at
  other times. EYR41_010712 and EYR41_005433 deletions produce partial phenotypes
  without a complete enzyme reconstitution or clean complementation. General growth,
  penetration and internal expansion are not fully separated. The S7 control uses
  rich-broth mycelial extract and supplies qualitative inhibition evidence, not isolated
  extracellular enzyme action in the infection assay.
- The original S4 plot and its workbook table differ materially in WT values and mutant
  sample patterns. Fig4H workbook labels differ from article labels, Fig3G values
  differ from the reported summary, Fig2C timing differs from Methods, and Fig5C/Fig5D
  controls and endpoint wording concern separate experiments. Missing cells are not
  zeros; biological-replicate allocation is incomplete. These discrepancies prevent
  precise numerical pooling or a clean claim that unchanged trap counts isolate adhesion.
  Native GenPept and primers resolve the named TWF154 loci while the mcp1/mep1 text
  conflict remains. Bounded exact-locus and exact-accession UniProt queries returned
  no entries; this is not global protein absence.
- GO:0006508 was checked in a previously acquired, verified native GO object, data-version
  2026-07-26 from the August 5 release archive. The proteolysis stanza was inspected
  completely, and GO:0004252 core definition, namespace, parent and EC-class fields
  were additionally checked for PII molecular function; its lengthy individual cross-reference
  inventory was not exhaustively read. Its biological-process identity covers peptide-bond
  hydrolysis, including processing, without proving nutritional use. Internal hyphal
  occupancy, prey degradation and the paper feeding interpretation do not supply a
  nutrient transporter, assimilation stoichiometry, exclusive nematode-carbon growth
  or fungal reproductive yield.
- Definition, definition source, hierarchy, identity, PROPOSED status and canonical
  example are unchanged. The first three Marlin/den Belder quotations and older source-notice
  checks remain historical; their full texts were not freshly reverified. The 2025
  Update Article is not treated as a correction or independent replication. Fifteen
  selected source objects include fourteen new registrations and one verified ontology
  reuse; fourteen are directly acquired native objects and one is the local figure
  archive containing seven native images. Nine fresh quotation occurrences total 21
  words for Lin and 16 for Ahman; three historical occurrences remain unchanged.
- Actual library object, record and receipt hashes were verified; pending publication
  is not shared. Catalog/get failures do not establish remote absence. Previous CBORG
  Tavily, Valency and Context7 quota failures remain documented, and no redundant
  retry or new paid research was launched. Bounded web discovery does not imply exhaustive
  literature or correction clearance. No author contact, independent scientific sign-off,
  PR or merge is claimed.
tags:
- microbiology
- fungal-nematophagy
- PII
- proteolysis
- primary-evidence
```
