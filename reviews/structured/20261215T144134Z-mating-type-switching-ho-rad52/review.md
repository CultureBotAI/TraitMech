# Mating-type switching: conditional MAT repair and qualified Rad52

- Review: 20261215T144134Z-mating-type-switching-ho-rad52
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T08:02:45Z
- Finished UTC: 2026-12-15T14:41:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the conditional yeast MAT-repair mechanism, qualified Rad52 reference and independently supported natural-lineage example while preserving irreversible fungal routes.

## Scope And Provenance

Whole record, six nodes and five edges, one qualified protein reference, one natural-lineage example, all three root excerpts, discussions, history and affected products.

Selection: One complete microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 480fbdba5dc9199bff71bfa5464aa58e38502f23.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000611 | data/traits/physiology/mating_type_switching.yaml | maintained | mating-type switching |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000611 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000611 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000611 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000611 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000611 | Twenty native captures with nineteen unique content hashes, exact local library receipts and nine bounded excerpts verified. The two HO query requests returned identical bytes. |
| candidate-science | passed | True | traitmech:000611 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000611 | One qualified reviewed S288c Rad52 reference passed the live audit with explicit historical construct limits. |
| Bounded live abstract comparison | passed | True | traitmech:000611 | Actual abstract-only verdicts: {'NOT_IN_ABSTRACT': 4, 'VERIFIED': 5}. All nine excerpts independently match the retained native source representation. |

## Scientific And Domain Assessments

### Reversible and irreversible changes of mating identity

identity: supported. Targets: traitmech:000611.

The unchanged broad definition includes bidirectional yeast repair routes and unidirectional fungal MAT loss. The terminology review is authority for scope, not a primary experiment. Cellular identity, colony self-fertility, nuclear state and ploidy remain distinct. The new Saccharomyces graph does not subsume the existing Schizosaccharomyces or filamentous-fungal evidence.

### Functional HO and recipient cleavage; nodes 0–1 / edge 0

graph: supported. Targets: traitmech:000611.

White and Haber induce GAL-HO in BWG1-7a-derived R166. Cleavage fragments precede repaired MAT products, supporting the initiating activity at the conditional-construct resolution. Current P09932 exactly matches the inactive S288c allele in Meiron et al.; it is excluded as a functional instance. Meiron uses mating reporters and chimeric constructs, not purified cleavage, and its residue-direction and construct-label discrepancies remain explicit. No active assay construct has an accepted exact UniProt instance.

### Physical tail and inferred donor-directed use; node 2 / edges 1–2

graph: supported. Targets: traitmech:000611.

Original White figures and strand-specific neutral/alkaline probes support distal 5-prime loss and retention of a 3-prime tail. Distal switched PCR junctions precede proximal junctions. These observations support an inferred substrate-to-repair link; they do not directly image a D-loop, isolate the processing nuclease or uniquely establish final resolution chemistry. The three PCR amplifications are technical repetitions, and absent predicted longer products retain the source-specific detection limits.

### Productive MAT repair dependency; nodes 3–4 / edge 3

graph: supported. Targets: traitmech:000611.

In the BWG1-7a-derived rad52::LEU2 strain, cleavage and resection persist while switched junctions and completed MAT products are not detected. This places the supported dependency downstream of initiation, without distinguishing strand invasion from synthesis initiation or asserting isolated sufficiency. Houston provides an independent HO-positive spore-pedigree perturbation in an explicitly S288c-derived lineage. Twenty RAD52 clones grow normally and twenty mutant clones show a pedigree of death; the table dashes mean donor preference was not determined, not zero switching.

### Whole Rad52 family and qualified current reference

grounding: supported. Targets: traitmech:000611.

Native InterPro IPR004585 is the named whole Rad52 family, distinct from broader Rad52/Rad59 groups and embedded domain interpretations. Current reviewed P06778 is RAD52/YML032C in S288c, 471 residues, entry 212/sequence 2 and UP000002311. Houston establishes the relevant strain lineage, supporting a qualified gene-product reference rather than exact historical-stock identity. Alternative starts and erroneous extended historical translations remain explicit. The live audit checks current metadata; it does not supply primary causal evidence.

### Phenotype realization and independent natural-lineage support; node 5 / edge 4

evidence: supported. Targets: traitmech:000611.

White reports switched MAT products with 19 switches among 38 tested cells after the conditional induction, whereas donor-deleted cells fail to switch. The confers edge is restricted to replacement with alternative mating information. Separately, native PNAS Dataset S1 identifies natural soil isolate ANE and reports both MAT forms in 12 of 12 single-spore-derived colonies and sporulation in 11 of 11 derivatives. This supports a natural-lineage example, not live-cell tracking or authentication of ANE HO. Assembly consensus, colony PCR and isolate ploidy are different measurements. The bounded deletion table does not report artificial HO deletion for ANE.

### Distinct pathways, source conflicts and access boundaries

evidence: supported. Targets: traitmech:000611.

Yamada primary-abstract metadata reverifies the retained excerpt, but incomplete full text prevents new detailed edges. Yun repeat names differ between Results/Figure 3 and Discussion/Methods; stable combined-MAT T10 is self-sterile, and Cs27-derived integrants can yield barren structures. Bulk DNA/cDNA does not establish a single-nucleus genotype or a recombinase. Houston fluorescent-locus proximity and CFP expression are distinct readouts from its Rad52 pedigree test; construct assignments, promoter names and temperatures conflict in the source. These limits are preserved without transferring speculative binding models.

### Native objects, bounded reading and guarded record mutation

provenance: supported. Targets: traitmech:000611.

Twenty native captures represent nineteen unique content hashes, six primary publications, one terminology review and registry/discovery data. Nineteen capture records were newly registered and species taxonomy was reused; two HO query requests returned identical content. Nine exact excerpts include three reverified root items. White original pages, Houston original tables, selected PNAS originals and the stated native text were assessed. Actual library states by source record {'pending': 20}, separate live abstract verdicts, guarded curation/history, maintained regeneration and exact-source QC are retained. Failed retrievals and challenge pages are not complete articles. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.2525679123; https://doi.org/10.1073/pnas.2525679123 | supports | Native identity/license; both abstracts, complete unsectioned Introduction, Results s2, complete Discussion s8, Methods s10/s11/s12/s13/s16 and embedded Figure1 caption. No original figure pixels, SI Appendix, datasets, other Results or remaining Methods inspected in this first canary. |
| source-2 | doi:10.1371/journal.pgen.1006981; https://doi.org/10.1371/journal.pgen.1006981 | supports | Native identity/license and both abstracts; all Results sec003-sec011 with embedded figure captions and Tables1/2; Discussion sec013-sec015 and Conclusions sec017; Methods sec019-sec023. Introduction, evolutionary Discussion sec016, current original figure pixels and supplementary files were not read in this acquisition. Existing record reports prior Figures3/4 inspection, which is historical and not a new pixel check. |
| source-3 | doi:10.5598/imafungus.2015.06.01.13; https://doi.org/10.5598/imafungus.2015.06.01.13 | context_only | Native article identity and license; entire section s3 MATING TYPE SWITCHING including bidirectional and unidirectional subsections. Other mechanism categories and original Figure1 pixels were not inspected. |
| source-4 | source:pmc:PMC12799175:PMC12799175.1.json; https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/PMC12799175.1.json | context_only | Complete native PMC JSON identity, version, manuscript/retraction flags, license code and object URLs/MD5s. Flags describe this retrieved snapshot, not an exhaustive independent notice search. |
| source-5 | source:pmc:PMC12799175:pnas.2525679123fig01.jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123fig01.jpg | supports | Entire original Figure1 JPG visually inspected, panelsA-D, against the article caption and Methods. PanelA is a schematic; panelsB-D summarize the represented assays and cassette associations. |
| source-6 | source:pmc:PMC12799175:pnas.2525679123.sapp.pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123.sapp.pdf | supports | Extracted PDF text pages2-6,9,11,13,24,25; original rendered page10 FigureS2 and page12 FigureS3 visually inspected. Other figure pixels and remaining supplement text were not read. No raw-gel image analysis was performed. |
| source-7 | source:pmc:PMC12799175:pnas.2525679123.sd01.csv; https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123.sd01.csv | supports | Entire header and selected wild-positive rows; complete ANE, CHS_3a, CPI_1c and AMH_1a rows inspected. All117 rows parsed for membership, but not all scientific rows manually assessed. ANE fields checked explicitly against the assay description. |
| source-8 | source:pmc:PMC12799175:pnas.2525679123.sd02.csv; https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123.sd02.csv | supports | Entire header and all44 rows read; artificial-deletion marker table, not a complementation-results table. ANE absence checked exactly within this table, not extrapolated to unassayed molecular features. |
| source-9 | source:uniprot:saccharomyces-cerevisiae-ho-query:json; https://rest.uniprot.org/uniprotkb/search | context_only | Complete single returned native UniProt entry: identity, strain, sequence, versions, references, features and cross-references. Exact complete-sequence comparison with the two selected GenBank translations. |
| source-10 | source:uniprot:saccharomyces-ho-locus-sequence-query:json; https://rest.uniprot.org/uniprotkb/search | context_only | Complete broader native query response and exact equality to the first query; one returned P09932 entry. This bounded search does not establish absence of other functional proteins. |
| source-11 | source:ncbi:ho-reference-alleles:gb-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Both native nucleotide records, source/CDS annotations and complete CDS translations; exact residue-by-residue comparison with P09932. Strain is unspecified for M14678.1 and S288C heterothallic for X90957.1. |
| source-12 | doi:10.1007/bf00326435; https://doi.org/10.1007/bf00326435 | supports | Complete extracted article text, pages1-7; original rendered page3 (Figures1-3 and Table2) and page5 (Figures5-6 and Table4). Other page pixels were not inspected; no quantitative image reanalysis. |
| source-13 | doi:10.1002/j.1460-2075.1990.tb08158.x; https://doi.org/10.1002/j.1460-2075.1990.tb08158.x | supports | Complete extracted article text pages1-11 including Methods, captions and references; original rendered pages3-6 visually inspected (Figures3-7 and surrounding text). Figures1/2 captions were read but their original pixels were not inspected. No raw-data or densitometric reanalysis. OCR confuses alpha with a and RAD52 with radS2; retained excerpts require exact source and symbol checks. |
| source-14 | source:interpro:IPR004585:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004585/ | context_only | Entire native JSON including accession, type, label, hierarchy, member database, description and cited reference. Used for family identity only; no human-protein mechanistic claim transferred to yeast. |
| source-15 | source:uniprot:saccharomyces-rad52-query:json; https://rest.uniprot.org/uniprotkb/search | context_only | Complete returned identity, gene/locus, sequence, versions, cross-references, source-reference list, features and comments including alternative initiation and sequence cautions. Primary conditional MAT-repair evidence was independently read in White/Haber1990. No sequence of the historical BWG1-7a stock was obtained. The independently inspected Houston/Broach2006 article and original tables establish a RAD52 perturbation in an explicitly S288c-derived S150-2B lineage. |
| source-16 | doi:10.1371/journal.pgen.0020098; https://doi.org/10.1371/journal.pgen.0020098 | supports | Current native identity, scientific abstract, Results s2a/s2c and selected s2d text, complete Discussion s3 and Methods s4 were read; both original tables were inspected. Main figure captions were read where embedded in these sections, but original main figure pixels, all s2b text and raw imaging data were not newly assessed. No natural-isolate provenance is supplied by the laboratory lineage. |
| source-17 | source:plos:10.1371/journal.pgen.0020098.t001:png; https://journals.plos.org/plosgenetics/article/figure/image | supports | Complete original table image, including headers, all rows and columns, footnotes and DOI; interpreted with the separately acquired native article. |
| source-18 | source:plos:10.1371/journal.pgen.0020098.t002:png; https://journals.plos.org/plosgenetics/article/figure/image | supports | Complete original table image, including headers, all rows and columns, footnotes and DOI; interpreted with the separately acquired native article. |
| source-19 | doi:10.1534/genetics.107.076315; https://doi.org/10.1534/genetics.107.076315 | supports | Complete native identity and primary abstract. Supports reverification of the existing sentence; no claim to complete original full text or figure inspection. |
| source-20 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete native JSON read: species identity, active flag, lineage, alternate names, strain list and statistics. No phenotype or stock authentication is inferred from name membership. |

## Limits And Additional Notes

- White and Haber 1990 use a galactose-induced HO construct in BWG1-7a-derived laboratory cells. Neutral/alkaline gels, strand-specific probes and PCR junctions support the represented physical intermediates. The graph does not claim natural kinetics, a universal minimum tail length, an identified processing nuclease or complete observation of every reaction. The precursor-to-repair edge retains the authors invasion/extension inference. Three repeated PCR amplifications are not three biological replicates.
- The rad52::LEU2 strain retains donor cassettes and still cleaves/resects MAT, but lacks productive switched junctions and the completed product. This supports a post-cleavage repair dependency. White 1990 does not distinguish initial strand invasion from initiation of synthesis as the exact Rad52-dependent step, demonstrate purified catalysis or establish every subsequent D-loop/Holliday-junction/resolution intermediate. The donor-deleted experiment is a separate perturbation, with some controls reported as unpublished or not shown.
- Houston and Broach 2006 identify all study strains as S288c-derived S150-2B descendants. Original Table 1 reports 20 normal RAD52 spore clones and 20 rad52-deletion pedigree-of-death clones; its dashes explicitly mean donor preference was not measured. Table 2 identifies the Y3446 heterozygote. This is a genetic viability/pedigree readout, not direct Rad52 imaging, a complementation test or an exact switching fraction. The live-locus/CFP experiments use other defined constructs and have different readouts. The source reverses LacO/TetO assignments in one passage, uses GAL10 versus GAL1 labels and gives 35 °C versus 37 °C; none is silently repaired.
- P06778 is the reviewed current S288c (taxon 559292) RAD52/YML032C reference, 471 residues, entry 212/sequence 2 in UP000002311. Its strain lineage is supported by the 2006 experiment; it is not the sequence-authenticated historical BWG1-7a allele or every laboratory stock. Native alternative starts at Met5/Met7 and extended-N-terminus sequence cautions remain explicit. The switching experiments do not establish a unique initiation isoform. InterPro IPR004585 supplies whole-family identity, not primary yeast mechanism evidence from its human-oriented descriptive text.
- Current HO entry P09932 exactly matches the inactive S288c translation CAA62447.1. Four positions distinguish it from AAA34683.1. Meiron 1995 reports native-clone failure and restoration by a C-terminal chimera, with mating and reporter readouts kept separate from purified cleavage or direct binding. Its abstract reverses the residue-change direction compared with Table 2/Results; construct labels and proxy assays retain their limits. P09932 is excluded as a functional HO example. The active GAL-HO/pHS2 construct sequences remain incompletely authenticated; no alternate protein is substituted merely to fill coverage.
- ANE is a wild soil isolate from beneath Quercus velutina in Pennsylvania. Dataset S1 reports both MAT forms in 12/12 genotyped single-spore-derived colonies and sporulation in 11/11 tested derivatives. This supports a natural-lineage example by colony PCR and sporulation, not live-cell switching, a direct HO-allele assay or the specific laboratory mechanism in that strain. The haploid-consensus assembly and diploid-isolate calls are different measurements. The misleading CHS_3a/CPI_1c initial calls and the AMH_1a stock/contamination case are excluded as substitute examples.
- The 2026 screen comprises 93 observed strains and a 23-strain complementation subset, distinct from genome-wide predictions. Original Figure 1 and SI Figures S2/S3, selected supplement text and the original strain/deletion datasets were assessed. Figure S3 uses genotype symbols rather than raw PCR gels; AKR1a and ASN8c have one transformant. SI arithmetic/class-label inconsistencies remain recorded. Causal ordering of heterozygosity/polyploidy and the complete pHS2 sequence are not established. Other figures, datasets and raw genomic data were not comprehensively reanalyzed.
- The 2015 terminology review preserves reversible and irreversible scope. Yun 2017 provides a distinct filamentous-fungal MAT-loss route, with DR2 versus DR1 labels and bulk-nuclear/sterility limits retained; prior original Figures 3/4 inspection remains historical. Yamada 2007 is currently reacquired as a native primary abstract, not complete full text. Partial web access, failed native full text, an empty cloud listing and a challenge-page access result remain distinct. No source access failure is treated as publication absence or retraction.
- Twenty selected native captures comprise nineteen newly acquired captures and one reused registered species object. They represent nineteen unique content hashes: the two distinct HO query requests returned identical bytes. Eighteen unique objects were newly acquired and one was reused. They cover six primary publications, one terminology review and database/identity material. The species object preserves its 2026-12-13 retrieval time; it does not authenticate ANE or its phenotype. Source canaries retain exact reading boundaries. Current White PDF page 1 was additionally checked for the retained excerpts after the earlier pages 3–6 figure assessment. Nine exact excerpts and live abstract/protein verdicts remain separate. Receipts distinguish shared records from durable pending imports. Bounded notice searches and retained CBORG budget failures are not exhaustive surveillance or independent sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T144134Z-mating-type-switching-ho-rad52
kind: record
repository: culturebotai/TraitMech
title: 'Mating-type switching: conditional MAT repair and qualified Rad52'
started_at: '2026-12-15T08:02:45Z'
finished_at: '2026-12-15T14:41:34Z'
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
summary: Assess the conditional yeast MAT-repair mechanism, qualified Rad52 reference
  and independently supported natural-lineage example while preserving irreversible
  fungal routes.
source:
  git_revision: 480fbdba5dc9199bff71bfa5464aa58e38502f23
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
    sha256: 83299f561e4010299b39fa96acf17f16c3cff7588a41b24478e143667a2894e2
    role: context
  - path: app/dashboard/priority.json
    sha256: 56ac8d736949e01bab1c750c878f09d0a94f4b80617f4e8442762db41ba64a1d
    role: context
  - path: app/discussions/data.js
    sha256: a98a02a0783cfc2fa02cf266d79358dae3705097904956ee0d3ac4cf2a642417
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/mating_type_switching.yaml
    sha256: a03cf6e05c0ce9144e25510925d21ff4a2e64ecda196983383bb9af36949e2d8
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/mating_type_switching/2026-12-15T133931Z-codex-7d4a6e.yaml
    sha256: 822050ec7229286394157ded01f2374e0e169bb7b670a484911b3dd7713a2e05
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: cc74cb98e452365a9f33dcc05867a6173d0473aac8d0cbce4234ff826928eefa
    role: context
  - path: pages/category/physiology.html
    sha256: b5536b5500d840b5685557151e4c87ff4cd4bd3e273baf7cfbf39231efd7467b
    role: context
  - path: pages/data/traits.json
    sha256: a0744bb84a9652ac68477dddc151c9d2eaa724e885f81a6e1e2a5925e5ab1bb8
    role: context
  - path: pages/traits/physiology/mating_type_switching.html
    sha256: 887d7f8b8d31b63e04f56d86d1b177e2a0aab0c676bef734a914cb6f159f48bd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b0cb3e301997ffe4e258f06b890ccedc47c0394db3efeddddd353c9963cc43af
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2a7c82ca50c5e19eeec8e758ea7f0c454d5311e0dcbfbbd4d3e846599c04075d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e72c04a621ce5bbbb34b32b99076e2378729c25093f5073ce5e00e2204afb38d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f40b54f966b459e082462484caebb30a53cbb20e2450ade5fe00754a0aec1549
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 0617f254eb9309ae54f2951d349023b4c6d1c16c3cc777604331c3afeab2980a
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 66a6af3eeb8d834a3868dafb639fa002dc4ef77ded21a20c31e8046b7773ab01
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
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
- target_id: traitmech:000611
  path: data/traits/physiology/mating_type_switching.yaml
  label: mating-type switching
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, six nodes and five edges, one qualified protein reference,
    one natural-lineage example, all three root excerpts, discussions, history and
    affected products.
  selection: One complete microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000611
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected originals and unperformed reanalysis
    reason: Current Yamada access supports its primary abstract with only partial
      full-text web reading. Houston main figure pixels, all its Results text, raw
      imaging, comprehensive PNAS supplement pixels and new Yun figure rereading are
      outside the stated current reading boundary.
  - target: Unestablished molecular and native scope
    reason: No active HO accession is accepted, no unique Rad52 isoform or historical-stock
      sequence is authenticated, and no direct D-loop, purified Rad52 chemistry, universal
      timing or universal fungal route is claimed.
  - target: Independent sign-off and exhaustive notice surveillance
    reason: Author self-review; bounded official notice searches and retained CBORG
      budget failures do not establish exhaustive or independent clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000611
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000611
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000611
  command: uv run --offline python .temp/causal-20261210/inspect_matswitch_final.py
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
  - traitmech:000611
  command: uv run --offline python .temp/causal-20261210/verify_matswitch_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty native captures with nineteen unique content hashes, exact local
    library receipts and nine bounded excerpts verified. The two HO query requests
    returned identical bytes.
  target_ids:
  - traitmech:000611
  command: uv run --offline python .temp/causal-20261210/verify_matswitch_sources.py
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
  - traitmech:000611
  command: uv run --offline python .temp/causal-20261210/check_matswitch_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One qualified reviewed S288c Rad52 reference passed the live audit with
    explicit historical construct limits.
  target_ids:
  - traitmech:000611
  command: uv run --offline python .temp/causal-20261210/run_matswitch_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Bounded live abstract comparison
  status: passed
  required: true
  summary: 'Actual abstract-only verdicts: {''NOT_IN_ABSTRACT'': 4, ''VERIFIED'':
    5}. All nine excerpts independently match the retained native source representation.'
  target_ids:
  - traitmech:000611
  command: just verify-snippets --record .temp/causal-20261210/matswitch-record-draft.yaml
    --out .temp/causal-20261210/matswitch-live-snippets.tsv --delay 3
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.2525679123
  locator: https://doi.org/10.1073/pnas.2525679123
  accessed_at: '2026-12-15T13:37:10.499798Z'
  support: supports
  summary: Native identity/license; both abstracts, complete unsectioned Introduction,
    Results s2, complete Discussion s8, Methods s10/s11/s12/s13/s16 and embedded Figure1
    caption. No original figure pixels, SI Appendix, datasets, other Results or remaining
    Methods inspected in this first canary.
  snapshot_sha256: 10cf41edab5ac1a416b9a00bae08dee3e2c06e540ad1acbcbc1e4514cd52a88b
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006981
  locator: https://doi.org/10.1371/journal.pgen.1006981
  accessed_at: '2026-12-15T13:37:10.504238Z'
  support: supports
  summary: Native identity/license and both abstracts; all Results sec003-sec011 with
    embedded figure captions and Tables1/2; Discussion sec013-sec015 and Conclusions
    sec017; Methods sec019-sec023. Introduction, evolutionary Discussion sec016, current
    original figure pixels and supplementary files were not read in this acquisition.
    Existing record reports prior Figures3/4 inspection, which is historical and not
    a new pixel check.
  snapshot_sha256: abbcbfdc689d25c052c6e0c8d0628c99ad51a75f366ef65775a500ef3d17cab6
- evidence_id: source-3
  kind: authority
  reference: doi:10.5598/imafungus.2015.06.01.13
  locator: https://doi.org/10.5598/imafungus.2015.06.01.13
  accessed_at: '2026-12-15T13:37:10.506954Z'
  support: context_only
  summary: Native article identity and license; entire section s3 MATING TYPE SWITCHING
    including bidirectional and unidirectional subsections. Other mechanism categories
    and original Figure1 pixels were not inspected.
  snapshot_sha256: d5fe6f50195584a1f15ab1c7344f58bcd149eaf5ce7aabb5c88118fdf6d13f8f
- evidence_id: source-4
  kind: database
  reference: source:pmc:PMC12799175:PMC12799175.1.json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/PMC12799175.1.json
  accessed_at: '2026-12-15T13:37:10.508345Z'
  support: context_only
  summary: Complete native PMC JSON identity, version, manuscript/retraction flags,
    license code and object URLs/MD5s. Flags describe this retrieved snapshot, not
    an exhaustive independent notice search.
  snapshot_sha256: 6d465d930686105cb7217229964e9d5b2ef82e069f7fe0eb2aaa0a81fc6ea162
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC12799175:pnas.2525679123fig01.jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123fig01.jpg
  accessed_at: '2026-12-15T13:37:10.517861Z'
  support: supports
  summary: Entire original Figure1 JPG visually inspected, panelsA-D, against the
    article caption and Methods. PanelA is a schematic; panelsB-D summarize the represented
    assays and cassette associations.
  snapshot_sha256: 8213daa94033be3f1bb5f8edbc14a34bda419cd12f2c5a6c662f61855df2c8cc
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC12799175:pnas.2525679123.sapp.pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123.sapp.pdf
  accessed_at: '2026-12-15T13:37:10.523746Z'
  support: supports
  summary: Extracted PDF text pages2-6,9,11,13,24,25; original rendered page10 FigureS2
    and page12 FigureS3 visually inspected. Other figure pixels and remaining supplement
    text were not read. No raw-gel image analysis was performed.
  snapshot_sha256: 778fcc8622a9a0d96bd282f9f23eb0779c00dcf9762ae55c1907d437f1a55aec
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC12799175:pnas.2525679123.sd01.csv
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123.sd01.csv
  accessed_at: '2026-12-15T13:37:10.525829Z'
  support: supports
  summary: Entire header and selected wild-positive rows; complete ANE, CHS_3a, CPI_1c
    and AMH_1a rows inspected. All117 rows parsed for membership, but not all scientific
    rows manually assessed. ANE fields checked explicitly against the assay description.
  snapshot_sha256: 2705735d5099870a8fcba74a8df9ee5377fa266ea4a3f2d2b40cc5514518f3ec
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC12799175:pnas.2525679123.sd02.csv
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12799175.1/pnas.2525679123.sd02.csv
  accessed_at: '2026-12-15T13:37:10.527428Z'
  support: supports
  summary: Entire header and all44 rows read; artificial-deletion marker table, not
    a complementation-results table. ANE absence checked exactly within this table,
    not extrapolated to unassayed molecular features.
  snapshot_sha256: 7c3ea148b28a05b3516f208219633e943416aeae7eba1b86d8bcb937ae6c0fa4
- evidence_id: source-9
  kind: database
  reference: source:uniprot:saccharomyces-cerevisiae-ho-query:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T13:37:10.529136Z'
  support: context_only
  summary: 'Complete single returned native UniProt entry: identity, strain, sequence,
    versions, references, features and cross-references. Exact complete-sequence comparison
    with the two selected GenBank translations.'
  snapshot_sha256: 9211f38c892f603780decafc7ce61abf99609ceba5995203070bd75fb527741f
- evidence_id: source-10
  kind: database
  reference: source:uniprot:saccharomyces-ho-locus-sequence-query:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T13:37:10.530839Z'
  support: context_only
  summary: Complete broader native query response and exact equality to the first
    query; one returned P09932 entry. This bounded search does not establish absence
    of other functional proteins.
  snapshot_sha256: 9211f38c892f603780decafc7ce61abf99609ceba5995203070bd75fb527741f
- evidence_id: source-11
  kind: database
  reference: source:ncbi:ho-reference-alleles:gb-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T13:37:10.532570Z'
  support: context_only
  summary: Both native nucleotide records, source/CDS annotations and complete CDS
    translations; exact residue-by-residue comparison with P09932. Strain is unspecified
    for M14678.1 and S288C heterothallic for X90957.1.
  snapshot_sha256: 339054b780bf83f50f98f3c91fec5be6ae0a86322f04dbc1eae374e94dff61b7
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1007/bf00326435
  locator: https://doi.org/10.1007/bf00326435
  accessed_at: '2026-12-15T13:37:10.549261Z'
  support: supports
  summary: Complete extracted article text, pages1-7; original rendered page3 (Figures1-3
    and Table2) and page5 (Figures5-6 and Table4). Other page pixels were not inspected;
    no quantitative image reanalysis.
  snapshot_sha256: b460efed8482e93b83e8e1909bf5ad96d0296d464a5fc6a3218a78019c269faa
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1002/j.1460-2075.1990.tb08158.x
  locator: https://doi.org/10.1002/j.1460-2075.1990.tb08158.x
  accessed_at: '2026-12-15T13:37:10.616231Z'
  support: supports
  summary: Complete extracted article text pages1-11 including Methods, captions and
    references; original rendered pages3-6 visually inspected (Figures3-7 and surrounding
    text). Figures1/2 captions were read but their original pixels were not inspected.
    No raw-data or densitometric reanalysis. OCR confuses alpha with a and RAD52 with
    radS2; retained excerpts require exact source and symbol checks.
  snapshot_sha256: 409dc422bfadab26c1bd0de968cc04af002d5286504ff0207cd86f8165589f38
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR004585:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004585/
  accessed_at: '2026-12-15T13:37:10.617869Z'
  support: context_only
  summary: Entire native JSON including accession, type, label, hierarchy, member
    database, description and cited reference. Used for family identity only; no human-protein
    mechanistic claim transferred to yeast.
  snapshot_sha256: 7299c8c0c8f1d9670de8df82aa6fb9afd21d89cd24d357354bda5d3c95c9d6e1
- evidence_id: source-15
  kind: database
  reference: source:uniprot:saccharomyces-rad52-query:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T13:37:10.619534Z'
  support: context_only
  summary: Complete returned identity, gene/locus, sequence, versions, cross-references,
    source-reference list, features and comments including alternative initiation
    and sequence cautions. Primary conditional MAT-repair evidence was independently
    read in White/Haber1990. No sequence of the historical BWG1-7a stock was obtained.
    The independently inspected Houston/Broach2006 article and original tables establish
    a RAD52 perturbation in an explicitly S288c-derived S150-2B lineage.
  snapshot_sha256: 779ca6bb8bbd3d59687cc5cfba691a32a430432c80eb413a39379f5e1942e2e3
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1371/journal.pgen.0020098
  locator: https://doi.org/10.1371/journal.pgen.0020098
  accessed_at: '2026-12-15T13:37:10.621985Z'
  support: supports
  summary: Current native identity, scientific abstract, Results s2a/s2c and selected
    s2d text, complete Discussion s3 and Methods s4 were read; both original tables
    were inspected. Main figure captions were read where embedded in these sections,
    but original main figure pixels, all s2b text and raw imaging data were not newly
    assessed. No natural-isolate provenance is supplied by the laboratory lineage.
  snapshot_sha256: 1eb78a6747630fad1a3544f618ea5148a53700ed8d477535d09128d6bd1ff10f
- evidence_id: source-17
  kind: primary_source
  reference: source:plos:10.1371/journal.pgen.0020098.t001:png
  locator: https://journals.plos.org/plosgenetics/article/figure/image
  accessed_at: '2026-12-15T13:37:10.624800Z'
  support: supports
  summary: Complete original table image, including headers, all rows and columns,
    footnotes and DOI; interpreted with the separately acquired native article.
  snapshot_sha256: 6962598c204bdf704de032e85ab28ecf9ddae1083f88a3113dddc578443181de
- evidence_id: source-18
  kind: primary_source
  reference: source:plos:10.1371/journal.pgen.0020098.t002:png
  locator: https://journals.plos.org/plosgenetics/article/figure/image
  accessed_at: '2026-12-15T13:37:10.644300Z'
  support: supports
  summary: Complete original table image, including headers, all rows and columns,
    footnotes and DOI; interpreted with the separately acquired native article.
  snapshot_sha256: 29fb1b6889cc21d8814bca1b526cd008a178c81a26cbd6666f54591ee1220ab9
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1534/genetics.107.076315
  locator: https://doi.org/10.1534/genetics.107.076315
  accessed_at: '2026-12-15T13:37:10.645801Z'
  support: supports
  summary: Complete native identity and primary abstract. Supports reverification
    of the existing sentence; no claim to complete original full text or figure inspection.
  snapshot_sha256: 55fdf19268a15ac29e81e59e29cb088c8d245f1156444dd37cbc8f344a68127d
- evidence_id: source-20
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-15T13:37:10.647354Z'
  support: context_only
  summary: 'Complete native JSON read: species identity, active flag, lineage, alternate
    names, strain list and statistics. No phenotype or stock authentication is inferred
    from name membership.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: Reversible and irreversible changes of mating identity
  outcome: supported
  summary: The unchanged broad definition includes bidirectional yeast repair routes
    and unidirectional fungal MAT loss. The terminology review is authority for scope,
    not a primary experiment. Cellular identity, colony self-fertility, nuclear state
    and ploidy remain distinct. The new Saccharomyces graph does not subsume the existing
    Schizosaccharomyces or filamentous-fungal evidence.
  target_ids:
  - traitmech:000611
  evidence_ids:
  - source-3
  - source-19
  - source-2
- assessment_id: ho-initiation
  area: graph
  topic: Functional HO and recipient cleavage; nodes 0–1 / edge 0
  outcome: supported
  summary: White and Haber induce GAL-HO in BWG1-7a-derived R166. Cleavage fragments
    precede repaired MAT products, supporting the initiating activity at the conditional-construct
    resolution. Current P09932 exactly matches the inactive S288c allele in Meiron
    et al.; it is excluded as a functional instance. Meiron uses mating reporters
    and chimeric constructs, not purified cleavage, and its residue-direction and
    construct-label discrepancies remain explicit. No active assay construct has an
    accepted exact UniProt instance.
  target_ids:
  - traitmech:000611
  evidence_ids:
  - source-13
  - source-9
  - source-10
  - source-11
  - source-12
- assessment_id: recipient-processing
  area: graph
  topic: Physical tail and inferred donor-directed use; node 2 / edges 1–2
  outcome: supported
  summary: Original White figures and strand-specific neutral/alkaline probes support
    distal 5-prime loss and retention of a 3-prime tail. Distal switched PCR junctions
    precede proximal junctions. These observations support an inferred substrate-to-repair
    link; they do not directly image a D-loop, isolate the processing nuclease or
    uniquely establish final resolution chemistry. The three PCR amplifications are
    technical repetitions, and absent predicted longer products retain the source-specific
    detection limits.
  target_ids:
  - traitmech:000611
  evidence_ids:
  - source-13
- assessment_id: rad52-dependency
  area: graph
  topic: Productive MAT repair dependency; nodes 3–4 / edge 3
  outcome: supported
  summary: In the BWG1-7a-derived rad52::LEU2 strain, cleavage and resection persist
    while switched junctions and completed MAT products are not detected. This places
    the supported dependency downstream of initiation, without distinguishing strand
    invasion from synthesis initiation or asserting isolated sufficiency. Houston
    provides an independent HO-positive spore-pedigree perturbation in an explicitly
    S288c-derived lineage. Twenty RAD52 clones grow normally and twenty mutant clones
    show a pedigree of death; the table dashes mean donor preference was not determined,
    not zero switching.
  target_ids:
  - traitmech:000611
  evidence_ids:
  - source-13
  - source-16
  - source-17
  - source-18
- assessment_id: reference-identity
  area: grounding
  topic: Whole Rad52 family and qualified current reference
  outcome: supported
  summary: Native InterPro IPR004585 is the named whole Rad52 family, distinct from
    broader Rad52/Rad59 groups and embedded domain interpretations. Current reviewed
    P06778 is RAD52/YML032C in S288c, 471 residues, entry 212/sequence 2 and UP000002311.
    Houston establishes the relevant strain lineage, supporting a qualified gene-product
    reference rather than exact historical-stock identity. Alternative starts and
    erroneous extended historical translations remain explicit. The live audit checks
    current metadata; it does not supply primary causal evidence.
  target_ids:
  - traitmech:000611
  evidence_ids:
  - source-14
  - source-15
  - source-16
  - source-18
- assessment_id: phenotype-and-example
  area: evidence
  topic: Phenotype realization and independent natural-lineage support; node 5 / edge
    4
  outcome: supported
  summary: White reports switched MAT products with 19 switches among 38 tested cells
    after the conditional induction, whereas donor-deleted cells fail to switch. The
    confers edge is restricted to replacement with alternative mating information.
    Separately, native PNAS Dataset S1 identifies natural soil isolate ANE and reports
    both MAT forms in 12 of 12 single-spore-derived colonies and sporulation in 11
    of 11 derivatives. This supports a natural-lineage example, not live-cell tracking
    or authentication of ANE HO. Assembly consensus, colony PCR and isolate ploidy
    are different measurements. The bounded deletion table does not report artificial
    HO deletion for ANE.
  target_ids:
  - traitmech:000611
  evidence_ids:
  - source-13
  - source-1
  - source-5
  - source-6
  - source-7
  - source-8
  - source-20
- assessment_id: alternative-routes
  area: evidence
  topic: Distinct pathways, source conflicts and access boundaries
  outcome: supported
  summary: Yamada primary-abstract metadata reverifies the retained excerpt, but incomplete
    full text prevents new detailed edges. Yun repeat names differ between Results/Figure
    3 and Discussion/Methods; stable combined-MAT T10 is self-sterile, and Cs27-derived
    integrants can yield barren structures. Bulk DNA/cDNA does not establish a single-nucleus
    genotype or a recombinase. Houston fluorescent-locus proximity and CFP expression
    are distinct readouts from its Rad52 pedigree test; construct assignments, promoter
    names and temperatures conflict in the source. These limits are preserved without
    transferring speculative binding models.
  target_ids:
  - traitmech:000611
  evidence_ids:
  - source-19
  - source-2
  - source-16
  - source-17
  - source-18
- assessment_id: provenance
  area: provenance
  topic: Native objects, bounded reading and guarded record mutation
  outcome: supported
  summary: 'Twenty native captures represent nineteen unique content hashes, six primary
    publications, one terminology review and registry/discovery data. Nineteen capture
    records were newly registered and species taxonomy was reused; two HO query requests
    returned identical content. Nine exact excerpts include three reverified root
    items. White original pages, Houston original tables, selected PNAS originals
    and the stated native text were assessed. Actual library states by source record
    {''pending'': 20}, separate live abstract verdicts, guarded curation/history,
    maintained regeneration and exact-source QC are retained. Failed retrievals and
    challenge pages are not complete articles. This is author self-review.'
  target_ids:
  - traitmech:000611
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
  - source-19
  - source-20
findings: []
actions: []
links:
- research/mating_type_switching-causal-sources-2026-12-15.json
- research/mating_type_switching-causal-research-2026-12-15.md
- history/records/mating_type_switching/2026-12-15T133931Z-codex-7d4a6e.yaml
limitations:
- White and Haber 1990 use a galactose-induced HO construct in BWG1-7a-derived laboratory
  cells. Neutral/alkaline gels, strand-specific probes and PCR junctions support the
  represented physical intermediates. The graph does not claim natural kinetics, a
  universal minimum tail length, an identified processing nuclease or complete observation
  of every reaction. The precursor-to-repair edge retains the authors invasion/extension
  inference. Three repeated PCR amplifications are not three biological replicates.
- The rad52::LEU2 strain retains donor cassettes and still cleaves/resects MAT, but
  lacks productive switched junctions and the completed product. This supports a post-cleavage
  repair dependency. White 1990 does not distinguish initial strand invasion from
  initiation of synthesis as the exact Rad52-dependent step, demonstrate purified
  catalysis or establish every subsequent D-loop/Holliday-junction/resolution intermediate.
  The donor-deleted experiment is a separate perturbation, with some controls reported
  as unpublished or not shown.
- Houston and Broach 2006 identify all study strains as S288c-derived S150-2B descendants.
  Original Table 1 reports 20 normal RAD52 spore clones and 20 rad52-deletion pedigree-of-death
  clones; its dashes explicitly mean donor preference was not measured. Table 2 identifies
  the Y3446 heterozygote. This is a genetic viability/pedigree readout, not direct
  Rad52 imaging, a complementation test or an exact switching fraction. The live-locus/CFP
  experiments use other defined constructs and have different readouts. The source
  reverses LacO/TetO assignments in one passage, uses GAL10 versus GAL1 labels and
  gives 35 °C versus 37 °C; none is silently repaired.
- P06778 is the reviewed current S288c (taxon 559292) RAD52/YML032C reference, 471
  residues, entry 212/sequence 2 in UP000002311. Its strain lineage is supported by
  the 2006 experiment; it is not the sequence-authenticated historical BWG1-7a allele
  or every laboratory stock. Native alternative starts at Met5/Met7 and extended-N-terminus
  sequence cautions remain explicit. The switching experiments do not establish a
  unique initiation isoform. InterPro IPR004585 supplies whole-family identity, not
  primary yeast mechanism evidence from its human-oriented descriptive text.
- Current HO entry P09932 exactly matches the inactive S288c translation CAA62447.1.
  Four positions distinguish it from AAA34683.1. Meiron 1995 reports native-clone
  failure and restoration by a C-terminal chimera, with mating and reporter readouts
  kept separate from purified cleavage or direct binding. Its abstract reverses the
  residue-change direction compared with Table 2/Results; construct labels and proxy
  assays retain their limits. P09932 is excluded as a functional HO example. The active
  GAL-HO/pHS2 construct sequences remain incompletely authenticated; no alternate
  protein is substituted merely to fill coverage.
- ANE is a wild soil isolate from beneath Quercus velutina in Pennsylvania. Dataset
  S1 reports both MAT forms in 12/12 genotyped single-spore-derived colonies and sporulation
  in 11/11 tested derivatives. This supports a natural-lineage example by colony PCR
  and sporulation, not live-cell switching, a direct HO-allele assay or the specific
  laboratory mechanism in that strain. The haploid-consensus assembly and diploid-isolate
  calls are different measurements. The misleading CHS_3a/CPI_1c initial calls and
  the AMH_1a stock/contamination case are excluded as substitute examples.
- The 2026 screen comprises 93 observed strains and a 23-strain complementation subset,
  distinct from genome-wide predictions. Original Figure 1 and SI Figures S2/S3, selected
  supplement text and the original strain/deletion datasets were assessed. Figure
  S3 uses genotype symbols rather than raw PCR gels; AKR1a and ASN8c have one transformant.
  SI arithmetic/class-label inconsistencies remain recorded. Causal ordering of heterozygosity/polyploidy
  and the complete pHS2 sequence are not established. Other figures, datasets and
  raw genomic data were not comprehensively reanalyzed.
- The 2015 terminology review preserves reversible and irreversible scope. Yun 2017
  provides a distinct filamentous-fungal MAT-loss route, with DR2 versus DR1 labels
  and bulk-nuclear/sterility limits retained; prior original Figures 3/4 inspection
  remains historical. Yamada 2007 is currently reacquired as a native primary abstract,
  not complete full text. Partial web access, failed native full text, an empty cloud
  listing and a challenge-page access result remain distinct. No source access failure
  is treated as publication absence or retraction.
- 'Twenty selected native captures comprise nineteen newly acquired captures and one
  reused registered species object. They represent nineteen unique content hashes:
  the two distinct HO query requests returned identical bytes. Eighteen unique objects
  were newly acquired and one was reused. They cover six primary publications, one
  terminology review and database/identity material. The species object preserves
  its 2026-12-13 retrieval time; it does not authenticate ANE or its phenotype. Source
  canaries retain exact reading boundaries. Current White PDF page 1 was additionally
  checked for the retained excerpts after the earlier pages 3–6 figure assessment.
  Nine exact excerpts and live abstract/protein verdicts remain separate. Receipts
  distinguish shared records from durable pending imports. Bounded notice searches
  and retained CBORG budget failures are not exhaustive surveillance or independent
  sign-off.'
tags:
- microbiology
- mating-type-switching
- yeast-genetics
- primary-evidence
```
