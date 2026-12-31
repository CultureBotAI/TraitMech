# Aerobic overflow: conditional bacterial Pta-AckA acetate mechanism

- Review: 20261213T190852Z-aerobic-overflow-conditional-acetate
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T17:54:57Z
- Finished UTC: 2026-12-13T19:08:52Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a conditional acetate branch while separating enzyme chemistry, net excretion, opposing fluxes and oxygen-controlled phenotype evidence.

## Scope And Provenance

Whole record, thirteen nodes and thirteen edges, two protein examples, one qualified laboratory canonical example, definition/evidence, discussions, history and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4702262856e196e2e710e1720aa24fcce023531c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000705 | data/traits/physiology/aerobic_overflow_metabolism.yaml | maintained | aerobic overflow metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000705 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000705 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000705 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000705 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000705 | Fourteen selected objects, exact local library receipts and twenty bounded excerpts verified, with representation and reuse limits. |
| candidate-science | passed | True | traitmech:000705 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed; two reference reactions balance without a cellular-energy claim. |
| focused-uniprot | passed | True | traitmech:000705 | Both reviewed K12 reference proteins passed the live audit, with original retrieval dates and explicit historical construct limits. |

## Scientific And Domain Assessments

### Oxygen-sufficient phenotype and product-specific representative

identity: supported. Targets: traitmech:000705.

The definition remains an organismal phenotype requiring incomplete oxidation, excreted products, sufficient oxygen and retained respiratory capacity. The illustrative Molenaar models, Basan allocation experiments and oxygen-controlled yeast pulse assays support bounded contexts without establishing exact synonymy with every use of overflow or the Crabtree effect. The bacterial graph does not transfer Pta-AckA to yeast. Identifier, phenotype parent, definition/source and PROPOSED status remain unchanged.

### Pta identity and reaction chemistry; edges 0–4

graph: supported. Targets: traitmech:000705.

The explicitly bacterial Pta family enables GO:0008959. Full-length ASKA JW2294 is expressed in AG1; truncation hosts differ. The source calls acetyl-phosphate formation reverse and measures phosphate-dependent CoA release from acetyl-CoA. Acetyl-phosphate identity is reaction interpretation rather than independent product quantification. Acetate-growth complementation concerns assimilation. Two preparation levels and technical repetitions remain distinct, and in vitro regulatory effects do not establish a cellular chain. Four chemical edges use balanced locked reference species without measured protonation claims.

### AckA activity and reversible reaction context; edges 5–9

graph: supported. Targets: traitmech:000705.

The Fox author abstract supports a purified acetate-kinase assignment without exact source strain, full assay methods or accession equivalence. The native Enjalbert PDF Figure 1, introduction and cofactor discussion explicitly represent acetyl-phosphate/ADP to acetate/ATP, consistent with GO:0008776 written in the opposite reversible direction. This established chemistry is not a newly reconstituted enzyme assay. Measured nucleotide pools differ from ATP flux or whole-cell energy yield. Specific AckA remains reviewed label only rather than being equated to a broader acetate/propionate kinase family.

### Conditional protein contributions to net excretion; edges 10–11

graph: supported. Targets: traitmech:000705.

BW25113 pta loss lowers acetate output while increasing lactate and retaining residual acetate; no rescue or oxygen minimum is established in that experiment. MG1655 ackA loss reduces net accumulation and fitted opposing gross fluxes but leaves residual output. RO:0004032 preserves positive contribution without asserting direct versus upstream action or universal necessity. Native Figure 5a shows that Acs deletion preserves uptake but changes the net response at intermediate acetate. High extracellular acetate can reverse net flux; the represented producing direction is conditional. Shake-flask aeration is not independent proof of oxygen sufficiency.

### Oxygen-controlled phenotype and laboratory example; edge 12

evidence: supported. Targets: traitmech:000705.

The publisher-extracted Vemuri primary text provides a separate MG1655/pTrc99A chemostat example with acetate output and dissolved oxygen above 40% saturation. The laboratory plasmid control is not unmodified wild type or a natural isolate. The active K12 taxon is independently verified and broader than the exact assay culture. Neither NOX/arcA perturbations nor redox correlations establish a uniform regulatory direction. This conditional edge does not claim that all upstream chemistry and oxygen measurements were collected in one end-to-end experiment.

### Reference identity, alternative mechanisms and assay boundaries

grounding: supported. Targets: traitmech:000705.

Reviewed P0A9M8 and P0A6A3 retain native K12 taxon/proteome, versions and original retrieval dates; historical clones and sequence conflicts remain qualified. IPR016475 is an exact bacterial-family concept, while IPR004372 is broader than the AckA protein label. Valgepea Acs/uptake correlations, Basan allocation models and the Vemuri redox perturbations depend on distinct experimental designs. None becomes a universal mechanism. Locked reaction terms balance atoms and charge without an entire-cell accounting claim.

### Representation-specific source inspection and reproducible checks

provenance: supported. Targets: traitmech:000705.

Fourteen exact objects represent nine publications and four database sources, including an author abstract, two representations of the isotope study and one preserved publisher web extraction. Complete main text was read for eight studies; all eleven isotope-study PDF pages and selected Pta pages were visually inspected. Native discrepancies, uninspected supplements and raw data, rights limits, failed access attempts and local-library pending receipts remain explicit. Twenty short excerpts are verified across the record. Guarded curation, append-only histories, maintained regeneration, focused live protein audit and exact-source QC passed. This is author self-review of a representative mechanism.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/nature15765; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4843128/fullTextXML | supports | Complete main scientific text, all embedded main/extended figure legends, Box 1 and all three extended tables/footnotes; no original images, separate supplements, raw data or delegated primary methods. |
| source-2 | doi:10.1038/srep42135; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5301487/fullTextXML | supports | Complete main abstract, Introduction, Results, Discussion, Methods and seven embedded figure legends; no original image/equation pixels, separate supplements, raw data or model rerun. |
| source-3 | doi:10.1038/srep42135; https://www.nature.com/articles/srep42135.pdf | supports | All eleven original PDF pages visually inspected, including seven figures, displayed equations, complete main text, references and license; separate supplements and raw data not inspected. |
| source-4 | doi:10.1186/1752-0509-4-166; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3014970/fullTextXML | supports | Complete main scientific text, six embedded figure legends and Table 1/footnotes; no original figure pixels, separate supplements, raw omics data or delegated control-method papers. |
| source-5 | doi:10.1186/1475-2859-8-54; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2774668/fullTextXML | supports | Complete main scientific text, seven tables/footnotes and five embedded figure legends; no original figure pixels, separate primer supplement, historical clone sequences or raw data. |
| source-6 | source:web:overflow-vemuri2006-publisher-extraction; https://journals.asm.org/doi/full/10.1128/aem.72.5.3653-3661.2006 | supports | Publisher-extracted complete main scientific text and eight figure legends; no native article PDF/XML, figure pixels, separate supplementary DOCs or raw data. |
| source-7 | doi:10.1038/msb.2009.82; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2795476/fullTextXML | supports | Complete main scientific text and five figure legends; no original figure pixels, supplementary equations/sensitivity analysis, model files or independent rerun. |
| source-8 | doi:10.1111/febs.13019; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4240471/fullTextXML | supports | Complete main scientific text, three tables/footnotes and four embedded figure legends; no original figure pixels, separate supplements, raw time series or independent statistical reanalysis. |
| source-9 | source:uniprot:P0A9M8-json; https://rest.uniprot.org/uniprotkb/P0A9M8.json | context_only | Native reviewed K12 Pta reference, entry 151/sequence 2, 714 residues, pta/b2297/JW2294 and UP000000625; record identity, function/catalytic/regulatory annotations, cited study identities and GO/InterPro cross-references were read. No original coordinate files, historical construct alignment or listed primary papers are acquired merely by reading this record. |
| source-10 | source:uniprot:P0A6A3-json; https://rest.uniprot.org/uniprotkb/P0A6A3.json | context_only | Native reviewed K12 AckA, entry 145/sequence 1, 400 residues, ackA/b2296/JW2293 and UP000000625, with explicit MG1655 genome/function provenance. Identity, all function/catalytic comments, features, references and GO/InterPro cross-references were reread. This current reference is compatible with the MG1655 gene-level study, not a resequenced historical assay clone. |
| source-11 | source:interpro:IPR016475-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR016475/ | context_only | Complete native InterPro metadata read: bacterial phosphate acetyltransferase family, PIRSF006107 membership model, GO:0008959 function association, Castaño-Cerezo 2009 citation and no representative experimental structure. Separate native P0A9M8 cross-reference verifies current reference membership. |
| source-12 | doi:10.1111/j.1742-4658.2010.07617.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1742-4658.2010.07617.x | supports | Complete ten-page primary PDF text reread, including Table 1 and six figure captions; original pages 4 and 9 visually rechecked for the kinetic table and assay methods. Other original figure pixels, raw data and independent sequence/structure reanalysis are outside this new inspection. |
| source-13 | doi:10.1016/S0021-9258(18)67045-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3020034%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json | supports | Complete native Europe PMC MED3020034 bibliographic record and author abstract reread; no full-text Methods, figures, exact source strain, assay conditions or raw kinetics. |
| source-14 | source:uniprot:taxonomy-83333-json; https://rest.uniprot.org/taxonomy/83333.json | context_only | Complete native taxonomy JSON: active strain-level K12 identity, species parent, lineage, alternate names, derivative-strain list and statistics. Identity only; no phenotype inferred from membership. |

## Limits And Additional Notes

- The thirteen-node/thirteen-edge graph is a representative composite. It separates recombinant Pta chemistry, a historical acetate-kinase abstract, established reversible reaction bookkeeping, BW25113 pta perturbation, MG1655 isotope/deletion cultures and an independent oxygen-controlled MG1655/pTrc99A phenotype. It is not an end-to-end pathway experiment in one culture.
- The definition requires sufficient oxygen and respiratory capacity. Shaking or product detection alone is insufficient. The bacterial phenotype citation uses a plasmid-bearing laboratory control, not a natural isolate or constitutive taxon-wide trait. The K12 taxon 83333 is active and includes named MG1655/BW25113 derivatives, but does not identify every assay genome or plasmid. Protein references remain separately qualified.
- Native P0A9M8 is entry 151/sequence 2, 714 residues; P0A6A3 is entry 145/sequence 1, 400 residues. Both are reviewed K12 proteins in UP000000625. The reused AckA source retains its original 2026-12-12 acquisition date. Native historical AckA sequence conflicts at positions 221 and 240 remain. No exact historical clone sequence or structure is asserted.
- IPR016475 identifies the explicitly bacterial Pta family; the specific AckA protein remains reviewed label only because IPR004372 is broader acetate/propionate kinase identity. GO:0008959 and GO:0008776 identify separate molecular functions. Locked GO/ChEBI/RO and native protein/family records were checked. Two reference reactions balance atoms and charge; this is not measured protonation, metal binding or an entire-cell ATP/proton budget.
- Campos 2010 calls acetyl-CoA formation forward and acetyl-phosphate formation reverse. The represented latter reaction is measured as phosphate-dependent CoA release, not independently quantified acetyl phosphate. Full-length K12 ASKA expression and truncation hosts differ. Table 1 averages enzyme preparations while methods also specify technical replicates. Acetate-growth complementation concerns assimilation. In vitro effectors and truncation phenotypes do not establish a cellular regulatory chain.
- Fox 1986 is author-abstract-only. It supports purified-kinase activity without exact source strain, full kinetics or modern accession equivalence. The ATP-forming AckA direction is established reaction context in the independently inspected Enjalbert Figure 1 and native GO definition, not a newly purified AckA assay in that study. No historical phosphoenzyme mechanism is added.
- Castaño 2009 uses BW25113 and lacks a displayed oxygen minimum/trace or complementation rescue. pta deletion reduces acetate but leaves residual output and increases lactate, so it does not eliminate overflow generally. Its coupled extract Pta assay measures acetyl-CoA formation. Table 4 n.a. means not applicable, not a measured zero. ATP/redox pools, transcription and inferred regulatory schematics are not intracellular flux measurements; replicate and uncertainty definitions remain limited.
- Enjalbert 2017 supplies complete XML and all eleven original PDF pages, seven figures and equations. These are two representations of one study. MG1655 deletion alleles are transferred from BW25113 and PCR checked. Culture methods do not supply an oxygen trace or flask capacity. Gross opposing fluxes are fitted from isotope time courses; net accumulation differs from either gross rate. AckA loss leaves residual output. Acs loss preserves uptake but alters the net response at intermediate acetate, visible in Figure 5a. Distinct dose/threshold statements are retained without a universal crossover. The whole-flask model uses measured ATP/ADP but borrowed concentrations/kinetics for other terms; raw data, separate supplements and independent model rerun were not inspected.
- Valgepea 2010 reports uptake/proteome correlations and distinct A-stat/D-stat/chemostat conditions, not an Acs loss/rescue experiment or a universal acetate threshold. The inspected text has an oxygen sensor but no minimum oxygen trace. Omics and culture replicate counts differ. Free-CoA terminology conflicts with one acetyl-CoA phrase; no exact pool assignment is inferred. Private archive credentials appearing in the original are not propagated or used.
- Basan 2015 was inspected as an author manuscript with complete main text, Methods, Box 1, extended tables and legends. NCM3722 experiments and MG1655 calibration differ. Proteome allocation and ATP partition require model assumptions; fixed-carbon burden perturbations differ from matched-growth comparisons. Oxygen-dependent oxidative-fermentation accounting and simultaneous uptake remain explicit. GO-label, units, cross-reference and table-accounting discrepancies remain in the private assessment. Original pixels, separate notes/source spreadsheets, raw proteomics and delegated You 2013 batch methods were not inspected in this pass.
- Molenaar 2009 is a theoretical Perspective with original illustrative models, not new organismal replication. Balanced growth, protein and membrane constraints depend on model topology and assumptions; the broad usage of overflow also includes anaerobic product shifts. Hagman 2014 supports a distinct oxygen-controlled yeast pulse phenotype, with selected laboratory taxa, conditional supplementation and unequal replication. Early ethanol response does not imply constant respiration or exact equivalence to long-term Crabtree classifications. Its Figure 4 RQ caption and cross-reference problems are retained without quantitative transcription from that caption. No bacterial Pta-AckA mechanism is transferred to yeast.
- Fourteen selected objects represent nine publications and four database objects: eight main-text studies, one abstract-only paper, and an additional PDF representation of the isotope study. Thirteen objects are native source representations; the Vemuri object is the actual preserved publisher web extraction. Campos PDF pages 4 and 9 were visually rechecked in this pass. Other original figure pixels and supplements were not uniformly inspected. Reading derivatives and source formats are not independent replication.
- Original source bytes, retrieval times, rights and representation-specific provenance are preserved. Molenaar native rights include noncommercial and share-alike conditions; Hagman attribution terms do not specify a CC version. Unknown rights are not upgraded. Actual library receipts determine publication status; pending is not shared. Failed gets do not establish remote absence. Three previously registered objects were independently verified against durable local objects, hash-named records and receipts after generic CLI get failures.
- Failed primary acquisition attempts remain excluded: Vemuri and You XML errors, publisher denial, PMC browser challenges and a successful-HTTP BioC error/help response. No challenge was bypassed. The successful Vemuri representation remains explicitly extracted text, not an original PDF/XML. Taxonomy request metadata was normalized to the library allowlist while preserving the original request parameter; failed dry-run checks made no maintained mutation.
- All twenty selected excerpt occurrences match their inspected native representation after whitespace normalization, with at most 25 quoted words per publication across the record. Every graph edge has primary-source evidence and explicit evidence-tier notes. CBORG Tavily, Valency and Context7 budget failures are retained; the available public sources, LBNL acquisition/reuse and web tools supplied evidence without a paid research call. This is author self-review, with no independent scientific sign-off or status promotion. The protected record and wider corpus goal remain outside this completed target.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T190852Z-aerobic-overflow-conditional-acetate
kind: record
repository: culturebotai/TraitMech
title: 'Aerobic overflow: conditional bacterial Pta-AckA acetate mechanism'
started_at: '2026-12-13T17:54:57Z'
finished_at: '2026-12-13T19:08:52Z'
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
summary: Assess a conditional acetate branch while separating enzyme chemistry, net
  excretion, opposing fluxes and oxygen-controlled phenotype evidence.
source:
  git_revision: 4702262856e196e2e710e1720aa24fcce023531c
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
    sha256: 4e9ac65b128d6001e195dc11ae5cfa8c757697089521718c53d6c39803683e25
    role: context
  - path: app/dashboard/priority.json
    sha256: 52972a26a0b8a5bc80a19de19bc182c32f11c4d24586adc7975c6a230265d709
    role: context
  - path: app/discussions/data.js
    sha256: 3af9e5e67b34b31f38b856272050a5b71257487f4cbdb6b2ad102f9ff4611aa7
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/physiology/aerobic_overflow_metabolism.yaml
    sha256: 4d03622745e26e7c15cb1d00f3382201bdc582e6ba2f152f670c420a539a4d54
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
  - path: history/records/aerobic_overflow_metabolism/2026-12-13T184557Z-codex-db6109.yaml
    sha256: 676e7b7f44685e6ec9fead4d4011783bbc0e7e209eb8b4c64f5d7bdcfefff5c6
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a84ef7bff048cce5f433656888d8ec0847b67c74964387d8c0a4dff34be5d84f
    role: context
  - path: pages/category/metabolism.html
    sha256: 347dc149e91ef9e20d282340f8f41657f1620540d0a1d47040f631eeb3a72fbb
    role: context
  - path: pages/data/traits.json
    sha256: 1e1771faf5a2c5a1380ec6273edb3414bdd535ee3eb30e82c00b67289526b868
    role: context
  - path: pages/traits/physiology/aerobic_overflow_metabolism.html
    sha256: 6cccfb8ef956a5787af0011e81fca39ec82cd62934e1eb223a4f3400f897df73
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8eae63d7537e0fe0b961b2f0243b6925781efd52edaf5291f095a33b9855896d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 07584a71c5eb541fcb35ccb739fd2d731893daf0b513d9e29844e9c518809a91
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3bab62581c86ce2ccc68ae97f38922a85ec4fc65411ee5d0adda256ca9118bf8
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 286ddf8b24cafb4bd0cf2936abc94539f40bd995f2aca6b13579d779b605a8f7
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: e4f180af4893aacf7e0772adff963e3d8f8cb7ef1b7406ce9e27f9b0598d6c74
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f49d2c9faac00ecdbe70433b8556f51ce3f252eca809d78c48583370dadd0f75
    role: context
  - path: research/aerobic_overflow_metabolism-causal-research-2026-12-13.md
    sha256: 0f807db1b77f9d42bd0313f69e6a1763f388f861452c2f28f6e9f63fabfd283c
    role: context
  - path: research/aerobic_overflow_metabolism-causal-sources-2026-12-13.json
    sha256: 19dd976de22cb5b1a4e3e3389b378684117d5eb08665e0bafdb6b976183d2b00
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
- target_id: traitmech:000705
  path: data/traits/physiology/aerobic_overflow_metabolism.yaml
  label: aerobic overflow metabolism
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, thirteen nodes and thirteen edges, two protein examples,
    one qualified laboratory canonical example, definition/evidence, discussions,
    history and affected products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000705
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Fox full text, Vemuri native article PDF/XML and figure pixels, separate
      supplements, raw data, most other figure pixels, delegated You 2013 methods
      and independent model reruns were not inspected. Actual failures and representation
      limits are retained.
  - target: Universal regulatory cause and complete cellular accounting
    reason: The composite does not establish one proteome-allocation, Acs-repression
      or redox/ArcA chain, a specific export transporter, a whole-cell ATP budget
      or mechanisms for every product and taxon.
  - target: Comprehensive correction/retraction surveillance
    reason: The historical 2026-10-12 notice check was not rerun as an exhaustive
      current audit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000705
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000705
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000705
  command: uv run --offline python .temp/causal-20261210/inspect_overflow_final.py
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
  - traitmech:000705
  command: uv run --offline python .temp/causal-20261210/verify_overflow_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen selected objects, exact local library receipts and twenty bounded
    excerpts verified, with representation and reuse limits.
  target_ids:
  - traitmech:000705
  command: uv run --offline python .temp/causal-20261210/verify_overflow_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed; two reference reactions balance without
    a cellular-energy claim.
  target_ids:
  - traitmech:000705
  command: uv run --offline python .temp/causal-20261210/check_overflow_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both reviewed K12 reference proteins passed the live audit, with original
    retrieval dates and explicit historical construct limits.
  target_ids:
  - traitmech:000705
  command: uv run --offline python .temp/causal-20261210/run_overflow_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/nature15765
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4843128/fullTextXML
  accessed_at: '2026-12-13T18:42:05.087692Z'
  support: supports
  summary: Complete main scientific text, all embedded main/extended figure legends,
    Box 1 and all three extended tables/footnotes; no original images, separate supplements,
    raw data or delegated primary methods.
  snapshot_sha256: 0c2d9c2b51d95be43e4b91bdcb5f64745cf22071349782eef422703176c8d3ba
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/srep42135
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5301487/fullTextXML
  accessed_at: '2026-12-13T18:42:05.094937Z'
  support: supports
  summary: Complete main abstract, Introduction, Results, Discussion, Methods and
    seven embedded figure legends; no original image/equation pixels, separate supplements,
    raw data or model rerun.
  snapshot_sha256: 122945abfcdc33034365d3d054a4d51097232d3ff8197944da7943a0446b5afa
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/srep42135
  locator: https://www.nature.com/articles/srep42135.pdf
  accessed_at: '2026-12-13T18:42:05.115630Z'
  support: supports
  summary: All eleven original PDF pages visually inspected, including seven figures,
    displayed equations, complete main text, references and license; separate supplements
    and raw data not inspected.
  snapshot_sha256: 0b1c0ee8be713552d1b115b49c477a2180847591caf8a35b6f7988a34f1bfcca
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1186/1752-0509-4-166
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3014970/fullTextXML
  accessed_at: '2026-12-13T18:42:05.117295Z'
  support: supports
  summary: Complete main scientific text, six embedded figure legends and Table 1/footnotes;
    no original figure pixels, separate supplements, raw omics data or delegated control-method
    papers.
  snapshot_sha256: 5832b875860a6c85627a245370843dbc13b19e42ab0596690fa04e30d5908980
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1186/1475-2859-8-54
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2774668/fullTextXML
  accessed_at: '2026-12-13T18:42:05.121305Z'
  support: supports
  summary: Complete main scientific text, seven tables/footnotes and five embedded
    figure legends; no original figure pixels, separate primer supplement, historical
    clone sequences or raw data.
  snapshot_sha256: 3858114e1a01f0344cb6f167921cccc8ec37f0cba3447c0c09fa4b3b1b1725cc
- evidence_id: source-6
  kind: primary_source
  reference: source:web:overflow-vemuri2006-publisher-extraction
  locator: https://journals.asm.org/doi/full/10.1128/aem.72.5.3653-3661.2006
  accessed_at: '2026-12-13T18:42:05.132919Z'
  support: supports
  summary: Publisher-extracted complete main scientific text and eight figure legends;
    no native article PDF/XML, figure pixels, separate supplementary DOCs or raw data.
  snapshot_sha256: 5b7bee44f71e28c1ba5dcbf19e25b1666d6d60af694403dca7908e5a24ff634f
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1038/msb.2009.82
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2795476/fullTextXML
  accessed_at: '2026-12-13T18:42:05.134756Z'
  support: supports
  summary: Complete main scientific text and five figure legends; no original figure
    pixels, supplementary equations/sensitivity analysis, model files or independent
    rerun.
  snapshot_sha256: 613b89c59e3c7d4254450c443c9d4562adb15df54dcf20f02c19f67f1484c1f5
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1111/febs.13019
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4240471/fullTextXML
  accessed_at: '2026-12-13T18:42:05.138587Z'
  support: supports
  summary: Complete main scientific text, three tables/footnotes and four embedded
    figure legends; no original figure pixels, separate supplements, raw time series
    or independent statistical reanalysis.
  snapshot_sha256: 1e7bfc8e5b6a5e0166874af6e4054537562740da7482523b8f54f31485a87e33
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P0A9M8-json
  locator: https://rest.uniprot.org/uniprotkb/P0A9M8.json
  accessed_at: '2026-12-13T18:42:05.145101Z'
  support: context_only
  summary: Native reviewed K12 Pta reference, entry 151/sequence 2, 714 residues,
    pta/b2297/JW2294 and UP000000625; record identity, function/catalytic/regulatory
    annotations, cited study identities and GO/InterPro cross-references were read.
    No original coordinate files, historical construct alignment or listed primary
    papers are acquired merely by reading this record.
  snapshot_sha256: 37b3a5f9d7092664ac7d59cc342142ea4046983174a332fcb651906c657b0966
- evidence_id: source-10
  kind: database
  reference: source:uniprot:P0A6A3-json
  locator: https://rest.uniprot.org/uniprotkb/P0A6A3.json
  accessed_at: '2026-12-13T18:42:05.146942Z'
  support: context_only
  summary: Native reviewed K12 AckA, entry 145/sequence 1, 400 residues, ackA/b2296/JW2293
    and UP000000625, with explicit MG1655 genome/function provenance. Identity, all
    function/catalytic comments, features, references and GO/InterPro cross-references
    were reread. This current reference is compatible with the MG1655 gene-level study,
    not a resequenced historical assay clone.
  snapshot_sha256: e8c283701de652cc42c4d4c9ece638ccab84b6566ac36086b2469b024531efe5
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR016475-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR016475/
  accessed_at: '2026-12-13T18:42:05.148769Z'
  support: context_only
  summary: 'Complete native InterPro metadata read: bacterial phosphate acetyltransferase
    family, PIRSF006107 membership model, GO:0008959 function association, Castaño-Cerezo
    2009 citation and no representative experimental structure. Separate native P0A9M8
    cross-reference verifies current reference membership.'
  snapshot_sha256: 3f9bf4897c378d80dd0e1ec7cba68f01551e580710693d5661f6ab70d80e54a7
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1111/j.1742-4658.2010.07617.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1742-4658.2010.07617.x
  accessed_at: '2026-12-13T18:42:05.153305Z'
  support: supports
  summary: Complete ten-page primary PDF text reread, including Table 1 and six figure
    captions; original pages 4 and 9 visually rechecked for the kinetic table and
    assay methods. Other original figure pixels, raw data and independent sequence/structure
    reanalysis are outside this new inspection.
  snapshot_sha256: 85a4e74d719d9dbc3806f08b2e03273c63fc420347646945a27c38c3a45cbd3e
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1016/S0021-9258(18)67045-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3020034%20AND%20SRC%3AMED&resultType=core&format=json
  accessed_at: '2026-12-13T18:42:05.154845Z'
  support: supports
  summary: Complete native Europe PMC MED3020034 bibliographic record and author abstract
    reread; no full-text Methods, figures, exact source strain, assay conditions or
    raw kinetics.
  snapshot_sha256: 386840e086658e6c69ecc8f567623955006013426658047a54ade338854b3912
- evidence_id: source-14
  kind: database
  reference: source:uniprot:taxonomy-83333-json
  locator: https://rest.uniprot.org/taxonomy/83333.json
  accessed_at: '2026-12-13T18:42:05.156556Z'
  support: context_only
  summary: 'Complete native taxonomy JSON: active strain-level K12 identity, species
    parent, lineage, alternate names, derivative-strain list and statistics. Identity
    only; no phenotype inferred from membership.'
  snapshot_sha256: 83c59ae9694d1874b8a175d7ce7608f77f5688d35adf307a0859dbb20f9e1c17
assessments:
- assessment_id: identity
  area: identity
  topic: Oxygen-sufficient phenotype and product-specific representative
  outcome: supported
  summary: The definition remains an organismal phenotype requiring incomplete oxidation,
    excreted products, sufficient oxygen and retained respiratory capacity. The illustrative
    Molenaar models, Basan allocation experiments and oxygen-controlled yeast pulse
    assays support bounded contexts without establishing exact synonymy with every
    use of overflow or the Crabtree effect. The bacterial graph does not transfer
    Pta-AckA to yeast. Identifier, phenotype parent, definition/source and PROPOSED
    status remain unchanged.
  target_ids:
  - traitmech:000705
  evidence_ids:
  - source-7
  - source-1
  - source-8
- assessment_id: pta-chemistry
  area: graph
  topic: Pta identity and reaction chemistry; edges 0–4
  outcome: supported
  summary: The explicitly bacterial Pta family enables GO:0008959. Full-length ASKA
    JW2294 is expressed in AG1; truncation hosts differ. The source calls acetyl-phosphate
    formation reverse and measures phosphate-dependent CoA release from acetyl-CoA.
    Acetyl-phosphate identity is reaction interpretation rather than independent product
    quantification. Acetate-growth complementation concerns assimilation. Two preparation
    levels and technical repetitions remain distinct, and in vitro regulatory effects
    do not establish a cellular chain. Four chemical edges use balanced locked reference
    species without measured protonation claims.
  target_ids:
  - traitmech:000705
  evidence_ids:
  - source-12
  - source-9
  - source-11
- assessment_id: acka-chemistry
  area: graph
  topic: AckA activity and reversible reaction context; edges 5–9
  outcome: supported
  summary: The Fox author abstract supports a purified acetate-kinase assignment without
    exact source strain, full assay methods or accession equivalence. The native Enjalbert
    PDF Figure 1, introduction and cofactor discussion explicitly represent acetyl-phosphate/ADP
    to acetate/ATP, consistent with GO:0008776 written in the opposite reversible
    direction. This established chemistry is not a newly reconstituted enzyme assay.
    Measured nucleotide pools differ from ATP flux or whole-cell energy yield. Specific
    AckA remains reviewed label only rather than being equated to a broader acetate/propionate
    kinase family.
  target_ids:
  - traitmech:000705
  evidence_ids:
  - source-13
  - source-2
  - source-3
  - source-10
- assessment_id: gene-contributions
  area: graph
  topic: Conditional protein contributions to net excretion; edges 10–11
  outcome: supported
  summary: BW25113 pta loss lowers acetate output while increasing lactate and retaining
    residual acetate; no rescue or oxygen minimum is established in that experiment.
    MG1655 ackA loss reduces net accumulation and fitted opposing gross fluxes but
    leaves residual output. RO:0004032 preserves positive contribution without asserting
    direct versus upstream action or universal necessity. Native Figure 5a shows that
    Acs deletion preserves uptake but changes the net response at intermediate acetate.
    High extracellular acetate can reverse net flux; the represented producing direction
    is conditional. Shake-flask aeration is not independent proof of oxygen sufficiency.
  target_ids:
  - traitmech:000705
  evidence_ids:
  - source-5
  - source-2
  - source-3
- assessment_id: phenotype-context
  area: evidence
  topic: Oxygen-controlled phenotype and laboratory example; edge 12
  outcome: supported
  summary: The publisher-extracted Vemuri primary text provides a separate MG1655/pTrc99A
    chemostat example with acetate output and dissolved oxygen above 40% saturation.
    The laboratory plasmid control is not unmodified wild type or a natural isolate.
    The active K12 taxon is independently verified and broader than the exact assay
    culture. Neither NOX/arcA perturbations nor redox correlations establish a uniform
    regulatory direction. This conditional edge does not claim that all upstream chemistry
    and oxygen measurements were collected in one end-to-end experiment.
  target_ids:
  - traitmech:000705
  evidence_ids:
  - source-6
  - source-14
- assessment_id: grounding-and-alternatives
  area: grounding
  topic: Reference identity, alternative mechanisms and assay boundaries
  outcome: supported
  summary: Reviewed P0A9M8 and P0A6A3 retain native K12 taxon/proteome, versions and
    original retrieval dates; historical clones and sequence conflicts remain qualified.
    IPR016475 is an exact bacterial-family concept, while IPR004372 is broader than
    the AckA protein label. Valgepea Acs/uptake correlations, Basan allocation models
    and the Vemuri redox perturbations depend on distinct experimental designs. None
    becomes a universal mechanism. Locked reaction terms balance atoms and charge
    without an entire-cell accounting claim.
  target_ids:
  - traitmech:000705
  evidence_ids:
  - source-9
  - source-10
  - source-11
  - source-14
  - source-4
  - source-1
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Representation-specific source inspection and reproducible checks
  outcome: supported
  summary: Fourteen exact objects represent nine publications and four database sources,
    including an author abstract, two representations of the isotope study and one
    preserved publisher web extraction. Complete main text was read for eight studies;
    all eleven isotope-study PDF pages and selected Pta pages were visually inspected.
    Native discrepancies, uninspected supplements and raw data, rights limits, failed
    access attempts and local-library pending receipts remain explicit. Twenty short
    excerpts are verified across the record. Guarded curation, append-only histories,
    maintained regeneration, focused live protein audit and exact-source QC passed.
    This is author self-review of a representative mechanism.
  target_ids:
  - traitmech:000705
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
findings: []
actions: []
links:
- research/aerobic_overflow_metabolism-causal-sources-2026-12-13.json
- research/aerobic_overflow_metabolism-causal-research-2026-12-13.md
- history/records/aerobic_overflow_metabolism/2026-12-13T184557Z-codex-db6109.yaml
limitations:
- The thirteen-node/thirteen-edge graph is a representative composite. It separates
  recombinant Pta chemistry, a historical acetate-kinase abstract, established reversible
  reaction bookkeeping, BW25113 pta perturbation, MG1655 isotope/deletion cultures
  and an independent oxygen-controlled MG1655/pTrc99A phenotype. It is not an end-to-end
  pathway experiment in one culture.
- The definition requires sufficient oxygen and respiratory capacity. Shaking or product
  detection alone is insufficient. The bacterial phenotype citation uses a plasmid-bearing
  laboratory control, not a natural isolate or constitutive taxon-wide trait. The
  K12 taxon 83333 is active and includes named MG1655/BW25113 derivatives, but does
  not identify every assay genome or plasmid. Protein references remain separately
  qualified.
- Native P0A9M8 is entry 151/sequence 2, 714 residues; P0A6A3 is entry 145/sequence
  1, 400 residues. Both are reviewed K12 proteins in UP000000625. The reused AckA
  source retains its original 2026-12-12 acquisition date. Native historical AckA
  sequence conflicts at positions 221 and 240 remain. No exact historical clone sequence
  or structure is asserted.
- IPR016475 identifies the explicitly bacterial Pta family; the specific AckA protein
  remains reviewed label only because IPR004372 is broader acetate/propionate kinase
  identity. GO:0008959 and GO:0008776 identify separate molecular functions. Locked
  GO/ChEBI/RO and native protein/family records were checked. Two reference reactions
  balance atoms and charge; this is not measured protonation, metal binding or an
  entire-cell ATP/proton budget.
- Campos 2010 calls acetyl-CoA formation forward and acetyl-phosphate formation reverse.
  The represented latter reaction is measured as phosphate-dependent CoA release,
  not independently quantified acetyl phosphate. Full-length K12 ASKA expression and
  truncation hosts differ. Table 1 averages enzyme preparations while methods also
  specify technical replicates. Acetate-growth complementation concerns assimilation.
  In vitro effectors and truncation phenotypes do not establish a cellular regulatory
  chain.
- Fox 1986 is author-abstract-only. It supports purified-kinase activity without exact
  source strain, full kinetics or modern accession equivalence. The ATP-forming AckA
  direction is established reaction context in the independently inspected Enjalbert
  Figure 1 and native GO definition, not a newly purified AckA assay in that study.
  No historical phosphoenzyme mechanism is added.
- Castaño 2009 uses BW25113 and lacks a displayed oxygen minimum/trace or complementation
  rescue. pta deletion reduces acetate but leaves residual output and increases lactate,
  so it does not eliminate overflow generally. Its coupled extract Pta assay measures
  acetyl-CoA formation. Table 4 n.a. means not applicable, not a measured zero. ATP/redox
  pools, transcription and inferred regulatory schematics are not intracellular flux
  measurements; replicate and uncertainty definitions remain limited.
- Enjalbert 2017 supplies complete XML and all eleven original PDF pages, seven figures
  and equations. These are two representations of one study. MG1655 deletion alleles
  are transferred from BW25113 and PCR checked. Culture methods do not supply an oxygen
  trace or flask capacity. Gross opposing fluxes are fitted from isotope time courses;
  net accumulation differs from either gross rate. AckA loss leaves residual output.
  Acs loss preserves uptake but alters the net response at intermediate acetate, visible
  in Figure 5a. Distinct dose/threshold statements are retained without a universal
  crossover. The whole-flask model uses measured ATP/ADP but borrowed concentrations/kinetics
  for other terms; raw data, separate supplements and independent model rerun were
  not inspected.
- Valgepea 2010 reports uptake/proteome correlations and distinct A-stat/D-stat/chemostat
  conditions, not an Acs loss/rescue experiment or a universal acetate threshold.
  The inspected text has an oxygen sensor but no minimum oxygen trace. Omics and culture
  replicate counts differ. Free-CoA terminology conflicts with one acetyl-CoA phrase;
  no exact pool assignment is inferred. Private archive credentials appearing in the
  original are not propagated or used.
- Basan 2015 was inspected as an author manuscript with complete main text, Methods,
  Box 1, extended tables and legends. NCM3722 experiments and MG1655 calibration differ.
  Proteome allocation and ATP partition require model assumptions; fixed-carbon burden
  perturbations differ from matched-growth comparisons. Oxygen-dependent oxidative-fermentation
  accounting and simultaneous uptake remain explicit. GO-label, units, cross-reference
  and table-accounting discrepancies remain in the private assessment. Original pixels,
  separate notes/source spreadsheets, raw proteomics and delegated You 2013 batch
  methods were not inspected in this pass.
- Molenaar 2009 is a theoretical Perspective with original illustrative models, not
  new organismal replication. Balanced growth, protein and membrane constraints depend
  on model topology and assumptions; the broad usage of overflow also includes anaerobic
  product shifts. Hagman 2014 supports a distinct oxygen-controlled yeast pulse phenotype,
  with selected laboratory taxa, conditional supplementation and unequal replication.
  Early ethanol response does not imply constant respiration or exact equivalence
  to long-term Crabtree classifications. Its Figure 4 RQ caption and cross-reference
  problems are retained without quantitative transcription from that caption. No bacterial
  Pta-AckA mechanism is transferred to yeast.
- 'Fourteen selected objects represent nine publications and four database objects:
  eight main-text studies, one abstract-only paper, and an additional PDF representation
  of the isotope study. Thirteen objects are native source representations; the Vemuri
  object is the actual preserved publisher web extraction. Campos PDF pages 4 and
  9 were visually rechecked in this pass. Other original figure pixels and supplements
  were not uniformly inspected. Reading derivatives and source formats are not independent
  replication.'
- Original source bytes, retrieval times, rights and representation-specific provenance
  are preserved. Molenaar native rights include noncommercial and share-alike conditions;
  Hagman attribution terms do not specify a CC version. Unknown rights are not upgraded.
  Actual library receipts determine publication status; pending is not shared. Failed
  gets do not establish remote absence. Three previously registered objects were independently
  verified against durable local objects, hash-named records and receipts after generic
  CLI get failures.
- 'Failed primary acquisition attempts remain excluded: Vemuri and You XML errors,
  publisher denial, PMC browser challenges and a successful-HTTP BioC error/help response.
  No challenge was bypassed. The successful Vemuri representation remains explicitly
  extracted text, not an original PDF/XML. Taxonomy request metadata was normalized
  to the library allowlist while preserving the original request parameter; failed
  dry-run checks made no maintained mutation.'
- All twenty selected excerpt occurrences match their inspected native representation
  after whitespace normalization, with at most 25 quoted words per publication across
  the record. Every graph edge has primary-source evidence and explicit evidence-tier
  notes. CBORG Tavily, Valency and Context7 budget failures are retained; the available
  public sources, LBNL acquisition/reuse and web tools supplied evidence without a
  paid research call. This is author self-review, with no independent scientific sign-off
  or status promotion. The protected record and wider corpus goal remain outside this
  completed target.
tags:
- microbiology
- aerobic-overflow
- acetate
- primary-evidence
```
