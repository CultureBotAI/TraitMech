# Which substrates and products support the amylase activity graph?

- Review: 20261226T111506Z-amylase-substrates-and-products
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T11:04:53Z
- Finished UTC: 2026-12-26T11:15:06Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph separates loss of soluble starch, the main product pair from maltononaose and maltose release by the Bacteroides enzyme. The reviewed Bacillus protein example supports the catalytic function. Every named product is confined to its own observation.

## Scope And Provenance

Check the record identity, both species examples, all 12 edges, molecular groundings and the AmyS example.

Selection: The preceding graph linked enzyme function to catabolism without substrate or product nodes. The archived studies support a more precise account of the cleavage observations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7573a30032e455e6926a71bbf434dc4c7c706ece.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000162 | data/traits/physiology/amylase_activity.yaml | maintained | amylase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000162 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000162 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000162 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000162 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000162 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000162 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000162 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000162 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000162 | After the offline environment blocked the default lookup for a changed entry version, the maintained audit regenerated one row from the archived P06278 response. The subsequent incremental audit passed with zero findings for 612 uses. |
| ground nodes | passed | True | traitmech:000162 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000162 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000162 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000162 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000162 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000162 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000162 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000162 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000162 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000162 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000162 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000162 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000162 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000162 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000162 | The structural canonical example audit passed with ontology lookups disabled. The Bacillus taxon and label match the archived protein entry. Brown and colleagues name Bacteroides ovatus. Its existing numeric identifier was retained without an independent taxonomy check. |
| candidate | passed | True | traitmech:000162 | All 22 excerpts match the archived text. The candidate passed the guarded round trip, graph, predicate, snippet and discussion checks. All 13 nodes belong to one component. Each of the three observed activities leads to the amylase trait. |
| ontology terms | passed | True | traitmech:000162 | Checked seven assigned GO and ChEBI terms and the chemical representation excluded for the nine-unit substrate. The protein entry supplies the InterPro cross-reference. |
| protein snapshot | passed | True | traitmech:000162 | The UniProt audit used the archived JSON for the one modified example. Only its declared and resolved entry versions changed, from 174 to 175. Sequence version 1 and both species-level declarations were preserved. |
| product comparison | passed | True | traitmech:000162 | The rendered graph contains all 13 nodes and 12 edges with their evidence. Only amylase activity changed in the data and priority indexes. The proposal audit now counts four record citations. |
| qc | passed | True | traitmech:000162 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000162 | The 94 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the record describe?

identity: supported. Targets: traitmech:000162.

A cell with the trait produces an enzyme that degrades starch. Amylase activity in GO describes molecular function. Neither this function nor the broader starch catabolic process is an exact replacement for the organismal phenotype. The question of an exact trait cross-reference stays open.

### What connects AmyS with internal cleavage?

evidence: supported. Targets: traitmech:000162.

Gray and colleagues report production of active enzymes. Kandra and colleagues measured cleavage patterns on modified short chains. The reviewed P06278 entry cites both papers and attributes EC 3.2.1.1 to the second with experimental evidence. Its species, gene, synonym, entry version and sequence version match the example.

### Which products did the soluble starch assay identify?

graph: supported. Targets: traitmech:000162.

The authors followed hydrolysis with an iodine assay. The corresponding branch has a starch input and contributes to starch breakdown. It has no named sugar output. Neither the abstract nor the protein entry identifies the commercial preparation as P06278.

### When are the three- and six-unit chains paired?

graph: supported. Targets: traitmech:000162.

Tran and colleagues found the main pair when the Bacillus enzyme acted on a nine-unit chain. Both output edges leave the activity with maltononaose as input. The eight-unit substrate gave different pairs. The graph assigns neither product directly to the general enzyme function.

### Where does the maltose observation belong?

graph: supported. Targets: traitmech:000162.

Brown and colleagues identify BoGH13ASus in Bacteroides ovatus. Figure 2 reports maltose and larger products. The authors observed resistance of granular potato starch, so the extracellular activity is restricted to accessible glucans. The graph leaves the proposed explanation for minor products unresolved.

### How far do the species assignments extend?

scope: supported. Targets: traitmech:000162.

The protein entry directly supports NCBITaxon 1402. The full text supports the Bacteroides ovatus name. Its existing taxon number lacks an independent local check in this review. No accession is transferred between species. The reaction measurements alone do not establish sugar uptake or growth.

### Which distinctions require local labels?

grounding: supported. Targets: traitmech:000162.

Three narrowly defined activities share the alpha-amylase parent. Assigning the parent identifier to each would merge observations made on different substrates. The maltononaose study does not establish the reducing-end form. The two fragment terms allow that form to remain unspecified. The protein node retains the InterPro family and carries P06278 as its example.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| sidar | doi:10.3389/fbioe.2020.00871; https://pmc-oa-opendata.s3.amazonaws.com/PMC7410926.1/PMC7410926.1.xml — Sidar et al., review section on amylases, PMID 32850729. | supports | The review distinguishes cleavage of internal alpha-1,4 bonds by endo-amylases from removal of terminal sugars by other enzymes. |
| gray | doi:10.1128/jb.166.2.635-643.1986; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=3009417&amp;retmode=xml — Gray et al., abstract, PMID 3009417. | supports | The authors found active enzymes corresponding to the two Bacillus genes. This supports enzyme production and leaves the product pattern to separate studies. |
| cleavage | doi:10.1016/s0014-5793(02)02649-2; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=11997021&amp;retmode=xml — Kandra et al., abstract, PMID 11997021. | supports | Measurements on modified maltooligosaccharides establish product patterns and cleavage frequencies for the Bacillus licheniformis enzyme. |
| amyentry | source:uniprot:p06278-json; https://rest.uniprot.org/uniprotkb/P06278.json — UniProtKB P06278, reviewed entry 175, sequence version 1. | supports | The entry identifies AmyS, synonym AmyL, in Bacillus licheniformis, NCBITaxon 1402. It lists InterPro IPR013776 and cites PMID 11997021 as experimental support for EC 3.2.1.1. It also cites PMID 3009417. |
| amypub | doi:10.1021/bp060057a; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16739954&amp;retmode=xml — Bravo Rodríguez et al., abstract, PMID 16739954. | supports | The iodine assay followed soluble starch hydrolysis by a commercial preparation. The abstract identifies neither an accession nor individual sugar products. |
| g9pub | doi:10.1016/j.febslet.2013.12.032; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24440349&amp;retmode=xml — Tran et al., abstract, PMID 24440349. | supports | Maltononaose gave maltotriose and maltohexaose as the main pair. The eight-unit chain gave different pairs. |
| bovpmc | doi:10.1007/s00018-023-04812-w; https://pmc.ncbi.nlm.nih.gov/articles/PMC10540511/ — Brown et al., abstract, substrate comparisons and Figure 2 caption, PMID 37500984. | supports | The extracellular Bacteroides ovatus enzyme released maltose and larger oligosaccharides. Granular potato starch resisted cleavage. The paper treats the proposed explanation for some products as a hypothesis. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The record retains phenotype as its parent. The pinned exact-label search did not establish an equivalent organism-level amylase class. |
| chebi | CHEBI 254; Pinned CHEBI terms 28017, 17306, 61991, 62007, 191678 | supports | Starch, maltose, maltotriose trisaccharide and maltohexaose hexasaccharide have matching entries. The name for 191678 specifies an aldehyde form that the study did not establish. |
| go | GO releases/2026-07-26; Pinned GO terms 0016160, 0004556, 0005983 | supports | Alpha-amylase activity is a direct subclass of amylase activity. Starch catabolism is a biological process that may include this reaction. |

## Limits And Additional Notes

- Two full texts, four abstracts and one archived protein entry were checked. Product identities follow the authors. No independent reanalysis of chromatography was made.
- The P06278 example is specific to the Bacillus enzyme. Neither the commercial preparation nor the nine-unit substrate study establishes its exact accession. No strain identity is inferred.
- The Bacteroides ovatus species name is supported by Brown et al. Its existing identifier 28116 was retained without a separate taxonomy check. No Bacteroides protein accession is assigned.
- The three activities describe narrower observations than GO:0004556. The reducing end of maltononaose is unspecified. Four nodes therefore use reviewed labels.
- Four archived receipts record pending publication. Registration of the remaining three objects is unverified. The local catalog returned no matches. No external checks were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T111506Z-amylase-substrates-and-products
kind: record
repository: CultureBotAI/TraitMech
title: Which substrates and products support the amylase activity graph?
started_at: '2026-12-26T11:04:53Z'
finished_at: '2026-12-26T11:15:06Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared each edge with the archived papers and
    protein entry and checked the term assignments in the ontology snapshots.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The graph separates loss of soluble starch, the main product pair from maltononaose
  and maltose release by the Bacteroides enzyme. The reviewed Bacillus protein example
  supports the catalytic function. Every named product is confined to its own observation.
scope:
  description: Check the record identity, both species examples, all 12 edges, molecular
    groundings and the AmyS example.
  selection: The preceding graph linked enzyme function to catabolism without substrate
    or product nodes. The archived studies support a more precise account of the cleavage
    observations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000162
  exclusions:
  - target: Reanalysis of the chromatograms
    reason: The review uses the authors’ product assignments. Four studies were available
      in abstract form.
  - target: Independent validation of NCBITaxon 28116
    reason: The full text identifies Bacteroides ovatus by name. The present review
      preserves the numeric identifier from the previous record.
source:
  git_revision: 7573a30032e455e6926a71bbf434dc4c7c706ece
  state: git_commit
  inputs:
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
  - path: README.md
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/dashboard/priority.html
    sha256: 889c6cf7bdc5a60712d25d7a2222ef34b8397b6422ae9b13f3732eb80fbf03f9
    role: context
  - path: app/dashboard/priority.json
    sha256: 55206909d59f2daa4077a1748b46fb3261a0d443a3d0a69b5074b7fd9744e092
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: dashboard/index.html
    sha256: 3808c8c872832ecbab487135ef4a19cbe1c15ad8c32306ac1252ea72ab9fadd1
    role: context
  - path: data/traits/metabolism/starch_degradation.yaml
    sha256: 3ed9ddcfc7fd4eede0adc9bf7012bb50ac165f7a66e6f2ace595bc89acda96ab
    role: context
  - path: data/traits/physiology/amylase_activity.yaml
    sha256: c904bc7631d7debceb34c2a02b1a4977abb5691b18d722a002362910a9ed1374
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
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
  - path: history/records/amylase_activity/2026-09-12T081149Z-codex-47e557.yaml
    sha256: 5c58a6e804af61c1b51bd696df11c270974e557089b22b83f27050779e328b7c
    role: context
  - path: history/records/amylase_activity/2026-12-26T110725Z-codex-7ec47b.yaml
    sha256: 83e7491b0bfc3f1a54919085aed4f411628de7824ca38d6da12f9753c03a7d42
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 16316d15d050e3785dde4a69ecc92e49c8f5a77d7d337f9c54bdd6034aaa5769
    role: context
  - path: pages/category/ecology.html
    sha256: 72d313bd721fee450b673298b8051e25788aade4ffb7dd8b9d398982f89c9e1a
    role: context
  - path: pages/category/environment.html
    sha256: 9f092bbc5d87065c40a67982fedb56dcc56835787fee2af0f68fa53964cfa6ac
    role: context
  - path: pages/category/genomics.html
    sha256: ff0ba245b1ebe460c4e7ee623965c290120fb29890e66b2f4cfb23d2d5d602cf
    role: context
  - path: pages/category/metabolism.html
    sha256: f747462e6696557cc764678c3f28383e683c6be0ade20999c3aca9df0041077b
    role: context
  - path: pages/category/morphology.html
    sha256: 61013bc1256a33722f5fbcfcdb4eef4d3540524b970b28c8106ab185457fe24b
    role: context
  - path: pages/category/observation.html
    sha256: db3c0ab5148b5f4287fb7daecde00ec3749832f13c55040d27e067d8949d864e
    role: context
  - path: pages/category/other.html
    sha256: ec4314e31b2675c2d094e8e476a3c678cc220794ccaace490b27c8f97851445e
    role: context
  - path: pages/category/physiology.html
    sha256: e2fa5bc541a42773da9f13ac37948acedefa1c342e5c65f5895cfb2767c28d07
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 57c262f538dac3fe38975186a8e9b89857d1a1ccb76e3872e111057b9b4822df
    role: context
  - path: pages/category/upper.html
    sha256: 0cb4939720b2ca52477f40411c546f4eba845567827177739173c5e741befce7
    role: context
  - path: pages/data/traits.json
    sha256: 52e8fb41f8fe0a4835498102c002aae79bfbdc11eac87664f6c954d5d01ce235
    role: context
  - path: pages/graph.html
    sha256: b8c85df0bcabb58fb9d519a689726afd5c3d2c0a4e2867a1eec26f3be10f261f
    role: context
  - path: pages/index.html
    sha256: 3af954b4e362464d9d990902f13768545c7751d754e26fed3c1a880697fd4764
    role: context
  - path: pages/map.html
    sha256: 601313b2d7c227f28016ff415997781bf19ab2d0a3d31e8d400d140cd3e3ea11
    role: context
  - path: pages/sequence-map.html
    sha256: b1b59162e0db6011f75fb8907715d134acec17b674409e53a8effd639fefe3b5
    role: context
  - path: pages/traits/physiology/amylase_activity.html
    sha256: 879c7f7d94f0dd99a4649198826d7bbd6731c425e92fc2d733a20bc5eb16157b
    role: context
  - path: pages/umap.html
    sha256: d0e1b51845e596cba5168d5626d166db6ac5d1c6a6ab98c89aa475096b250686
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a08470ca1b10d61d119640d6be788e61ca05f5cdea5d76566d925222601175c5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e39acc37836b0f207c59b38d003bb29f7762df3b4acd4e3bd2d8e71064be9fdb
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 96e55d8bbfb9041a9349e164d12437c4c92ff63c84ae72def473e6aa938cd5e4
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7759fb0409bb865057a19ad807433814f347f457018dbdacc3641c341dd47ce9
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ba7ceb890c2fc5d719aa615b53b51a8c2d9dfa2941b9bd2d90f56e1c5a3dfc95
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 64ea9bb6b4ac7942d3d674a1c0a8060fff4846fe31191d15d94642809bbe420e
    role: context
  - path: research/amylase_activity-causal-research-2026-12-26.md
    sha256: d5f981c959b1fc397cda39ed14dcb19683bf3223c2d8f4543c855fd0a844c5e9
    role: context
  - path: research/amylase_activity-causal-sources-2026-12-26.json
    sha256: c231efc96d40f1e451e499e3abfa1cd25bd3831570f18214f015808b4f914fb8
    role: context
  - path: research/starch_degradation-causal-sources-2026-12-17.json
    sha256: 809a9979ec1694178810394cf24a3d28bc114bf40602d6df18afe9de907846ec
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_amylase_activity_trait.py
    sha256: 58abfae4734ce9ba7f8b9e99d3ce3c74d73de2855084f542fa064b7d5cb47290
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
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
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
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
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/amylase_activity.yaml
  target_id: traitmech:000162
  label: amylase activity
  ownership_note: Distinguish an endohydrolase from its activity and from whole-organism
    starch use. Check which product data belong to which enzyme.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: After the offline environment blocked the default lookup for a changed
    entry version, the maintained audit regenerated one row from the archived P06278
    response. The subsequent incremental audit passed with zero findings for 612 uses.
  target_ids:
  - traitmech:000162
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000162
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000162
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000162
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000162
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000162
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000162
  command: just validate-strict data/traits/physiology/amylase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The Bacillus taxon and label match the archived protein entry. Brown and colleagues
    name Bacteroides ovatus. Its existing numeric identifier was retained without
    an independent taxonomy check.
  target_ids:
  - traitmech:000162
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All 22 excerpts match the archived text. The candidate passed the guarded
    round trip, graph, predicate, snippet and discussion checks. All 13 nodes belong
    to one component. Each of the three observed activities leads to the amylase trait.
  target_ids:
  - traitmech:000162
  command: .venv/bin/python .temp/causal-20261210/amylase-activity-m5-v1660/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: ontology-terms
  name: ontology terms
  status: passed
  required: true
  summary: Checked seven assigned GO and ChEBI terms and the chemical representation
    excluded for the nine-unit substrate. The protein entry supplies the InterPro
    cross-reference.
  target_ids:
  - traitmech:000162
  command: .venv/bin/python .temp/causal-20261210/amylase-activity-m5-v1660/terms.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshot
  name: protein snapshot
  status: passed
  required: true
  summary: The UniProt audit used the archived JSON for the one modified example.
    Only its declared and resolved entry versions changed, from 174 to 175. Sequence
    version 1 and both species-level declarations were preserved.
  target_ids:
  - traitmech:000162
  command: .venv/bin/python .temp/causal-20261210/amylase-activity-m5-v1660/local_protein.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered graph contains all 13 nodes and 12 edges with their evidence.
    Only amylase activity changed in the data and priority indexes. The proposal audit
    now counts four record citations.
  target_ids:
  - traitmech:000162
  command: .venv/bin/python .temp/causal-20261210/amylase-activity-m5-v1660/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000162
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 94 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000162
  command: .venv/bin/python .temp/causal-20261210/amylase-activity-m5-v1660/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: sidar
  kind: authority
  reference: doi:10.3389/fbioe.2020.00871
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7410926.1/PMC7410926.1.xml
    — Sidar et al., review section on amylases, PMID 32850729.
  accessed_at: '2026-12-26T11:07:46Z'
  support: supports
  summary: The review distinguishes cleavage of internal alpha-1,4 bonds by endo-amylases
    from removal of terminal sugars by other enzymes.
  snapshot_sha256: 91425814c109c3a30bf2a0cd16fbb8d7ceee84b911d926e65c6b3d5208d9596e
- evidence_id: gray
  kind: primary_source
  reference: doi:10.1128/jb.166.2.635-643.1986
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3009417&retmode=xml
    — Gray et al., abstract, PMID 3009417.
  accessed_at: '2026-12-26T11:07:46Z'
  support: supports
  summary: The authors found active enzymes corresponding to the two Bacillus genes.
    This supports enzyme production and leaves the product pattern to separate studies.
  snapshot_sha256: fcab8152c73ac6d6c23e09cfc3da25b91b1e0eb239e34bc09811f8c4d3e606e8
- evidence_id: cleavage
  kind: primary_source
  reference: doi:10.1016/s0014-5793(02)02649-2
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11997021&retmode=xml
    — Kandra et al., abstract, PMID 11997021.
  accessed_at: '2026-12-26T11:07:46Z'
  support: supports
  summary: Measurements on modified maltooligosaccharides establish product patterns
    and cleavage frequencies for the Bacillus licheniformis enzyme.
  snapshot_sha256: f256d658d19152baad2adec2c3ca33757e94cbb3875c6d25cb2c8af5f79db066
- evidence_id: amyentry
  kind: database
  reference: source:uniprot:p06278-json
  locator: https://rest.uniprot.org/uniprotkb/P06278.json — UniProtKB P06278, reviewed
    entry 175, sequence version 1.
  accessed_at: '2026-12-26T11:07:46Z'
  support: supports
  summary: The entry identifies AmyS, synonym AmyL, in Bacillus licheniformis, NCBITaxon
    1402. It lists InterPro IPR013776 and cites PMID 11997021 as experimental support
    for EC 3.2.1.1. It also cites PMID 3009417.
  snapshot_sha256: 87be77955609e57f5d4df751176dd9b00b37a9417fe9a904a50cb0fb31e95bfa
- evidence_id: amypub
  kind: primary_source
  reference: doi:10.1021/bp060057a
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16739954&retmode=xml
    — Bravo Rodríguez et al., abstract, PMID 16739954.
  accessed_at: '2026-12-26T11:07:46Z'
  support: supports
  summary: The iodine assay followed soluble starch hydrolysis by a commercial preparation.
    The abstract identifies neither an accession nor individual sugar products.
  snapshot_sha256: 4024de98eb001a7f543427d20d311aa20f6c4c01b8a58d5412b3ae9b0cf637a4
- evidence_id: g9pub
  kind: primary_source
  reference: doi:10.1016/j.febslet.2013.12.032
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24440349&retmode=xml
    — Tran et al., abstract, PMID 24440349.
  accessed_at: '2026-12-26T11:07:46Z'
  support: supports
  summary: Maltononaose gave maltotriose and maltohexaose as the main pair. The eight-unit
    chain gave different pairs.
  snapshot_sha256: 6f346766ff5804e6be127b50d3859fc7aa5775a4c5570bc55618f6d441c2e3be
- evidence_id: bovpmc
  kind: primary_source
  reference: doi:10.1007/s00018-023-04812-w
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10540511/ — Brown et al., abstract,
    substrate comparisons and Figure 2 caption, PMID 37500984.
  accessed_at: '2026-12-26T11:07:46Z'
  support: supports
  summary: The extracellular Bacteroides ovatus enzyme released maltose and larger
    oligosaccharides. Granular potato starch resisted cleavage. The paper treats the
    proposed explanation for some products as a hypothesis.
  snapshot_sha256: 92fa4ec29a62111d6889ef42dc9a2f72a9fc79f519a1bd363e14053951505952
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T11:04:54Z'
  support: supports
  summary: The record retains phenotype as its parent. The pinned exact-label search
    did not establish an equivalent organism-level amylase class.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 28017, 17306, 61991, 62007, 191678
  accessed_at: '2026-12-26T11:04:54Z'
  support: supports
  summary: Starch, maltose, maltotriose trisaccharide and maltohexaose hexasaccharide
    have matching entries. The name for 191678 specifies an aldehyde form that the
    study did not establish.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0016160, 0004556, 0005983
  accessed_at: '2026-12-26T11:04:54Z'
  support: supports
  summary: Alpha-amylase activity is a direct subclass of amylase activity. Starch
    catabolism is a biological process that may include this reaction.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: phenotype
  area: identity
  topic: What does the record describe?
  outcome: supported
  summary: A cell with the trait produces an enzyme that degrades starch. Amylase
    activity in GO describes molecular function. Neither this function nor the broader
    starch catabolic process is an exact replacement for the organismal phenotype.
    The question of an exact trait cross-reference stays open.
  target_ids:
  - traitmech:000162
  evidence_ids:
  - metpo
  - go
  - sidar
  - gray
- assessment_id: support
  area: evidence
  topic: What connects AmyS with internal cleavage?
  outcome: supported
  summary: Gray and colleagues report production of active enzymes. Kandra and colleagues
    measured cleavage patterns on modified short chains. The reviewed P06278 entry
    cites both papers and attributes EC 3.2.1.1 to the second with experimental evidence.
    Its species, gene, synonym, entry version and sequence version match the example.
  target_ids:
  - traitmech:000162
  evidence_ids:
  - gray
  - cleavage
  - amyentry
- assessment_id: soluble
  area: graph
  topic: Which products did the soluble starch assay identify?
  outcome: supported
  summary: The authors followed hydrolysis with an iodine assay. The corresponding
    branch has a starch input and contributes to starch breakdown. It has no named
    sugar output. Neither the abstract nor the protein entry identifies the commercial
    preparation as P06278.
  target_ids:
  - traitmech:000162
  evidence_ids:
  - amypub
  - amyentry
  - sidar
- assessment_id: pair
  area: graph
  topic: When are the three- and six-unit chains paired?
  outcome: supported
  summary: Tran and colleagues found the main pair when the Bacillus enzyme acted
    on a nine-unit chain. Both output edges leave the activity with maltononaose as
    input. The eight-unit substrate gave different pairs. The graph assigns neither
    product directly to the general enzyme function.
  target_ids:
  - traitmech:000162
  evidence_ids:
  - g9pub
  - chebi
- assessment_id: bo
  area: graph
  topic: Where does the maltose observation belong?
  outcome: supported
  summary: Brown and colleagues identify BoGH13ASus in Bacteroides ovatus. Figure
    2 reports maltose and larger products. The authors observed resistance of granular
    potato starch, so the extracellular activity is restricted to accessible glucans.
    The graph leaves the proposed explanation for minor products unresolved.
  target_ids:
  - traitmech:000162
  evidence_ids:
  - bovpmc
- assessment_id: scope
  area: scope
  topic: How far do the species assignments extend?
  outcome: supported
  summary: The protein entry directly supports NCBITaxon 1402. The full text supports
    the Bacteroides ovatus name. Its existing taxon number lacks an independent local
    check in this review. No accession is transferred between species. The reaction
    measurements alone do not establish sugar uptake or growth.
  target_ids:
  - traitmech:000162
  evidence_ids:
  - amyentry
  - bovpmc
  - amypub
- assessment_id: grounding
  area: grounding
  topic: Which distinctions require local labels?
  outcome: supported
  summary: Three narrowly defined activities share the alpha-amylase parent. Assigning
    the parent identifier to each would merge observations made on different substrates.
    The maltononaose study does not establish the reducing-end form. The two fragment
    terms allow that form to remain unspecified. The protein node retains the InterPro
    family and carries P06278 as its example.
  target_ids:
  - traitmech:000162
  evidence_ids:
  - chebi
  - go
  - amyentry
  - g9pub
findings: []
actions: []
links:
- research/amylase_activity-causal-sources-2026-12-26.json
- research/amylase_activity-causal-research-2026-12-26.md
- history/records/amylase_activity/2026-12-26T110725Z-codex-7ec47b.yaml
- research/starch_degradation-causal-sources-2026-12-17.json
limitations:
- Two full texts, four abstracts and one archived protein entry were checked. Product
  identities follow the authors. No independent reanalysis of chromatography was made.
- The P06278 example is specific to the Bacillus enzyme. Neither the commercial preparation
  nor the nine-unit substrate study establishes its exact accession. No strain identity
  is inferred.
- The Bacteroides ovatus species name is supported by Brown et al. Its existing identifier
  28116 was retained without a separate taxonomy check. No Bacteroides protein accession
  is assigned.
- The three activities describe narrower observations than GO:0004556. The reducing
  end of maltononaose is unspecified. Four nodes therefore use reviewed labels.
- Four archived receipts record pending publication. Registration of the remaining
  three objects is unverified. The local catalog returned no matches. No external
  checks were made.
tags:
- microbiology
- physiology
- amylase
```
