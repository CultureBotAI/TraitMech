# Endocytosis: Sla2 lipid-binding contribution to yeast uptake

- Review: 20261214T074642Z-endocytosis-sla2-pip2-uptake
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T06:15:58Z
- Finished UTC: 2026-12-14T07:46:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative Sla2 branch while separating lipid binding, cortical localization, membrane bending, completed uptake and later vacuolar trafficking.

## Scope And Provenance

Whole record and every four-node/three-edge graph element, one protein reference, one qualified laboratory example, eight new and two retained excerpts, discussions, history and products assessed. Legacy historical inspection notes remain unchanged.

Selection: One whole microbial phenotype record; no graph sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7101cfc6c406fe864c40c7b71408d1c050889ea1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000636 | data/traits/physiology/endocytosis.yaml | maintained | endocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000636 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000636 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000636 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000636 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000636 | Eighteen native objects, actual publication receipts, eight new and two retained excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000636 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000636 | One reviewed S288c Sla2 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Broad microbial uptake phenotype and a representative process

identity: supported. Targets: traitmech:000636.

The unchanged definition requires membrane-bound internalization and does not universally require Sla2, clathrin, actin or subsequent degradation. The two older abstracts support uptake/trafficking with their own assay limits. GO:0072583 identifies the represented clathrin-dependent biological process, not an exact phenotype mapping. The 1995 end4/FM4-64 result constrains universal route claims.

### Sla2 supplies a lipid-binding activity; edge 0

graph: supported. Targets: traitmech:000636.

Native-MS experiments on purified fungal Sla2 ANTH domains support PIP2 binding with reference-protein corrections and buffer-dependent macroscopic constants. These are isolated domains and soluble diC8-PIP2, not full-length proteins on native membranes. The yeast reference belongs to IPR030224, but family membership does not prove the same activity in every homolog. Crystal fragments, mixed assemblies and growth assays do not substitute for this binding evidence.

### Lipid binding contributes within a cellular uptake process; edge 1

graph: supported. Targets: traitmech:000636.

Sun combines ANTH-fragment cortical localization and partial alpha-factor uptake with a lipid-binding-defective 4K-A localization/FM4-64 phenotype. Its radiotracer panel compares WT and the fragment, not 4K-A. Picco coupling mutants retain selected flat membranes despite actin assembly, under different constructs and conditions. Together the evidence supports a contribution within endocytosis, not lipid-binding sufficiency, equivalent constructs or a direct force law. RO:0002418 retains the intervening partner/machinery context.

### Internalization supports the broader phenotype; edge 2

graph: supported. Targets: traitmech:000636.

Acid-resistant alpha-factor uptake in the Sla2 fragment strain supports conditional cellular internalization, with partial efficiency. FM4-64 vacuolar delivery supplies a distinct later endpoint; open mutant invaginations are explicitly surface-connected. Fluorescence/scission proxies and selected CLEM geometry alone do not prove completed uptake. The older receptor paper separately distinguishes signaling, uptake and degradation.

### Qualified species-level ANTH reporter example

evidence: supported. Targets: traitmech:000636.

The complete native Table S1 distinguishes DDY3444 ANTH-GFP from DDY3471 with an additional bar1 marker, without assigning every stock to a figure. Figures 1B/E provide fragment dye delivery and radiotracer uptake at the stated conditions. Three experiments supply SD; patch counts are not independent cultures. Duplicate/incomplete genotype text remains unresolved. The example is not an exact radiotracer-stock assignment, natural isolate, authenticated S288c sequence or wild-type efficiency claim.

### Family, molecular function, process and reference sequence

grounding: supported. Targets: traitmech:000636.

P33338 entry 209/sequence 5 is reviewed S288c SLA2, 968 residues, taxon 559292/proteome UP000002311; the focused live audit passes. IPR030224 is a broad Sla2/HIP1/HIP1R family, separate from generic ANTH domains. Its listed epsin representative structure is not used as a Sla2 structure. GO:0005546 supplies lipid-binding function, and GO:0072583 supplies the process. Q12518 Ent1 is contextual evidence only because broad domain architecture is not an exact family identity. Experimental fragments and reference-domain boundaries are not collapsed.

### Structural and numerical evidence stays within measured endpoints

evidence: supported. Targets: traitmech:000636.

All selected Garcia-Alai supplemental pages and Picco supplementary PDF/CSV data were inspected. Native-MS oligomer populations, cooperative-binding fits, composite structural models and growth rescue are distinct from uptake. Picco 11/12 coupling-mutant sites each derive from one frozen sample; selected flat sites and a no-vesicle set do not establish universal absence. CSV time samples are not cells, WT data are reused, subset geometry and values above the prose distance range remain explicit. No independent raw-movie analysis or force-law validation is claimed.

### Original representations and exact-source validation

provenance: supported. Targets: traitmech:000636.

Eighteen native objects represent five primary studies and six registry responses; one taxonomy object is reused with fresh verification. Eight new excerpts and two retained abstract excerpts verify literally. Actual publication counts are {'pending': 16, 'shared': 2}; pending is not shared. Corrected CC0 InterPro metadata preserves the earlier incorrect import and unchanged original bytes. Failed index checksums/browser pages are not scientific full text. Guarded writing, both histories, maintained regeneration, target-scoped products and exact-source full QC pass. This is author self-review with PROPOSED status retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1091/mbc.e17-11-0688; https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/PMC5994895.1.xml?md5=c5c05df37aa13a202dc860a88f4d5c3c | supports | Complete native scientific Abstract, Introduction, five Results subsections, Discussion, seven main figure captions, both main sample-size tables and all Materials and Methods, including fourteen listed strain genotypes, were read. Original figure pixels/PDF, supplementary PDF/CSV files, raw movies, code execution and exact stock sequences were not inspected at this stage. |
| source-2 | doi:10.1091/mbc.e17-11-0688; https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/PMC5994895.1.pdf?md5=e200a75675ed833e639db26e05322c20 | supports | Original PDF pages1 and3–11 visually inspected: title/rights, all seven main figures, both sample-size tables and displayed Methods/strain genotypes. The full13-page PDF was rendered without diagnostics. Page2 and reference pages12–13 were not visually inspected; complete scientific text was read separately in native JATS. Supplementary files and raw data remain uninspected at this stage. |
| source-3 | source:endoph-picco2018supp:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/mbc-29-1346-s001.pdf?md5=8f0d328612c639ee6dd5928714fd3aa0 | supports | All five native PDF pages visually inspected and full extracted text read: cover, Figures S1/S2 and separate descriptions of numerical Files S3/S4. No raw trajectory, tomography or CSV reanalysis claimed at this stage. |
| source-4 | source:endoph-picco2018data2:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/mbc-29-1346-s002.csv?md5=1081f8a85e63416dee979b13acc7d072 | supports | Parsed all3355 CSV rows and five columns, reviewed every textual heading and all12 labeled trajectory blocks, and checked finite ranges and explicitly retained nonfinite entries. This is the published average-trajectory table, not raw cell tracks or a rerun of fitting/statistical inference. |
| source-5 | source:endoph-picco2018data3:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/mbc-29-1346-s003.csv?md5=7b95c88437e5d314e553871e3cc563a3 | supports | Read the complete native CSV and parsed all271 rows, two columns and nine labeled numerical blocks. Reviewed units, group sizes, finite ranges and the two membrane-distance entries exceeding600nm. These are published fitted-geometry measurements, not raw tomograms or an independent fitting/statistical reanalysis. |
| source-6 | doi:10.1038/s41467-017-02443-x; https://access.archive-ouverte.unige.ch/access/metadata/e79ef1bb-0859-498c-8642-dd79eeb83876/download | supports | All14 original PDF pages visually inspected, comprising the institutional cover and13 published article pages. Complete scientific Abstract, Introduction, Results, Discussion and Methods, all7 main figures, Table1, strain/construct text, data availability and license were read. Supplementary Figures/Tables, original spectra/diffraction data, PDB coordinates and exact stock sequences were not inspected at this stage. |
| source-7 | source:endoph-garcia2018supp:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC5780493.1/41467_2017_2443_MOESM1_ESM.pdf?md5=156719ad4d6bb53e861e9641f243a5b2 | supports | All eighteen native PDF pages visually inspected, including six supplementary figures, five supplementary tables, sequences and references. Published figures and captions assessed; no independent coordinate, raw-spectrum, SAXS or sequence-alignment reanalysis claimed. |
| source-8 | doi:10.1083/jcb.200611011; https://pmc-oa-opendata.s3.amazonaws.com/PMC2064142.1/PMC2064142.1.xml?md5=491a2c4d4c10a872e023e1aa359a30f2 | supports | Complete native scientific Abstract, Introduction, four Results subsections, Discussion, all nine main figure captions, Methods, supplementary-material descriptions and permissions read. Original PDF/figure pixels, supplementary strain table, movies and raw data were not inspected at this assessment stage. |
| source-9 | doi:10.1083/jcb.200611011; https://pmc-oa-opendata.s3.amazonaws.com/PMC2064142.1/PMC2064142.1.pdf?md5=31161d43d7b6f057acce3fc38148b104 | supports | Native PDF pages 1–9 and 11 visually inspected, covering title, all nine main figures and the principal Methods. All thirteen pages rendered without diagnostics. Page 10 and reference pages 12–13 were not visually inspected; complete scientific prose was read separately in JATS. No raw movies, spectra or supplementary strain table inspected at this stage. |
| source-10 | source:endoph-sun2007supp2:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC2064142.1/jcellbiol_jcb.200611011_2.html?md5=5f5230ff75a12bd11fe7a4a7e841da3c | supports | Entire native supplemental HTML source read, including all thirty strain identifiers DDY3444–DDY3473, continuation rows and marker footnote. HTML structure was inspected directly; no browser rendering, raw stock sequencing or independent genotype validation claimed. |
| source-11 | doi:10.1083/jcb.128.5.779; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7533169&amp;retmode=xml | supports | Current native PubMed identifiers, title and complete scientific abstract read; retained record snippet verified literally. Full text, original figures, methods and assay stocks were not reacquired here. Historical record notes keep their original inspection dates/scope; the current abstract is not a new full-paper review. |
| source-12 | doi:10.1128/mcb.14.11.7245-7255.1994; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7935439&amp;retmode=xml | supports | Current native PubMed identifiers, title and complete scientific abstract read; retained record snippet verified literally. Full text, original figures, methods and assay stocks were not reacquired here. Historical record notes keep their original inspection dates/scope; the current abstract is not a new full-paper review. |
| source-13 | source:uniprot:P33338-json; https://rest.uniprot.org/uniprotkb/P33338.json | context_only | Native identity, gene/alias fields, entry/sequence versions and complete sequence checksum; function comments, domain/region/mutagenesis features, reference title/identifier metadata, and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD links inspected. No claim that every comment, every residue annotation or linked publication was independently reviewed. |
| source-14 | source:uniprot:Q12518-json; https://rest.uniprot.org/uniprotkb/Q12518.json | context_only | Native identity, gene/alias fields, entry/sequence versions and complete sequence checksum; function comments, domain/region/mutagenesis features, reference title/identifier metadata, and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD links inspected. No claim that every comment, every residue annotation or linked publication was independently reviewed. |
| source-15 | source:interpro:IPR030224-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR030224/ | context_only | Complete native InterPro metadata response read, including type/name, description, member database, hierarchy, GO associations, literature metadata and representative-structure label. Linked protein members, structures and cited publications were not acquired through this response. |
| source-16 | source:ols:GO0005546-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0005546 | context_only | Complete native OLS term response read and compared with the pinned GO term, including active identity, definition, namespace, synonym scope, definition citations and hierarchy links. Linked endpoints and cited studies were not independently retrieved. |
| source-17 | source:ols:GO0072583-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0072583 | context_only | Complete native OLS term response read and compared with the pinned GO term, including active identity, definition, namespace, synonym scope, definition citations and hierarchy links. Linked endpoints and cited studies were not independently retrieved. |
| source-18 | source:uniprot-taxonomy:4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Previously fully inspected native response reused unchanged; current catalog identity, native hash, local-object/record/receipt hashes, publication status and required semantic identity fields reverified for endocytosis. No new remote acquisition or independently authenticated stock claimed. |

## Limits And Additional Notes

- This is one representative fungal route, not a complete or universal microbial endocytosis mechanism. Family identity, molecular function, uptake process and the broader organismal phenotype remain distinct. Lipid binding contributes within a process requiring other machinery; neither isolated-domain affinity nor growth rescue establishes vesicle formation. Definition text/source, hierarchy, identifier, PROPOSED status and prior history are unchanged.
- Sun 2007: complete scientific JATS text, all nine main captions and Methods read; original PDF pages 1–9 and 11 visually inspected, including all nine figures and principal Methods. Pages 10, 12–13 were not visually inspected. Sla2 residues 1–360 fused to GFP replace full-length protein. Figure 1B shows fragment FM4-64 delivery, 1C the 4K-A mutant, 1D WT dye delivery and 1E WT-versus-fragment radiotracer uptake; the earlier XML assessment locator is superseded by this verified panel map. Figure 1E is not a 4K-A radiotracer curve. The fragment perturbs patch lifetime and internalizes ligand at about half the WT rate. Unpublished expression comparisons were not inspected.
- Acid-resistant alpha-factor uptake uses YPD-grown cells at 25 C, 0.5% casamino acids and 1% BSA, with pH 1.1-resistant versus pH 6.0 total counts and three experiments supplying SD. Deep surface-connected mutant invaginations are not sealed vesicles; early FM4-64/cargo access, Pdr5 labeling, cortical protein dynamics, scission proxies and later dye delivery differ. PIP2 concentration changes partly cite prior work rather than new direct lipid quantitation. Uncoating, microdomain and phase-separation models remain qualified. The original PDF alpha-factor heading differs from the JATS Delta-factor rendering; the main Methods supplementary link points to a different manuscript.
- The complete native Sun Table S1 HTML lists 30 strains, including continuation rows. DDY3444 is ANTH-GFP; DDY3471 additionally has bar1::cgURA3. These are distinct from DDY3445 4K-A and DDY3472 ANTH-mCherry/Clc1-GFP. Exact figure-to-stock mapping is not supplied, so the canonical species example is qualified and no radiotracer stock is assigned. Duplicate genotypes, incomplete/double-escaped allele text and MATa/MATa text remain source issues. The supplementary index failed provider checksum and was not accepted as scientific source material. Figure S1 and movies were not acquired.
- Garcia-Alai 2018: all 14 institutional PDF pages, including the cover, and all 18 supplementary pages were visually inspected; scientific text, seven figures, the main table, six supplemental figures, five supplemental tables and construct sequences were read. The 2023 repository deposit date is not the 2018 publication date. Purified isolated domains and soluble diC8-PIP2 in ammonium-acetate buffers are not full-length proteins on native membranes. Native-MS reference corrections remove nonspecific lipid clustering; N=3 independent measurements does not mean three yeast cultures. Macroscopic binding constants and cooperativity depend on model/buffer conditions.
- The yeast ENTH2/PIP2 crystal and thermophilic Sla2 ANTH crystal are separate structures, not a whole-complex co-crystal. Composite geometry, human SAXS, DLS/secondary-structure changes, CID products and time-dependent ion abundances do not directly measure live force or endocytosis. MKY0764 fragment spot assays at 30/34/37 C establish growth under those conditions, not cargo uptake. S4 dialysis/replenishment supports reversible assembly; T104E retains lipid binding while lacking the measured large complex. Supplemental mass-direction/figure/table differences, residue labels, resolution wording, artificial construct residues and buffer-adduct lipid-count uncertainty remain explicit. Cross-species assembly is not in-vivo interchangeability. MOESM2 and coordinate files were not inspected.
- Picco 2018: complete scientific JATS text, seven main captions, two sample-size tables and Methods read; PDF pages 1, 3–11 visually inspected, not 2/12–13. All five supplemental PDF pages and both numerical CSV files were inspected. CLEM coupling-mutant sets contain 11/12 sites from one frozen sample per genotype, not independent cultures. Selected flat membranes do not exclude unstable curvature or other conditions. WT data are reused from earlier studies. Sac6 tracking distinguishes immobile, retracting and successful events; a selected CLEM set without vesicles is not universal absence. Time alignment and scission are proxies. Bbc1 phenotypes, fluorescence amounts, ribosome-exclusion geometry and centroids do not directly measure nucleation flux or force.
- Picco data2 has 3,355 CSV rows in 12 blocks and 1,641 time samples, not that many cells; initial retracting samples contain NaN and an old figure number differs from the final article. Data3 has 271 rows in nine blocks; the 47 Bbc1 distance measurements include values above 600 nm despite the main prose description. A curvature column in nm represents radius under its caption, and volume measurements are a selected less-than-135-nm subset. Duplicate values and subset selection are preserved. Neither CSV supplies independent raw movies or a validated force-law reconstruction.
- Reviewed P33338 is a 968-residue S288c SLA2/END4/MOP2/UFG1 reference, entry 209/sequence 5, taxon 559292/proteome UP000002311. UniProt domain-feature boundaries differ from the experimental 1–360 fragment. IPR030224 is a broad Sla2/HIP1/HIP1R family; membership does not prove identical lipid specificity or phenotype. Its listed representative 5OO7 belongs to an epsin-domain structure and is not used as a Sla2 structure. Q12518 Ent1 is contextual identity evidence only; its ENTH/UIM architecture does not provide a unique whole-protein family node. GO:0005546 is molecular function and GO:0072583 is a clathrin-dependent process, not an exact phenotype mapping. Species 4932 is distinct from reference strain 559292 and engineered stocks.
- The original private InterPro import carried an incorrect generic CC BY 4.0 label. The selected v2 metadata records the verified InterPro CC0 1.0 Universal license without altering original response bytes; the earlier record and correction remain retained. Official license: https://interpro-documentation.readthedocs.io/en/latest/license.html. Other source rights are preserved individually; public access alone does not imply a reuse grant.
- Vida 1995 and Schandel 1994 were reacquired as native PubMed abstracts only. Their two retained quotes are verified literally without changing historical record inspection/access notes. Vida distinguishes early labeling from later vacuolar transport and reports FM4-64 transport not blocked in end4 under its assay, unlike Lucifer yellow. This constrains universal Sla2/tracer claims and is not silently equated with the 2007 construct. Schandel distinguishes receptor signaling, internalization and later degradation. Historical full-text/stock claims were not freshly revalidated here.
- Eighteen native source objects represent five primary studies and six registry responses; one taxonomy object was reused with fresh catalog/hash/receipt verification. Eight new excerpts total 18 words from Sun, 17 from Garcia-Alai and nine from Picco. Two retained excerpts total 19 words from Vida and 12 from Schandel. Multiple representations are not independent studies. Actual receipts distinguish durable local import from Drive publication; pending is not shared and failed get is not remote absence.
- The 2012 Skruzny coupling paper remains partially accessible primary text/abstract, not a freshly reviewed full paper; the 2015 coassembly paper is an abstract lead. Bounded web discovery and retained CBORG budget failures do not establish exhaustive literature or notice clearance. No paid research, author contact, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T074642Z-endocytosis-sla2-pip2-uptake
kind: record
repository: culturebotai/TraitMech
title: 'Endocytosis: Sla2 lipid-binding contribution to yeast uptake'
started_at: '2026-12-14T06:15:58Z'
finished_at: '2026-12-14T07:46:42Z'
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
summary: Assess a representative Sla2 branch while separating lipid binding, cortical
  localization, membrane bending, completed uptake and later vacuolar trafficking.
source:
  git_revision: 7101cfc6c406fe864c40c7b71408d1c050889ea1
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
    sha256: b43dc2e945f4f09d89618e333d4bfe83f931ecbbb06045b4fbfefec16aaf8e6b
    role: context
  - path: app/dashboard/priority.json
    sha256: 9ca2e3cbb728d24576073b32039c74ad33a633988c91f509561b1cf220e1d3a9
    role: context
  - path: app/discussions/data.js
    sha256: d311460cbe3a3a337393fbb20708685b78719390f8a869b6e1be4c16074a7e30
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/endocytosis.yaml
    sha256: d600b7807bb86ec53f9e6f4ad94f8cdf2c558796b4aecccaefd9c86ea73b60c1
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
  - path: history/records/endocytosis/2026-12-14T072803Z-codex-5eda9e.yaml
    sha256: f836d441f80f09a56f9b77ef681871004664a9edb43c1577524f770c9919e9b7
    role: context
  - path: pages/browse.html
    sha256: 39e7689126b30ccb2401c5b15be7ebcdca9a4f147895503fed67f4d8d075f5cb
    role: context
  - path: pages/category/physiology.html
    sha256: 149ae9ef6a773dfdb56b481fea9cd0e7baa540c89c47dd9d4947713e706346ba
    role: context
  - path: pages/data/traits.json
    sha256: 20c8e24bd19dd4b449a1f0b7ac5e4fc706858cac76d342998c683947c61ecc72
    role: context
  - path: pages/traits/physiology/endocytosis.html
    sha256: 74b91187f880cc59437e22a04bd08bebc443ab00119c37f7af363160fe6d2cf9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 79ab058e95871e8cadb60c17e8c4824557146543852a6bb07361b2a5d894dcb2
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e0aededff699201f34625940d8b1caf9f913b0a81c2e8929130e4105f27b4be0
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0fc30f73a948cddb686ad042a5c9705358a125c8e180a254fe6d3d370b550009
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 58cbc068ca96579bb0799b5ff3620fb0188963191f91dcaae7e864af38540ad1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 0b0d33230d93feac40897ba185d7b55384da32a9339bd48b01244d4309ab4f9b
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f7cf6bc91b89b9ad8f4743e622b3f1d58f7368b33876e37f766fbb6676b95d29
    role: context
  - path: research/endocytosis-causal-research-2026-12-14.md
    sha256: 63a4fb75a955efa683b565097b9f01d21fb8fbaa7e4c22d0bb397644fde29e6e
    role: context
  - path: research/endocytosis-causal-sources-2026-12-14.json
    sha256: 01e7d778ffed9e33642dce2e80546058934d1b67454e5f4ee57a6df14a5d2934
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
- target_id: traitmech:000636
  path: data/traits/physiology/endocytosis.yaml
  label: endocytosis
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and every four-node/three-edge graph element, one protein
    reference, one qualified laboratory example, eight new and two retained excerpts,
    discussions, history and products assessed. Legacy historical inspection notes
    remain unchanged.
  selection: One whole microbial phenotype record; no graph sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000636
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Legacy full-text reacquisition
    reason: The two older sources were freshly read as native PubMed abstracts; historical
      full-text/access notes were not independently revalidated.
  - target: Uninspected source material
    reason: Sun Figure S1 and movies; Garcia-Alai MOESM2 and coordinate files; original
      raw movies, exact stock sequences and full earlier Skruzny 2012 coupling paper.
      Main-PDF visual page limits remain explicit.
  - target: Other mechanisms
    reason: Alternative microbial routes, universal family function, complete force/cargo
      accounting and natural prevalence remain outside the representative branch.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000636
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000636
  command: uv run --offline python .temp/causal-20261210/inspect_endoph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000636
  command: uv run --offline python .temp/causal-20261210/verify_endoph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eighteen native objects, actual publication receipts, eight new and two
    retained excerpts verified with representation limits.
  target_ids:
  - traitmech:000636
  command: uv run --offline python .temp/causal-20261210/verify_endoph_sources.py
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
  - traitmech:000636
  command: uv run --offline python .temp/causal-20261210/check_endoph_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Sla2 reference passed the live audit with explicit historical
    construct limits.
  target_ids:
  - traitmech:000636
  command: uv run --offline python .temp/causal-20261210/run_endoph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1091/mbc.e17-11-0688
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/PMC5994895.1.xml?md5=c5c05df37aa13a202dc860a88f4d5c3c
  accessed_at: '2026-12-14T07:25:13.659985Z'
  support: supports
  summary: Complete native scientific Abstract, Introduction, five Results subsections,
    Discussion, seven main figure captions, both main sample-size tables and all Materials
    and Methods, including fourteen listed strain genotypes, were read. Original figure
    pixels/PDF, supplementary PDF/CSV files, raw movies, code execution and exact
    stock sequences were not inspected at this stage.
  snapshot_sha256: 00ce5ff82cc00e6e0972d802126146ceaa2c4b332e8ec66465619d8a014d3c21
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1091/mbc.e17-11-0688
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/PMC5994895.1.pdf?md5=e200a75675ed833e639db26e05322c20
  accessed_at: '2026-12-14T07:25:13.696310Z'
  support: supports
  summary: 'Original PDF pages1 and3–11 visually inspected: title/rights, all seven
    main figures, both sample-size tables and displayed Methods/strain genotypes.
    The full13-page PDF was rendered without diagnostics. Page2 and reference pages12–13
    were not visually inspected; complete scientific text was read separately in native
    JATS. Supplementary files and raw data remain uninspected at this stage.'
  snapshot_sha256: 4966e46df77d4ef5a18656d6146137182421fe676cdd14bc1b4776a75fb27f3b
- evidence_id: source-3
  kind: primary_source
  reference: source:endoph-picco2018supp:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/mbc-29-1346-s001.pdf?md5=8f0d328612c639ee6dd5928714fd3aa0
  accessed_at: '2026-12-14T07:25:13.699741Z'
  support: supports
  summary: 'All five native PDF pages visually inspected and full extracted text read:
    cover, Figures S1/S2 and separate descriptions of numerical Files S3/S4. No raw
    trajectory, tomography or CSV reanalysis claimed at this stage.'
  snapshot_sha256: f3f99eb4a899e7d29d7e6e42f7be32f8867b7058ad0562266f64b144902655d4
- evidence_id: source-4
  kind: primary_source
  reference: source:endoph-picco2018data2:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/mbc-29-1346-s002.csv?md5=1081f8a85e63416dee979b13acc7d072
  accessed_at: '2026-12-14T07:25:13.701627Z'
  support: supports
  summary: Parsed all3355 CSV rows and five columns, reviewed every textual heading
    and all12 labeled trajectory blocks, and checked finite ranges and explicitly
    retained nonfinite entries. This is the published average-trajectory table, not
    raw cell tracks or a rerun of fitting/statistical inference.
  snapshot_sha256: 0eb13d0bd5c6217683ed87325fc08731ede4268f82255e7c0246916e69564cd0
- evidence_id: source-5
  kind: primary_source
  reference: source:endoph-picco2018data3:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5994895.1/mbc-29-1346-s003.csv?md5=7b95c88437e5d314e553871e3cc563a3
  accessed_at: '2026-12-14T07:25:13.702570Z'
  support: supports
  summary: Read the complete native CSV and parsed all271 rows, two columns and nine
    labeled numerical blocks. Reviewed units, group sizes, finite ranges and the two
    membrane-distance entries exceeding600nm. These are published fitted-geometry
    measurements, not raw tomograms or an independent fitting/statistical reanalysis.
  snapshot_sha256: 7695a5d06f556b87e4fd3cb38cd25aa67564955eb173602484d8bf84ccecaf50
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1038/s41467-017-02443-x
  locator: https://access.archive-ouverte.unige.ch/access/metadata/e79ef1bb-0859-498c-8642-dd79eeb83876/download
  accessed_at: '2026-12-14T07:25:13.724066Z'
  support: supports
  summary: All14 original PDF pages visually inspected, comprising the institutional
    cover and13 published article pages. Complete scientific Abstract, Introduction,
    Results, Discussion and Methods, all7 main figures, Table1, strain/construct text,
    data availability and license were read. Supplementary Figures/Tables, original
    spectra/diffraction data, PDB coordinates and exact stock sequences were not inspected
    at this stage.
  snapshot_sha256: 2950691bca1e7f9a96fd1c028bee1d15c8ec625a432a53cc37ab64c28c784522
- evidence_id: source-7
  kind: primary_source
  reference: source:endoph-garcia2018supp:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5780493.1/41467_2017_2443_MOESM1_ESM.pdf?md5=156719ad4d6bb53e861e9641f243a5b2
  accessed_at: '2026-12-14T07:25:13.748134Z'
  support: supports
  summary: All eighteen native PDF pages visually inspected, including six supplementary
    figures, five supplementary tables, sequences and references. Published figures
    and captions assessed; no independent coordinate, raw-spectrum, SAXS or sequence-alignment
    reanalysis claimed.
  snapshot_sha256: 33f0a4861932d2da5a7bc78057cef684dd86412bf313a867b044d3c1514a069d
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1083/jcb.200611011
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2064142.1/PMC2064142.1.xml?md5=491a2c4d4c10a872e023e1aa359a30f2
  accessed_at: '2026-12-14T07:25:13.750185Z'
  support: supports
  summary: Complete native scientific Abstract, Introduction, four Results subsections,
    Discussion, all nine main figure captions, Methods, supplementary-material descriptions
    and permissions read. Original PDF/figure pixels, supplementary strain table,
    movies and raw data were not inspected at this assessment stage.
  snapshot_sha256: 235b59fe96cbfc0ecb4ce3e7899735144732fea6eea4ce69a96b21758d843862
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1083/jcb.200611011
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2064142.1/PMC2064142.1.pdf?md5=31161d43d7b6f057acce3fc38148b104
  accessed_at: '2026-12-14T07:25:13.770443Z'
  support: supports
  summary: Native PDF pages 1–9 and 11 visually inspected, covering title, all nine
    main figures and the principal Methods. All thirteen pages rendered without diagnostics.
    Page 10 and reference pages 12–13 were not visually inspected; complete scientific
    prose was read separately in JATS. No raw movies, spectra or supplementary strain
    table inspected at this stage.
  snapshot_sha256: e6a45964aeeb010ea267e44e1561fdf225c9fbcb2d4a88e60aef7b7b1fe1c245
- evidence_id: source-10
  kind: primary_source
  reference: source:endoph-sun2007supp2:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2064142.1/jcellbiol_jcb.200611011_2.html?md5=5f5230ff75a12bd11fe7a4a7e841da3c
  accessed_at: '2026-12-14T07:25:13.772122Z'
  support: supports
  summary: Entire native supplemental HTML source read, including all thirty strain
    identifiers DDY3444–DDY3473, continuation rows and marker footnote. HTML structure
    was inspected directly; no browser rendering, raw stock sequencing or independent
    genotype validation claimed.
  snapshot_sha256: 83609fc295afef046758d1e1aabe76a6c5d63a66a63e0e1f9c26b78a528d7852
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1083/jcb.128.5.779
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7533169&retmode=xml
  accessed_at: '2026-12-14T07:25:13.773617Z'
  support: supports
  summary: Current native PubMed identifiers, title and complete scientific abstract
    read; retained record snippet verified literally. Full text, original figures,
    methods and assay stocks were not reacquired here. Historical record notes keep
    their original inspection dates/scope; the current abstract is not a new full-paper
    review.
  snapshot_sha256: 822778a18cb95276de22e4974edb2d03d18ba62a4eabaea39338ebf453fe46c6
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/mcb.14.11.7245-7255.1994
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7935439&retmode=xml
  accessed_at: '2026-12-14T07:25:13.774862Z'
  support: supports
  summary: Current native PubMed identifiers, title and complete scientific abstract
    read; retained record snippet verified literally. Full text, original figures,
    methods and assay stocks were not reacquired here. Historical record notes keep
    their original inspection dates/scope; the current abstract is not a new full-paper
    review.
  snapshot_sha256: 90cfe62914244057ebee7edc91094ca88d420cce6ee2434dc5a72a555a1d3b8c
- evidence_id: source-13
  kind: database
  reference: source:uniprot:P33338-json
  locator: https://rest.uniprot.org/uniprotkb/P33338.json
  accessed_at: '2026-12-14T07:25:13.776136Z'
  support: context_only
  summary: Native identity, gene/alias fields, entry/sequence versions and complete
    sequence checksum; function comments, domain/region/mutagenesis features, reference
    title/identifier metadata, and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD links
    inspected. No claim that every comment, every residue annotation or linked publication
    was independently reviewed.
  snapshot_sha256: d247107d127ec429b7d6f9377e10c71cea1f31a77ad680db90ac4f1f0b4a1a22
- evidence_id: source-14
  kind: database
  reference: source:uniprot:Q12518-json
  locator: https://rest.uniprot.org/uniprotkb/Q12518.json
  accessed_at: '2026-12-14T07:25:13.777522Z'
  support: context_only
  summary: Native identity, gene/alias fields, entry/sequence versions and complete
    sequence checksum; function comments, domain/region/mutagenesis features, reference
    title/identifier metadata, and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD links
    inspected. No claim that every comment, every residue annotation or linked publication
    was independently reviewed.
  snapshot_sha256: 152facd0e24f306f55a971a626e55ddf947697fa7215ef6c939b8285bfe6a715
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR030224-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR030224/
  accessed_at: '2026-12-14T07:25:13.778810Z'
  support: context_only
  summary: Complete native InterPro metadata response read, including type/name, description,
    member database, hierarchy, GO associations, literature metadata and representative-structure
    label. Linked protein members, structures and cited publications were not acquired
    through this response.
  snapshot_sha256: 7abec50fd01174fe48040a62ac7a34680aa8df5097cf533e0c072239fdcc89dc
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0005546-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0005546
  accessed_at: '2026-12-14T07:25:13.780038Z'
  support: context_only
  summary: Complete native OLS term response read and compared with the pinned GO
    term, including active identity, definition, namespace, synonym scope, definition
    citations and hierarchy links. Linked endpoints and cited studies were not independently
    retrieved.
  snapshot_sha256: 6891dcbbe9ec0614f125442c55e26234ab8239bdc1ff9ea09cafbbac503f0123
- evidence_id: source-17
  kind: database
  reference: source:ols:GO0072583-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0072583
  accessed_at: '2026-12-14T07:25:13.781164Z'
  support: context_only
  summary: Complete native OLS term response read and compared with the pinned GO
    term, including active identity, definition, namespace, synonym scope, definition
    citations and hierarchy links. Linked endpoints and cited studies were not independently
    retrieved.
  snapshot_sha256: b9ebb46ddc6aeaa2d42bfe456265e858aaab2a6fb826c5e0ef153bae54c6ed15
- evidence_id: source-18
  kind: database
  reference: source:uniprot-taxonomy:4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T07:25:13.782809Z'
  support: context_only
  summary: Previously fully inspected native response reused unchanged; current catalog
    identity, native hash, local-object/record/receipt hashes, publication status
    and required semantic identity fields reverified for endocytosis. No new remote
    acquisition or independently authenticated stock claimed.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: Broad microbial uptake phenotype and a representative process
  outcome: supported
  summary: The unchanged definition requires membrane-bound internalization and does
    not universally require Sla2, clathrin, actin or subsequent degradation. The two
    older abstracts support uptake/trafficking with their own assay limits. GO:0072583
    identifies the represented clathrin-dependent biological process, not an exact
    phenotype mapping. The 1995 end4/FM4-64 result constrains universal route claims.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - source-11
  - source-12
  - source-17
- assessment_id: binding
  area: graph
  topic: Sla2 supplies a lipid-binding activity; edge 0
  outcome: supported
  summary: Native-MS experiments on purified fungal Sla2 ANTH domains support PIP2
    binding with reference-protein corrections and buffer-dependent macroscopic constants.
    These are isolated domains and soluble diC8-PIP2, not full-length proteins on
    native membranes. The yeast reference belongs to IPR030224, but family membership
    does not prove the same activity in every homolog. Crystal fragments, mixed assemblies
    and growth assays do not substitute for this binding evidence.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - source-6
  - source-7
  - source-13
  - source-15
  - source-16
- assessment_id: process-contribution
  area: graph
  topic: Lipid binding contributes within a cellular uptake process; edge 1
  outcome: supported
  summary: Sun combines ANTH-fragment cortical localization and partial alpha-factor
    uptake with a lipid-binding-defective 4K-A localization/FM4-64 phenotype. Its
    radiotracer panel compares WT and the fragment, not 4K-A. Picco coupling mutants
    retain selected flat membranes despite actin assembly, under different constructs
    and conditions. Together the evidence supports a contribution within endocytosis,
    not lipid-binding sufficiency, equivalent constructs or a direct force law. RO:0002418
    retains the intervening partner/machinery context.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - source-8
  - source-9
  - source-1
  - source-2
  - source-3
- assessment_id: phenotype
  area: graph
  topic: Internalization supports the broader phenotype; edge 2
  outcome: supported
  summary: Acid-resistant alpha-factor uptake in the Sla2 fragment strain supports
    conditional cellular internalization, with partial efficiency. FM4-64 vacuolar
    delivery supplies a distinct later endpoint; open mutant invaginations are explicitly
    surface-connected. Fluorescence/scission proxies and selected CLEM geometry alone
    do not prove completed uptake. The older receptor paper separately distinguishes
    signaling, uptake and degradation.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - source-8
  - source-9
  - source-12
  - source-17
- assessment_id: laboratory-example
  area: evidence
  topic: Qualified species-level ANTH reporter example
  outcome: supported
  summary: The complete native Table S1 distinguishes DDY3444 ANTH-GFP from DDY3471
    with an additional bar1 marker, without assigning every stock to a figure. Figures
    1B/E provide fragment dye delivery and radiotracer uptake at the stated conditions.
    Three experiments supply SD; patch counts are not independent cultures. Duplicate/incomplete
    genotype text remains unresolved. The example is not an exact radiotracer-stock
    assignment, natural isolate, authenticated S288c sequence or wild-type efficiency
    claim.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-18
- assessment_id: grounding
  area: grounding
  topic: Family, molecular function, process and reference sequence
  outcome: supported
  summary: P33338 entry 209/sequence 5 is reviewed S288c SLA2, 968 residues, taxon
    559292/proteome UP000002311; the focused live audit passes. IPR030224 is a broad
    Sla2/HIP1/HIP1R family, separate from generic ANTH domains. Its listed epsin representative
    structure is not used as a Sla2 structure. GO:0005546 supplies lipid-binding function,
    and GO:0072583 supplies the process. Q12518 Ent1 is contextual evidence only because
    broad domain architecture is not an exact family identity. Experimental fragments
    and reference-domain boundaries are not collapsed.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
- assessment_id: assay-and-sampling
  area: evidence
  topic: Structural and numerical evidence stays within measured endpoints
  outcome: supported
  summary: All selected Garcia-Alai supplemental pages and Picco supplementary PDF/CSV
    data were inspected. Native-MS oligomer populations, cooperative-binding fits,
    composite structural models and growth rescue are distinct from uptake. Picco
    11/12 coupling-mutant sites each derive from one frozen sample; selected flat
    sites and a no-vesicle set do not establish universal absence. CSV time samples
    are not cells, WT data are reused, subset geometry and values above the prose
    distance range remain explicit. No independent raw-movie analysis or force-law
    validation is claimed.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - source-6
  - source-7
  - source-2
  - source-3
  - source-4
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Original representations and exact-source validation
  outcome: supported
  summary: 'Eighteen native objects represent five primary studies and six registry
    responses; one taxonomy object is reused with fresh verification. Eight new excerpts
    and two retained abstract excerpts verify literally. Actual publication counts
    are {''pending'': 16, ''shared'': 2}; pending is not shared. Corrected CC0 InterPro
    metadata preserves the earlier incorrect import and unchanged original bytes.
    Failed index checksums/browser pages are not scientific full text. Guarded writing,
    both histories, maintained regeneration, target-scoped products and exact-source
    full QC pass. This is author self-review with PROPOSED status retained.'
  target_ids:
  - traitmech:000636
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
- research/endocytosis-causal-sources-2026-12-14.json
- research/endocytosis-causal-research-2026-12-14.md
- history/records/endocytosis/2026-12-14T072803Z-codex-5eda9e.yaml
limitations:
- This is one representative fungal route, not a complete or universal microbial endocytosis
  mechanism. Family identity, molecular function, uptake process and the broader organismal
  phenotype remain distinct. Lipid binding contributes within a process requiring
  other machinery; neither isolated-domain affinity nor growth rescue establishes
  vesicle formation. Definition text/source, hierarchy, identifier, PROPOSED status
  and prior history are unchanged.
- 'Sun 2007: complete scientific JATS text, all nine main captions and Methods read;
  original PDF pages 1–9 and 11 visually inspected, including all nine figures and
  principal Methods. Pages 10, 12–13 were not visually inspected. Sla2 residues 1–360
  fused to GFP replace full-length protein. Figure 1B shows fragment FM4-64 delivery,
  1C the 4K-A mutant, 1D WT dye delivery and 1E WT-versus-fragment radiotracer uptake;
  the earlier XML assessment locator is superseded by this verified panel map. Figure
  1E is not a 4K-A radiotracer curve. The fragment perturbs patch lifetime and internalizes
  ligand at about half the WT rate. Unpublished expression comparisons were not inspected.'
- Acid-resistant alpha-factor uptake uses YPD-grown cells at 25 C, 0.5% casamino acids
  and 1% BSA, with pH 1.1-resistant versus pH 6.0 total counts and three experiments
  supplying SD. Deep surface-connected mutant invaginations are not sealed vesicles;
  early FM4-64/cargo access, Pdr5 labeling, cortical protein dynamics, scission proxies
  and later dye delivery differ. PIP2 concentration changes partly cite prior work
  rather than new direct lipid quantitation. Uncoating, microdomain and phase-separation
  models remain qualified. The original PDF alpha-factor heading differs from the
  JATS Delta-factor rendering; the main Methods supplementary link points to a different
  manuscript.
- The complete native Sun Table S1 HTML lists 30 strains, including continuation rows.
  DDY3444 is ANTH-GFP; DDY3471 additionally has bar1::cgURA3. These are distinct from
  DDY3445 4K-A and DDY3472 ANTH-mCherry/Clc1-GFP. Exact figure-to-stock mapping is
  not supplied, so the canonical species example is qualified and no radiotracer stock
  is assigned. Duplicate genotypes, incomplete/double-escaped allele text and MATa/MATa
  text remain source issues. The supplementary index failed provider checksum and
  was not accepted as scientific source material. Figure S1 and movies were not acquired.
- 'Garcia-Alai 2018: all 14 institutional PDF pages, including the cover, and all
  18 supplementary pages were visually inspected; scientific text, seven figures,
  the main table, six supplemental figures, five supplemental tables and construct
  sequences were read. The 2023 repository deposit date is not the 2018 publication
  date. Purified isolated domains and soluble diC8-PIP2 in ammonium-acetate buffers
  are not full-length proteins on native membranes. Native-MS reference corrections
  remove nonspecific lipid clustering; N=3 independent measurements does not mean
  three yeast cultures. Macroscopic binding constants and cooperativity depend on
  model/buffer conditions.'
- The yeast ENTH2/PIP2 crystal and thermophilic Sla2 ANTH crystal are separate structures,
  not a whole-complex co-crystal. Composite geometry, human SAXS, DLS/secondary-structure
  changes, CID products and time-dependent ion abundances do not directly measure
  live force or endocytosis. MKY0764 fragment spot assays at 30/34/37 C establish
  growth under those conditions, not cargo uptake. S4 dialysis/replenishment supports
  reversible assembly; T104E retains lipid binding while lacking the measured large
  complex. Supplemental mass-direction/figure/table differences, residue labels, resolution
  wording, artificial construct residues and buffer-adduct lipid-count uncertainty
  remain explicit. Cross-species assembly is not in-vivo interchangeability. MOESM2
  and coordinate files were not inspected.
- 'Picco 2018: complete scientific JATS text, seven main captions, two sample-size
  tables and Methods read; PDF pages 1, 3–11 visually inspected, not 2/12–13. All
  five supplemental PDF pages and both numerical CSV files were inspected. CLEM coupling-mutant
  sets contain 11/12 sites from one frozen sample per genotype, not independent cultures.
  Selected flat membranes do not exclude unstable curvature or other conditions. WT
  data are reused from earlier studies. Sac6 tracking distinguishes immobile, retracting
  and successful events; a selected CLEM set without vesicles is not universal absence.
  Time alignment and scission are proxies. Bbc1 phenotypes, fluorescence amounts,
  ribosome-exclusion geometry and centroids do not directly measure nucleation flux
  or force.'
- Picco data2 has 3,355 CSV rows in 12 blocks and 1,641 time samples, not that many
  cells; initial retracting samples contain NaN and an old figure number differs from
  the final article. Data3 has 271 rows in nine blocks; the 47 Bbc1 distance measurements
  include values above 600 nm despite the main prose description. A curvature column
  in nm represents radius under its caption, and volume measurements are a selected
  less-than-135-nm subset. Duplicate values and subset selection are preserved. Neither
  CSV supplies independent raw movies or a validated force-law reconstruction.
- Reviewed P33338 is a 968-residue S288c SLA2/END4/MOP2/UFG1 reference, entry 209/sequence
  5, taxon 559292/proteome UP000002311. UniProt domain-feature boundaries differ from
  the experimental 1–360 fragment. IPR030224 is a broad Sla2/HIP1/HIP1R family; membership
  does not prove identical lipid specificity or phenotype. Its listed representative
  5OO7 belongs to an epsin-domain structure and is not used as a Sla2 structure. Q12518
  Ent1 is contextual identity evidence only; its ENTH/UIM architecture does not provide
  a unique whole-protein family node. GO:0005546 is molecular function and GO:0072583
  is a clathrin-dependent process, not an exact phenotype mapping. Species 4932 is
  distinct from reference strain 559292 and engineered stocks.
- 'The original private InterPro import carried an incorrect generic CC BY 4.0 label.
  The selected v2 metadata records the verified InterPro CC0 1.0 Universal license
  without altering original response bytes; the earlier record and correction remain
  retained. Official license: https://interpro-documentation.readthedocs.io/en/latest/license.html.
  Other source rights are preserved individually; public access alone does not imply
  a reuse grant.'
- Vida 1995 and Schandel 1994 were reacquired as native PubMed abstracts only. Their
  two retained quotes are verified literally without changing historical record inspection/access
  notes. Vida distinguishes early labeling from later vacuolar transport and reports
  FM4-64 transport not blocked in end4 under its assay, unlike Lucifer yellow. This
  constrains universal Sla2/tracer claims and is not silently equated with the 2007
  construct. Schandel distinguishes receptor signaling, internalization and later
  degradation. Historical full-text/stock claims were not freshly revalidated here.
- Eighteen native source objects represent five primary studies and six registry responses;
  one taxonomy object was reused with fresh catalog/hash/receipt verification. Eight
  new excerpts total 18 words from Sun, 17 from Garcia-Alai and nine from Picco. Two
  retained excerpts total 19 words from Vida and 12 from Schandel. Multiple representations
  are not independent studies. Actual receipts distinguish durable local import from
  Drive publication; pending is not shared and failed get is not remote absence.
- The 2012 Skruzny coupling paper remains partially accessible primary text/abstract,
  not a freshly reviewed full paper; the 2015 coassembly paper is an abstract lead.
  Bounded web discovery and retained CBORG budget failures do not establish exhaustive
  literature or notice clearance. No paid research, author contact, independent scientific
  sign-off, PR or merge is claimed.
tags:
- microbiology
- budding-yeast
- endocytosis
- Sla2
- primary-evidence
```
