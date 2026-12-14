# Aggrephagy: conditional Cct2 mechanism in yeast

- Review: 20261214T013420Z-aggrephagy-conditional-cct2
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T00:03:50Z
- Finished UTC: 2026-12-14T01:34:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a source-bounded yeast mechanism while distinguishing phosphorylation, physical interactions, reporter turnover and organismal phenotype.

## Scope And Provenance

Whole maintained record, six nodes and five edges, four native protein references, one qualified laboratory canonical example, definition/evidence, all discussions, history and affected products.

Selection: One whole microbial selective-autophagy record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a1d27e4e6b0e2d211d6e37c3241106cee0f1591b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000646 | data/traits/physiology/aggrephagy.yaml | maintained | aggrephagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000646 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000646 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000646 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000646 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000646 | Seventeen native objects, actual local library receipts and thirteen bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000646 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000646 | Four reviewed S288c reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Selective aggregate macroautophagy with conditional cargo boundaries

identity: supported. Targets: traitmech:000646.

The unchanged phenotype definition is broader than this Cct2 route and distinct from GO0035973 process identity. The2026 heat-stress abstract distinguishes Cue5-mediated aggregate clearance from autophagy-independent Cct2/polyQ turnover. The2014 yeast Cue5/Rsp5 report does not transfer human Tollip rescue to yeast. The2023 IBophagy report supplies a boundary, not exact synonymy or disjointness. These three sources remain abstract-only in this review.

### Atg1-Cct2 phosphorylation; edge0

graph: supported. Targets: traitmech:000646.

Figure4B-C compares yeast-affinity-purified Atg1 with kinase-deadD211A against recombinant GST-Cct2. This supports the protein-level phosphorylation relation while preserving preparation limits. Site mutants implicate S412/S470; native sequence resolves the SynopsisS142 mismatch. All Dataset EV1 rows were inspected: the deletion peptide covering S470 has ambiguous localization, so complete absence of that site is not claimed. PSM counts and XCorr are not occupancy or localization probability.

### Atg11/Atg8 binding to Cct2; edges1-2

graph: supported. Targets: traitmech:000646.

Figure2 combines full-length cellular association with direct binding of an Atg11 R4 fragment containing CC4. EV1B supports recombinant Cct2-Atg8 binding and EV1C cellular association. Binding-defective Cct2 variants reduce cellular Atg8 association but retain recombinant binding;2A mutants retain direct binding while phosphorylation enhances it. The molecular-interaction predicate is symmetric and does not assert directional regulation or a complete linear mediation chain.

### Cct2 participation and the qualified phenotype bridge; edges3-4

graph: supported. Targets: traitmech:000646.

The inspected Cct2 mutant comparisons connect altered binding/phosphorylation to aggregate-reporter cleavage and Ape1-P22L localization/maturation under nutrient-rich conditions. The ATG5-deletion control supports the macroautophagy context of Ape1 handling, without relabeling it a polyQ flux experiment. Ape1 maturation is not complete destruction; GFP cleavage is a separate turnover proxy. FRAP is bounded to the measured interval. The process supports a conditional trait instance, not constitutive species expression or a natural-isolate phenotype.

### Qualified CT31 laboratory phenotype

evidence: supported. Targets: traitmech:000646.

The cited canonical example is the engineered CT31 strain, not an unperturbed natural isolate. Table EV1 supplies its BY4741 background and copper-inducible polyQ plus Cct2 constructs. EV2E-F reports the cleavage comparison after 0.1 mM copper induction for 12 hours from OD600 0.6 under nutrient-rich conditions. Active species taxonomy4932 is independently checked without authenticating the exact stock. Tag order, proxy interpretation and the open natural-isolate gap remain explicit.

### Four native references and taxon-agnostic identities

grounding: supported. Targets: traitmech:000646.

Current reviewed S288c entries provide versions, sequences, taxon559292, proteomeUP000002311 and native chromosome links independently of BY4741 assay-stock authentication. Cct2, Atg11 and Atg8 use inspected whole-family InterPro identities without transferring phenotype across all members. Atg1 remains reviewed label-only because the inspected broad Atg1-like family includes Ran1/Pat1. The four-reference focused live audit passed. No uninspected narrower-family absence claim is made.

### Every represented element is assessed with cargo and construct limits

completeness: supported. Targets: traitmech:000646.

All strain and peptide rows were inspected in original XLSX structures without editing, rendering or recalculation. The polyQ/GFP tag-order discrepancy, omitted construct in one strain row, EV2 panel-letter mismatch and Figure5D caption wording remain explicit. Protein-concentration inconsistencies are not silently corrected. Ordinary Ape1 dependence on Atg11 prevents labeling that scaffold aggrephagy-specific. Remaining natural examples, other cargo routes and mediation questions stay open.

### Native originals and exact-source validation

provenance: supported. Targets: traitmech:000646.

Seventeen native objects cover five representations/supplements of one primary study, nine database entries and three abstract-only boundary studies; representations are not independent studies. Thirteen excerpt occurrences verify. Actual publication counts are {'pending': 16, 'shared': 1}; pending is not shared. Original rights, acquisition failures, bounded visual inspection and CBORG failures remain explicit. Guarded curation/history, maintained products, focused protein audit and exact-source QC passed. This is author self-review with PROPOSED status preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s44319-024-00275-7; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11549370/fullTextXML | supports | Native metadata, scientific abstract, synopsis, complete Introduction, Results Sec3-Sec8, Discussion Sec9 and complete Methods Sec10 including the reagents table were read. All main and expanded-view captions embedded in these sections were read. References were checked only for selected leads. Original figure pixels, Appendix, Table EV1, mass-spectrometry datasets, source-data archives and peer-review file have not yet been inspected. |
| source-2 | doi:10.1038/s44319-024-00275-7; https://link.springer.com/content/pdf/10.1038/s44319-024-00275-7.pdf | supports | Native title, DOI and CC BY4/data-CC0 notice; original yeast Figure1-Figure5 pixels on PDF pages2,4,6,8,10 and associated captions. Complete scientific prose was read separately in the retained JATS. Mammalian Figure6 pixels and other PDF pages were not comprehensively visually reviewed. |
| source-3 | source:chen2024:expanded-view-figures; https://static-content.springer.com/esm/art%3A10.1038%2Fs44319-024-00275-7/MediaObjects/44319_2024_275_MOESM13_ESM.pdf | supports | Original yeast EV1-EV4 pixels on pages2,3,5,7; EV1 caption page1 and all EV1-EV4 captions from native text/JATS. Mammalian EV5 pixels were not inspected. No source-data archives were inspected. |
| source-4 | source:chen2024:table-ev1; https://static-content.springer.com/esm/art%3A10.1038%2Fs44319-024-00275-7/MediaObjects/44319_2024_275_MOESM2_ESM.xlsx | supports | Read-only standard-library ZIP/XML extraction of original worksheet yeast strains A1:C60, all58 named strain rows and their source/genotype cells. Original stored text and coordinates retained, including encoding and construct notation irregularities; no rendering, editing or recalculation. |
| source-5 | source:chen2024:dataset-ev1; https://static-content.springer.com/esm/art%3A10.1038%2Fs44319-024-00275-7/MediaObjects/44319_2024_275_MOESM4_ESM.xlsx | supports | Read-only ZIP/XML inspection of legend and all WT/atg1-deletion peptide rows, modifications, PSM counts and Sequest confidence/scores. Selected peptides mapped exactly to current native P39076 reference coordinates. No raw spectra, localization-probability analysis, replicate normalization, intensity quantification or experimental-stock sequencing. |
| source-6 | source:uniprot:P39076-json; https://rest.uniprot.org/uniprotkb/P39076.json | context_only | Native accession, version, sequence length and selected residue coordinates, gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity comments, and selected chromosome/proteome/InterPro cross-links inspected. No exhaustive annotation or cited-literature audit. |
| source-7 | source:uniprot:P53104-json; https://rest.uniprot.org/uniprotkb/P53104.json | context_only | Native accession, version, sequence length and selected residue coordinates, gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity comments, and selected chromosome/proteome/InterPro cross-links inspected. No exhaustive annotation or cited-literature audit. |
| source-8 | source:uniprot:Q12527-json; https://rest.uniprot.org/uniprotkb/Q12527.json | context_only | Native accession, version, sequence length and selected residue coordinates, gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity comments, and selected chromosome/proteome/InterPro cross-links inspected. No exhaustive annotation or cited-literature audit. |
| source-9 | source:uniprot:P38182-json; https://rest.uniprot.org/uniprotkb/P38182.json | context_only | Native accession, version, sequence length and selected residue coordinates, gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity comments, and selected chromosome/proteome/InterPro cross-links inspected. No exhaustive annotation or cited-literature audit. |
| source-10 | source:interpro:IPR012716-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012716/ | context_only | Native accession, family type, name, complete descriptive scope, hierarchy and member-database identities inspected. Literature entries and quantitative database coverage are not independently validated primary experiments. |
| source-11 | source:interpro:IPR045269-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045269/ | context_only | Native accession, family type, name, complete descriptive scope, hierarchy and member-database identities inspected. Literature entries and quantitative database coverage are not independently validated primary experiments. |
| source-12 | source:interpro:IPR040040-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040040/ | context_only | Native accession, family type, name, complete descriptive scope, hierarchy and member-database identities inspected. Literature entries and quantitative database coverage are not independently validated primary experiments. |
| source-13 | source:interpro:IPR004241-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004241/ | context_only | Native accession, family type, name, complete descriptive scope, hierarchy and member-database identities inspected. Literature entries and quantitative database coverage are not independently validated primary experiments. |
| source-14 | source:europepmc:aggrephagy-dialynaki2026meta; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1080%2F15548627.2026.2724473&amp;resultType=core&amp;format=json | supports | DOI/PMID-matched native bibliographic metadata, complete scientific abstract, access links and supplied comment/correction fields inspected. Request used query=DOI:10.1080/15548627.2026.2724473, resultType=core, format=json. Full text and original figures were not inspected in this acquisition. |
| source-15 | source:europepmc:aggrephagy-lu2014meta; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.cell.2014.05.048&amp;resultType=core&amp;format=json | supports | DOI/PMID-matched native bibliographic metadata, complete scientific abstract, access links and supplied comment/correction fields inspected. Request used query=DOI:10.1016/j.cell.2014.05.048, resultType=core, format=json. Full text and original figures were not inspected in this acquisition. |
| source-16 | source:europepmc:aggrephagy-ibophagy2023meta; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1080%2F27694127.2023.2236407&amp;resultType=core&amp;format=json | supports | DOI/PMID-matched native bibliographic metadata, complete scientific abstract, access links and supplied comment/correction fields inspected. Request used query=DOI:10.1080/27694127.2023.2236407, resultType=core, format=json. Full text and original figures were not inspected in this acquisition. |
| source-17 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete native taxonomy JSON freshly read: active species4932 identity, names, lineage, strain list and statistics. Supplies species identity only, not phenotype, exact stock authentication or a natural-isolate claim. |

## Limits And Additional Notes

- One conditional yeast mechanism is represented. The trait definition, definition source, parent and PROPOSED mapping status are unchanged. GO0035973 denotes the process rather than an exact organismal phenotype. Cue5-dependent heat-stress clearance, IBophagy, proteasomal turnover and disaggregation remain separate contexts; receptor differences alone do not establish synonymy or disjointness.
- The main Chen2024 scientific text, Methods, main and expanded-view captions were read. Original main Figures1-5 and yeast EV1-4 were inspected as pixels, with EV1 figure page inspected separately from its caption page. The remaining PDF pages were not all visually reviewed. Mammalian Figure6/EV5, Appendix, source-data archives, peer-review files and Dataset EV2 were not inspected.
- All58 named strain rows in Table EV1 were inspected in their native XLSX cell records. BY4741 is a laboratory stock; the represented tagged, deletion, phosphosite and cargo constructs are engineered derivatives, not natural-isolate examples. The table calls the polyQ construct47Q-GFP while figure/caption text calls itGFP-47Q, and the atg11-deletion row omits the Cct2 construct shown in an experiment. No exact panel-stock mapping or reporter orientation is silently invented.
- All26 wild-type and24 atg1-deletion peptide rows in Dataset EV1 were inspected, with twelve stored fields per row. The wild-type TVLGGGCAEMVMSK peptide localizes to S412; the deletion counterpart shown atT400 is a different localization. The S470-containing wild-type peptide is assignedS10, but the corresponding deletion peptide has ambiguousS/T/Y localization. This does not demonstrate complete absence of S470 phosphorylation. PSM counts and XCorr are not occupancy, independent biological replication or site-localization probabilities; raw spectra were not reanalyzed.
- The spreadsheet artifact runtime was unavailable. The two original XLSX ZIP/XML structures were read without edits or recalculation. Cell coordinates, types, styles, stored values and formulas were retained in derived extraction records, and no spreadsheet render or workbook authoring is claimed. Native encoding anomalies were preserved.
- Atg1-3xFLAG was affinity-purified from yeast, while GST-Cct2 was recombinant. The wild-type/kinase-deadD211A comparison supports Atg1-dependent phosphorylation but does not establish a single-component enzyme preparation. Native P39076 has S412 and S470, whereas position142 is N, so the SynopsisS142 wording conflicts with the reference and Results. Site mutants and the peptide table are distinct evidence; no exhaustive phosphosite inventory is asserted.
- Atg11 full-length cellular association and direct binding of its R4 residues860-1178 fragment are distinct assays; R4 contains CC4 and is not a minimal isolated domain. Cct2D473A/I487E weaken Atg11 binding and cellular Atg8 association while retaining recombinant Atg8 binding. Atg11 deletion does not prove aggrephagy specificity because ordinary Ape1 handling is also affected.
- Recombinant Cct2-Atg8 pulldowns establish physical interaction, not directional regulation. The graph arrows for RO0002436 use diagram orientation only because the predicate is symmetric. Atg1-prephosphorylation enhances binding and the2A mutant retains some direct binding; no Kd, complete fold-integrity proof or exclusive mediation claim is made. Atg8 reference sequence, processed/lipidated forms and recombinant His-tagged preparation are kept distinct, without adding an unassayed lipidation edge.
- Ape1-P22L maturation and vacuolar localization do not alone establish complete cargo destruction. GFP-polyQ cleavage provides a separate turnover proxy. FRAP shows low recovery within the measured interval, not a universal phase definition. The copper-inducible polyQ assay used0.1mM CuSO4 for12h fromOD6000.6 under nutrient-rich conditions. Routine30C growth and temperature-sensitive TRiC comparisons are not universal conditions for the trait.
- Figure EV2 panel lettering is inconsistent with some prose: the inspected display places the AIM-mutant comparison inH and ATG2/ATG14 deletion comparisons inI/J. Figure5D caption wording differs from the displayed Ape1 cargo groups. Contradictory protein-concentration units in Methods are not silently corrected or used for quantitative affinity inference. Mammalian residue, cell-line and reagent wording inconsistencies are outside the represented yeast mechanism.
- One cited canonical example describes the engineered CT31 laboratory phenotype under the reported copper induction. Table EV1 identifies its BY4741 background and polyQ/Cct2 constructs; EV2E-F provides the reporter-cleavage comparison. Native taxonomy4932 verifies active S. cerevisiae identity, not the assay stock. This qualitative laboratory example does not resolve the open natural-isolate gap. The tag-order discrepancy and proxy limits remain explicit.
- Four reviewed S288c references provide accession, version, taxon559292, proteomeUP000002311 and native sequence identity; they do not authenticate engineered BY4741 stock sequences. Native InterPro supplies family-level identities for Cct2, Atg11 and Atg8. The inspected Atg1-like family also includes Ran1/Pat1 and is not used as exact Atg1 identity; the node remains reviewed label-only. No exhaustive narrower-family absence claim is made.
- Three older/newer boundary studies were inspected through fresh DOI-matched scientific abstracts, not their full text or original figures. Dialynaki2026 distinguishes Cue5-dependent heat-stress aggregate clearance from autophagy-independent Cct2/polyQ vacuolar turnover; Lu2014 yeast Cue5/Rsp5 findings do not transfer human Tollip rescue to yeast; Folger2023 distinguishes IBophagy. Publisher snippets and discovered2022 literature are discovery leads, not selected native full-text evidence.
- Seventeen native objects comprise five Chen2024 article/supplement representations, four UniProt entries, four InterPro entries, one reused active species-taxonomy object and three abstract metadata responses. Duplicate representations are not independent studies. Thirteen short excerpt occurrences are verified. Actual library publication counts are{'pending': 16, 'shared': 1}; pending objects are durable locally but are not reported shared. Original rights and licenses are retained, including articleCC BY4.0/dataCC0 qualifications and unknown registry/abstract rights.
- Retained CBORG Tavily, Valency and Context7 budget failures are not successful current searches. Bounded web/notice searches identified no notice in the returned results, without claiming exhaustive correction/retraction clearance. No paid research, independent scientific sign-off, PR or merge is implied.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T013420Z-aggrephagy-conditional-cct2
kind: record
repository: culturebotai/TraitMech
title: 'Aggrephagy: conditional Cct2 mechanism in yeast'
started_at: '2026-12-14T00:03:50Z'
finished_at: '2026-12-14T01:34:20Z'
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
summary: Assess a source-bounded yeast mechanism while distinguishing phosphorylation,
  physical interactions, reporter turnover and organismal phenotype.
source:
  git_revision: a1d27e4e6b0e2d211d6e37c3241106cee0f1591b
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
    sha256: 9631d6d490b87f11c7724e07c18331f80a9172b40c90e4ac64c5725c6ee650e6
    role: context
  - path: app/dashboard/priority.json
    sha256: f4c172bb11170f6d9cacc5309ff30e566b1b016a438920f392c224142386f22d
    role: context
  - path: app/discussions/data.js
    sha256: 0ea3de3c347782af5311f9077a6ffb5649526718cfe2995dc9882f554c8e5aae
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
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
  - path: history/records/aggrephagy/2026-12-14T011127Z-codex-2bf81e.yaml
    sha256: 204e9a0e1db1b816e37d869460ef4dec570e9ec0affdd5312507dd24951bd0e6
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: e892f77235df0a54836c611035c796da2af749d4a342ae384f950a54000825a8
    role: context
  - path: pages/category/physiology.html
    sha256: 5fa3bdf019cbae5ce80704f6a03cb8ac404288ac04d1a9213c7f78b7ce11b705
    role: context
  - path: pages/data/traits.json
    sha256: 752e0acdedb99f30984731832d85131eee9fa7cbb9e952897f025ca0e92c084a
    role: context
  - path: pages/traits/physiology/aggrephagy.html
    sha256: 22b755339efec13bf539ebf41c02a54979710f7d9ae8766364d936f44ca96169
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 549ca66a9f0f36884989240e3e43b4a9f57d3ac7040812a597ef0f6dda495a9e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ac0c5775fe3d7e087f75e0bf59811d20d3c244ed9ce6588e1a9c7292d1f3812c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 837c2d850f1ea5586ea1bb6923437e0771a1a4a1651d806d8f372e9f708f2fde
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1643869f53f9aca00c4d15911cb82949fccc80ee431cb58e815ba1747efcaef1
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
    sha256: 21a1e3dd082019401a3bf882bac4f7bc83b512230477c85a8cd56cda56e7674c
    role: context
  - path: research/aggrephagy-causal-research-2026-12-13.md
    sha256: e2e2924ae669f97dcd1b984e771629efddd8657dccd4c8aca285398f91a254c1
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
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
- target_id: traitmech:000646
  path: data/traits/physiology/aggrephagy.yaml
  label: aggrephagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole maintained record, six nodes and five edges, four native protein
    references, one qualified laboratory canonical example, definition/evidence, all
    discussions, history and affected products.
  selection: One whole microbial selective-autophagy record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000646
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Mammalian Figure6/EV5, Appendix, source-data archives, peer-review files,
      Dataset EV2 and full texts/figures of the three abstract-only boundary studies.
  - target: Broader mechanism and phenotype claims
    reason: No natural-isolate exemplar, universal Cct2 requirement, exclusive linear
      mediation, complete phosphorylation-site occupancy, quantitative binding affinity
      or human disease conclusion.
  - target: Exhaustive source surveillance
    reason: Web/notice searches are bounded and retained CBORG budget failures are
      not successful current searches.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000646
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000646
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000646
  command: uv run --offline python .temp/causal-20261210/inspect_aggr_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000646
  command: uv run --offline python .temp/causal-20261210/verify_aggr_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seventeen native objects, actual local library receipts and thirteen bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000646
  command: uv run --offline python .temp/causal-20261210/verify_aggr_sources_v3.py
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
  - traitmech:000646
  command: uv run --offline python .temp/causal-20261210/check_aggr_candidate_v3.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Four reviewed S288c reference proteins passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000646
  command: uv run --offline python .temp/causal-20261210/run_aggr_protein_check_v3.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s44319-024-00275-7
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11549370/fullTextXML
  accessed_at: '2026-12-14T01:06:05.641032Z'
  support: supports
  summary: Native metadata, scientific abstract, synopsis, complete Introduction,
    Results Sec3-Sec8, Discussion Sec9 and complete Methods Sec10 including the reagents
    table were read. All main and expanded-view captions embedded in these sections
    were read. References were checked only for selected leads. Original figure pixels,
    Appendix, Table EV1, mass-spectrometry datasets, source-data archives and peer-review
    file have not yet been inspected.
  snapshot_sha256: f1480d1c3028983628b9de2280a0daa2b5da7d8d70932e46f4a0271eee49eefc
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s44319-024-00275-7
  locator: https://link.springer.com/content/pdf/10.1038/s44319-024-00275-7.pdf
  accessed_at: '2026-12-14T01:06:05.696488Z'
  support: supports
  summary: Native title, DOI and CC BY4/data-CC0 notice; original yeast Figure1-Figure5
    pixels on PDF pages2,4,6,8,10 and associated captions. Complete scientific prose
    was read separately in the retained JATS. Mammalian Figure6 pixels and other PDF
    pages were not comprehensively visually reviewed.
  snapshot_sha256: 56d45e48551bc3f69beb5f794734c977fa945ae769650d7efc9bb503538404c1
- evidence_id: source-3
  kind: primary_source
  reference: source:chen2024:expanded-view-figures
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs44319-024-00275-7/MediaObjects/44319_2024_275_MOESM13_ESM.pdf
  accessed_at: '2026-12-14T01:06:05.728961Z'
  support: supports
  summary: Original yeast EV1-EV4 pixels on pages2,3,5,7; EV1 caption page1 and all
    EV1-EV4 captions from native text/JATS. Mammalian EV5 pixels were not inspected.
    No source-data archives were inspected.
  snapshot_sha256: f2770217925bd3ff130361768bf15733cf6a7d3eeb9f0db4b13ad93c9d9b44f5
- evidence_id: source-4
  kind: primary_source
  reference: source:chen2024:table-ev1
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs44319-024-00275-7/MediaObjects/44319_2024_275_MOESM2_ESM.xlsx
  accessed_at: '2026-12-14T01:06:05.730821Z'
  support: supports
  summary: Read-only standard-library ZIP/XML extraction of original worksheet yeast
    strains A1:C60, all58 named strain rows and their source/genotype cells. Original
    stored text and coordinates retained, including encoding and construct notation
    irregularities; no rendering, editing or recalculation.
  snapshot_sha256: e58ab40b4dbff4feb0392a47623a35e2ece375f27ae958926b27134d5e1d888e
- evidence_id: source-5
  kind: primary_source
  reference: source:chen2024:dataset-ev1
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs44319-024-00275-7/MediaObjects/44319_2024_275_MOESM4_ESM.xlsx
  accessed_at: '2026-12-14T01:06:05.732306Z'
  support: supports
  summary: Read-only ZIP/XML inspection of legend and all WT/atg1-deletion peptide
    rows, modifications, PSM counts and Sequest confidence/scores. Selected peptides
    mapped exactly to current native P39076 reference coordinates. No raw spectra,
    localization-probability analysis, replicate normalization, intensity quantification
    or experimental-stock sequencing.
  snapshot_sha256: e1d259a7e6b0ce04fa86b21f9fcaeb46dc53d4372cb70c31a1d54a5c150d565e
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P39076-json
  locator: https://rest.uniprot.org/uniprotkb/P39076.json
  accessed_at: '2026-12-14T01:06:05.733805Z'
  support: context_only
  summary: Native accession, version, sequence length and selected residue coordinates,
    gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity
    comments, and selected chromosome/proteome/InterPro cross-links inspected. No
    exhaustive annotation or cited-literature audit.
  snapshot_sha256: 926ee9734e706e0f0fffaeb608136a4fd3cbc5834bc591b4474b4daf61fb2d69
- evidence_id: source-7
  kind: database
  reference: source:uniprot:P53104-json
  locator: https://rest.uniprot.org/uniprotkb/P53104.json
  accessed_at: '2026-12-14T01:06:05.736375Z'
  support: context_only
  summary: Native accession, version, sequence length and selected residue coordinates,
    gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity
    comments, and selected chromosome/proteome/InterPro cross-links inspected. No
    exhaustive annotation or cited-literature audit.
  snapshot_sha256: c57c49ed044a8394f91cdc9830da384a76903bb39259e64d1bd4808791b5dff9
- evidence_id: source-8
  kind: database
  reference: source:uniprot:Q12527-json
  locator: https://rest.uniprot.org/uniprotkb/Q12527.json
  accessed_at: '2026-12-14T01:06:05.738681Z'
  support: context_only
  summary: Native accession, version, sequence length and selected residue coordinates,
    gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity
    comments, and selected chromosome/proteome/InterPro cross-links inspected. No
    exhaustive annotation or cited-literature audit.
  snapshot_sha256: 4d46308a4cf3f92b058240629640e559e8ebb5f80f9bd133d62c8ec10c0a48d7
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P38182-json
  locator: https://rest.uniprot.org/uniprotkb/P38182.json
  accessed_at: '2026-12-14T01:06:05.740661Z'
  support: context_only
  summary: Native accession, version, sequence length and selected residue coordinates,
    gene, taxon, protein existence, all textual function/regulation/PTM/location/similarity
    comments, and selected chromosome/proteome/InterPro cross-links inspected. No
    exhaustive annotation or cited-literature audit.
  snapshot_sha256: 28b258b5e4564bd1e58b6ab3fa3b967cc33ea10a8c80722bcf1718033228b4ae
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR012716-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012716/
  accessed_at: '2026-12-14T01:06:05.742103Z'
  support: context_only
  summary: Native accession, family type, name, complete descriptive scope, hierarchy
    and member-database identities inspected. Literature entries and quantitative
    database coverage are not independently validated primary experiments.
  snapshot_sha256: 8045d87b0557c730e655b461b52ed66af67d680b57306b51564d2c8b9c13d44f
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR045269-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045269/
  accessed_at: '2026-12-14T01:06:05.743760Z'
  support: context_only
  summary: Native accession, family type, name, complete descriptive scope, hierarchy
    and member-database identities inspected. Literature entries and quantitative
    database coverage are not independently validated primary experiments.
  snapshot_sha256: 186827c80dc40c2e9ee693ff4eafe5cc6792465638b80c5921b535570ac36bf7
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR040040-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040040/
  accessed_at: '2026-12-14T01:06:05.745538Z'
  support: context_only
  summary: Native accession, family type, name, complete descriptive scope, hierarchy
    and member-database identities inspected. Literature entries and quantitative
    database coverage are not independently validated primary experiments.
  snapshot_sha256: b42504315ac4ada43608ff13b6cab99587d03219f1ae9314449949a502546d63
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR004241-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004241/
  accessed_at: '2026-12-14T01:06:05.747120Z'
  support: context_only
  summary: Native accession, family type, name, complete descriptive scope, hierarchy
    and member-database identities inspected. Literature entries and quantitative
    database coverage are not independently validated primary experiments.
  snapshot_sha256: c5149473f15a7afe7f11dc92da92c65e93c2b93f79bca667d9d830760ef954e5
- evidence_id: source-14
  kind: primary_source
  reference: source:europepmc:aggrephagy-dialynaki2026meta
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1080%2F15548627.2026.2724473&resultType=core&format=json
  accessed_at: '2026-12-14T01:06:05.748650Z'
  support: supports
  summary: DOI/PMID-matched native bibliographic metadata, complete scientific abstract,
    access links and supplied comment/correction fields inspected. Request used query=DOI:10.1080/15548627.2026.2724473,
    resultType=core, format=json. Full text and original figures were not inspected
    in this acquisition.
  snapshot_sha256: ff79afe70d252e35ce73eba09e1aff7593b8db81534424b9e5cd60f77d2ae7a0
- evidence_id: source-15
  kind: primary_source
  reference: source:europepmc:aggrephagy-lu2014meta
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.cell.2014.05.048&resultType=core&format=json
  accessed_at: '2026-12-14T01:06:05.750195Z'
  support: supports
  summary: DOI/PMID-matched native bibliographic metadata, complete scientific abstract,
    access links and supplied comment/correction fields inspected. Request used query=DOI:10.1016/j.cell.2014.05.048,
    resultType=core, format=json. Full text and original figures were not inspected
    in this acquisition.
  snapshot_sha256: 09dc06060b1a16e5c58a532955053375370344bef38023d46063071f4ee14c1b
- evidence_id: source-16
  kind: primary_source
  reference: source:europepmc:aggrephagy-ibophagy2023meta
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1080%2F27694127.2023.2236407&resultType=core&format=json
  accessed_at: '2026-12-14T01:06:05.751806Z'
  support: supports
  summary: DOI/PMID-matched native bibliographic metadata, complete scientific abstract,
    access links and supplied comment/correction fields inspected. Request used query=DOI:10.1080/27694127.2023.2236407,
    resultType=core, format=json. Full text and original figures were not inspected
    in this acquisition.
  snapshot_sha256: 00f743a7dc80d6eb19127c8f3c81188509bb35f55604dd3916b3a2dcd5242293
- evidence_id: source-17
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T01:06:05.753491Z'
  support: context_only
  summary: 'Complete native taxonomy JSON freshly read: active species4932 identity,
    names, lineage, strain list and statistics. Supplies species identity only, not
    phenotype, exact stock authentication or a natural-isolate claim.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: Selective aggregate macroautophagy with conditional cargo boundaries
  outcome: supported
  summary: The unchanged phenotype definition is broader than this Cct2 route and
    distinct from GO0035973 process identity. The2026 heat-stress abstract distinguishes
    Cue5-mediated aggregate clearance from autophagy-independent Cct2/polyQ turnover.
    The2014 yeast Cue5/Rsp5 report does not transfer human Tollip rescue to yeast.
    The2023 IBophagy report supplies a boundary, not exact synonymy or disjointness.
    These three sources remain abstract-only in this review.
  target_ids:
  - traitmech:000646
  evidence_ids:
  - source-1
  - source-14
  - source-15
  - source-16
- assessment_id: phosphorylation
  area: graph
  topic: Atg1-Cct2 phosphorylation; edge0
  outcome: supported
  summary: 'Figure4B-C compares yeast-affinity-purified Atg1 with kinase-deadD211A
    against recombinant GST-Cct2. This supports the protein-level phosphorylation
    relation while preserving preparation limits. Site mutants implicate S412/S470;
    native sequence resolves the SynopsisS142 mismatch. All Dataset EV1 rows were
    inspected: the deletion peptide covering S470 has ambiguous localization, so complete
    absence of that site is not claimed. PSM counts and XCorr are not occupancy or
    localization probability.'
  target_ids:
  - traitmech:000646
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-6
  - source-7
- assessment_id: physical-interactions
  area: graph
  topic: Atg11/Atg8 binding to Cct2; edges1-2
  outcome: supported
  summary: Figure2 combines full-length cellular association with direct binding of
    an Atg11 R4 fragment containing CC4. EV1B supports recombinant Cct2-Atg8 binding
    and EV1C cellular association. Binding-defective Cct2 variants reduce cellular
    Atg8 association but retain recombinant binding;2A mutants retain direct binding
    while phosphorylation enhances it. The molecular-interaction predicate is symmetric
    and does not assert directional regulation or a complete linear mediation chain.
  target_ids:
  - traitmech:000646
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-8
  - source-9
- assessment_id: process-and-phenotype
  area: graph
  topic: Cct2 participation and the qualified phenotype bridge; edges3-4
  outcome: supported
  summary: The inspected Cct2 mutant comparisons connect altered binding/phosphorylation
    to aggregate-reporter cleavage and Ape1-P22L localization/maturation under nutrient-rich
    conditions. The ATG5-deletion control supports the macroautophagy context of Ape1
    handling, without relabeling it a polyQ flux experiment. Ape1 maturation is not
    complete destruction; GFP cleavage is a separate turnover proxy. FRAP is bounded
    to the measured interval. The process supports a conditional trait instance, not
    constitutive species expression or a natural-isolate phenotype.
  target_ids:
  - traitmech:000646
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: laboratory-example
  area: evidence
  topic: Qualified CT31 laboratory phenotype
  outcome: supported
  summary: The cited canonical example is the engineered CT31 strain, not an unperturbed
    natural isolate. Table EV1 supplies its BY4741 background and copper-inducible
    polyQ plus Cct2 constructs. EV2E-F reports the cleavage comparison after 0.1 mM
    copper induction for 12 hours from OD600 0.6 under nutrient-rich conditions. Active
    species taxonomy4932 is independently checked without authenticating the exact
    stock. Tag order, proxy interpretation and the open natural-isolate gap remain
    explicit.
  target_ids:
  - traitmech:000646
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-17
- assessment_id: protein-grounding
  area: grounding
  topic: Four native references and taxon-agnostic identities
  outcome: supported
  summary: Current reviewed S288c entries provide versions, sequences, taxon559292,
    proteomeUP000002311 and native chromosome links independently of BY4741 assay-stock
    authentication. Cct2, Atg11 and Atg8 use inspected whole-family InterPro identities
    without transferring phenotype across all members. Atg1 remains reviewed label-only
    because the inspected broad Atg1-like family includes Ran1/Pat1. The four-reference
    focused live audit passed. No uninspected narrower-family absence claim is made.
  target_ids:
  - traitmech:000646
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-17
- assessment_id: experimental-limits
  area: completeness
  topic: Every represented element is assessed with cargo and construct limits
  outcome: supported
  summary: All strain and peptide rows were inspected in original XLSX structures
    without editing, rendering or recalculation. The polyQ/GFP tag-order discrepancy,
    omitted construct in one strain row, EV2 panel-letter mismatch and Figure5D caption
    wording remain explicit. Protein-concentration inconsistencies are not silently
    corrected. Ordinary Ape1 dependence on Atg11 prevents labeling that scaffold aggrephagy-specific.
    Remaining natural examples, other cargo routes and mediation questions stay open.
  target_ids:
  - traitmech:000646
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Native originals and exact-source validation
  outcome: supported
  summary: 'Seventeen native objects cover five representations/supplements of one
    primary study, nine database entries and three abstract-only boundary studies;
    representations are not independent studies. Thirteen excerpt occurrences verify.
    Actual publication counts are {''pending'': 16, ''shared'': 1}; pending is not
    shared. Original rights, acquisition failures, bounded visual inspection and CBORG
    failures remain explicit. Guarded curation/history, maintained products, focused
    protein audit and exact-source QC passed. This is author self-review with PROPOSED
    status preserved.'
  target_ids:
  - traitmech:000646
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
findings: []
actions: []
links:
- research/aggrephagy-causal-sources-2026-12-13.json
- research/aggrephagy-causal-research-2026-12-13.md
- history/records/aggrephagy/2026-12-14T011127Z-codex-2bf81e.yaml
limitations:
- One conditional yeast mechanism is represented. The trait definition, definition
  source, parent and PROPOSED mapping status are unchanged. GO0035973 denotes the
  process rather than an exact organismal phenotype. Cue5-dependent heat-stress clearance,
  IBophagy, proteasomal turnover and disaggregation remain separate contexts; receptor
  differences alone do not establish synonymy or disjointness.
- The main Chen2024 scientific text, Methods, main and expanded-view captions were
  read. Original main Figures1-5 and yeast EV1-4 were inspected as pixels, with EV1
  figure page inspected separately from its caption page. The remaining PDF pages
  were not all visually reviewed. Mammalian Figure6/EV5, Appendix, source-data archives,
  peer-review files and Dataset EV2 were not inspected.
- All58 named strain rows in Table EV1 were inspected in their native XLSX cell records.
  BY4741 is a laboratory stock; the represented tagged, deletion, phosphosite and
  cargo constructs are engineered derivatives, not natural-isolate examples. The table
  calls the polyQ construct47Q-GFP while figure/caption text calls itGFP-47Q, and
  the atg11-deletion row omits the Cct2 construct shown in an experiment. No exact
  panel-stock mapping or reporter orientation is silently invented.
- All26 wild-type and24 atg1-deletion peptide rows in Dataset EV1 were inspected,
  with twelve stored fields per row. The wild-type TVLGGGCAEMVMSK peptide localizes
  to S412; the deletion counterpart shown atT400 is a different localization. The
  S470-containing wild-type peptide is assignedS10, but the corresponding deletion
  peptide has ambiguousS/T/Y localization. This does not demonstrate complete absence
  of S470 phosphorylation. PSM counts and XCorr are not occupancy, independent biological
  replication or site-localization probabilities; raw spectra were not reanalyzed.
- The spreadsheet artifact runtime was unavailable. The two original XLSX ZIP/XML
  structures were read without edits or recalculation. Cell coordinates, types, styles,
  stored values and formulas were retained in derived extraction records, and no spreadsheet
  render or workbook authoring is claimed. Native encoding anomalies were preserved.
- Atg1-3xFLAG was affinity-purified from yeast, while GST-Cct2 was recombinant. The
  wild-type/kinase-deadD211A comparison supports Atg1-dependent phosphorylation but
  does not establish a single-component enzyme preparation. Native P39076 has S412
  and S470, whereas position142 is N, so the SynopsisS142 wording conflicts with the
  reference and Results. Site mutants and the peptide table are distinct evidence;
  no exhaustive phosphosite inventory is asserted.
- Atg11 full-length cellular association and direct binding of its R4 residues860-1178
  fragment are distinct assays; R4 contains CC4 and is not a minimal isolated domain.
  Cct2D473A/I487E weaken Atg11 binding and cellular Atg8 association while retaining
  recombinant Atg8 binding. Atg11 deletion does not prove aggrephagy specificity because
  ordinary Ape1 handling is also affected.
- Recombinant Cct2-Atg8 pulldowns establish physical interaction, not directional
  regulation. The graph arrows for RO0002436 use diagram orientation only because
  the predicate is symmetric. Atg1-prephosphorylation enhances binding and the2A mutant
  retains some direct binding; no Kd, complete fold-integrity proof or exclusive mediation
  claim is made. Atg8 reference sequence, processed/lipidated forms and recombinant
  His-tagged preparation are kept distinct, without adding an unassayed lipidation
  edge.
- Ape1-P22L maturation and vacuolar localization do not alone establish complete cargo
  destruction. GFP-polyQ cleavage provides a separate turnover proxy. FRAP shows low
  recovery within the measured interval, not a universal phase definition. The copper-inducible
  polyQ assay used0.1mM CuSO4 for12h fromOD6000.6 under nutrient-rich conditions.
  Routine30C growth and temperature-sensitive TRiC comparisons are not universal conditions
  for the trait.
- 'Figure EV2 panel lettering is inconsistent with some prose: the inspected display
  places the AIM-mutant comparison inH and ATG2/ATG14 deletion comparisons inI/J.
  Figure5D caption wording differs from the displayed Ape1 cargo groups. Contradictory
  protein-concentration units in Methods are not silently corrected or used for quantitative
  affinity inference. Mammalian residue, cell-line and reagent wording inconsistencies
  are outside the represented yeast mechanism.'
- One cited canonical example describes the engineered CT31 laboratory phenotype under
  the reported copper induction. Table EV1 identifies its BY4741 background and polyQ/Cct2
  constructs; EV2E-F provides the reporter-cleavage comparison. Native taxonomy4932
  verifies active S. cerevisiae identity, not the assay stock. This qualitative laboratory
  example does not resolve the open natural-isolate gap. The tag-order discrepancy
  and proxy limits remain explicit.
- Four reviewed S288c references provide accession, version, taxon559292, proteomeUP000002311
  and native sequence identity; they do not authenticate engineered BY4741 stock sequences.
  Native InterPro supplies family-level identities for Cct2, Atg11 and Atg8. The inspected
  Atg1-like family also includes Ran1/Pat1 and is not used as exact Atg1 identity;
  the node remains reviewed label-only. No exhaustive narrower-family absence claim
  is made.
- Three older/newer boundary studies were inspected through fresh DOI-matched scientific
  abstracts, not their full text or original figures. Dialynaki2026 distinguishes
  Cue5-dependent heat-stress aggregate clearance from autophagy-independent Cct2/polyQ
  vacuolar turnover; Lu2014 yeast Cue5/Rsp5 findings do not transfer human Tollip
  rescue to yeast; Folger2023 distinguishes IBophagy. Publisher snippets and discovered2022
  literature are discovery leads, not selected native full-text evidence.
- 'Seventeen native objects comprise five Chen2024 article/supplement representations,
  four UniProt entries, four InterPro entries, one reused active species-taxonomy
  object and three abstract metadata responses. Duplicate representations are not
  independent studies. Thirteen short excerpt occurrences are verified. Actual library
  publication counts are{''pending'': 16, ''shared'': 1}; pending objects are durable
  locally but are not reported shared. Original rights and licenses are retained,
  including articleCC BY4.0/dataCC0 qualifications and unknown registry/abstract rights.'
- Retained CBORG Tavily, Valency and Context7 budget failures are not successful current
  searches. Bounded web/notice searches identified no notice in the returned results,
  without claiming exhaustive correction/retraction clearance. No paid research, independent
  scientific sign-off, PR or merge is implied.
tags:
- microbiology
- yeast
- aggrephagy
- Cct2
- primary-evidence
```
