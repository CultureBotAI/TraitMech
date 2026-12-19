# What a change in GC skew can tell us

- Review: 20261219T122319Z-gc-skew-and-replication-landmarks
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T04:53:34Z
- Finished UTC: 2026-12-19T12:23:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The local measure compares two bases on one DNA strand. The graph records where skew changes in bacterial comparisons and why the sign and its interpretation can vary.

## Scope And Provenance

The genomic property, its measurement, supporting microbial comparisons, canonical examples, evidence, history and generated pages.

Selection: This review covers the definition and each edge of the current graph for one descriptor.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 09427ec8fc6335e10a6c54fbb70b82bb91dbf0e4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000097 | data/traits/genomics/gc_skew.yaml | maintained | GC skew |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000097 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000097 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000097 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000097 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000097 | The source check verified the ontology, 10 retained files and 13 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000097 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | traitmech:000097 | 2 absent from abstracts, 11 verified in abstracts. The abstract comparison matched eleven of thirteen passages. Both remaining passages matched body paragraph 7 of the archived SkewDB article, which gives the formula and defines the base counts. |

## Scientific And Domain Assessments

### Distinguish skew from GC content

identity: supported. Targets: traitmech:000097.

Skew compares the difference in counts with their sum. The METPO GC content class concerns the combined fraction. The broader synonym includes asymmetries between other bases.

### Check the bacterial example

graph: supported. Targets: traitmech:000097.

Guanine distribution follows the direction of replication on the Escherichia coli K-12 chromosome. The original cross-species study supplies the complementary observation about the origin and terminus.

### Locate the reported change in sign

graph: supported. Targets: traitmech:000097.

Eight of nine bacteria showed a switch at the origin in the third-position comparison. The authors also describe species where those positions and the full sequence have opposite signs. The region and sites matter.

### Compare the proposed explanations

graph: supported. Targets: traitmech:000097.

Similar GC asymmetries occurred with different inferred spectra. A study of 339 genomes also found a positive correlation missed by a simple mutation model. The analysis of paired genomes did not establish a general rearrangement effect.

### Separate landmark positions from molecular processes

grounding: supported. Targets: traitmech:000097.

The position of an origin is distinct from the initiation of DNA replication. A general hypothesis involving repair does not identify a specific pathway supported at the level of the observed DNA.

### Source coverage and record history

provenance: supported. Targets: traitmech:000097.

The 13 passages used in this assessment matched the original sources. The manifest covers the pinned ontology and 10 external files. External file counts are 9 locally imported with publication pending, 1 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/oxfordjournals.molbev.a025626; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8676740&amp;retmode=xml — Abstract, sentences 1–3 | supports | Lobry reports unequal base frequencies on a single strand and finds that boundaries between compositionally distinct regions coincide with the origin and terminus of replication in a three-species comparison. |
| source-2 | doi:10.1016/s0378-1119(99)00297-8; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=10570985&amp;retmode=xml — Abstract, parity rule and scope of the review | supports | The review distinguishes approximate parity at the scale of a genome from local deviations within strands. It considers both mutation and selection and recognizes that they can act together. |
| source-3 | doi:10.1038/s41597-022-01179-8; https://pmc-oa-opendata.s3.amazonaws.com/PMC8941118.1/PMC8941118.1.xml — Background, paragraph on window size (body paragraph 7, zero-based) | supports | The local difference between G and C counts is divided by their sum. The author discusses sensitivity to the width of the window and distinguishes this representation from the cumulative profile in the database. |
| source-4 | doi:10.1007/pl00006428; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=9847411&amp;retmode=xml — Abstract, opening comparison and final two sentences | supports | The survey reports a sign change in both GC and AT skew at the origin in eight of nine bacterial genomes studied. In some species the sign for third codon positions differs from that for all sites. |
| source-5 | doi:10.1126/science.277.5331.1453; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=9278503&amp;retmode=xml — Abstract, chromosome sequence and replication orientation | supports | The K-12 genome report relates the distribution of guanines to the local direction of replication. The observation supports the strain context of the retained Escherichia coli example. |
| source-6 | doi:10.1101/gr.5525106; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17068325&amp;retmode=xml — Abstract, comparison of seven taxa and interpretation of substitution asymmetries | supports | Each taxon had more G than C on the leading strand in this comparison. The inferred asymmetries varied across taxa and no substitution type had a significant bias in every taxon. |
| source-7 | doi:10.1016/j.jtbi.2008.04.004; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18486155&amp;retmode=xml — Abstract, model prediction and comparison of 339 genomes | supports | The model with only a directional mutation bias missed the positive correlation in coding-sequence skew between strands. Adding a compositional term allowed the model to fit the observation. |
| source-8 | doi:10.1002/jobm.201200252; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=23457112&amp;retmode=xml — Abstract, selection of pairs and comparison | supports | Five pairs of bacterial genomes were selected to contrast the strength of skew within genera. The authors found no direct relation to coding-sequence skew or rearrangement in that comparison. |
| source-9 | doi:10.3389/fmicb.2026.1727296; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=41868380&amp;retmode=xml — Abstract, proposed explanation for bacterial chromosomes | context_only | The authors propose contributions from mutation or DNA repair to bacterial patterns in a paper centered on archaea. |
| source-10 | source:ncbi:taxonomy-genomic-patterns-species-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=562,1423,146919&amp;retmode=xml — Taxon 562, ScientificName and Rank | context_only | NCBI Taxonomy places Escherichia coli (562, canonical example) at species rank. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000127 | supports | METPO:1000127 describes total GC content. The local record compares G with C on a specified strand. Exchanging the two counts reverses the sign of nonzero skew and leaves GC content unchanged. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000025, PATO:0001470 | supports | Composition supplies the two base counts. The signed ratio uses their difference as the numerator and their sum as the denominator. |
| release-go | GO releases/2026-07-26; go.obo — GO:0006260, GO:0006270, GO:0006274, GO:0006281, GO:0070383 | supports | The release identifies molecular processes considered for this descriptor. A process label cannot establish why a pattern occurs in a particular sample. |

## Limits And Additional Notes

- A change of sign does not identify the replication origin in every genome. The comparison of site classes shows why the region and subset must be specified.
- The selected studies do not uniquely attribute a strand difference to one type of substitution, to a particular repair pathway or to the orientation of genes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T122319Z-gc-skew-and-replication-landmarks
kind: record
repository: culturebotai/TraitMech
title: What a change in GC skew can tell us
started_at: '2026-12-18T04:53:34Z'
finished_at: '2026-12-19T12:23:19Z'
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
summary: The local measure compares two bases on one DNA strand. The graph records
  where skew changes in bacterial comparisons and why the sign and its interpretation
  can vary.
source:
  git_revision: 09427ec8fc6335e10a6c54fbb70b82bb91dbf0e4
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
    sha256: cb1824db696e02f9973d50efc8d0a3ff05778b6a38d8362811d35db084742ddc
    role: context
  - path: app/dashboard/priority.json
    sha256: e7f3df629e3583f0d6572d835bdd0627c004b650e46b2345328b2c85a859580c
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/genomics/codon_usage_bias.yaml
    sha256: 40eee07e2e01423e917e32306885b9053334f675e55288963f7b598caada231a
    role: context
  - path: data/traits/genomics/gc_skew.yaml
    sha256: 1163f082358f99601e23c0f0060365e8188c53713727d4d16769a3d12a97f7f4
    role: target
  - path: data/traits/genomics/pangenome_openness.yaml
    sha256: 480b1ba3f4993385fff7f532aef9b3e43cbafec2aca312ff2de6cb83a9674ff3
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
  - path: history/records/gc_skew/2026-12-19T110851Z-codex-cfc32f.yaml
    sha256: cd24ba8d6ca5d5f09ff4019ee6e363740f35cb535718d246ec6d3a5633469f6f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4e23a1a3379d39adc165ff595c2e711a623c1a65e9adb018322a537377e6ac42
    role: context
  - path: pages/category/physiology.html
    sha256: 2f1a159777a283fc1cee3c337d46cb361caa7a5e56e8df772cbc9f6920a71e37
    role: context
  - path: pages/data/traits.json
    sha256: ffc05951bcffa421b4bceedfd5a04df670a0208b6a6747ec7fbea35631b8ef7a
    role: context
  - path: pages/traits/genomics/gc_skew.html
    sha256: f89a71f5cd7f39e2c57b9ecb34ca46dcbc5100db7a852808813342a46e91184c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 7ddb3c5f635e22657170306cf62c628559c57ee7e5bc402bddf973bbbaa5740d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b73dc3d9b1189421a8fafcb0149045d071f4223dea8b5b4a91c7a5154ba94f9a
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 688be57b0b4b47e01296a10c66d02060c195bf2861be3f30b904aadb38b867de
    role: context
  - path: reports/metpo_2026_06_12_release_delta.tsv
    sha256: afe858d2aa0ade08322c7808d5917ff370e069ba02c2642d483342db8e9323ac
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 400144ec19a0a7b80d85abdea4c2a0427bd4384aadd9cccefd096217c81e8697
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 66b3ab27d0a9d6c28a331c43f9e6aba61cdf34d6059a828ecf086a9e02cb0f42
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/gc_skew-causal-research-2026-12-19.md
    sha256: 2fa604b7cc38e98b4f0483cff81e2388bc7cf76dd04badb9d042c3f290f156e9
    role: context
  - path: research/gc_skew-causal-sources-2026-12-19.json
    sha256: 9a6809e80ee5f92ba4b2b4abb4d1dafc61ef929b11ebd6855001b063b3826def
    role: context
  - path: research/traits/ecology/free_living-deep-research-falcon.md
    sha256: a14575f54f8e6e51aa5eb680f05f2a331c4bdc4fc0dd93cd0cc18ccd7e06b40a
    role: context
  - path: research/traits/genomics/codon_usage_bias-deep-research-falcon.md
    sha256: c05bf0d39eaaef2b4c2c0e4f8ecf22ced69ff3e1ac1fb2753be370a6c8823ea0
    role: context
  - path: research/traits/genomics/gc_content-deep-research-falcon.md
    sha256: b59df6fa90c9ec9b6e747ee0fc9f7c34fb4895c33cfe575355fe34215da62bae
    role: context
  - path: research/traits/genomics/gc_high-deep-research-falcon.md
    sha256: 23be16c0bad4cceb49b082e5eb95baee64c42919919eaaf902369f00e5821f18
    role: context
  - path: research/traits/genomics/gc_low-deep-research-falcon.md
    sha256: 634c3bc142f879828dc4fb1599db383001274186d7adea5a5e56e4d20b376ee6
    role: context
  - path: research/traits/genomics/gc_mid1-deep-research-falcon.md
    sha256: c5576c0692fee9d339f2cb23a929c3359ca8e3d8c28ed91126d44f765ce192ad
    role: context
  - path: research/traits/genomics/gc_skew-deep-research-falcon.md
    sha256: aa7376d52a8b305085d2255d5056608ced32a86fd39884d572547d2237799aad
    role: context
  - path: research/traits/genomics/genomic_island-deep-research-falcon.md
    sha256: 4b8f488941d027b7ded38046dc2dcf8234ffea81693aa6166c1b64d5945cdfac
    role: context
  - path: research/traits/genomics/pangenome_openness-deep-research-falcon.md
    sha256: d1173c72e181c7f6dc4ac7b8136303aa6b534e2984a33c6ac582a72407ed0674
    role: context
  - path: research/traits/physiology/copiotrophic-deep-research-falcon.md
    sha256: 2f317d9860bbf33ac74e1c7e594ddf4a1ff33f49346129b104b593b8c167f2dd
    role: context
  - path: research/traits/physiology/heterotrophic-deep-research-falcon.md
    sha256: 9e12fb2940d10ba6dd935746ca310daa01550f053ebdaf20d1b4088f4eca5178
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
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
- kind: maintained
  path: data/traits/genomics/gc_skew.yaml
  target_id: traitmech:000097
  label: GC skew
  ownership_note: Separate measured strand asymmetry from compositional changes near
    replication boundaries. Check whether the cited observations establish the explanations
    proposed for the asymmetry.
scope:
  description: The genomic property, its measurement, supporting microbial comparisons,
    canonical examples, evidence, history and generated pages.
  selection: This review covers the definition and each edge of the current graph
    for one descriptor.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000097
  exclusions:
  - target: Causal generalizations beyond the comparison
    reason: The graph does not infer the pathway responsible for a particular base
      substitution from an observed strand composition.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000097
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000097
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000097
  command: uv run --offline python .temp/causal-20261210/inspect_genomicpatterns_final_v1.py
    genomicpatterns v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000097
  command: uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify genomicpatterns v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 10 retained files and 13 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000097
  command: uv run --offline python .temp/causal-20261210/verify_genomicpatterns_genomics_sources_v1.py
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
  - traitmech:000097
  command: uv run --offline python .temp/causal-20261210/check_genomicpatterns_candidates_v1.py
    genomicpatterns check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 absent from abstracts, 11 verified in abstracts. The abstract comparison
    matched eleven of thirteen passages. Both remaining passages matched body paragraph
    7 of the archived SkewDB article, which gives the formula and defines the base
    counts.
  target_ids:
  - traitmech:000097
  command: just verify-snippets --record .temp/causal-20261210/skewgc-record-draft.yaml
    --out .temp/causal-20261210/skewgc-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1093/oxfordjournals.molbev.a025626
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8676740&retmode=xml
    — Abstract, sentences 1–3
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: Lobry reports unequal base frequencies on a single strand and finds that
    boundaries between compositionally distinct regions coincide with the origin and
    terminus of replication in a three-species comparison.
  snapshot_sha256: 69e288f56de2ca4ff7321e3173f4c42a11a150eb7a65272759175c6633658269
- evidence_id: source-2
  kind: authority
  reference: doi:10.1016/s0378-1119(99)00297-8
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10570985&retmode=xml
    — Abstract, parity rule and scope of the review
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: The review distinguishes approximate parity at the scale of a genome from
    local deviations within strands. It considers both mutation and selection and
    recognizes that they can act together.
  snapshot_sha256: c0f912b826a5d3aaddf55452837a18fc86246f32a384380b1d4f27bc7fe9dd6a
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/s41597-022-01179-8
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8941118.1/PMC8941118.1.xml
    — Background, paragraph on window size (body paragraph 7, zero-based)
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: The local difference between G and C counts is divided by their sum. The
    author discusses sensitivity to the width of the window and distinguishes this
    representation from the cumulative profile in the database.
  snapshot_sha256: 5760ac94fe154d9bed33eccbdd08ae25b497fbb549b6d17d8643fcecbe3d8d74
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1007/pl00006428
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9847411&retmode=xml
    — Abstract, opening comparison and final two sentences
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: The survey reports a sign change in both GC and AT skew at the origin in
    eight of nine bacterial genomes studied. In some species the sign for third codon
    positions differs from that for all sites.
  snapshot_sha256: d0dca83d79b32a64bca481ce0efd059154ed2407dbe2265021243449cc244b18
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1126/science.277.5331.1453
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9278503&retmode=xml
    — Abstract, chromosome sequence and replication orientation
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: The K-12 genome report relates the distribution of guanines to the local
    direction of replication. The observation supports the strain context of the retained
    Escherichia coli example.
  snapshot_sha256: af5acdec922315e6d525851d7e618e2c9e2e7cf3e9b9daa439f9299ae6f543e6
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1101/gr.5525106
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17068325&retmode=xml
    — Abstract, comparison of seven taxa and interpretation of substitution asymmetries
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: Each taxon had more G than C on the leading strand in this comparison.
    The inferred asymmetries varied across taxa and no substitution type had a significant
    bias in every taxon.
  snapshot_sha256: 88ff06a67053a5015af6419c5d09209efbc35849623e1ca55cc5c1090583ec28
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1016/j.jtbi.2008.04.004
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18486155&retmode=xml
    — Abstract, model prediction and comparison of 339 genomes
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: The model with only a directional mutation bias missed the positive correlation
    in coding-sequence skew between strands. Adding a compositional term allowed the
    model to fit the observation.
  snapshot_sha256: 0b44980597117acdbff8e69e7c43b4e3e66c97eb51e60e95ef7ad26ebbeb086c
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1002/jobm.201200252
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23457112&retmode=xml
    — Abstract, selection of pairs and comparison
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: Five pairs of bacterial genomes were selected to contrast the strength
    of skew within genera. The authors found no direct relation to coding-sequence
    skew or rearrangement in that comparison.
  snapshot_sha256: 669c12f6680ea6b4916ce1e7628fd7b049fdba96fa7806103c4af0c3416986a5
- evidence_id: source-9
  kind: authority
  reference: doi:10.3389/fmicb.2026.1727296
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41868380&retmode=xml
    — Abstract, proposed explanation for bacterial chromosomes
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: context_only
  summary: The authors propose contributions from mutation or DNA repair to bacterial
    patterns in a paper centered on archaea.
  snapshot_sha256: 254fad411cf53a7cc5f9f2afa27c9ce78acd8c76035ebc2e4647bc795c87945b
- evidence_id: source-10
  kind: database
  reference: source:ncbi:taxonomy-genomic-patterns-species-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=562,1423,146919&retmode=xml
    — Taxon 562, ScientificName and Rank
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: context_only
  summary: NCBI Taxonomy places Escherichia coli (562, canonical example) at species
    rank.
  snapshot_sha256: 7d9e57a482368ade4db086585d2883ceb71a418012e9a2f61f515df037f297a9
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000127
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: METPO:1000127 describes total GC content. The local record compares G with
    C on a specified strand. Exchanging the two counts reverses the sign of nonzero
    skew and leaves GC content unchanged.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000025, PATO:0001470
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: Composition supplies the two base counts. The signed ratio uses their difference
    as the numerator and their sum as the denominator.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0006260, GO:0006270, GO:0006274, GO:0006281, GO:0070383
  accessed_at: '2026-12-19T11:05:27.703391Z'
  support: supports
  summary: The release identifies molecular processes considered for this descriptor.
    A process label cannot establish why a pattern occurs in a particular sample.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: measurement
  area: identity
  topic: Distinguish skew from GC content
  outcome: supported
  summary: Skew compares the difference in counts with their sum. The METPO GC content
    class concerns the combined fraction. The broader synonym includes asymmetries
    between other bases.
  target_ids:
  - traitmech:000097
  evidence_ids:
  - source-3
  - source-2
  - release-pato
  - release-metpo
- assessment_id: genome
  area: graph
  topic: Check the bacterial example
  outcome: supported
  summary: Guanine distribution follows the direction of replication on the Escherichia
    coli K-12 chromosome. The original cross-species study supplies the complementary
    observation about the origin and terminus.
  target_ids:
  - traitmech:000097
  evidence_ids:
  - source-5
  - source-1
  - source-10
  - release-metpo
- assessment_id: sites
  area: graph
  topic: Locate the reported change in sign
  outcome: supported
  summary: Eight of nine bacteria showed a switch at the origin in the third-position
    comparison. The authors also describe species where those positions and the full
    sequence have opposite signs. The region and sites matter.
  target_ids:
  - traitmech:000097
  evidence_ids:
  - source-4
  - source-3
  - release-metpo
- assessment_id: bias
  area: graph
  topic: Compare the proposed explanations
  outcome: supported
  summary: Similar GC asymmetries occurred with different inferred spectra. A study
    of 339 genomes also found a positive correlation missed by a simple mutation model.
    The analysis of paired genomes did not establish a general rearrangement effect.
  target_ids:
  - traitmech:000097
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - release-metpo
- assessment_id: boundaries
  area: grounding
  topic: Separate landmark positions from molecular processes
  outcome: supported
  summary: The position of an origin is distinct from the initiation of DNA replication.
    A general hypothesis involving repair does not identify a specific pathway supported
    at the level of the observed DNA.
  target_ids:
  - traitmech:000097
  evidence_ids:
  - release-go
  - source-9
  - source-1
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: The 13 passages used in this assessment matched the original sources. The
    manifest covers the pinned ontology and 10 external files. External file counts
    are 9 locally imported with publication pending, 1 awaiting receipt verification.
    Each record has its own event history and a linked source revision. The check
    compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000097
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
  - release-metpo
  - release-pato
  - release-go
findings: []
actions: []
links:
- research/gc_skew-causal-sources-2026-12-19.json
- research/gc_skew-causal-research-2026-12-19.md
- history/records/gc_skew/2026-12-19T110851Z-codex-cfc32f.yaml
limitations:
- A change of sign does not identify the replication origin in every genome. The comparison
  of site classes shows why the region and subset must be specified.
- The selected studies do not uniquely attribute a strand difference to one type of
  substitution, to a particular repair pathway or to the orientation of genes.
tags:
- microbiology
- microbial-genomics
- gc_skew
- primary-evidence
```
