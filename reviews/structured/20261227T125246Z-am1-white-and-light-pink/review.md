# Which AM1 isolates were white?

- Review: 20261227T125246Z-am1-white-and-light-pink
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T12:42:01Z
- Finished UTC: 2026-12-27T12:52:46Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The reports agree on the colony colors but leave four parental assignments in conflict. Other AM1 derivatives still looked light pink after loss of the major carotenoid. The archived protein names do not resolve the cause of white colonies in CM502.

## Scope And Provenance

Review the AM1 example and evidence for the white colony classification, including the comparison with light pink derivatives.

Selection: The prior graph distinguished pigment loss from visible color but did not explain which reports agree on the four additional isolates or which derivatives retain residual color.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d962f1e8da0d3a85219f802415013607235fd138.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1003029 | data/traits/morphology/white_pigmented.yaml | maintained | white pigmented |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1003029 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1003029 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1003029 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1003029 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1003029 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1003029 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1003029 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1003029 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1003029 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | METPO:1003029 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1003029 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1003029 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1003029 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1003029 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1003029 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1003029 | The index contains the new question and six evidence items. The existing 1,073 discussions are unchanged. |
| validate history | passed | True | METPO:1003029 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1003029 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1003029 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1003029 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1003029 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1003029 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1003029 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1003029 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1003029 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1003029 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1003029 | The validator rejected a missing evidence reference and a missing discussion prompt. The record retains all four relationships. The discussion points to the graph. |
| source check | passed | True | METPO:1003029 | Ten excerpts match the sources. Table 1 and the Results give the same colors for the four additional isolates but disagree on their parentage. The protein records leave the historical assignment open. |
| rendered | passed | True | METPO:1003029 | All five nodes and four edges match the revised record. The discussion link and six excerpts match. The priority table is unchanged. |
| taxonomy | passed | True | METPO:1003029 | All 970 examples resolve. The label now matches NCBITaxon:272630. This resolves one label warning and leaves 88 on other records unchanged. |
| qc | passed | True | METPO:1003029 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1003029 | All 131 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1003029 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1003029 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which isolates qualify as white?

identity: supported. Targets: METPO:1003029.

The direct colony descriptions support CM502, CM1263 and CM1266. The authors call the other three isolates pink. Only CM502 serves as the named example of a white derivative in the AM1 background.

### Which parent supplied each pair?

evidence: unknown. Targets: METPO:1003029.

The Results and Table 1 reverse the pairing with CM501 or CM502. I retained the reported colors. The comparison leaves the direction of descent unresolved.

### Does absence of the main product explain a white colony?

graph: supported. Targets: METPO:1003029.

Two derivatives lacked the major carotenoid and retained a pink color. The graph distinguishes a reported loss of pink color from the more general observation that the pigment mixture changed. The edge for white classification now cites the colony observations directly.

### What does the organism identifier establish?

grounding: supported. Targets: METPO:1003029.

NCBITaxon:272630 identifies the AM1 background. The pinned taxonomy lists the older name as a related synonym. The white phenotype applies to individual derivatives. The canonical label now matches the taxonomy.

### Can the historical designation be mapped to a protein?

grounding: unknown. Targets: METPO:1003029.

The three archived protein entries give distinct ordered loci and the same chromosome. None of their cross-references lists AY331188. The 2003 abstract and the later joint citation do not identify which modern entry belongs to the historical observation.

### Do the papers replicate the phenotype independently?

scope: supported. Targets: METPO:1003029.

The 2008 and 2013 reports reuse the same pink and white isolates. The later light pink derivatives resolve a different question about residual color. Their pigment measurements cannot establish the composition in CM502.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/white_pigmented.yaml; AM1 example, graph and discussion | supports | The graph identifies the colony colors of six isolates. The discussion compares two light pink derivatives and keeps the molecular attribution open. |
| prior | reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml; Earlier judgment about strain color and gene names | context_only | The earlier review checked CM501 and CM502 and identified the ambiguity in the historical gene name. It did not resolve a sequence identity. |
| strain | DOI:10.1186/1756-0500-1-1; Marx, Table 1, rows for CM501, CM502 and CM1263 through CM1266 | supports | The strain table describes CM502, CM1263 and CM1266 as white and CM501, CM1264 and CM1265 as pink. CM502 is an isolate of AM1-W. |
| prose | DOI:10.1186/1756-0500-1-1; Marx, Results and Discussion, comparison of four isolates | supports | The prose assigns CM1263 and CM1264 to CM502 and CM1265 and CM1266 to CM501. Table 1 reverses those assignments. The two accounts agree on all four colors. |
| later | DOI:10.1371/journal.pgen.1003427; Carroll et al., description of strains | supports | The study again identifies CM501 as pink and CM502 as white. It attributes the difference to carotenoid production in these same two strains. |
| comparison | DOI:10.1016/j.synbio.2023.08.002; Mo et al., Results for YA3663 and YA3664 and discussion of the earlier studies | supports | Both derivatives lacked compound 1 and appeared light pink. The authors describe other peaks with absorption characteristic of carotenoids. Their discussion cites two studies of colorless derivatives together. |
| initial | DOI:10.1128/AEM.69.12.7563-7566.2003; Van Dien et al., abstract and indexed accession for PMID 14660416 | supports | The abstract distinguishes one candidate associated with color loss from three other candidates. The publication metadata list GenBank AY331188. The abstract lacks the corresponding ordered locus. |
| name | UniProtKB:C5AWW0; Archived AM1 protein record, name and ordered locus | supports | C5AWW0 uses the gene name crtI at MexAM1_META1p3219. The archived entry does not cite the GenBank accession attached to the earlier publication. |
| loci | UniProtKB:C5AZ64; AM1 protein search, entries C5AZ64 and C5AZ69 | supports | C5AZ64 uses ctrI at MexAM1_META1p3665. C5AZ69 corresponds to MexAM1_META1p3670. The same organism and chromosome appear in all three entries. |
| taxon | NCBITaxon:272630; NCBI Taxonomy, 12 July 2026, preferred label and related synonym | supports | The preferred label is Methylorubrum extorquens AM1. The historical name Methylobacterium extorquens AM1 is a related synonym for the same strain background. |

## Limits And Additional Notes

- Marx reports different parental backgrounds for the same two pairs in Table 1 and in the Results. The colors agree. The four derivative labels supply no independent estimate of color frequency.
- The AM1 pigment comparison in Mo et al. concerns other derivatives. Their chromatograms cannot establish the pigment composition of CM502.
- The 2003 source is an indexed abstract with a publication record. The archived protein entries do not link AY331188 to a specific protein. No sequence comparison was made.
- This review used the article text and strain table. It does not include independent inspection of chromatogram images or raw spectra.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T125246Z-am1-white-and-light-pink
kind: record
repository: CultureBotAI/TraitMech
title: Which AM1 isolates were white?
started_at: '2026-12-27T12:42:01Z'
finished_at: '2026-12-27T12:52:46Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the strain table with the primary text
    and checked the pigment comparison, publication metadata, historical names and
    protein annotations.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The reports agree on the colony colors but leave four parental assignments
  in conflict. Other AM1 derivatives still looked light pink after loss of the major
  carotenoid. The archived protein names do not resolve the cause of white colonies
  in CM502.
scope:
  description: Review the AM1 example and evidence for the white colony classification,
    including the comparison with light pink derivatives.
  selection: The prior graph distinguished pigment loss from visible color but did
    not explain which reports agree on the four additional isolates or which derivatives
    retain residual color.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1003029
  exclusions:
  - target: An exact protein assignment for CM502, chromatogram images and raw spectral
      data
    reason: The archived publication and database identifiers do not resolve the protein.
      The pigment comparison uses the published text.
source:
  git_revision: d962f1e8da0d3a85219f802415013607235fd138
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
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
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/dashboard/priority.json
    sha256: 6f10cc664b3645adc8092b4f971c07797bcf1c30c1e0bedda9da4dcbb87dd8f1
    role: context
  - path: app/discussions/data.js
    sha256: 509a586689897a45ddcb9c5c99277afa593b43820a9aab5deac7b2af02db8f91
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 5ca82bffc9e7bef3f22881c05902ef6e67c0f0165ef1f6c84b320eccc29637bf
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/carotenoid_pigmentation.yaml
    sha256: ca2cc47c007dc713fb34592713ae37597cce7ea7e9e992fe4fc3653dcafb48f9
    role: context
  - path: data/traits/morphology/pink_pigmented.yaml
    sha256: d55bf0dd003c205f6fc0e45b55a65e39078da72d9dae4e96dc4224b8231913f8
    role: context
  - path: data/traits/morphology/white_pigmented.yaml
    sha256: de1313e3338f098537acf24d84f80cd741401bc3e3fe4ba4da654273af17da5e
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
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
  - path: history/records/white_pigmented/2026-12-18T112305Z-codex-f03416.yaml
    sha256: bfc8c88eea4849491f7b8a3b83ed92880f5c6bd20223d896bc269c79d6d790b2
    role: context
  - path: history/records/white_pigmented/2026-12-27T124530Z-codex-19446a.yaml
    sha256: eff29234a1d76b8053ed9c499b94e259eaba98e182861f678da5af2ad365f4a3
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4d021ab6971667e3ef679409322113b872fa76930b8dbbed79dda7e957785fb1
    role: context
  - path: pages/category/ecology.html
    sha256: 86c52ad5db6aff9ccf7eb6937710fe71f0efc1d0154ad88f69b160328239e000
    role: context
  - path: pages/category/environment.html
    sha256: 9479d18c91c60f9e47e8acb51efdb0cebd5cf273db3ec6e0f5aa3c2d46eec290
    role: context
  - path: pages/category/genomics.html
    sha256: 2b4f3ae08511e9e80a1f93593a291aa45469dde0f40addba76979cac00433d35
    role: context
  - path: pages/category/metabolism.html
    sha256: fa30abbc3773995967ac8e1898d04d8832d9d3eeb3ea13922ba38fb56ecd6c50
    role: context
  - path: pages/category/morphology.html
    sha256: a728fc7de1fb641e930d7d10216798340691e4257bc1b670537c219633b5ba5f
    role: context
  - path: pages/category/observation.html
    sha256: 10ab336fa35ea28d86d54e24131c6523a6195ff7acf255a111ecf141637bc6ab
    role: context
  - path: pages/category/other.html
    sha256: 56b2f2d7907a17b8ef5dc8eeffb16e5d22e688a7d1c60c62e827ad2218a6f906
    role: context
  - path: pages/category/physiology.html
    sha256: fbbdca66d78f35df759e66bf426805aee93d3a5904f08c0ce855c0f80a4d9da8
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1430d869e0e325bc3ee766729d3d7ab28337e0054b1683eeabe34a26f6e44037
    role: context
  - path: pages/category/upper.html
    sha256: 768bb5758a38dd8dfb6d9975b3887b4ce59331a1760bf52b62d3d10b7fef45e1
    role: context
  - path: pages/data/traits.json
    sha256: 563b49919eab701e28de4400a9988f3be52db671168343bf6d257b691d0d09d0
    role: context
  - path: pages/graph.html
    sha256: b00ee9293fe505dca3cedc637032d2dbbf5f6945e41784efb57cb5ed8983148b
    role: context
  - path: pages/index.html
    sha256: 74c04be63d7a71d8446a4f9b2950be2822d9987bf5c8c71854eb3cdaf71dfc83
    role: context
  - path: pages/map.html
    sha256: 619dc7e45b7381c0e705f58ea635e42b23cad0f7e9fec3381c741ad49abc200e
    role: context
  - path: pages/sequence-map.html
    sha256: ed10c5b0eb2fef25b292c7a5e9893aa5d19d6a649e822bdd7c7bb91a5bf45ed3
    role: context
  - path: pages/traits/morphology/white_pigmented.html
    sha256: bc2bd743d9ac94edeecdeec9f8d97146c8dcd44532e2527a81cfd8533d349214
    role: context
  - path: pages/umap.html
    sha256: b6e3e5fddd0fb402f1d8b9a9cd566a6702dbe8bada356caab8d9d23222e00623
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 14284f4678407cb19c5a724c5b8a35144256a6f34de61ea969144708a7b7a773
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a2a380c26ce77c1b76685c717004b7155a3cb6f5ea5aac529f5aff74d2db6053
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c26ec1a07b71356945fcb85a7f8a1dbbbad8929cb93e2a722528ffc48e2671fc
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1ff7e46a99cd17ab3c0d5e18151c2959ac32d376f7c0adfb3e5b882576b63d3c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 989b974f20bfc8c1c77aa593393029fc8f245cb64162958d332b82ca15589ba6
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/carotenoid_pigmentation-causal-research-2026-12-18.md
    sha256: edd92f23995ffcde217387b5d5f0f2f34e8696fb818f3d7fd15b49eb6c477fd8
    role: context
  - path: research/carotenoid_pigmentation-causal-sources-2026-12-18.json
    sha256: e91077ce398b5431f3c04ecd016e4b819032c2119d750178f690e808143b4c68
    role: context
  - path: research/pink_pigmented-causal-research-2026-12-18.md
    sha256: c9d0f5c0a15985c04c17a40b5d23cd39c64f155884e649158251e0e664ff34e8
    role: context
  - path: research/pink_pigmented-causal-sources-2026-12-18.json
    sha256: 2710fa0991344b75154fef1b76b424ddfdc9ae30d1408e9e107e300acbe9f8ea
    role: context
  - path: research/white_pigmented-am1-research-2026-12-27.md
    sha256: 5bd53451f6530ec4aed49cbe0a6ec7a47bb7bbc27f8c04e32b687f6c4e34558e
    role: context
  - path: research/white_pigmented-am1-sources-2026-12-27.json
    sha256: 25f849987e3e3179fa3ad981233f2bfbba596682e45dbfcc803d97081b540216
    role: context
  - path: research/white_pigmented-causal-research-2026-12-18.md
    sha256: 7aab2417b4780a1873b9ef7a1e7d6c4c6b54d27d3d6efd50dec8fb46837a799c
    role: context
  - path: research/white_pigmented-causal-sources-2026-12-18.json
    sha256: 8b3ff7f58ce6babbddb93e053608b288165a39972d86d6c9f5f3a0ca8c1eb5a0
    role: context
  - path: reviews/structured/20261218T121749Z-pink-color-and-the-am1-pigment/review.yaml
    sha256: 63e2ebce5e72208f1d5910bd3e5fa901f8c91d675609e6d835e70b043510527d
    role: context
  - path: reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.md
    sha256: a731483434b0f9922100979545917e46a831158279e36cba8287e925da2bdee9
    role: context
  - path: reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml
    sha256: a65237b1371a1c0bb4a21ea4d393a732571b541557db52555f58ca3b5e560dc7
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_eukaryotic_flagellar_resorption_trait.py
    sha256: e38fe2b7d91dd7a4d7e2e190b51cb3317094a8c69b2534ed098fb8417b2ae4ba
    role: context
  - path: scripts/add_fungal_appressorium_formation_trait.py
    sha256: fc62b168bc471ee8435ec132473845cfc76b324fcfdad20ab7390367f3628066
    role: context
  - path: scripts/add_fungal_arbuscule_formation_trait.py
    sha256: cf6b652d611c1326259ade640e3a729710d5cce22e6bdd7b59925f87dfce1098
    role: context
  - path: scripts/add_fungal_sclerotium_formation_trait.py
    sha256: 26d84dbf01ff3ea10c835aa6831441a6742097a1c8ea877d6e49b7e0dbeac7a9
    role: context
  - path: scripts/add_gravitropism_trait.py
    sha256: df2a50ede719c008e4315e15d17a750b4e373f1f0c6dc41f6fcb45f5a1cccd30
    role: context
  - path: scripts/add_isogamy_trait.py
    sha256: d83634b5ddf44f53f606e43a3ef47b169bb79d109d9edfe529ad53a02dda7b67
    role: context
  - path: scripts/add_photokinesis_trait.py
    sha256: 5a93e85001bed421a9e0ba1d9eb6f791e0bd17917310c9badf3c322251715154
    role: context
  - path: scripts/add_phototaxis_trait.py
    sha256: c13aa0a8d85f43fc8b20a44b38e7b92255e236b3c1e0d595e4c8f2439b7e5fd7
    role: context
  - path: scripts/add_phototropism_trait.py
    sha256: 0261eef289d46ee0cf2e0b03b76cb24e1167c904a0e1f615da27aa44dd80ab1e
    role: context
  - path: scripts/add_rheotropism_trait.py
    sha256: d388cbb67b65ae1a9cd3a9094ff0ae5daa7aed9ffb58622fce3dd578e02e9648
    role: context
  - path: scripts/add_synnema_formation_trait.py
    sha256: b5dedf14bb98bdada69570de4608c5fe68729bfff4c2fef39469aeac7b03bad5
    role: context
  - path: scripts/add_viscotaxis_trait.py
    sha256: 639b40289488a88028d2a1a8362d437cc133fc1262520cbead84cdb49f37dda9
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/connect_morphology_graphs_183.py
    sha256: b60e8b3215115aae20beb4d99e18e17d84d71b3d8e1afa0f3cce7b3092c7abac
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
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/migrate_oxygen_senses.py
    sha256: 372e977a58ec6e17cdd45021c5849895142c67187eb29b995b8c39f0e899d2f3
    role: context
  - path: scripts/migrate_pathway_vs_process.py
    sha256: f236de7183048732e9001b7fac4367affff58d8b7a7d5c63286e6b058a4b38c2
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: ea54832420148f6a6d7eea903e6149676dde30f99991138841b6568adf42d25d
    role: context
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  target_id: METPO:1003029
  path: data/traits/morphology/white_pigmented.yaml
  label: white pigmented
  ownership_note: Check which AM1 derivatives the authors describe as white and whether
    loss of the principal carotenoid is a sufficient criterion. Test the proposed
    link from the historical gene designation to a current protein entry using archived
    references.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - METPO:1003029
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index contains the new question and six evidence items. The existing
    1,073 discussions are unchanged.
  target_ids:
  - METPO:1003029
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - METPO:1003029
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1003029
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1003029
  command: just validate data/traits/morphology/white_pigmented.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1003029
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - METPO:1003029
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1003029
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1003029
  command: just validate-strict data/traits/morphology/white_pigmented.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1003029
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - METPO:1003029
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected a missing evidence reference and a missing discussion
    prompt. The record retains all four relationships. The discussion points to the
    graph.
  target_ids:
  - METPO:1003029
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Ten excerpts match the sources. Table 1 and the Results give the same colors
    for the four additional isolates but disagree on their parentage. The protein
    records leave the historical assignment open.
  target_ids:
  - METPO:1003029
  command: Compare the strain table and article text, the second strain report, the
    pigment study and archived database identifiers
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All five nodes and four edges match the revised record. The discussion
    link and six excerpts match. The priority table is unchanged.
  target_ids:
  - METPO:1003029
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. The label now matches NCBITaxon:272630. This
    resolves one label warning and leaves 88 on other records unchanged.
  target_ids:
  - METPO:1003029
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1003029
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 131 recorded inputs match the local source commit.
  target_ids:
  - METPO:1003029
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - METPO:1003029
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. The two assertions failed on the
    same lines for both revisions.
  target_ids:
  - METPO:1003029
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/white_pigmented.yaml
  locator: AM1 example, graph and discussion
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: The graph identifies the colony colors of six isolates. The discussion
    compares two light pink derivatives and keeps the molecular attribution open.
  snapshot_sha256: de1313e3338f098537acf24d84f80cd741401bc3e3fe4ba4da654273af17da5e
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml
  locator: Earlier judgment about strain color and gene names
  accessed_at: '2026-12-27T12:52:46Z'
  support: context_only
  summary: The earlier review checked CM501 and CM502 and identified the ambiguity
    in the historical gene name. It did not resolve a sequence identity.
  snapshot_sha256: a65237b1371a1c0bb4a21ea4d393a732571b541557db52555f58ca3b5e560dc7
- evidence_id: strain
  kind: primary_source
  reference: DOI:10.1186/1756-0500-1-1
  locator: Marx, Table 1, rows for CM501, CM502 and CM1263 through CM1266
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: The strain table describes CM502, CM1263 and CM1266 as white and CM501,
    CM1264 and CM1265 as pink. CM502 is an isolate of AM1-W.
  snapshot_sha256: d22106d01eab5a4e129329f1d7bf381d4ec3e4686b8c758e0bed83f7ac10be90
- evidence_id: prose
  kind: primary_source
  reference: DOI:10.1186/1756-0500-1-1
  locator: Marx, Results and Discussion, comparison of four isolates
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: The prose assigns CM1263 and CM1264 to CM502 and CM1265 and CM1266 to CM501.
    Table 1 reverses those assignments. The two accounts agree on all four colors.
  snapshot_sha256: d22106d01eab5a4e129329f1d7bf381d4ec3e4686b8c758e0bed83f7ac10be90
- evidence_id: later
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1003427
  locator: Carroll et al., description of strains
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: The study again identifies CM501 as pink and CM502 as white. It attributes
    the difference to carotenoid production in these same two strains.
  snapshot_sha256: 41e7768f7c3d1a29cd29a4f7bcd750e60a246be68226538a0e9bd0ab61ecd133
- evidence_id: comparison
  kind: primary_source
  reference: DOI:10.1016/j.synbio.2023.08.002
  locator: Mo et al., Results for YA3663 and YA3664 and discussion of the earlier
    studies
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: Both derivatives lacked compound 1 and appeared light pink. The authors
    describe other peaks with absorption characteristic of carotenoids. Their discussion
    cites two studies of colorless derivatives together.
  snapshot_sha256: e63306af49eae75508047d0cc923fe1c79fb62a32715322c06f4ecec5231e452
- evidence_id: initial
  kind: primary_source
  reference: DOI:10.1128/AEM.69.12.7563-7566.2003
  locator: Van Dien et al., abstract and indexed accession for PMID 14660416
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: The abstract distinguishes one candidate associated with color loss from
    three other candidates. The publication metadata list GenBank AY331188. The abstract
    lacks the corresponding ordered locus.
  snapshot_sha256: e3c1ee0b281ab643e5eaa6f0cf3e2908971893fab261ec8ae5259b0d3cd52780
- evidence_id: name
  kind: authority
  reference: UniProtKB:C5AWW0
  locator: Archived AM1 protein record, name and ordered locus
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: C5AWW0 uses the gene name crtI at MexAM1_META1p3219. The archived entry
    does not cite the GenBank accession attached to the earlier publication.
  snapshot_sha256: b48c6983a61b9ce27b72ff2772a71c04e60e57c9125855c67993a1df795188c5
- evidence_id: loci
  kind: authority
  reference: UniProtKB:C5AZ64
  locator: AM1 protein search, entries C5AZ64 and C5AZ69
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: C5AZ64 uses ctrI at MexAM1_META1p3665. C5AZ69 corresponds to MexAM1_META1p3670.
    The same organism and chromosome appear in all three entries.
  snapshot_sha256: 68fb03e9b716e3beaa464910b86da59aeb99fb81994de7153a9596ea9871a396
- evidence_id: taxon
  kind: authority
  reference: NCBITaxon:272630
  locator: NCBI Taxonomy, 12 July 2026, preferred label and related synonym
  accessed_at: '2026-12-27T12:52:46Z'
  support: supports
  summary: The preferred label is Methylorubrum extorquens AM1. The historical name
    Methylobacterium extorquens AM1 is a related synonym for the same strain background.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
assessments:
- assessment_id: color
  area: identity
  topic: Which isolates qualify as white?
  outcome: supported
  summary: The direct colony descriptions support CM502, CM1263 and CM1266. The authors
    call the other three isolates pink. Only CM502 serves as the named example of
    a white derivative in the AM1 background.
  target_ids:
  - METPO:1003029
  evidence_ids:
  - record
  - strain
  - prose
  - later
- assessment_id: parents
  area: evidence
  topic: Which parent supplied each pair?
  outcome: unknown
  summary: The Results and Table 1 reverse the pairing with CM501 or CM502. I retained
    the reported colors. The comparison leaves the direction of descent unresolved.
  target_ids:
  - METPO:1003029
  evidence_ids:
  - strain
  - prose
- assessment_id: graph
  area: graph
  topic: Does absence of the main product explain a white colony?
  outcome: supported
  summary: Two derivatives lacked the major carotenoid and retained a pink color.
    The graph distinguishes a reported loss of pink color from the more general observation
    that the pigment mixture changed. The edge for white classification now cites
    the colony observations directly.
  target_ids:
  - METPO:1003029
  evidence_ids:
  - record
  - comparison
  - later
- assessment_id: strain
  area: grounding
  topic: What does the organism identifier establish?
  outcome: supported
  summary: NCBITaxon:272630 identifies the AM1 background. The pinned taxonomy lists
    the older name as a related synonym. The white phenotype applies to individual
    derivatives. The canonical label now matches the taxonomy.
  target_ids:
  - METPO:1003029
  evidence_ids:
  - record
  - strain
  - taxon
- assessment_id: protein
  area: grounding
  topic: Can the historical designation be mapped to a protein?
  outcome: unknown
  summary: The three archived protein entries give distinct ordered loci and the same
    chromosome. None of their cross-references lists AY331188. The 2003 abstract and
    the later joint citation do not identify which modern entry belongs to the historical
    observation.
  target_ids:
  - METPO:1003029
  evidence_ids:
  - initial
  - comparison
  - name
  - loci
  - prior
- assessment_id: scope
  area: scope
  topic: Do the papers replicate the phenotype independently?
  outcome: supported
  summary: The 2008 and 2013 reports reuse the same pink and white isolates. The later
    light pink derivatives resolve a different question about residual color. Their
    pigment measurements cannot establish the composition in CM502.
  target_ids:
  - METPO:1003029
  evidence_ids:
  - strain
  - later
  - comparison
findings: []
actions: []
links:
- research/white_pigmented-am1-sources-2026-12-27.json
- research/white_pigmented-am1-research-2026-12-27.md
- history/records/white_pigmented/2026-12-27T124530Z-codex-19446a.yaml
- research/white_pigmented-causal-sources-2026-12-18.json
- research/white_pigmented-causal-research-2026-12-18.md
- data/traits/morphology/pink_pigmented.yaml
- reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml
- reviews/structured/20261218T121749Z-pink-color-and-the-am1-pigment/review.yaml
- research/pink_pigmented-causal-sources-2026-12-18.json
- data/traits/morphology/carotenoid_pigmentation.yaml
limitations:
- Marx reports different parental backgrounds for the same two pairs in Table 1 and
  in the Results. The colors agree. The four derivative labels supply no independent
  estimate of color frequency.
- The AM1 pigment comparison in Mo et al. concerns other derivatives. Their chromatograms
  cannot establish the pigment composition of CM502.
- The 2003 source is an indexed abstract with a publication record. The archived protein
  entries do not link AY331188 to a specific protein. No sequence comparison was made.
- This review used the article text and strain table. It does not include independent
  inspection of chromatogram images or raw spectra.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- morphology
- pigmentation
```
