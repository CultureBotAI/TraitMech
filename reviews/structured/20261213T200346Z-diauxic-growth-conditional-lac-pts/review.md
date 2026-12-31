# Diauxic growth: conditional bacterial lac/PTS mechanism

- Review: 20261213T200346Z-diauxic-growth-conditional-lac-pts
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T18:45:17Z
- Finished UTC: 2026-12-13T20:03:46Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a conditional lac/PTS branch while separating direct transport inhibition, genetic contributions, inferred feedback and nutrient-switching growth.

## Scope And Provenance

Whole record, seven nodes and seven edges, four protein examples, one qualified laboratory canonical example, definition/evidence, discussions, history and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4473f38ca2f68ec40ee26bdbaf82ae40e4481055.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000704 | data/traits/physiology/diauxic_growth.yaml | maintained | diauxic growth |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000704 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000704 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000704 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000704 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000704 | Seventeen selected objects, exact local library receipts and nineteen bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000704 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000704 | Four reviewed K12 reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Sequential nutrient use and variable lag

identity: supported. Targets: traitmech:000704.

The unchanged phenotype definition is broader than a mandatory growth arrest or glucose-first order. Boulineau separates heterogeneous single-cell responses from externally imposed population switches. George supports acetate-first use, Sandercock extends scope to nitrogen transitions, and Wang supports short or absent yeast lags. Zampar shows that the later nutrient can be ethanol produced during the first phase. Current author-abstract limits and older detailed inspections are distinguished.

### Carrier activity and EIIA inhibition; edges 0–1

graph: supported. Targets: traitmech:000704.

Purified E. coli LacY performs lactose exchange and gradient-driven TDG transport. Mixed Salmonella IIIglc/E. coli carrier experiments support state-dependent inhibition, with binding and transport readouts kept separate. Partial inhibition, orientation and nonspecific binding prevent universal quantitative claims. The E. coli Crr reference is not the assayed Salmonella preparation. Exact GO symport identity also uses native LacY annotation; proton stoichiometry was not measured in the diauxic cultures.

### Inferred transport contribution to repression; edge 2

graph: supported. Targets: traitmech:000704.

The lacYA plasmid bypass in Kimata is a transport-associated perturbation, not an isolated LacY activity manipulation. Aggarwal combines medium-transfer physiology with indirectly estimated allolactose and induction/dilution modeling. Together they support a compressed upstream relation whose intervening feedback steps are explicit. No direct physical inhibition of transcription by transport, direct intracellular inducer assay or universal sufficiency is asserted.

### Conditional Crr, LacI and PtsG contributions; edges 3–5

graph: supported. Targets: traitmech:000704.

Kimata crr loss supports contribution in a defined promoter background; Inada lacI disruption and IPTG remove the reported repression and lag without a rescue or operator-occupancy assay. PtsG loss/complementation and constitutive expression restore specific expression endpoints; the crp/ptsG growth rescue is a separate plotted experiment. Unequal Northern loads, the final lane-caption discrepancy and explicitly unpublished transcription work remain bounded. RO:0004032 does not specify direct action or universal necessity.

### Conditional growth contribution and laboratory example; edge 6

evidence: supported. Targets: traitmech:000704.

W3110 population growth and delayed LacZ induction support a qualified glucose/lactose example. Repression contributes in the tested context, but exogenous cAMP can eliminate visible lag while early repression persists. This counterexample precludes treating repression as sufficient or synonymous with the broader phenotype. Active K12 taxonomy is independently verified and broader than the exact W3110 stock; natural-isolate origin and a constitutive species phenotype are not asserted.

### Protein identity and separate function/process terms

grounding: supported. Targets: traitmech:000704.

All four reviewed K12 references retain native genes, taxon, proteome, versions and retrieval dates. LacI and Crr sequence cautions are preserved. Inspected LacY/RafB, LacI/GalR and EIIA family/domain annotations are broader than the specific proteins; IPR011299 is a domain-level match rather than exact PtsG identity. Reviewed labels avoid erroneous taxon-specific grounding of generic nodes. Locked GO terms identify symport and glucose repression separately, without an exhaustive narrower-family absence claim.

### Native representations, bounded inspections and reproducible checks

provenance: supported. Targets: traitmech:000704.

Seventeen objects represent nine papers and six databases, including three abstract-only papers and duplicate representations of Boulineau and Zampar. Original biochemical/genetic PDF pages were inspected, Kimata OCR quotes checked against pixels, and the Aggarwal main text preserved as tool extraction. Zampar license statements differ between cover and article. Failed access and pending library receipts remain explicit. Nineteen excerpts, guarded curation, append-only history, maintained regeneration, focused live protein audit and exact-source QC passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pone.0061686; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3640066/fullTextXML | supports | Complete main scientific text, six main figure legends and seven supplementary captions; no original pixels, Text S1 equations, raw data or model rerun yet. |
| source-2 | doi:10.1371/journal.pone.0061686; https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0061686&amp;type=printable | supports | All nine native article pages and six main figures visually inspected; no separate supplements or model rerun. |
| source-3 | doi:10.1046/j.1365-2443.1996.24025.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2443.1996.24025.x | supports | All nine pages, seven numbered figures, main text and Methods; no raw data or cited independent protocols. |
| source-4 | doi:10.1002/j.1460-2075.1983.tb01490.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1002%2Fj.1460-2075.1983.tb01490.x | supports | All six pages, four figures, three tables and Methods; no raw data or cited independent protocols. |
| source-5 | doi:10.1073/pnas.94.24.12914; https://pure.uva.nl/ws/files/3432550/2378_24459y.pdf | supports | All eight repository PDF pages: two covers and six complete article pages; all six figures and two tables. Separate labeled OCR, no raw data or unpublished experiments. |
| source-6 | source:web:diauxie-aggarwal2022feedback-pmc-extraction; https://pmc.ncbi.nlm.nih.gov/articles/PMC8943705/ | supports | Complete primary article main text and captions through Conclusions; web extraction only, with indirect-estimation and intervention limits. |
| source-7 | doi:10.1128/jb.164.2.866-871.1985; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3863813%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core | supports | Complete source-qualified MED metadata and author abstract; no fresh full-text, figure, supplement or raw-data inspection in this object. |
| source-8 | doi:10.1128/jb.01571-06; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18055600%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core | supports | Complete source-qualified MED metadata and author abstract; no fresh full-text, figure, supplement or raw-data inspection in this object. |
| source-9 | doi:10.1371/journal.pbio.1002041; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A25626068%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core | supports | Complete source-qualified MED metadata and author abstract; no fresh full-text, figure, supplement or raw-data inspection in this object. |
| source-10 | doi:10.1038/msb.2013.11; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23549479%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core | supports | Complete source-qualified MED metadata and author abstract; no fresh full-text, figure, supplement or raw-data inspection in this object. |
| source-11 | doi:10.1038/msb.2013.11; https://www.research-collection.ethz.ch/server/api/core/bitstreams/766c0502-4276-4126-ab0e-b8d7d69344c9/content | supports | Fourteen pages acquired and rendered; cover, Introduction, temporal-organization Results, culture/measurement/fitting/model Methods and final license read. Pixels inspected on PDF pages 1, 2, 4 (Figure 1), 10 (culture Methods), and 14 (license). Other mechanistic Results/figures and supplements were not comprehensively reassessed. |
| source-12 | source:uniprot:P03023-json; https://rest.uniprot.org/uniprotkb/P03023.json | context_only | Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version, function, relevant modifications/conflicts and GO/InterPro cross-references. |
| source-13 | source:uniprot:P02920-json; https://rest.uniprot.org/uniprotkb/P02920.json | context_only | Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version, function, relevant modifications/conflicts and GO/InterPro cross-references. |
| source-14 | source:uniprot:P69783-json; https://rest.uniprot.org/uniprotkb/P69783.json | context_only | Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version, function, relevant modifications/conflicts and GO/InterPro cross-references. |
| source-15 | source:uniprot:P69786-json; https://rest.uniprot.org/uniprotkb/P69786.json | context_only | Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version, function, relevant modifications/conflicts and GO/InterPro cross-references. |
| source-16 | source:interpro:IPR011299-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011299/ | context_only | Native accession, domain classification, combined-domain description, member signature, GO annotations and literature metadata. |
| source-17 | source:uniprot:taxonomy-83333-json; https://rest.uniprot.org/taxonomy/83333.json | context_only | Active K12 taxon 83333, parent E. coli 562, rank and lineage reread from the exact already inspected native registry object; original retrieval and verified library receipt retained. |

## Limits And Additional Notes

- This seven-node/seven-edge graph is a composite of separate experiments. It does not establish one universal molecular mechanism of diauxie or an end-to-end mechanism in one culture. Conditional repression contributes to the depicted glucose/lactose transition; it is not alone sufficient. Inada Figure 4 retains early repression after exogenous cAMP removes the visible lag.
- Nelson uses Salmonella IIIglc and E. coli T206 LacY. Binding, lactose exchange, TDG countertransport and gradient-driven TDG uptake are distinct readouts. Protein orientation, nonspecific binding and incomplete inhibition limit quantification. No exact E. coli P69783 assay, universal affinity/substrate dependence, intact-cell phosphorylation trace or proton stoichiometry is asserted.
- Inada uses W3110 population turbidity and LacZ activity. lacI disruption and IPTG remove repression/lag, but no rescue or operator-occupancy measurement is shown. crr results are data not shown. Engineered cAMP-independent CRP does not establish that CRP is dispensable in wild type. Imported lactose and the natural inducer allolactose are distinct.
- Kimata uses defined lacL8UV5 promoter backgrounds and a lacYA expression plasmid, not a LacY-only construct. crr disruption, ptsG loss/complementation, crp/cya backgrounds and a plotted crp/ptsG growth rescue are separate comparisons. Endpoints are not complete growth time courses for every genotype. Northern RNA loads differ; Figure 5A has nine lanes but the final caption label repeats 8. Figure 6 is a model, and direct CRP-dependent ptsG transcription is explicitly unpublished.
- The transport-to-repression edge is an explicit upstream inference combining transport-associated bypass and feedback evidence, not a direct physical interaction. Aggarwal uses MG1655 medium transfers and estimates intracellular allolactose indirectly from efflux, uptake corrections and calibration. Main extracted text was inspected; original pixels, supplements and raw data were not. No universal quantitative repression factor, spontaneous depletion experiment or direct intracellular inducer measurement is claimed.
- Boulineau AB460 is an engineered reporter with external microfluidic switching. Length and fluorescence proxies, maturation delay, conditioning cells, recovering-pair selection and lumped LacYZ modeling limit molecular inference. All nine original pages were inspected; prior Text S1 work remains historical. George, Sandercock and Wang were freshly rechecked only as author abstracts, and older full-article checks are not relabeled as new. Acetate-first, nitrogen-source and variable yeast lag remain valid boundaries.
- Zampar FY4 initially receives glucose alone and later consumes produced ethanol. Three independent cultures and extracellular concentration measurements are distinct from differentiated rates and constrained intracellular flux intervals. Selected Results, Methods and Figure 1 were rechecked, with no full reassessment of all mechanistic figures, supplements or model rerun. The ETH cover is generated at download; its license says CC-BY-NC-SA-3.0 while the article says CC-BY-3.0. Both are preserved and rights remain unresolved.
- All four protein examples are reviewed K12 references in UP000000625, not proof of exact historical assay sequences: P03023 entry 216/sequence 3, P02920 208/1, P69783 162/2, P69786 160/1. Native sequence conflicts and initiation cautions are retained in assessments. Specific proteins remain reviewed label only because inspected InterPro matches are broader or partial. Exact GO terms identify separate symport and repression nodes. No exhaustive narrower-family absence claim is made.
- Seventeen selected objects represent nine papers and six database objects. Six papers have inspected main-text representations and three remain author-abstract-only. Extra Boulineau PDF and Zampar abstract objects are not independent replication. Sixteen objects are native source representations and one is a preserved publisher web extraction. Native PDF text, OCR and reading-order derivatives are separately hashed; Kimata quotations were checked against pixels. Nineteen excerpt occurrences match, with no more than 25 quoted words per publication across the record.
- Original bytes, retrieval times and actual library receipts are preserved; pending publication is not shared. A failed generic get does not prove remote absence. Failed XML, TDM and publisher routes, BioC help/error responses and a challenge page returned with PDF-like routing were excluded. No browser challenge was bypassed. CBORG Tavily/Valency/Context7 budget errors are retained; available LBNL acquisition, literature reuse and public web sources supplied the evidence without a paid provider call.
- This is author self-review without independent scientific sign-off or status promotion. Identity, definition/source, parent and prior history remain unchanged. The qualified W3110 phenotype example is a laboratory culture within a broader active K12 taxon. Natural-isolate provenance, other nutrient mechanisms and a complete energy/carbon balance remain unresolved; the wider corpus goal is still incomplete.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T200346Z-diauxic-growth-conditional-lac-pts
kind: record
repository: culturebotai/TraitMech
title: 'Diauxic growth: conditional bacterial lac/PTS mechanism'
started_at: '2026-12-13T18:45:17Z'
finished_at: '2026-12-13T20:03:46Z'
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
summary: Assess a conditional lac/PTS branch while separating direct transport inhibition,
  genetic contributions, inferred feedback and nutrient-switching growth.
source:
  git_revision: 4473f38ca2f68ec40ee26bdbaf82ae40e4481055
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
    sha256: 25c47158c1fdd741437904b2650a14061b3839b549b1335101619289b2e08c75
    role: context
  - path: app/dashboard/priority.json
    sha256: 10163cc7d3a1082231c5d1bb8787dabcf4a9ce61437933e30774e9c1f25a2903
    role: context
  - path: app/discussions/data.js
    sha256: d36551e5dd751c868f2c72532eade308792cc74f909f85d629eeecf8673e2072
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/physiology/diauxic_growth.yaml
    sha256: 583fc57a062b26638991c12b9bf44579306f919e6552acd6b29a7ba8c2b4cea4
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
  - path: history/records/diauxic_growth/2026-12-13T194500Z-codex-533d51.yaml
    sha256: d99217809c8e78cfa17d3d551211641d60b25385be0ddc85911cb384edafba19
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: d53ae9927aed1cce2a5ae668df2b1c014832f0de1055f26d1e2f007c2bbae3a7
    role: context
  - path: pages/category/metabolism.html
    sha256: b9e82f2924fcbafdef9af9cebed2fb82a83bafb85ff5d618e5cff530747fdc5a
    role: context
  - path: pages/data/traits.json
    sha256: ed7dbb148061f3d07714f2c15426781072c8b32cf124f647a0a1e80941016a90
    role: context
  - path: pages/traits/physiology/diauxic_growth.html
    sha256: 6a2a5f16d850537a810b6acf42a0cf69240a8938bf4e5e65c8554618cc99b190
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 95cab781754f7c5293a4bbd2d8751e241cdf43ac21d741ef959abc0dc65c5f98
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0acefdc4b599401c32f12f0446e4691a05c49b1a9884555f85450cf39e08d97a
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: df1c9e8c76d12c13cabe31c4a898f1f7a2e10ac8e6c7e8cc6ce5d6ce703105d6
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2e76a0307980b8eac3fbb5441184b215de935924390dc2aa26e88ecf0d219ff1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 6250d9d10d7ea500848c5b951bd9e64c5b045871e3575695e10f3433764817f5
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: da92d5f2651b80ae3c09433025f9c2d05e3cc7005593761cc3e004810b062b52
    role: context
  - path: research/diauxic_growth-causal-research-2026-12-13.md
    sha256: d1000e9b9d9e3f175fa1c073f9e94290b15118c8dcab4e1857e6843e8a7523f0
    role: context
  - path: research/diauxic_growth-causal-sources-2026-12-13.json
    sha256: cb41622ba819c4fe8353c187687caadaafbf1d003d450458c37ed133cfe47a64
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
- target_id: traitmech:000704
  path: data/traits/physiology/diauxic_growth.yaml
  label: diauxic growth
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, seven nodes and seven edges, four protein examples, one
    qualified laboratory canonical example, definition/evidence, discussions, history
    and affected products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000704
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Current George, Sandercock and Wang inspections are author abstracts.
      Aggarwal original figure pixels, separate supplements, raw data, independent
      model reruns and the remaining Zampar mechanistic figures were not comprehensively
      inspected. Older detailed checks remain historical.
  - target: Universal mechanism and complete accounting
    reason: No universal positive lag, glucose-first order, cAMP-decrease chain, direct
      lactose-LacI ligand edge, exact historical clone equivalence or whole-cell energy/carbon
      budget is asserted.
  - target: Comprehensive correction/retraction surveillance
    reason: The historical 2026-10-11 notice check was not rerun as an exhaustive
      current audit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000704
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000704
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000704
  command: uv run --offline python .temp/causal-20261210/inspect_diauxie_final.py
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
  - traitmech:000704
  command: uv run --offline python .temp/causal-20261210/verify_diauxie_products_v3.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seventeen selected objects, exact local library receipts and nineteen bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000704
  command: uv run --offline python .temp/causal-20261210/amend_diauxie_quote.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000704
  command: uv run --offline python .temp/causal-20261210/check_diauxie_candidate_v3.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Four reviewed K12 reference proteins passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000704
  command: uv run --offline python .temp/causal-20261210/run_diauxie_protein_check_v3.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pone.0061686
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3640066/fullTextXML
  accessed_at: '2026-12-13T19:33:23.009550Z'
  support: supports
  summary: Complete main scientific text, six main figure legends and seven supplementary
    captions; no original pixels, Text S1 equations, raw data or model rerun yet.
  snapshot_sha256: 2e053fd4dd6d5f9985d9698b1a116871788eec7f42535a0c4a9f1b500e29c767
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pone.0061686
  locator: https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0061686&type=printable
  accessed_at: '2026-12-13T19:33:23.021791Z'
  support: supports
  summary: All nine native article pages and six main figures visually inspected;
    no separate supplements or model rerun.
  snapshot_sha256: 1288f9e4e969e35d5134f252bccbc0ba462d910a862e0955a801ca4717163b2f
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1046/j.1365-2443.1996.24025.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2443.1996.24025.x
  accessed_at: '2026-12-13T19:33:23.029121Z'
  support: supports
  summary: All nine pages, seven numbered figures, main text and Methods; no raw data
    or cited independent protocols.
  snapshot_sha256: a11e1124261ff7d4ac4ddf585449be3415aba7d300b5fe9904ce0a668baa8dda
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1002/j.1460-2075.1983.tb01490.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1002%2Fj.1460-2075.1983.tb01490.x
  accessed_at: '2026-12-13T19:33:23.040655Z'
  support: supports
  summary: All six pages, four figures, three tables and Methods; no raw data or cited
    independent protocols.
  snapshot_sha256: db77e5f2527521d2fef220b953963cd6eb77659c876f36b487a6739abdc0d38b
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1073/pnas.94.24.12914
  locator: https://pure.uva.nl/ws/files/3432550/2378_24459y.pdf
  accessed_at: '2026-12-13T19:33:23.050677Z'
  support: supports
  summary: 'All eight repository PDF pages: two covers and six complete article pages;
    all six figures and two tables. Separate labeled OCR, no raw data or unpublished
    experiments.'
  snapshot_sha256: 50cd13a922b7f596f226cd63873dee3646e375daeac783be7340e188565dc32b
- evidence_id: source-6
  kind: primary_source
  reference: source:web:diauxie-aggarwal2022feedback-pmc-extraction
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8943705/
  accessed_at: '2026-12-13T19:33:23.052460Z'
  support: supports
  summary: Complete primary article main text and captions through Conclusions; web
    extraction only, with indirect-estimation and intervention limits.
  snapshot_sha256: 54a15b7f94772f782de9b04bbbad5d4a19dcabf422ec30a8ba2019a803caf0be
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/jb.164.2.866-871.1985
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3863813%20AND%20SRC%3AMED&format=json&resultType=core
  accessed_at: '2026-12-13T19:33:23.053439Z'
  support: supports
  summary: Complete source-qualified MED metadata and author abstract; no fresh full-text,
    figure, supplement or raw-data inspection in this object.
  snapshot_sha256: af90422b9be8e3070cae700ef7498b84d47bad522914b39e15a7cef3ff97cf83
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1128/jb.01571-06
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18055600%20AND%20SRC%3AMED&format=json&resultType=core
  accessed_at: '2026-12-13T19:33:23.055005Z'
  support: supports
  summary: Complete source-qualified MED metadata and author abstract; no fresh full-text,
    figure, supplement or raw-data inspection in this object.
  snapshot_sha256: 98999086e5cb82c8ca20fc45136adf58bebefc440de76fc3ec475597ea4902c2
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1002041
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A25626068%20AND%20SRC%3AMED&format=json&resultType=core
  accessed_at: '2026-12-13T19:33:23.056832Z'
  support: supports
  summary: Complete source-qualified MED metadata and author abstract; no fresh full-text,
    figure, supplement or raw-data inspection in this object.
  snapshot_sha256: 28bc5eb416dc3be0743930ea78f4015b7feb09d95bfcb5ad497b1af29831dfd3
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1038/msb.2013.11
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23549479%20AND%20SRC%3AMED&format=json&resultType=core
  accessed_at: '2026-12-13T19:33:23.058052Z'
  support: supports
  summary: Complete source-qualified MED metadata and author abstract; no fresh full-text,
    figure, supplement or raw-data inspection in this object.
  snapshot_sha256: 50ffec00ef87669ee484bbde902d0deb17bf4fe3637b95d5056a247bde05fdd8
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1038/msb.2013.11
  locator: https://www.research-collection.ethz.ch/server/api/core/bitstreams/766c0502-4276-4126-ab0e-b8d7d69344c9/content
  accessed_at: '2026-12-13T19:33:23.062816Z'
  support: supports
  summary: Fourteen pages acquired and rendered; cover, Introduction, temporal-organization
    Results, culture/measurement/fitting/model Methods and final license read. Pixels
    inspected on PDF pages 1, 2, 4 (Figure 1), 10 (culture Methods), and 14 (license).
    Other mechanistic Results/figures and supplements were not comprehensively reassessed.
  snapshot_sha256: 9bcb103c2557d5b9aaf55b40de23730c5a157853e3f9e6db14f6492b490cc2e0
- evidence_id: source-12
  kind: database
  reference: source:uniprot:P03023-json
  locator: https://rest.uniprot.org/uniprotkb/P03023.json
  accessed_at: '2026-12-13T19:33:23.064015Z'
  support: context_only
  summary: Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version,
    function, relevant modifications/conflicts and GO/InterPro cross-references.
  snapshot_sha256: e1fe02dd34731138b2445361ad66489a1d06ed7cf107f99d7b47dd605f9ba1a2
- evidence_id: source-13
  kind: database
  reference: source:uniprot:P02920-json
  locator: https://rest.uniprot.org/uniprotkb/P02920.json
  accessed_at: '2026-12-13T19:33:23.065364Z'
  support: context_only
  summary: Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version,
    function, relevant modifications/conflicts and GO/InterPro cross-references.
  snapshot_sha256: a18d6c4b56b681373f1b0ef6246562479fd50c38ebf525dd1ca92ccfd9865c0a
- evidence_id: source-14
  kind: database
  reference: source:uniprot:P69783-json
  locator: https://rest.uniprot.org/uniprotkb/P69783.json
  accessed_at: '2026-12-13T19:33:23.067113Z'
  support: context_only
  summary: Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version,
    function, relevant modifications/conflicts and GO/InterPro cross-references.
  snapshot_sha256: 1d77d8975fbff60a7c7fc727eeb2d8ecfa3b4d6edd85bf335dadd49d69dcb9c6
- evidence_id: source-15
  kind: database
  reference: source:uniprot:P69786-json
  locator: https://rest.uniprot.org/uniprotkb/P69786.json
  accessed_at: '2026-12-13T19:33:23.068722Z'
  support: context_only
  summary: Native accession, reviewed status, gene/loci, K12 taxon/proteome, sequence/version,
    function, relevant modifications/conflicts and GO/InterPro cross-references.
  snapshot_sha256: 6d07c4af7fc35ca89c3ee609ae09d8aeff4693e9407fdedbfc32055bd999ce03
- evidence_id: source-16
  kind: database
  reference: source:interpro:IPR011299-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011299/
  accessed_at: '2026-12-13T19:33:23.071405Z'
  support: context_only
  summary: Native accession, domain classification, combined-domain description, member
    signature, GO annotations and literature metadata.
  snapshot_sha256: e4fc6de5a029bef2f294e525e7cdb80f4e09e2156eb23cccd114f677522f015d
- evidence_id: source-17
  kind: database
  reference: source:uniprot:taxonomy-83333-json
  locator: https://rest.uniprot.org/taxonomy/83333.json
  accessed_at: '2026-12-13T19:33:23.072730Z'
  support: context_only
  summary: Active K12 taxon 83333, parent E. coli 562, rank and lineage reread from
    the exact already inspected native registry object; original retrieval and verified
    library receipt retained.
  snapshot_sha256: 83c59ae9694d1874b8a175d7ce7608f77f5688d35adf307a0859dbb20f9e1c17
assessments:
- assessment_id: identity
  area: identity
  topic: Sequential nutrient use and variable lag
  outcome: supported
  summary: The unchanged phenotype definition is broader than a mandatory growth arrest
    or glucose-first order. Boulineau separates heterogeneous single-cell responses
    from externally imposed population switches. George supports acetate-first use,
    Sandercock extends scope to nitrogen transitions, and Wang supports short or absent
    yeast lags. Zampar shows that the later nutrient can be ethanol produced during
    the first phase. Current author-abstract limits and older detailed inspections
    are distinguished.
  target_ids:
  - traitmech:000704
  evidence_ids:
  - source-1
  - source-2
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
- assessment_id: transport
  area: graph
  topic: Carrier activity and EIIA inhibition; edges 0–1
  outcome: supported
  summary: Purified E. coli LacY performs lactose exchange and gradient-driven TDG
    transport. Mixed Salmonella IIIglc/E. coli carrier experiments support state-dependent
    inhibition, with binding and transport readouts kept separate. Partial inhibition,
    orientation and nonspecific binding prevent universal quantitative claims. The
    E. coli Crr reference is not the assayed Salmonella preparation. Exact GO symport
    identity also uses native LacY annotation; proton stoichiometry was not measured
    in the diauxic cultures.
  target_ids:
  - traitmech:000704
  evidence_ids:
  - source-4
  - source-13
  - source-14
- assessment_id: feedback
  area: graph
  topic: Inferred transport contribution to repression; edge 2
  outcome: supported
  summary: The lacYA plasmid bypass in Kimata is a transport-associated perturbation,
    not an isolated LacY activity manipulation. Aggarwal combines medium-transfer
    physiology with indirectly estimated allolactose and induction/dilution modeling.
    Together they support a compressed upstream relation whose intervening feedback
    steps are explicit. No direct physical inhibition of transcription by transport,
    direct intracellular inducer assay or universal sufficiency is asserted.
  target_ids:
  - traitmech:000704
  evidence_ids:
  - source-5
  - source-6
- assessment_id: genetic-contributions
  area: graph
  topic: Conditional Crr, LacI and PtsG contributions; edges 3–5
  outcome: supported
  summary: Kimata crr loss supports contribution in a defined promoter background;
    Inada lacI disruption and IPTG remove the reported repression and lag without
    a rescue or operator-occupancy assay. PtsG loss/complementation and constitutive
    expression restore specific expression endpoints; the crp/ptsG growth rescue is
    a separate plotted experiment. Unequal Northern loads, the final lane-caption
    discrepancy and explicitly unpublished transcription work remain bounded. RO:0004032
    does not specify direct action or universal necessity.
  target_ids:
  - traitmech:000704
  evidence_ids:
  - source-5
  - source-3
  - source-6
- assessment_id: phenotype-context
  area: evidence
  topic: Conditional growth contribution and laboratory example; edge 6
  outcome: supported
  summary: W3110 population growth and delayed LacZ induction support a qualified
    glucose/lactose example. Repression contributes in the tested context, but exogenous
    cAMP can eliminate visible lag while early repression persists. This counterexample
    precludes treating repression as sufficient or synonymous with the broader phenotype.
    Active K12 taxonomy is independently verified and broader than the exact W3110
    stock; natural-isolate origin and a constitutive species phenotype are not asserted.
  target_ids:
  - traitmech:000704
  evidence_ids:
  - source-3
  - source-17
- assessment_id: grounding
  area: grounding
  topic: Protein identity and separate function/process terms
  outcome: supported
  summary: All four reviewed K12 references retain native genes, taxon, proteome,
    versions and retrieval dates. LacI and Crr sequence cautions are preserved. Inspected
    LacY/RafB, LacI/GalR and EIIA family/domain annotations are broader than the specific
    proteins; IPR011299 is a domain-level match rather than exact PtsG identity. Reviewed
    labels avoid erroneous taxon-specific grounding of generic nodes. Locked GO terms
    identify symport and glucose repression separately, without an exhaustive narrower-family
    absence claim.
  target_ids:
  - traitmech:000704
  evidence_ids:
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
- assessment_id: provenance
  area: provenance
  topic: Native representations, bounded inspections and reproducible checks
  outcome: supported
  summary: Seventeen objects represent nine papers and six databases, including three
    abstract-only papers and duplicate representations of Boulineau and Zampar. Original
    biochemical/genetic PDF pages were inspected, Kimata OCR quotes checked against
    pixels, and the Aggarwal main text preserved as tool extraction. Zampar license
    statements differ between cover and article. Failed access and pending library
    receipts remain explicit. Nineteen excerpts, guarded curation, append-only history,
    maintained regeneration, focused live protein audit and exact-source QC passed.
    This is author self-review.
  target_ids:
  - traitmech:000704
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
- research/diauxic_growth-causal-sources-2026-12-13.json
- research/diauxic_growth-causal-research-2026-12-13.md
- history/records/diauxic_growth/2026-12-13T194500Z-codex-533d51.yaml
limitations:
- This seven-node/seven-edge graph is a composite of separate experiments. It does
  not establish one universal molecular mechanism of diauxie or an end-to-end mechanism
  in one culture. Conditional repression contributes to the depicted glucose/lactose
  transition; it is not alone sufficient. Inada Figure 4 retains early repression
  after exogenous cAMP removes the visible lag.
- Nelson uses Salmonella IIIglc and E. coli T206 LacY. Binding, lactose exchange,
  TDG countertransport and gradient-driven TDG uptake are distinct readouts. Protein
  orientation, nonspecific binding and incomplete inhibition limit quantification.
  No exact E. coli P69783 assay, universal affinity/substrate dependence, intact-cell
  phosphorylation trace or proton stoichiometry is asserted.
- Inada uses W3110 population turbidity and LacZ activity. lacI disruption and IPTG
  remove repression/lag, but no rescue or operator-occupancy measurement is shown.
  crr results are data not shown. Engineered cAMP-independent CRP does not establish
  that CRP is dispensable in wild type. Imported lactose and the natural inducer allolactose
  are distinct.
- Kimata uses defined lacL8UV5 promoter backgrounds and a lacYA expression plasmid,
  not a LacY-only construct. crr disruption, ptsG loss/complementation, crp/cya backgrounds
  and a plotted crp/ptsG growth rescue are separate comparisons. Endpoints are not
  complete growth time courses for every genotype. Northern RNA loads differ; Figure
  5A has nine lanes but the final caption label repeats 8. Figure 6 is a model, and
  direct CRP-dependent ptsG transcription is explicitly unpublished.
- The transport-to-repression edge is an explicit upstream inference combining transport-associated
  bypass and feedback evidence, not a direct physical interaction. Aggarwal uses MG1655
  medium transfers and estimates intracellular allolactose indirectly from efflux,
  uptake corrections and calibration. Main extracted text was inspected; original
  pixels, supplements and raw data were not. No universal quantitative repression
  factor, spontaneous depletion experiment or direct intracellular inducer measurement
  is claimed.
- Boulineau AB460 is an engineered reporter with external microfluidic switching.
  Length and fluorescence proxies, maturation delay, conditioning cells, recovering-pair
  selection and lumped LacYZ modeling limit molecular inference. All nine original
  pages were inspected; prior Text S1 work remains historical. George, Sandercock
  and Wang were freshly rechecked only as author abstracts, and older full-article
  checks are not relabeled as new. Acetate-first, nitrogen-source and variable yeast
  lag remain valid boundaries.
- Zampar FY4 initially receives glucose alone and later consumes produced ethanol.
  Three independent cultures and extracellular concentration measurements are distinct
  from differentiated rates and constrained intracellular flux intervals. Selected
  Results, Methods and Figure 1 were rechecked, with no full reassessment of all mechanistic
  figures, supplements or model rerun. The ETH cover is generated at download; its
  license says CC-BY-NC-SA-3.0 while the article says CC-BY-3.0. Both are preserved
  and rights remain unresolved.
- 'All four protein examples are reviewed K12 references in UP000000625, not proof
  of exact historical assay sequences: P03023 entry 216/sequence 3, P02920 208/1,
  P69783 162/2, P69786 160/1. Native sequence conflicts and initiation cautions are
  retained in assessments. Specific proteins remain reviewed label only because inspected
  InterPro matches are broader or partial. Exact GO terms identify separate symport
  and repression nodes. No exhaustive narrower-family absence claim is made.'
- Seventeen selected objects represent nine papers and six database objects. Six papers
  have inspected main-text representations and three remain author-abstract-only.
  Extra Boulineau PDF and Zampar abstract objects are not independent replication.
  Sixteen objects are native source representations and one is a preserved publisher
  web extraction. Native PDF text, OCR and reading-order derivatives are separately
  hashed; Kimata quotations were checked against pixels. Nineteen excerpt occurrences
  match, with no more than 25 quoted words per publication across the record.
- Original bytes, retrieval times and actual library receipts are preserved; pending
  publication is not shared. A failed generic get does not prove remote absence. Failed
  XML, TDM and publisher routes, BioC help/error responses and a challenge page returned
  with PDF-like routing were excluded. No browser challenge was bypassed. CBORG Tavily/Valency/Context7
  budget errors are retained; available LBNL acquisition, literature reuse and public
  web sources supplied the evidence without a paid provider call.
- This is author self-review without independent scientific sign-off or status promotion.
  Identity, definition/source, parent and prior history remain unchanged. The qualified
  W3110 phenotype example is a laboratory culture within a broader active K12 taxon.
  Natural-isolate provenance, other nutrient mechanisms and a complete energy/carbon
  balance remain unresolved; the wider corpus goal is still incomplete.
tags:
- microbiology
- diauxic-growth
- lac-operon
- primary-evidence
```
