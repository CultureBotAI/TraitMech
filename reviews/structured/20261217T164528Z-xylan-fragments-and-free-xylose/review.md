# How much of a xylan hydrolysate is free xylose?

- Review: 20261217T164528Z-xylan-fragments-and-free-xylose
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T03:30:09Z
- Finished UTC: 2026-12-17T16:45:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

An endoxylanase cleaves the backbone and a beta-xylosidase can release terminal xylose. Different experiments resolve chain length, retention of side groups and regulation of xylanase supply.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98eca2bd2a198577276a1c5d3fb98a60522cd8b2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000113 | data/traits/metabolism/xylan_degradation.yaml | maintained | xylan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000113 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000113 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000113 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000113 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000113 | The source check verified 23 retained files and 20 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000113 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000113 | The live reference check passed for UniProtKB:P23556, UniProtKB:P23552. |
| live-abstract-attempt-1 | failed | False | traitmech:000113 | 20 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000113 | 20 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000113 | 20 unresolved. The original product plots and indexed abstracts were compared separately. The four excerpts cited by PubMed identifier were checked directly against their indexed records. The second review supplies context for the role of glycoside hydrolases. The live abstract service returned timeouts, HTTP 503, HTTP 504 and gateway timeouts across 3 attempts. The final check left 10 references unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### Which carbohydrate is hydrolyzed

identity: supported. Targets: traitmech:000113.

The definition concerns a xylan backbone with variable substituents. The broad lignocellulose review and the genome citation cannot assign individual products. The bibliographic result for the additional Bacteroides enzyme was excluded from reaction evidence.

### How to tell the two gene products apart

grounding: supported. Targets: traitmech:000113.

In the early Caldocellum paper, ORF1 and ORF5 correspond to separate activities. The original XynA quotation skipped a mass value without marking the gap. Its replacement is contiguous. The second paper tests XynA. The XynB entry records uncertainty about the first residue.

### What the endoxylanase releases

graph: supported. Targets: traitmech:000113.

Figure 2A compares the product ladders of two F32 endoxylanases. In Bacteroides ovatus the predominantly soluble activity yielded xylobiose and a membrane-associated activity yielded xylose. These comparisons support alternative product profiles.

### How terminal cleavage changes product length

graph: supported. Targets: traitmech:000113.

Figure 6 compares four short substrates and shows shorter chains during hydrolysis. Figure 7 shows the combined treatment. The text compares it with the endoxylanase alone.

### Why the WSUCF1 result has no matching protein example here

grounding: supported. Targets: traitmech:000113.

The RefSeq record represents a sequence shared across isolates. The UniProt match belongs to SURF-189. The activity measurement remains evidence for the reaction in WSUCF1.

### What carbon availability changes

graph: supported. Targets: traitmech:000113.

The general review describes preferential carbon use. The direct T-6 comparison concerns repression of expression of an extracellular xylanase. It does not demonstrate direct inhibition of an existing enzyme.

### What the esterase contributes

graph: supported. Targets: traitmech:000113.

The text and captions specify beechwood despite an inconsistent substrate name in the abstract. Figure 4 distinguishes free xylose from short chains. Figure 5B reports substituted products. The combinations differ in their effects.

### Source coverage and record history

provenance: supported. Targets: traitmech:000113.

All 20 excerpt occurrences matched the retained sources. The manifest covers 23 files, with 11 locally imported with publication pending, 12 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/aem.56.4.1017-1024.1990; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, protein assignment | supports | The authors tentatively assign XynA activity to ORF1. The molecular mass between the open reading frame designation and the following verb was elided in the previous snippet. A shorter continuous span retains the qualification. |
| source-2 | source:uniprot:p23556-json; https://rest.uniprot.org/uniprotkb/P23556.json — Organism, reference section and mass | context_only | The entry connects both organism names to taxon 44001 and cites PMID 2111111. Its 40,455 Da mass agrees with the open reading frame reported in that article. |
| source-3 | doi:10.1186/s13068-025-02639-0; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11948903/fullTextXML — Abstract and hydrolysates, Figure 3 | supports | The values in the previous graph measure xylose equivalents across X1 through X6. Those values cannot be reported as a yield of free xylose. |
| source-4 | doi:10.1111/j.1757-1707.2009.01004.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, plant wall composition | supports | The abstract describes xylan as the predominant hemicellulose and names its major sugars. |
| source-5 | doi:10.1016/j.crbiot.2024.100191; https://api.crossref.org/works/10.1016/j.crbiot.2024.100191 — Title and DOI | context_only | The title concerns the assignment of an exo role to a Bacteroides ovatus enzyme. |
| source-6 | doi:10.1007/s00253-023-12977-4; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract and key points | context_only | The review lists multiple ways in which bacteria regulate hemicellulase genes. Carbon catabolite repression is one of them. |
| source-7 | pmid:18776029; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, substrate range | context_only | The authors describe hemicellulose fermentation and interpret the genome as encoding a range of polysaccharide hydrolases. |
| source-8 | pmid:1444385; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, carbohydrate source | supports | The authors report use of xylan as a sole carbohydrate source by Bacteroides ovatus. |
| source-9 | source:uniprot:p23552-json; https://rest.uniprot.org/uniprotkb/P23552.json — Nucleotide cross-reference and citation | context_only | The reviewed xynB record points to M34459, protein AAA23063.1 and PMID 2111111. The article assigns beta-xylosidase activity to ORF5. |
| source-10 | doi:10.1128/aem.56.9.2677-2683.1990; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Identity and activity | supports | The authors test the xynA product from the thermophile under its former name and report activity on xylan. |
| source-11 | doi:10.1128/aem.03677-14; https://pmc.ncbi.nlm.nih.gov/articles/PMC4345376/ — Results and Figure 2A legend | supports | The authors report products from two to five units for the F32 XynA comparison. In the F32 XynB comparison the product list includes a monosaccharide as well as oligomers. |
| source-12 | source:pmc:4345376-zam9991160920002-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/292f/4345376/69e65b5c8687/zam9991160920002.jpg — Panel A | context_only | Relative to the marker and the xylan control, lanes 1 and 2 have several bands in the oligosaccharide region. Lanes 3 through 6 have a different pattern with a faint upper band near X1. |
| source-13 | doi:10.1186/s12896-014-0106-8; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4300165/fullTextXML — Protein assignment | supports | The authors distinguish two candidate genes in Geobacillus sp. WSUCF1 and identify WP_020755811 as the source of the tested GH39 enzyme. |
| source-14 | source:pmc:4300165-12896-2014-106-fig6-html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC4300165.1/12896_2014_106_Fig6_HTML.jpg — Figure 6, lanes 1 through 16 | context_only | Bands migrate toward the xylose end of each group of marker sugars over time. Multiple products remain visible, especially in the longer substrate series. The xylobiose lanes have weaker product spots than some of the other groups. |
| source-15 | source:pmc:4300165-12896-2014-106-fig7-html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC4300165.1/12896_2014_106_Fig7_HTML.jpg — Figure 7, time series | context_only | The plotted yield increases across the measurements. The last bar reaches just under 90 percent at 24 hours. The legend identifies the two enzymes and defines yield relative to the theoretical amount of xylose. |
| source-16 | source:uniprot:refseq-wp-020755811-v1-json; https://rest.uniprot.org/uniprotkb/search — Full sequence and RefSeq cross-reference | context_only | The single unreviewed result has the same 503 amino acids as WP_020755811.1. |
| source-17 | source:ncbi:wp-020755811-genpept; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Definition, organism and accession version | context_only | The accession identifies a 503 residue sequence shared across taxa in the genus. The record is explicitly multispecies. |
| source-18 | pmid:25070894; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, extracellular enzyme | supports | The T-6 xylanase yields short substituted products from branched xylan. |
| source-19 | doi:10.1007/s00253-023-12977-4; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10766802/fullTextXML — Carbon catabolite repression, Figure 1C discussion | supports | The earlier excerpt is part of a sentence describing increased transcription in a model without glucose. The authors discuss a general set of genes for nonpreferred substrates. |
| source-20 | doi:10.1016/j.cbpa.2015.10.018; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Rechecked source in the present assessment | supports | The review puts lignocellulose breakdown in a comparative context. The abstract alone cannot assign free xylose production to a particular enzyme. |
| source-21 | source:pmc:11948903-13068-2025-2639-fig4-html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11948903.1/13068_2025_2639_Fig4_HTML.jpg — Figure 4A | context_only | The panel shows higher X1, X2 and X3 concentrations with each esterase than with AnXyn11 alone. The three separate measurements should not be summed and reported as free xylose. |
| source-22 | source:pmc:11948903-13068-2025-2639-fig5-html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11948903.1/13068_2025_2639_Fig5_HTML.jpg — Figure 5B | context_only | The UX and XUX bars increase with each esterase. The X2 comparison with TlGE15 is marked as nonsignificant. The vertical axis is broken. |
| source-23 | source:uniprot:proteome-up000516388-json; https://rest.uniprot.org/proteomes/UP000516388.json — Strain, assembly and chromosome | context_only | The reference proteome identifies SURF-189 and chromosome CP061470. The sequence match to the WSUCF1 paper leads to a record of a different isolate. |

## Limits And Additional Notes

- The same xynB gene name denotes different activities in the Caldicellulosiruptor and F32 papers. The Caldicellulosiruptor XynB entry has two possible translation starts.
- The matching UniProt sequence for WP_020755811.1 belongs to the SURF-189 proteome. It cannot identify the assayed WSUCF1 isolate.
- The CE15 article names birchwood in its abstract. Its methods, results and figures identify the tested material as pretreated beechwood. The response depends on the partner xylanase.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T164528Z-xylan-fragments-and-free-xylose
kind: record
repository: culturebotai/TraitMech
title: How much of a xylan hydrolysate is free xylose?
started_at: '2026-12-17T03:30:09Z'
finished_at: '2026-12-17T16:45:28Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: An endoxylanase cleaves the backbone and a beta-xylosidase can release terminal
  xylose. Different experiments resolve chain length, retention of side groups and
  regulation of xylanase supply.
source:
  git_revision: 98eca2bd2a198577276a1c5d3fb98a60522cd8b2
  state: git_commit
  inputs:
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
    sha256: faba33c228a1e3829fe0dbb39352a24a06a8b40a6748143534f011ae6c3bc5bd
    role: context
  - path: app/dashboard/priority.json
    sha256: 930e174bfa1fbb47d644ceeb10d2978e17e701a62f4e1c2ba24afd92114a5899
    role: context
  - path: app/discussions/data.js
    sha256: b80bccf80f55fc13e66cafccdf965572c3128df2add95093adc68bb781f26024
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/biopolymer_degradation.yaml
    sha256: b5e921fe276ac3dc831267fcc021e7e1d5a88c3fdaeffccd1700cfb2fb43b2e9
    role: context
  - path: data/traits/metabolism/starch_degradation.yaml
    sha256: 3ed9ddcfc7fd4eede0adc9bf7012bb50ac165f7a66e6f2ace595bc89acda96ab
    role: context
  - path: data/traits/metabolism/xylan_degradation.yaml
    sha256: e93433b736794c748aaaceb0e0322eb0d421ed51954e844a9038e3179502a24d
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
  - path: history/infrastructure/backfill_canonical_examples_444/2026-12-17T152248Z-codex-e9681c.yaml
    sha256: 3daa007b02022839b79d04a6e38ed78bda839e6c6d71b4ac2756c723b602bf6b
    role: context
  - path: history/records/xylan_degradation/2026-08-26T091530Z-codex-733d39.yaml
    sha256: 9b4ff762b0c8245c00509dc9cde589aa8b4b18b3bccee6a0e35f9b3e2a742092
    role: context
  - path: history/records/xylan_degradation/2026-12-17T153441Z-codex-1baba7.yaml
    sha256: 1e1d6a132664fc83ab9a988bfa82f7a3c0a4a68efa5a6db17eca1f036ea4cb11
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: e62eca40f292d5d04ea3cd10867134305d3502f6241e1f8ec0c022535163ce86
    role: context
  - path: pages/category/physiology.html
    sha256: f603af90c40c129c7fcfe53398af852b9cabc5e56b6cd21540a0d671d8be6fe3
    role: context
  - path: pages/data/traits.json
    sha256: 76afda7de554ce2bc28a6d7df2c3f5c35076798a4777be770c8f408ae48e0879
    role: context
  - path: pages/traits/metabolism/xylan_degradation.html
    sha256: c639dac9b8d4591688fd1fceff2385d3d4002971b290a7149968005fbc254b07
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 4875e5c347309d00de9677a15dde2018ddd3331d6458da46a15b81d2b641614c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 36c5029c44675c829c130b78b85191e959610f92b7c17933e8dda1a133480427
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a6d039cfee75282a30ae1c3bab39018540cec03cdf3b0afa1f4d34e88f8bd1c6
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5abee419d82ddad92f6a43ae1d221d3aa41aed31906fd9ac5cd4ddd639e551d0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d55f1e2ad43f7627b411e7cb1f0fc55df6b63840ba74a67fdbd1099e3d6764cb
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 5de849dec2af8b022a9c0d4b73d74f40a571f26c1c0b852e89465510f8da10ba
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: dae42b2f36833255169facfd352f4b3161d096ae30e1a9953d898b2027772962
    role: context
  - path: research/alpha_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: 5af2332773b240c544f72a1429aea6d1e3a022a9a037ad778203133d435e8d31
    role: context
  - path: research/traits/metabolism/biopolymer_degradation-deep-research-falcon.md
    sha256: 1176a9ec1d56849c655e4c14ae3d159bdca9b1f013aefea20f976bfa474a005c
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-codex.md
    sha256: aaceaf88c5a6e4be31e0c67ef0d06bc0adfb4718cd394d11974c9afc6505fd1f
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-falcon.md
    sha256: 3a0efac818030dfc8d47176be71fbcb393cc257da4f6cdd9ad5cdba28dfd534a
    role: context
  - path: research/traits/metabolism/lignin_degradation-deep-research-falcon.md
    sha256: 6175a1f3fd53b8a262307c38d1c7d2464756de7def9f76a8fcbd1c180375437f
    role: context
  - path: research/traits/metabolism/starch_degradation-deep-research-falcon.md
    sha256: 70705c733a038b6e150573486f7fbbed05182f5b6fc256100aadf890a7160ef5
    role: context
  - path: research/traits/metabolism/xylan_degradation-deep-research-falcon.md
    sha256: ec113659a273d8c050e75549cfbbf0084d0d5761e1e3977bc3542f20ebdd453e
    role: context
  - path: research/traits/physiology/chemoorganoheterotrophic-deep-research-falcon.md
    sha256: 199ee4c9ac7b6daaf3d1d1febdc1305eab59a2a45c5db4d81345bd07de078db9
    role: context
  - path: research/xylan_degradation-causal-research-2026-12-17.md
    sha256: 5b6eb6d224bba3fb5dbffbba3bb28fee514188f68958349de26f0f8b242b1678
    role: context
  - path: research/xylan_degradation-causal-sources-2026-12-17.json
    sha256: e86512454a9c69e5abe2f7d24deb665032fdc90081c783a4270b158756bacaf3
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261024T025000Z-cycle3-stage5-remediated-records-review/review.yaml
    sha256: e5a486426c0e12e65be815867ce7eb2a06e6f5604967b5124d0ea5ba1e33df1c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_faprotax_metabolic_traits.py
    sha256: 125eed0d037f7bec9299c9aae2d8b04b0f799739e44c51379809269f56b5aa66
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: 4725eff3656bacc93bf520fee5855aed1b6738b7b71f3fa56423ae06a8020522
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/restore_substituted_citations.py
    sha256: 5447850371d2017ff5038f48b5c0f6df8c314652d06f7f69100493da6ffcabce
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
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: 8ccc8714dc1480677ecedb4dcd2ffc84f66049209fd2d9829082bb48d5db2408
    role: context
targets:
- kind: maintained
  path: data/traits/metabolism/xylan_degradation.yaml
  target_id: traitmech:000113
  label: xylan degradation
  ownership_note: Separate measured free xylose from reducing sugar equivalents, resolve
    the endo and exo activities and check the historical taxon of XynA.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000113
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: A yield expressed as xylose equivalents includes contributions from short
      chains. This value alone cannot establish the concentration of free xylose.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000113
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000113
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000113
  command: uv run --offline python .temp/causal-20261210/inspect_polysaccharides_final_v1.py
    polysaccharides v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000113
  command: uv run --offline python .temp/causal-20261210/verify_polysaccharides_products_v1.py
    polysaccharides v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 23 retained files and 20 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000113
  command: uv run --offline python .temp/causal-20261210/verify_polysaccharides_hydrolases_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000113
  command: uv run --offline python .temp/causal-20261210/check_polysaccharides_candidates_v1.py
    polysaccharides check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P23556, UniProtKB:P23552.
  target_ids:
  - traitmech:000113
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/xylpoly-canary-v2 --out .temp/causal-20261210/xylpoly-canary-uniprot-v2.tsv
    --accession P23556 --accession P23552
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 20 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000113
  command: just verify-snippets --record .temp/causal-20261210/xylpoly-record-draft-v2.yaml
    --out .temp/causal-20261210/xylpoly-revised-live-snippets.tsv --delay 64
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 20 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000113
  command: just verify-snippets --record .temp/causal-20261210/xylpoly-record-draft-v2.yaml
    --out .temp/causal-20261210/xylpoly-revised-live-snippets-v2.tsv --delay 136
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 20 unresolved. The original product plots and indexed abstracts were compared
    separately. The four excerpts cited by PubMed identifier were checked directly
    against their indexed records. The second review supplies context for the role
    of glycoside hydrolases. The live abstract service returned timeouts, HTTP 503,
    HTTP 504 and gateway timeouts across 3 attempts. The final check left 10 references
    unresolved. The retained sources provide the evidence for the excerpts.
  target_ids:
  - traitmech:000113
  command: just verify-snippets --record .temp/causal-20261210/xylpoly-record-draft-v2.yaml
    --out .temp/causal-20261210/xylpoly-revised-live-snippets-v3.tsv --delay 208
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/aem.56.4.1017-1024.1990
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, protein
    assignment
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors tentatively assign XynA activity to ORF1. The molecular mass
    between the open reading frame designation and the following verb was elided in
    the previous snippet. A shorter continuous span retains the qualification.
  snapshot_sha256: 91357ea999066c006d9d3683ae933ef3b44978b7148346ca2cf69ce57c94cd43
- evidence_id: source-2
  kind: database
  reference: source:uniprot:p23556-json
  locator: https://rest.uniprot.org/uniprotkb/P23556.json — Organism, reference section
    and mass
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The entry connects both organism names to taxon 44001 and cites PMID 2111111.
    Its 40,455 Da mass agrees with the open reading frame reported in that article.
  snapshot_sha256: 06bee5f7851001e00b979770ee4a848b09c20a77a88d795879dce88365540afe
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1186/s13068-025-02639-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11948903/fullTextXML
    — Abstract and hydrolysates, Figure 3
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The values in the previous graph measure xylose equivalents across X1 through
    X6. Those values cannot be reported as a yield of free xylose.
  snapshot_sha256: 0dcb526995679d335d3499a5e74b69f0f2fc3e72e0698eda7a6f47702a899654
- evidence_id: source-4
  kind: authority
  reference: doi:10.1111/j.1757-1707.2009.01004.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, plant
    wall composition
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The abstract describes xylan as the predominant hemicellulose and names
    its major sugars.
  snapshot_sha256: 57bfb26c0c34c5d5f7b48a80cedd163fd7041a607d752774765f8577ddb62e44
- evidence_id: source-5
  kind: database
  reference: doi:10.1016/j.crbiot.2024.100191
  locator: https://api.crossref.org/works/10.1016/j.crbiot.2024.100191 — Title and
    DOI
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The title concerns the assignment of an exo role to a Bacteroides ovatus
    enzyme.
  snapshot_sha256: 21c01ea72211d82011f12c68a2642cc6243efe559413c3c46a92267103f2773a
- evidence_id: source-6
  kind: authority
  reference: doi:10.1007/s00253-023-12977-4
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract and
    key points
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The review lists multiple ways in which bacteria regulate hemicellulase
    genes. Carbon catabolite repression is one of them.
  snapshot_sha256: 1f6fe42d82090fb614a845d371282527b57e35422d73fc3f68fd9af245e22196
- evidence_id: source-7
  kind: primary_source
  reference: pmid:18776029
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, substrate
    range
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The authors describe hemicellulose fermentation and interpret the genome
    as encoding a range of polysaccharide hydrolases.
  snapshot_sha256: 037872483c39540d6608919f84370791348136d3a2f38972b5e6d5efba7c45ec
- evidence_id: source-8
  kind: primary_source
  reference: pmid:1444385
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, carbohydrate
    source
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors report use of xylan as a sole carbohydrate source by Bacteroides
    ovatus.
  snapshot_sha256: 085ff283fd17ae6bc9f811da6bb7f63820ead3bf1c0c7f5dcdbfab5fb56e9578
- evidence_id: source-9
  kind: database
  reference: source:uniprot:p23552-json
  locator: https://rest.uniprot.org/uniprotkb/P23552.json — Nucleotide cross-reference
    and citation
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The reviewed xynB record points to M34459, protein AAA23063.1 and PMID
    2111111. The article assigns beta-xylosidase activity to ORF5.
  snapshot_sha256: c6fd0a96f45c8da1074053dad2f5da474ed69f5a3d8247c77e527c4389355d6a
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1128/aem.56.9.2677-2683.1990
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Identity and
    activity
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors test the xynA product from the thermophile under its former
    name and report activity on xylan.
  snapshot_sha256: 0ddb7f8b7833124c88beedbe16a5154f68c642fa0ffd63dcba6bff788580fea3
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1128/aem.03677-14
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4345376/ — Results and Figure
    2A legend
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors report products from two to five units for the F32 XynA comparison.
    In the F32 XynB comparison the product list includes a monosaccharide as well
    as oligomers.
  snapshot_sha256: ab6cbd1603c28d537cf89dd868cdedde79beeecda0cd7f7e18be2fd84d1e485b
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:4345376-zam9991160920002-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/292f/4345376/69e65b5c8687/zam9991160920002.jpg
    — Panel A
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: Relative to the marker and the xylan control, lanes 1 and 2 have several
    bands in the oligosaccharide region. Lanes 3 through 6 have a different pattern
    with a faint upper band near X1.
  snapshot_sha256: 03f07498ee5d65bd8da2171234002b0ffb9dc6a2cf88794eab1a268f97e34503
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1186/s12896-014-0106-8
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4300165/fullTextXML
    — Protein assignment
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors distinguish two candidate genes in Geobacillus sp. WSUCF1 and
    identify WP_020755811 as the source of the tested GH39 enzyme.
  snapshot_sha256: df1e03d755b1e9571c58fe47e657b57d4259e4534aa445b4d0dc12a45170f7d3
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:4300165-12896-2014-106-fig6-html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4300165.1/12896_2014_106_Fig6_HTML.jpg
    — Figure 6, lanes 1 through 16
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: Bands migrate toward the xylose end of each group of marker sugars over
    time. Multiple products remain visible, especially in the longer substrate series.
    The xylobiose lanes have weaker product spots than some of the other groups.
  snapshot_sha256: 85b837cd1498571abaf7f60c68f44234d2a156f78fe3972137fc123e5da98ffd
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:4300165-12896-2014-106-fig7-html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4300165.1/12896_2014_106_Fig7_HTML.jpg
    — Figure 7, time series
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The plotted yield increases across the measurements. The last bar reaches
    just under 90 percent at 24 hours. The legend identifies the two enzymes and defines
    yield relative to the theoretical amount of xylose.
  snapshot_sha256: 844bb88e1d6e1a5ee77b370bdae8a10a6fbcffcb93e14ff165aa46dba3935630
- evidence_id: source-16
  kind: database
  reference: source:uniprot:refseq-wp-020755811-v1-json
  locator: https://rest.uniprot.org/uniprotkb/search — Full sequence and RefSeq cross-reference
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The single unreviewed result has the same 503 amino acids as WP_020755811.1.
  snapshot_sha256: 0b215f9749298186f3d3cd79a4b7fba3c114a59cfb272e739b3823e95937fdb0
- evidence_id: source-17
  kind: database
  reference: source:ncbi:wp-020755811-genpept
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Definition,
    organism and accession version
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The accession identifies a 503 residue sequence shared across taxa in the
    genus. The record is explicitly multispecies.
  snapshot_sha256: 7b756d4f616f1e279164bd963f2a544b65e19b8b45610ba7d8168426f37c033a
- evidence_id: source-18
  kind: primary_source
  reference: pmid:25070894
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, extracellular
    enzyme
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The T-6 xylanase yields short substituted products from branched xylan.
  snapshot_sha256: 4a28e7dba33aa440e2bf2dfe8172d3ee5ef9457603d8c1e91da5b88ba8ef796c
- evidence_id: source-19
  kind: authority
  reference: doi:10.1007/s00253-023-12977-4
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10766802/fullTextXML
    — Carbon catabolite repression, Figure 1C discussion
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The earlier excerpt is part of a sentence describing increased transcription
    in a model without glucose. The authors discuss a general set of genes for nonpreferred
    substrates.
  snapshot_sha256: 2acb70b93628889d36fd417b181a5766860722808703eb455ef3e4547bcbd101
- evidence_id: source-20
  kind: authority
  reference: doi:10.1016/j.cbpa.2015.10.018
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Rechecked source
    in the present assessment
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The review puts lignocellulose breakdown in a comparative context. The
    abstract alone cannot assign free xylose production to a particular enzyme.
  snapshot_sha256: ab6cf33cb1d6616ba85550fb7be5b2876ea9ed9a05fe167ecea3306b4aedcc7d
- evidence_id: source-21
  kind: primary_source
  reference: source:pmc:11948903-13068-2025-2639-fig4-html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11948903.1/13068_2025_2639_Fig4_HTML.jpg
    — Figure 4A
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The panel shows higher X1, X2 and X3 concentrations with each esterase
    than with AnXyn11 alone. The three separate measurements should not be summed
    and reported as free xylose.
  snapshot_sha256: 9b512f560952277b0d94357ae1d745eacd2d9af13310ef3dac6e0e374dcab0fb
- evidence_id: source-22
  kind: primary_source
  reference: source:pmc:11948903-13068-2025-2639-fig5-html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11948903.1/13068_2025_2639_Fig5_HTML.jpg
    — Figure 5B
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The UX and XUX bars increase with each esterase. The X2 comparison with
    TlGE15 is marked as nonsignificant. The vertical axis is broken.
  snapshot_sha256: 88faab8cc5152fed6a958d32a5832baa0c7317e2355630afd818600f3b848bc4
- evidence_id: source-23
  kind: database
  reference: source:uniprot:proteome-up000516388-json
  locator: https://rest.uniprot.org/proteomes/UP000516388.json — Strain, assembly
    and chromosome
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The reference proteome identifies SURF-189 and chromosome CP061470. The
    sequence match to the WSUCF1 paper leads to a record of a different isolate.
  snapshot_sha256: 0d2d66386018011e0ef74073b83ababa14beab0e3a35dc55add5c67c152604bb
assessments:
- assessment_id: substrate
  area: identity
  topic: Which carbohydrate is hydrolyzed
  outcome: supported
  summary: The definition concerns a xylan backbone with variable substituents. The
    broad lignocellulose review and the genome citation cannot assign individual products.
    The bibliographic result for the additional Bacteroides enzyme was excluded from
    reaction evidence.
  target_ids:
  - traitmech:000113
  evidence_ids:
  - source-4
  - source-20
  - source-7
  - source-5
- assessment_id: pair
  area: grounding
  topic: How to tell the two gene products apart
  outcome: supported
  summary: In the early Caldocellum paper, ORF1 and ORF5 correspond to separate activities.
    The original XynA quotation skipped a mass value without marking the gap. Its
    replacement is contiguous. The second paper tests XynA. The XynB entry records
    uncertainty about the first residue.
  target_ids:
  - traitmech:000113
  evidence_ids:
  - source-1
  - source-2
  - source-9
  - source-10
- assessment_id: lengths
  area: graph
  topic: What the endoxylanase releases
  outcome: supported
  summary: Figure 2A compares the product ladders of two F32 endoxylanases. In Bacteroides
    ovatus the predominantly soluble activity yielded xylobiose and a membrane-associated
    activity yielded xylose. These comparisons support alternative product profiles.
  target_ids:
  - traitmech:000113
  evidence_ids:
  - source-12
  - source-11
  - source-8
- assessment_id: ends
  area: graph
  topic: How terminal cleavage changes product length
  outcome: supported
  summary: Figure 6 compares four short substrates and shows shorter chains during
    hydrolysis. Figure 7 shows the combined treatment. The text compares it with the
    endoxylanase alone.
  target_ids:
  - traitmech:000113
  evidence_ids:
  - source-13
  - source-14
  - source-15
- assessment_id: lineage
  area: grounding
  topic: Why the WSUCF1 result has no matching protein example here
  outcome: supported
  summary: The RefSeq record represents a sequence shared across isolates. The UniProt
    match belongs to SURF-189. The activity measurement remains evidence for the reaction
    in WSUCF1.
  target_ids:
  - traitmech:000113
  evidence_ids:
  - source-17
  - source-16
  - source-23
  - source-13
- assessment_id: control
  area: graph
  topic: What carbon availability changes
  outcome: supported
  summary: The general review describes preferential carbon use. The direct T-6 comparison
    concerns repression of expression of an extracellular xylanase. It does not demonstrate
    direct inhibition of an existing enzyme.
  target_ids:
  - traitmech:000113
  evidence_ids:
  - source-6
  - source-19
  - source-18
- assessment_id: sidegroups
  area: graph
  topic: What the esterase contributes
  outcome: supported
  summary: The text and captions specify beechwood despite an inconsistent substrate
    name in the abstract. Figure 4 distinguishes free xylose from short chains. Figure
    5B reports substituted products. The combinations differ in their effects.
  target_ids:
  - traitmech:000113
  evidence_ids:
  - source-3
  - source-21
  - source-22
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 20 excerpt occurrences matched the retained sources. The manifest covers
    23 files, with 11 locally imported with publication pending, 12 awaiting receipt
    verification. Each record has its own event history and a linked source revision.
    The check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000113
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
  - source-21
  - source-22
  - source-23
findings: []
actions: []
links:
- research/xylan_degradation-causal-sources-2026-12-17.json
- research/xylan_degradation-causal-research-2026-12-17.md
- history/records/xylan_degradation/2026-12-17T153441Z-codex-1baba7.yaml
limitations:
- The same xynB gene name denotes different activities in the Caldicellulosiruptor
  and F32 papers. The Caldicellulosiruptor XynB entry has two possible translation
  starts.
- The matching UniProt sequence for WP_020755811.1 belongs to the SURF-189 proteome.
  It cannot identify the assayed WSUCF1 isolate.
- The CE15 article names birchwood in its abstract. Its methods, results and figures
  identify the tested material as pretreated beechwood. The response depends on the
  partner xylanase.
tags:
- microbiology
- microbial-physiology
- xylan_degradation
- primary-evidence
```
