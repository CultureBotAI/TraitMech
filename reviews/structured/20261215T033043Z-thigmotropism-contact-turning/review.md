# Thigmotropism: channel and regulator contributions to contact turning

- Review: 20261215T033043Z-thigmotropism-contact-turning
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T02:30:05Z
- Finished UTC: 2026-12-15T03:30:43Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess four genetic contributions to contact turning, two separately supported uptake contributions, an explicitly inferred signaling bridge and phenotype realization.

## Scope And Provenance

Whole record, seven nodes and eight edges, four qualified protein references, one species-level laboratory exemplar, four freshly rechecked root excerpts, discussions, both histories and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 164498427e2dd815aa277e432b6962d871818bb6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000594 | data/traits/physiology/thigmotropism.yaml | maintained | thigmotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000594 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000594 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000594 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000594 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000594 | Fifteen selected native objects, actual library receipts and sixteen literal excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000594 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000594 | Four qualified SC5314 references, one reviewed and three unreviewed passed the live audit with explicit historical construct limits. |
| Bounded live abstract comparison | passed | True | traitmech:000594 | Sixteen occurrences across four references: three verified in abstracts and thirteen inconclusive because they are not in abstracts. Exact retained-original checks verify all sixteen. |

## Scientific And Domain Assessments

### Contact-directed growth preserves phenotype boundaries

identity: supported. Targets: traitmech:000594.

The unchanged definition and phenotype parent distinguish active growth reorientation from locomotion, passive bending, adhesion alone, thigmodifferentiation and electrical guidance. Original author abstracts freshly support pore contact and ridge responses without proving in-vivo epithelial penetration or excluding all chemical influences.

### Three genetic contributions with restoration controls; edges 3-5

graph: supported. Targets: traitmech:000594.

Original Figure 3A, contact Results and supplementary construction/strain data distinguish CCH1 loss and conditional induction, MID1 loss and reintegration, and FIG1 loss and reintegration. Residual turning precludes universal necessity. The triplicated CCH1 locus, conditional native allele, carbon-source controls and URA3-restored backgrounds are explicit. MID1 induction in the CCH1-deficient double mutant does not restore turning.

### Separate bulk uptake supports import; edges 0-1

graph: supported. Targets: traitmech:000594.

Original Supplementary Figure S2 and Methods support Cch1/Mid1 contributions to bulk 45Ca accumulation in yeast cells after two hours at 30 C. Technical filters and independent experiments are distinguished. Conditional CCH1 restoration uses matched-carbon normalization. This is not single-channel conductance, spatial cytosolic imaging or a contact-exposed hyphal uptake measurement. Fig1 deletion does not reduce accumulation in the tested low-calcium condition.

### Inferred transport connection and phenotype realization; edges 2 and 7

graph: supported. Targets: traitmech:000594.

The channel perturbations and separate uptake results motivate an explicitly inferred import-to-turning edge. Original Figure 4B is a model, not direct gating or calcium-microdomain evidence. The ridge assay scores interactions producing changed growth direction at six hours, with at least 100 interactions per strain in each of three independent experiments. The final edge realizes the phenotype rather than introducing another molecular experiment. Older patch-clamp conductances are not assigned to these genes or uniquely calcium-selective channels.

### Crz1 contribution without an invented pathway order; edge 6

graph: supported. Targets: traitmech:000594.

The CRZ1-null MKY380 stock has attenuated turning in original Figure 3A, without a Crz1-specific restoration shown there. CNA1/CNB1 deletions and FK506 do not reproduce that contact phenotype. The source explicitly leaves relevant Crz1 targets and their position relative to influx unresolved. Its galvanotropic calcineurin requirement is not transferred to thigmotropism.

### Family identity, current references and laboratory exemplar remain separate

grounding: supported. Targets: traitmech:000594.

Native entries and live audits verify Q5A936, A0A1D8PNU4, Q59WR6 and Q5A4H5 with SC5314 taxon 237561, declared versions and UP000000559. CGD named-locus summaries check historical gene names without exact allelic mapping. Native InterPro family types support Mid1/Yam8 and Fig1 groundings; broad C2H2 domains and calcium-channel domains do not replace whole Crz1/Cch1 identities. Independently checked species taxon 5476 identifies the qualified CAI4/CIp10 laboratory phenotype exemplar, not a natural isolate or every experimental stock sequence.

### Mechanical constraint and Rsr1 context are qualitative and bounded

evidence: supported. Targets: traitmech:000594.

Current Thomson native text and captions support contact-induced polarity behavior, mechanical constraint and the distinction between acute tip turning and subapical bending. Spitzenkorper position is not an absolute predictor of direction. No channel-to-Rsr1 order is assigned. Fresh original figures, supplemental DOCX and movies were not acquired; the historical figure/table review is not relabeled. Main versus supplementary-caption force units and differing sample/error summaries remain unresolved, with no numerical threshold curated.

### Original observations, sequence discrepancies and query scope remain explicit

evidence: supported. Targets: traitmech:000594.

Fresh Figure 3 and supplemental S2 pixels distinguish uptake, genetic rescue and strain context. CCH1/MID1/double-mutant yeast growth changes and unplotted hyphal-extension statements are not universal plotted controls. MID1 1677/1641-bp descriptions and RPS1/RPS10 nomenclature remain unresolved. The five-entry protein search is bounded and neither Rsr1 candidate is automatically selected. The Brand cache get failed generically despite a matching local catalog record; exact original/object/receipt checks support reuse without claiming successful get.

### Guarded curation, exact source checks and truthful publication states

provenance: supported. Targets: traitmech:000594.

Fifteen native source objects represent four primary publications and registry evidence. Sixteen literal excerpts, actual selected library records and original hashes were checked; receipt states are {'pending': 14, 'shared': 1}. Failed supplementary acquisitions are not evidence, and pending imports are not shared. Guarded mutation, append-only histories, maintained regeneration, focused live protein validation and exact-source full QC passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.cub.2006.12.043; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1885950/fullTextXML | supports | Read native identity/license, complete Results and Discussion, Conclusion, Experimental Procedures and all four main-figure captions. No original figure pixels or supplemental Experimental Procedures/Figures S1-S2/Table S1 have yet been inspected. Follow-up assessment: For this trait, freshly reread contact-turning, calcium-signaling and uptake Results, assay Methods, original Figures 3-4 and supplemental pages S2-S3. Earlier galvanotropism checks of other images/pages are retained but not relabeled as repeated inspections. Native list found the selected object; get failed generically. Direct verification of the retained original, registered object and receipts supports reuse, not a claimed successful get. |
| source-2 | source:pmc:PMC1885950:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1885950/supplementaryFiles | supports | Visually inspected all four original main-figure JPEGs and all four original supplemental PDF pages, including both supplemental figures and complete Table S1. Main captions were read in native JATS. PDF text extraction has glyph/unit defects and was checked against pixels; no OCR or raw-data reanalysis was performed. Follow-up assessment: The original Figure 3 and Supplementary Figure S2/Table S1 directly distinguish perturbation, restoration, bulk uptake and construct context. Figure 4 is an explanatory model. |
| source-3 | source:uniprot:Q5A936:json; https://rest.uniprot.org/uniprotkb/Q5A936.json | context_only | Read complete native identity, entry status/versions, organism, gene/locus names, proteome and sequence metadata, cross-references and citation list; compare the two query responses with the exact accession entry. No experimental-stock sequence equivalence or channel gating mechanism is inferred. |
| source-4 | source:cgd:CCH1:locus-html-20261215; https://www.candidagenome.org/cgi-bin/locus.pl | context_only | Read the complete returned original HTML, including title, canonical URL, description, JSON-LD and noscript locus summary. It is a compact server-rendered identity summary; dynamic gene-page tables, allele sequences and detailed annotations were not acquired. |
| source-5 | source:ncbi-gene:3640175:xml-20261215; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read the native Gene-track, Gene-ref, BioSource/taxon/strain/haplotype, protein name, RefSeq product and CGD/UniProt cross-reference sections. No sequence alignment, current allele equivalence or laboratory-stock genotype is established. |
| source-6 | source:ols:GO0098703:json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Read the complete native term response: active identifier, label, definition, exact uptake synonym and biological-process namespace. The ontology specifies a process, not the experimental basis for a causal edge. |
| source-7 | source:uniprot:taxonomy5476:json; https://rest.uniprot.org/taxonomy/5476 | context_only | Read the native taxon identifier, scientific name, active status, species rank, parent/lineage, names and displayed strain list. Taxonomy identifies Candida albicans at species level; it does not establish a phenotype, a natural-isolate status or an exact identity for CAI4/CIp10. |
| source-8 | doi:10.1111/cmi.12369; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4371639/fullTextXML | supports | Read native identity, license, abstract, complete Results/Discussion and Experimental procedures, including captions for all eight main figures. Current original figure pixels, supplemental DOCX tables/figures/methods and movies have not yet been inspected. The existing record describes historical Figure 6/Table S1 checks, which are not relabeled as new inspections. Follow-up assessment: Current native text and all main captions were read. No fresh original figure pixels, DOCX or movies were obtained. Three failed acquisition attempts and a unit discrepancy in native JATS are retained separately. Historical Figure 6/Table S1 checks are not new inspections. |
| source-9 | source:europepmc:MED1287165:core-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search | supports | Read the complete original author abstract, DOI/PMID/title/authors and native full-text link metadata. Full methods, original figures, exact strains, supplements and electrophysiological or statistical raw data were not inspected in this refresh. |
| source-10 | source:europepmc:MED9534238:core-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search | supports | Read the complete original author abstract, DOI/PMID/title/authors and native full-text link metadata. Full methods, original figures, exact strains, supplements and electrophysiological or statistical raw data were not inspected in this refresh. |
| source-11 | source:uniprot:thigmotropism-mid1-fig1-crz1-rsr1:taxonomy-search-20261215; https://rest.uniprot.org/uniprotkb/search | context_only | Read identity, gene/locus names, taxonomy, entry and sequence versions, protein lengths, proteome/GeneID/CGD links, InterPro labels, functional and disruption annotations, sequence-caution fields and cited-publication metadata for all five returned entries. Native sequence equality to historical experimental stocks and all possible database candidates were not established. Follow-up assessment: All five returned candidates were inspected. Four examples in the final graph include three selected entries from this search plus the separately checked Q5A936. Neither Rsr1 candidate is selected; no exhaustive database search or experimental-stock sequence equality is asserted. |
| source-12 | source:interpro:IPR024338-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR024338/ | context_only | Read the complete native entry metadata, formal family type, name, hierarchy, member signatures, description, GO links where supplied and literature metadata. Check the matching family annotation in the selected native Candida protein search. The referenced yeast papers and all family-member sequences were not independently reviewed here. |
| source-13 | source:interpro:IPR016509-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR016509/ | context_only | Read the complete native entry metadata, formal family type, name, hierarchy, member signatures, description, GO links where supplied and literature metadata. Check the matching family annotation in the selected native Candida protein search. The referenced yeast papers and all family-member sequences were not independently reviewed here. |
| source-14 | source:cgd:MID1:locus-html-20261215; https://www.candidagenome.org/cgi-bin/locus.pl | context_only | Read the complete returned original HTML, including title, canonical URL, description, JSON-LD and noscript locus summary. It is a compact server-rendered identity summary; dynamic gene-page tables, allele sequences and detailed annotations were not acquired. |
| source-15 | source:cgd:FIG1:locus-html-20261215; https://www.candidagenome.org/cgi-bin/locus.pl | context_only | Read the complete returned original HTML, including title, canonical URL, description, JSON-LD and noscript locus summary. It is a compact server-rendered identity summary; dynamic gene-page tables, allele sequences and detailed annotations were not acquired. |

## Limits And Additional Notes

- The represented mechanism is a bounded Candida laboratory response, not every fungal or microbial thigmotropic mechanism. Significant residual turning remains after the channel perturbations.
- Cch1 and Mid1 contribute to bulk uptake in a separate yeast-cell tracer assay. Transport-to-contact-turning is explicitly inferred; physical Mid1-to-Cch1 gating, local calcium microdomains, direct conductance and the order of polarity effectors were not measured.
- Fig1 loss attenuates contact turning but does not reduce uptake under the tested low-calcium condition. No Fig1-to-import or vesicle-delivery edge is inferred from another organism's mating biology.
- Crz1 loss attenuates turning, without a Crz1 rescue in original Figure 3. Calcineurin perturbations do not reproduce this thigmotropic defect. Relevant transcriptional targets and their position relative to influx remain unresolved.
- CCH1 required three disruption rounds and a conditionally regulated remaining native allele. MID1 and FIG1 have reintegrated controls. Glucose repression, maltose induction, matched-carbon normalization, URA3 restoration and the source RPS1/RPS10 nomenclature discrepancy remain explicit.
- Current SC5314 protein references are qualified same-gene examples, not demonstrated sequences of all historical CAI4-derived experimental stocks. MID1 coding lengths of 1677 and 1641 bp conflict in the supplement. The species-level laboratory phenotype exemplar does not assert a natural isolate or an invented strain taxon.
- Yeast growth-rate changes and the authors' data-not-shown hyphal-extension statement are distinct from contact-turning measurements. The latter is not claimed as a plotted control for every Fig1/Crz1 comparison. Interaction counts are not independent experimental-replicate counts.
- The older 1992 and 1998 sources were freshly inspected at native author-abstract scope only. The patch-clamp observations are not assigned to Cch1/Mid1 or a uniquely calcium-selective channel.
- Thomson native text and captions provide qualitative mechanical/polarity context. Fresh original figure pixels, the supplemental Word document and movies were not inspected. Archive timeout, HTTP500 retry and publisher HTTP403 do not prove all legal copies are unavailable. Main micronewtons versus supplementary-caption nanonewtons and conflicting sample/error summaries remain unresolved; no numerical force threshold is adopted.
- Rsr1-associated polarity behavior is not converted into an ordered channel-to-Rsr1 pathway, and Spitzenkorper position is not an absolute predictor of direction. The Rsr1 2008 and Cdc42 2014 studies and later fungal-channel work are follow-up leads, not evidence incorporated from search titles.
- A bounded notice search is not exhaustive correction/retraction clearance. Previously recorded CBORG budget failures are retained without claiming new successful calls. No paid provider, independent agent review, human scientific sign-off or raw-data statistical reanalysis was performed.
- Library statuses come from the selected receipts. Durable pending imports are not labeled shared; the failed Brand cache get is not reported as successful reuse through get.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T033043Z-thigmotropism-contact-turning
kind: record
repository: culturebotai/TraitMech
title: 'Thigmotropism: channel and regulator contributions to contact turning'
started_at: '2026-12-15T02:30:05Z'
finished_at: '2026-12-15T03:30:43Z'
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
summary: Assess four genetic contributions to contact turning, two separately supported
  uptake contributions, an explicitly inferred signaling bridge and phenotype realization.
source:
  git_revision: 164498427e2dd815aa277e432b6962d871818bb6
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
    sha256: 11829b6efb81c046cc7a623af6e8d78fe529e429f26acd204c6612d455eaeef7
    role: context
  - path: app/dashboard/priority.json
    sha256: 6bb790eabbfaaa99f8cdb3a44bd8649c14a8a89e33758fbd162ddc236d53b09d
    role: context
  - path: app/discussions/data.js
    sha256: a61e593fe8b5aa46df48b7481699eb571eee52e0d312993d523a26289646eebf
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/galvanotropism.yaml
    sha256: f8d6b804cded8c327829c083b35eceb5b9a8e2c1b0c9ef254714faacf75eb09e
    role: context
  - path: data/traits/physiology/thigmotropism.yaml
    sha256: 1261439153ebe2926becb5fa3da6e7ee1d657d0952fdc8b49409226b69ec661e
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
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
  - path: history/records/thigmotropism/2026-12-15T031311Z-codex-d9cb3c.yaml
    sha256: 2628148dd323932313cde4ecb122fb5b14cef1d60ce3ad9edcbbc290badf78e5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: d9ee9f5d433165adf0967d8a0202078345ecdd284a84e04453e153aa2a50726e
    role: context
  - path: pages/category/physiology.html
    sha256: 98a8606874140c6b921f254817b66f8e7911eabd10e92fe6b4c7f07102e878ba
    role: context
  - path: pages/data/traits.json
    sha256: 7340e94d97f3ffc136324717ced094a3bc0538b83469afd23ed81553f32da534
    role: context
  - path: pages/traits/physiology/thigmotropism.html
    sha256: 14b9a8ba0605365467f862c24c138b31f96ca3211fb22cd0e28ac22dd42370d3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2599339cdadd0563f6db6440070cd545f5be7783bf2d9d57f58e7fbdf2278269
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 086813733f43f654eedf4afa9a331da20c2829325cecb6d610cf8b0c465a047b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 548103d36406dacf874101b4d23a9ad4f34af09ffe6d1f964819fb0fa768af73
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2d4bc557fe4358135fa20f6e67aaafbcd190b0a1a348505bbc72b6bf9d3735dd
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 69f79e67c8cf2aa6091519b630416734f942264b6147599d9619469698fbd672
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 197a24efe85da4e5dfc1a645d763e007af97e0ced6a17d70fbbe6497a50a25fc
    role: context
  - path: research/thigmotropism-causal-research-2026-12-15.md
    sha256: 23daadad4f0a210f4bfe5b6e30756b2e6582825eb130c9ec92dd6acb7629d311
    role: context
  - path: research/thigmotropism-causal-sources-2026-12-15.json
    sha256: 7c57dbfde3a9a8d8736c2c066e3a9fe84c5169cf01d72edfd80bb6fced6105bc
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
- target_id: traitmech:000594
  path: data/traits/physiology/thigmotropism.yaml
  label: thigmotropism
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, seven nodes and eight edges, four qualified protein references,
    one species-level laboratory exemplar, four freshly rechecked root excerpts, discussions,
    both histories and affected products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000594
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Fresh original Thomson figures, supplementary DOCX and movies; original
      full methods and figures for the 1992 and 1998 papers; raw-data reanalysis,
      current allele/stock sequencing and complete literature coverage. Historical
      Figure 6/Table S1 checks remain historical.
  - target: Mechanistic extrapolation
    reason: No directly measured Mid1-to-Cch1 gating, local calcium microdomain, universal
      obligatory sensor, Fig1 uptake dependency, calcineurin requirement, ordered
      Crz1 or channel-to-Rsr1 pathway, quantitative force threshold or host-invasion
      mechanism.
  - target: Comprehensive surveillance
    reason: Bounded notice searches and previously recorded CBORG budget failures
      do not establish exhaustive literature or correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000594
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000594
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000594
  command: uv run --offline python .temp/causal-20261210/inspect_thigmo_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000594
  command: uv run --offline python .temp/causal-20261210/verify_thigmo_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fifteen selected native objects, actual library receipts and sixteen literal
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000594
  command: uv run --offline python .temp/causal-20261210/verify_thigmo_sources.py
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
  - traitmech:000594
  command: uv run --offline python .temp/causal-20261210/check_thigmo_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Four qualified SC5314 references, one reviewed and three unreviewed passed
    the live audit with explicit historical construct limits.
  target_ids:
  - traitmech:000594
  command: uv run --offline python .temp/causal-20261210/run_thigmo_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Bounded live abstract comparison
  status: passed
  required: true
  summary: 'Sixteen occurrences across four references: three verified in abstracts
    and thirteen inconclusive because they are not in abstracts. Exact retained-original
    checks verify all sixteen.'
  target_ids:
  - traitmech:000594
  command: just verify-snippets --record .temp/causal-20261210/thigmo-record-draft.yaml
    --out .temp/causal-20261210/thigmo-live-snippets.tsv
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.cub.2006.12.043
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1885950/fullTextXML
  accessed_at: '2026-12-15T03:06:42.756497Z'
  support: supports
  summary: 'Read native identity/license, complete Results and Discussion, Conclusion,
    Experimental Procedures and all four main-figure captions. No original figure
    pixels or supplemental Experimental Procedures/Figures S1-S2/Table S1 have yet
    been inspected. Follow-up assessment: For this trait, freshly reread contact-turning,
    calcium-signaling and uptake Results, assay Methods, original Figures 3-4 and
    supplemental pages S2-S3. Earlier galvanotropism checks of other images/pages
    are retained but not relabeled as repeated inspections. Native list found the
    selected object; get failed generically. Direct verification of the retained original,
    registered object and receipts supports reuse, not a claimed successful get.'
  snapshot_sha256: 43a6ad0ce755610f234abc1ac743d4d58906d34f47d572cd97b290ace645b2a9
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC1885950:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1885950/supplementaryFiles
  accessed_at: '2026-12-15T03:06:42.759891Z'
  support: supports
  summary: 'Visually inspected all four original main-figure JPEGs and all four original
    supplemental PDF pages, including both supplemental figures and complete Table
    S1. Main captions were read in native JATS. PDF text extraction has glyph/unit
    defects and was checked against pixels; no OCR or raw-data reanalysis was performed.
    Follow-up assessment: The original Figure 3 and Supplementary Figure S2/Table
    S1 directly distinguish perturbation, restoration, bulk uptake and construct context.
    Figure 4 is an explanatory model.'
  snapshot_sha256: 1660d1d049cfafd7d15ba79134452f90f3b0cf94a1df5dd1786c6316aac489dd
- evidence_id: source-3
  kind: database
  reference: source:uniprot:Q5A936:json
  locator: https://rest.uniprot.org/uniprotkb/Q5A936.json
  accessed_at: '2026-12-15T03:06:42.760791Z'
  support: context_only
  summary: Read complete native identity, entry status/versions, organism, gene/locus
    names, proteome and sequence metadata, cross-references and citation list; compare
    the two query responses with the exact accession entry. No experimental-stock
    sequence equivalence or channel gating mechanism is inferred.
  snapshot_sha256: 0e08f8234c00d0679bcbc4a15931b0497f245cd9b153a802aaf6093531920e30
- evidence_id: source-4
  kind: database
  reference: source:cgd:CCH1:locus-html-20261215
  locator: https://www.candidagenome.org/cgi-bin/locus.pl
  accessed_at: '2026-12-15T03:06:42.761557Z'
  support: context_only
  summary: Read the complete returned original HTML, including title, canonical URL,
    description, JSON-LD and noscript locus summary. It is a compact server-rendered
    identity summary; dynamic gene-page tables, allele sequences and detailed annotations
    were not acquired.
  snapshot_sha256: be79b0665d917e26d09d656673b3144cd0fd21d3bf117c7055e6301bfc9f2159
- evidence_id: source-5
  kind: database
  reference: source:ncbi-gene:3640175:xml-20261215
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T03:06:42.762519Z'
  support: context_only
  summary: Read the native Gene-track, Gene-ref, BioSource/taxon/strain/haplotype,
    protein name, RefSeq product and CGD/UniProt cross-reference sections. No sequence
    alignment, current allele equivalence or laboratory-stock genotype is established.
  snapshot_sha256: 7a2f5040fc4c87e0ea163f2570d4ed5ec6eb4a0671eaee59f7b4f5c240f7f001
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0098703:json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-15T03:06:42.763306Z'
  support: context_only
  summary: 'Read the complete native term response: active identifier, label, definition,
    exact uptake synonym and biological-process namespace. The ontology specifies
    a process, not the experimental basis for a causal edge.'
  snapshot_sha256: 0900d87738be4e46798e32105f405ed5e91da77748f63aaeb7db8ca63b941758
- evidence_id: source-7
  kind: database
  reference: source:uniprot:taxonomy5476:json
  locator: https://rest.uniprot.org/taxonomy/5476
  accessed_at: '2026-12-15T03:06:42.764075Z'
  support: context_only
  summary: Read the native taxon identifier, scientific name, active status, species
    rank, parent/lineage, names and displayed strain list. Taxonomy identifies Candida
    albicans at species level; it does not establish a phenotype, a natural-isolate
    status or an exact identity for CAI4/CIp10.
  snapshot_sha256: 0c0ba9b75436e7f654d8e4e397a9fd74450499dfec877cbccc5815d50ab2b80c
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1111/cmi.12369
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4371639/fullTextXML
  accessed_at: '2026-12-15T03:06:42.765567Z'
  support: supports
  summary: 'Read native identity, license, abstract, complete Results/Discussion and
    Experimental procedures, including captions for all eight main figures. Current
    original figure pixels, supplemental DOCX tables/figures/methods and movies have
    not yet been inspected. The existing record describes historical Figure 6/Table
    S1 checks, which are not relabeled as new inspections. Follow-up assessment: Current
    native text and all main captions were read. No fresh original figure pixels,
    DOCX or movies were obtained. Three failed acquisition attempts and a unit discrepancy
    in native JATS are retained separately. Historical Figure 6/Table S1 checks are
    not new inspections.'
  snapshot_sha256: be70809657fd8146ed5b6935fb316d2f24a8e3f978f42c38e3ddba8b7354d713
- evidence_id: source-9
  kind: primary_source
  reference: source:europepmc:MED1287165:core-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  accessed_at: '2026-12-15T03:06:42.766517Z'
  support: supports
  summary: Read the complete original author abstract, DOI/PMID/title/authors and
    native full-text link metadata. Full methods, original figures, exact strains,
    supplements and electrophysiological or statistical raw data were not inspected
    in this refresh.
  snapshot_sha256: 137524c0484942c06090f32d45238bb4f6f8e39aa3d980c691f7c590d788fe75
- evidence_id: source-10
  kind: primary_source
  reference: source:europepmc:MED9534238:core-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  accessed_at: '2026-12-15T03:06:42.767380Z'
  support: supports
  summary: Read the complete original author abstract, DOI/PMID/title/authors and
    native full-text link metadata. Full methods, original figures, exact strains,
    supplements and electrophysiological or statistical raw data were not inspected
    in this refresh.
  snapshot_sha256: c4c1daf829af2d100bdbcaa9834468bf0583d4183e94141043d2f190c415fa27
- evidence_id: source-11
  kind: database
  reference: source:uniprot:thigmotropism-mid1-fig1-crz1-rsr1:taxonomy-search-20261215
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T03:06:42.768630Z'
  support: context_only
  summary: 'Read identity, gene/locus names, taxonomy, entry and sequence versions,
    protein lengths, proteome/GeneID/CGD links, InterPro labels, functional and disruption
    annotations, sequence-caution fields and cited-publication metadata for all five
    returned entries. Native sequence equality to historical experimental stocks and
    all possible database candidates were not established. Follow-up assessment: All
    five returned candidates were inspected. Four examples in the final graph include
    three selected entries from this search plus the separately checked Q5A936. Neither
    Rsr1 candidate is selected; no exhaustive database search or experimental-stock
    sequence equality is asserted.'
  snapshot_sha256: d9e7d837639e94a9f3304d95a7e15416315c036527a2d4d8e3332b5906f43c66
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR024338-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR024338/
  accessed_at: '2026-12-15T03:06:42.769572Z'
  support: context_only
  summary: Read the complete native entry metadata, formal family type, name, hierarchy,
    member signatures, description, GO links where supplied and literature metadata.
    Check the matching family annotation in the selected native Candida protein search.
    The referenced yeast papers and all family-member sequences were not independently
    reviewed here.
  snapshot_sha256: 7e607b3f4603ccc216bd7292c31104d26c1b42434efe320f4ff6751e9f4d8113
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR016509-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR016509/
  accessed_at: '2026-12-15T03:06:42.770367Z'
  support: context_only
  summary: Read the complete native entry metadata, formal family type, name, hierarchy,
    member signatures, description, GO links where supplied and literature metadata.
    Check the matching family annotation in the selected native Candida protein search.
    The referenced yeast papers and all family-member sequences were not independently
    reviewed here.
  snapshot_sha256: 19d0a7549834161094637de9809fd9e79590cf06fa5ffd69fcddb90c43ae3c69
- evidence_id: source-14
  kind: database
  reference: source:cgd:MID1:locus-html-20261215
  locator: https://www.candidagenome.org/cgi-bin/locus.pl
  accessed_at: '2026-12-15T03:06:42.771149Z'
  support: context_only
  summary: Read the complete returned original HTML, including title, canonical URL,
    description, JSON-LD and noscript locus summary. It is a compact server-rendered
    identity summary; dynamic gene-page tables, allele sequences and detailed annotations
    were not acquired.
  snapshot_sha256: 0dda1001707b33966ebf0b3607690a0711ebcf8d64326420b935c5e6275c659e
- evidence_id: source-15
  kind: database
  reference: source:cgd:FIG1:locus-html-20261215
  locator: https://www.candidagenome.org/cgi-bin/locus.pl
  accessed_at: '2026-12-15T03:06:42.771980Z'
  support: context_only
  summary: Read the complete returned original HTML, including title, canonical URL,
    description, JSON-LD and noscript locus summary. It is a compact server-rendered
    identity summary; dynamic gene-page tables, allele sequences and detailed annotations
    were not acquired.
  snapshot_sha256: b409f4b9a1690b6fc26de74a08e5638161ff857be1350a5e2a001851b9b209f1
assessments:
- assessment_id: identity
  area: identity
  topic: Contact-directed growth preserves phenotype boundaries
  outcome: supported
  summary: The unchanged definition and phenotype parent distinguish active growth
    reorientation from locomotion, passive bending, adhesion alone, thigmodifferentiation
    and electrical guidance. Original author abstracts freshly support pore contact
    and ridge responses without proving in-vivo epithelial penetration or excluding
    all chemical influences.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-9
  - source-10
  - source-1
- assessment_id: channel-genetics
  area: graph
  topic: Three genetic contributions with restoration controls; edges 3-5
  outcome: supported
  summary: Original Figure 3A, contact Results and supplementary construction/strain
    data distinguish CCH1 loss and conditional induction, MID1 loss and reintegration,
    and FIG1 loss and reintegration. Residual turning precludes universal necessity.
    The triplicated CCH1 locus, conditional native allele, carbon-source controls
    and URA3-restored backgrounds are explicit. MID1 induction in the CCH1-deficient
    double mutant does not restore turning.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-1
  - source-2
- assessment_id: uptake
  area: graph
  topic: Separate bulk uptake supports import; edges 0-1
  outcome: supported
  summary: Original Supplementary Figure S2 and Methods support Cch1/Mid1 contributions
    to bulk 45Ca accumulation in yeast cells after two hours at 30 C. Technical filters
    and independent experiments are distinguished. Conditional CCH1 restoration uses
    matched-carbon normalization. This is not single-channel conductance, spatial
    cytosolic imaging or a contact-exposed hyphal uptake measurement. Fig1 deletion
    does not reduce accumulation in the tested low-calcium condition.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-1
  - source-2
  - source-6
- assessment_id: inference-realization
  area: graph
  topic: Inferred transport connection and phenotype realization; edges 2 and 7
  outcome: supported
  summary: The channel perturbations and separate uptake results motivate an explicitly
    inferred import-to-turning edge. Original Figure 4B is a model, not direct gating
    or calcium-microdomain evidence. The ridge assay scores interactions producing
    changed growth direction at six hours, with at least 100 interactions per strain
    in each of three independent experiments. The final edge realizes the phenotype
    rather than introducing another molecular experiment. Older patch-clamp conductances
    are not assigned to these genes or uniquely calcium-selective channels.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-1
  - source-2
  - source-10
- assessment_id: crz1
  area: graph
  topic: Crz1 contribution without an invented pathway order; edge 6
  outcome: supported
  summary: The CRZ1-null MKY380 stock has attenuated turning in original Figure 3A,
    without a Crz1-specific restoration shown there. CNA1/CNB1 deletions and FK506
    do not reproduce that contact phenotype. The source explicitly leaves relevant
    Crz1 targets and their position relative to influx unresolved. Its galvanotropic
    calcineurin requirement is not transferred to thigmotropism.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-1
  - source-2
  - source-11
- assessment_id: grounding-examples
  area: grounding
  topic: Family identity, current references and laboratory exemplar remain separate
  outcome: supported
  summary: Native entries and live audits verify Q5A936, A0A1D8PNU4, Q59WR6 and Q5A4H5
    with SC5314 taxon 237561, declared versions and UP000000559. CGD named-locus summaries
    check historical gene names without exact allelic mapping. Native InterPro family
    types support Mid1/Yam8 and Fig1 groundings; broad C2H2 domains and calcium-channel
    domains do not replace whole Crz1/Cch1 identities. Independently checked species
    taxon 5476 identifies the qualified CAI4/CIp10 laboratory phenotype exemplar,
    not a natural isolate or every experimental stock sequence.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-3
  - source-4
  - source-5
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-7
  - source-2
- assessment_id: polarity-context
  area: evidence
  topic: Mechanical constraint and Rsr1 context are qualitative and bounded
  outcome: supported
  summary: Current Thomson native text and captions support contact-induced polarity
    behavior, mechanical constraint and the distinction between acute tip turning
    and subapical bending. Spitzenkorper position is not an absolute predictor of
    direction. No channel-to-Rsr1 order is assigned. Fresh original figures, supplemental
    DOCX and movies were not acquired; the historical figure/table review is not relabeled.
    Main versus supplementary-caption force units and differing sample/error summaries
    remain unresolved, with no numerical threshold curated.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-8
- assessment_id: source-boundaries
  area: evidence
  topic: Original observations, sequence discrepancies and query scope remain explicit
  outcome: supported
  summary: Fresh Figure 3 and supplemental S2 pixels distinguish uptake, genetic rescue
    and strain context. CCH1/MID1/double-mutant yeast growth changes and unplotted
    hyphal-extension statements are not universal plotted controls. MID1 1677/1641-bp
    descriptions and RPS1/RPS10 nomenclature remain unresolved. The five-entry protein
    search is bounded and neither Rsr1 candidate is automatically selected. The Brand
    cache get failed generically despite a matching local catalog record; exact original/object/receipt
    checks support reuse without claiming successful get.
  target_ids:
  - traitmech:000594
  evidence_ids:
  - source-1
  - source-2
  - source-11
  - source-14
  - source-15
- assessment_id: provenance
  area: provenance
  topic: Guarded curation, exact source checks and truthful publication states
  outcome: supported
  summary: 'Fifteen native source objects represent four primary publications and
    registry evidence. Sixteen literal excerpts, actual selected library records and
    original hashes were checked; receipt states are {''pending'': 14, ''shared'':
    1}. Failed supplementary acquisitions are not evidence, and pending imports are
    not shared. Guarded mutation, append-only histories, maintained regeneration,
    focused live protein validation and exact-source full QC passed. This is author
    self-review.'
  target_ids:
  - traitmech:000594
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
- research/thigmotropism-causal-sources-2026-12-15.json
- research/thigmotropism-causal-research-2026-12-15.md
- history/records/thigmotropism/2026-12-15T031311Z-codex-d9cb3c.yaml
limitations:
- The represented mechanism is a bounded Candida laboratory response, not every fungal
  or microbial thigmotropic mechanism. Significant residual turning remains after
  the channel perturbations.
- Cch1 and Mid1 contribute to bulk uptake in a separate yeast-cell tracer assay. Transport-to-contact-turning
  is explicitly inferred; physical Mid1-to-Cch1 gating, local calcium microdomains,
  direct conductance and the order of polarity effectors were not measured.
- Fig1 loss attenuates contact turning but does not reduce uptake under the tested
  low-calcium condition. No Fig1-to-import or vesicle-delivery edge is inferred from
  another organism's mating biology.
- Crz1 loss attenuates turning, without a Crz1 rescue in original Figure 3. Calcineurin
  perturbations do not reproduce this thigmotropic defect. Relevant transcriptional
  targets and their position relative to influx remain unresolved.
- CCH1 required three disruption rounds and a conditionally regulated remaining native
  allele. MID1 and FIG1 have reintegrated controls. Glucose repression, maltose induction,
  matched-carbon normalization, URA3 restoration and the source RPS1/RPS10 nomenclature
  discrepancy remain explicit.
- Current SC5314 protein references are qualified same-gene examples, not demonstrated
  sequences of all historical CAI4-derived experimental stocks. MID1 coding lengths
  of 1677 and 1641 bp conflict in the supplement. The species-level laboratory phenotype
  exemplar does not assert a natural isolate or an invented strain taxon.
- Yeast growth-rate changes and the authors' data-not-shown hyphal-extension statement
  are distinct from contact-turning measurements. The latter is not claimed as a plotted
  control for every Fig1/Crz1 comparison. Interaction counts are not independent experimental-replicate
  counts.
- The older 1992 and 1998 sources were freshly inspected at native author-abstract
  scope only. The patch-clamp observations are not assigned to Cch1/Mid1 or a uniquely
  calcium-selective channel.
- Thomson native text and captions provide qualitative mechanical/polarity context.
  Fresh original figure pixels, the supplemental Word document and movies were not
  inspected. Archive timeout, HTTP500 retry and publisher HTTP403 do not prove all
  legal copies are unavailable. Main micronewtons versus supplementary-caption nanonewtons
  and conflicting sample/error summaries remain unresolved; no numerical force threshold
  is adopted.
- Rsr1-associated polarity behavior is not converted into an ordered channel-to-Rsr1
  pathway, and Spitzenkorper position is not an absolute predictor of direction. The
  Rsr1 2008 and Cdc42 2014 studies and later fungal-channel work are follow-up leads,
  not evidence incorporated from search titles.
- A bounded notice search is not exhaustive correction/retraction clearance. Previously
  recorded CBORG budget failures are retained without claiming new successful calls.
  No paid provider, independent agent review, human scientific sign-off or raw-data
  statistical reanalysis was performed.
- Library statuses come from the selected receipts. Durable pending imports are not
  labeled shared; the failed Brand cache get is not reported as successful reuse through
  get.
tags:
- microbiology
- thigmotropism
- calcium
- primary-evidence
```
