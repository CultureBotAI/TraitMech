# What do the sections of Gigaspora margarita establish about auxiliary cell formation?

- Review: 20261226T090102Z-gigaspora-auxiliary-cell-sections
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T08:51:30Z
- Finished UTC: 2026-12-26T09:01:02Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The PDF identifies the isolate and resolves the temperature. The sections show internal structures and wall labelling. The cause of swelling remains open.

## Scope And Provenance

Compare the published methods and images with the existing example and check for evidence of initiation.

Selection: The record left the temperature and images unresolved. The archived PDF contains both.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e8cee41e0af620c7e345381c5a98890053c8242a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000671 | data/traits/morphology/fungal_auxiliary_cell_formation.yaml | maintained | fungal auxiliary cell formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000671 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000671 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000671 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000671 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000671 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000671 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000671 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000671 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000671 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000671 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000671 | All 268 focused tests passed, including fungal auxiliary cells, internal vesicles, canonical examples and physical evidence checks. |
| history recheck | passed | True | traitmech:000671 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000671 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000671 | The structural canonical example audit passed with ontology lookups disabled. The existing species identifier was retained. |
| candidate | passed | True | traitmech:000671 | Two primary study excerpts matched the PDF and abstract after whitespace normalization. The terminology excerpt was outside the local comparison. The example passed the structural check without live taxonomy resolution. |
| product comparison | passed | True | traitmech:000671 | The generated page has the example, all three evidence items and the updated question. The priority dashboard, citation audit and graph reports were unchanged. Only the target changed in the record index. |
| qc | passed | True | traitmech:000671 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000671 | The 88 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Where did the cells form?

identity: supported. Targets: traitmech:000671.

The Results identify auxiliary cells on the germ tubes of Gigaspora margarita. Their position on external hyphae fits the record. The INVAM account describes variability in the shape of the cells and their occurrence in clusters. A single swelling and a cluster have different counting units.

### Which isolate and time interval do the methods identify?

grounding: supported. Targets: traitmech:000671.

Pages 190 and 191 identify MAFF520054 and specify a plate incubation of 10 days in darkness at 25°C. The observation remains tied to this isolate under the existing species identifier. The printed temperature resolves the earlier rendering ambiguity. It does not establish a threshold or a time of first appearance.

### What is visible in the named sections?

evidence: supported. Targets: traitmech:000671.

Figure 3a shows lipid bodies and vacuoles in an auxiliary cell. Figure 3i identifies a Golgi apparatus. Figure 5c shows label on the outer wall. The authors leave the role of polyphosphate in the wall open. A count of germ tubes in this study would address a different question from a count of auxiliary cells.

### What does the other species tell us about function?

scope: supported. Targets: traitmech:000671.

Isolated Scutellospora reticulata cells produced hyphae without colonizing roots under the reported conditions. The authors infer resource reallocation. They do not directly follow material moving to a spore. The comparison gives no independent observation of swelling in Gigaspora.

### Which local change initiates the swelling?

graph: concern. Targets: traitmech:000671.

The images show the contents and wall of formed cells. The regrowth assay starts with isolated cells. These observations cannot establish how a region of a hypha expands into an auxiliary cell. No protein in these observations has a demonstrated causal role in initiating that transition.

## Findings

### swelling-onset: The cause of local expansion into an auxiliary cell remains open

major / open / confirmed; issue key: auxiliary-cell-formation-driver.

The microscopy resolves structures in existing cells. It does not identify a change that makes a segment of the hypha expand. The other species provides evidence about regrowth after cells have formed.

## Recommended Actions And Acceptance Checks

### check-onset

Look for direct evidence in an identified fungus that links a local change in the hypha to the appearance of an auxiliary cell.

- Distinguish initiation of swelling from its later contents, growth of a cluster and regrowth after isolation.
- For a molecular explanation verify the fungal protein identity and its causal role in the same transition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| kugapdf | doi:10.1111/j.1469-8137.2007.02345.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1469-8137.2007.02345.x — Kuga et al. (2008), Fungal materials on pp. 190–191, Results on p. 193, Figures 3a and 3i on p. 194 and Figure 5c on p. 196. | supports | The printed temperature is 25°C. The authors identify MAFF520054 and report auxiliary cells on germ tubes. Sections show lipid bodies and vacuoles, a Golgi apparatus and labelling at the outer wall. They do not show what initiates local expansion. |
| auxmarg | doi:10.1111/j.1469-8137.2007.02345.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18194149%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Europe PMC abstract of Kuga et al., PMID 18194149. | context_only | The authors report polyphosphate in vacuoles and the outer wall and leave its role in the wall open. The abstract and PDF describe one study. |
| invamsite | source:invam:gigaspora-margarita-html; https://invam.ku.edu/margarita — INVAM species account for Gigaspora margarita, Auxiliary Cells section. | context_only | The account describes aggregates borne on tightly coiled hyphae. That description applies to cells already present and does not identify the culture in the microscopy study. |
| declerck | doi:10.1017/s0953756203008761; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15035509%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Declerck et al. (2004), Europe PMC abstract, PMID 15035509. | supports | In Scutellospora reticulata the authors report hyphal regrowth from isolated cells without root colonization under the conditions studied. Reallocation of resources is an interpretation. The counts do not measure flux. |

## Limits And Additional Notes

- This review verified the two primary study excerpts. It did not revisit the terminology page, culture catalogue, taxonomy entry or sequence analysis cited in the existing example.
- The reported plate incubation gives neither the time of first swelling nor a temperature requirement. The sections show established cells. They leave the driver of local expansion unresolved.
- Only the abstract was checked for Scutellospora. The INVAM comparison used the text of the species account. Supplements were outside scope.
- An earlier local receipt for the Kuga abstract recorded pending publication. Registration of the other three objects remains unverified. All checks used local material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T090102Z-gigaspora-auxiliary-cell-sections
kind: record
repository: CultureBotAI/TraitMech
title: What do the sections of Gigaspora margarita establish about auxiliary cell
  formation?
started_at: '2026-12-26T08:51:30Z'
finished_at: '2026-12-26T09:01:02Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the printed methods, results, selected images,
    comparative account, abstracts and rendered trait.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The PDF identifies the isolate and resolves the temperature. The sections
  show internal structures and wall labelling. The cause of swelling remains open.
scope:
  description: Compare the published methods and images with the existing example
    and check for evidence of initiation.
  selection: The record left the temperature and images unresolved. The archived PDF
    contains both.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000671
  exclusions:
  - target: Terminology and ancillary identity records
    reason: This review retained the earlier terminology, isolate catalogue and sequence
      context without new verification.
  - target: Full regrowth study and supplements
    reason: Only the abstract of the comparative study was checked. No supplementary
      images were used.
source:
  git_revision: e8cee41e0af620c7e345381c5a98890053c8242a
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
  - path: app/discussions/data.js
    sha256: 0b0a1ae42439b193947ff3560f0b394631b2058dff2f1f7e3ab9465ffb8be2d5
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
    sha256: 7f7d60367e55f9c0cd26d42d1d0ce02bf58ced1d1e1f2be921b786753d5a4da8
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 4057ca5a930476ebe1cfa3761294dba69072a603b77f3443d83bdba612b77c6c
    role: context
  - path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    sha256: a566a6c3397a85f775cbfb85a241c7554a5e50ba9607a129e1ea0c62ac841cd5
    role: target
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 7ea39406bccfa14a60ae35ddd489fc543be2857ea89c452ce8c33a66733b05f5
    role: context
  - path: data/traits/morphology/fungal_internal_mycorrhizal_vesicle_formation.yaml
    sha256: 59a79492d77b66c6afa12d376bdc5501e78ae16e89cd99f0daef9d8638addc54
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
  - path: history/records/fungal_auxiliary_cell_formation/2026-10-08T020855Z-codex-db1fc7.yaml
    sha256: f4b8b54f311407e965409b9c2ba4b4751585dff9f6b0f1a36dc3dcce57d841a1
    role: context
  - path: history/records/fungal_auxiliary_cell_formation/2026-12-26T085450Z-codex-381c14.yaml
    sha256: b16ceacdfdec56da802bb922fcc39add0fdf40b4eac254163fd4224b59c30811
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
    sha256: de44caa658c0b94141333f52cc1eddbcb4b6fd8615657eb82f95f97081e9c2a6
    role: context
  - path: pages/category/ecology.html
    sha256: 2865d903d48e50f776d1457c8ed8f02a94fe5fb8b3ae6ab67c70c704279f1ccb
    role: context
  - path: pages/category/environment.html
    sha256: 264164d962ba8e2943a6b9fc68b860db8b8ae9b5257b6abef3004a72b2c9404c
    role: context
  - path: pages/category/genomics.html
    sha256: 768c929a63c218c5de41b3bb3a658ff082a305234d54ccb66505a730435f5b9a
    role: context
  - path: pages/category/metabolism.html
    sha256: 99e9870abfd55ca876febcf0d24a4ee77088acaadaa00920c6e339d6851b3c2f
    role: context
  - path: pages/category/morphology.html
    sha256: a96c6c330d26cb2f476a374782a5f37c5de733171ef159ec17fa20d8780fd83d
    role: context
  - path: pages/category/observation.html
    sha256: a9dece676364bed97e7eba5b4906419e6b6fa9bf909aca5b2a5c35113a92aec9
    role: context
  - path: pages/category/other.html
    sha256: 61e6b69e68f537576e48e366158e3c1d184ba25ac6a2c78f50b40a8477c44741
    role: context
  - path: pages/category/physiology.html
    sha256: 8133b60f5e02d7cf09e5eaecfd1f076b9b70908282ef3a2aa2f36a73d7b0c347
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3d27b9fa6ce4ec69c8ae260ee398c10dde73d7b4daba0386b909e446c6892fbc
    role: context
  - path: pages/category/upper.html
    sha256: 34b880c5ff447142c5ddb454cc49e36f06e2ba3fa7476cd81180b75bcdfae1b1
    role: context
  - path: pages/data/traits.json
    sha256: ac453c332762f948a3119be970d24ea8e4260e5300f44884e8e887d57ed63fa4
    role: context
  - path: pages/graph.html
    sha256: 7e6c3d0b435a3d1e318935b7b23fb92fd8bf2af2856a61e4672811bbddf205ac
    role: context
  - path: pages/index.html
    sha256: 7ca557f4f646aeb7cd2fee3fa6736fa3da3d376e3a79c6f747b8e3a38d515f02
    role: context
  - path: pages/map.html
    sha256: e9a65df9b3678f2f037db40678596f8601780ebb56e5ca1a071ef116512a6744
    role: context
  - path: pages/sequence-map.html
    sha256: 687f151cb389bba5444efbe2d8580449f667a764aba754c11fb9a3904501c12d
    role: context
  - path: pages/traits/morphology/fungal_auxiliary_cell_formation.html
    sha256: 5ae0dc02c0f7cb0cb4c092acf2ac9880c2f5c6ff032b2b665a391ba4eb308abb
    role: context
  - path: pages/umap.html
    sha256: c4f49bcac1c0ce4d038acd4baf3f927430393ba8e9b42c4872921de32ffcc70a
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 970c527f3bc3b98d4e1425f093a3e1a54da05cba9ebdf60bbb0df3ea4b30d990
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cdfaa62211da33eccc87eef0fdea4d35785014f4cd01bff6e748be09c7e04794
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c3d7c9a454d06ae52c8663a37acfa04e16c463737bc21c23f8ca8aa10bb2de12
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-research-2026-12-26.md
    sha256: 56f055702693316ffb28911f2f27c1873e78898f17248571b814181965f356b1
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
    sha256: 5cfcb30c473c0870819f7ca2a55dd9bb24e14195186620957eaeb96fceae5882
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.json
    sha256: 01d19af9ecc6a8e41e3bc3c4a4b1087a37e7d71b751aaea8bc5ad653b96baf96
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.md
    sha256: 36ee3bae7c728666ff69fc1c2726be5d915d1f854272636f31ef333934aa1c6e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_auxiliary_cell_formation_trait.py
    sha256: 798ef4ece0d4cfbe2372e86cb6c3eeced6f5c4aa098f8fb1ce6e8f281bb41e63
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
  - path: tests/test_add_fungal_auxiliary_cell_formation_trait.py
    sha256: ca326b50681b140555207571cc41564aac01e0859760a3c7da82b1c2c79e3078
    role: context
  - path: tests/test_add_fungal_internal_mycorrhizal_vesicle_formation_trait.py
    sha256: 87bd44a0d60fc1b52fd5804a5fdb34a5ffc90ccbba6b6eabcc05c0b297d3e8cc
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
  path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  target_id: traitmech:000671
  label: fungal auxiliary cell formation
  ownership_note: Check which evidence concerns development of an external fungal
    swelling and which concerns internal vesicles or the contents of mature cells.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000671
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
  - traitmech:000671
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
  - traitmech:000671
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 268 focused tests passed, including fungal auxiliary cells, internal
    vesicles, canonical examples and physical evidence checks.
  target_ids:
  - traitmech:000671
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_auxiliary_cell_formation_trait.py
    tests/test_add_fungal_internal_mycorrhizal_vesicle_formation_trait.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000671
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000671
  command: just validate-strict data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The existing species identifier was retained.
  target_ids:
  - traitmech:000671
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Two primary study excerpts matched the PDF and abstract after whitespace
    normalization. The terminology excerpt was outside the local comparison. The example
    passed the structural check without live taxonomy resolution.
  target_ids:
  - traitmech:000671
  command: .venv/bin/python .temp/causal-20261210/auxcell-m5-v1645/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The generated page has the example, all three evidence items and the updated
    question. The priority dashboard, citation audit and graph reports were unchanged.
    Only the target changed in the record index.
  target_ids:
  - traitmech:000671
  command: .venv/bin/python .temp/causal-20261210/auxcell-m5-v1645/verify_products.py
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
  - traitmech:000671
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 88 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000671
  command: .venv/bin/python .temp/causal-20261210/auxcell-m5-v1645/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: kugapdf
  kind: primary_source
  reference: doi:10.1111/j.1469-8137.2007.02345.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1469-8137.2007.02345.x
    — Kuga et al. (2008), Fungal materials on pp. 190–191, Results on p. 193, Figures
    3a and 3i on p. 194 and Figure 5c on p. 196.
  accessed_at: '2026-12-26T08:55:09Z'
  support: supports
  summary: The printed temperature is 25°C. The authors identify MAFF520054 and report
    auxiliary cells on germ tubes. Sections show lipid bodies and vacuoles, a Golgi
    apparatus and labelling at the outer wall. They do not show what initiates local
    expansion.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: auxmarg
  kind: primary_source
  reference: doi:10.1111/j.1469-8137.2007.02345.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18194149%20AND%20SRC%3AMED&resultType=core&format=json
    — Europe PMC abstract of Kuga et al., PMID 18194149.
  accessed_at: '2026-12-26T08:55:09Z'
  support: context_only
  summary: The authors report polyphosphate in vacuoles and the outer wall and leave
    its role in the wall open. The abstract and PDF describe one study.
  snapshot_sha256: fdc8002c81c4247bfd2c169dd0c587e4ce4ec77af21b06e17acab53a7f294463
- evidence_id: invamsite
  kind: database
  reference: source:invam:gigaspora-margarita-html
  locator: https://invam.ku.edu/margarita — INVAM species account for Gigaspora margarita,
    Auxiliary Cells section.
  accessed_at: '2026-12-26T08:55:09Z'
  support: context_only
  summary: The account describes aggregates borne on tightly coiled hyphae. That description
    applies to cells already present and does not identify the culture in the microscopy
    study.
  snapshot_sha256: 964933881d1d260677ee1cf2de593c94e0d10e29102487387d1a3422485dcf67
- evidence_id: declerck
  kind: primary_source
  reference: doi:10.1017/s0953756203008761
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15035509%20AND%20SRC%3AMED&resultType=core&format=json
    — Declerck et al. (2004), Europe PMC abstract, PMID 15035509.
  accessed_at: '2026-12-26T08:55:09Z'
  support: supports
  summary: In Scutellospora reticulata the authors report hyphal regrowth from isolated
    cells without root colonization under the conditions studied. Reallocation of
    resources is an interpretation. The counts do not measure flux.
  snapshot_sha256: 9b420b26f0c88c362a92d3fd0ef37e6b068dbcc5a3825290582db02ff86111cc
assessments:
- assessment_id: identity
  area: identity
  topic: Where did the cells form?
  outcome: supported
  summary: The Results identify auxiliary cells on the germ tubes of Gigaspora margarita.
    Their position on external hyphae fits the record. The INVAM account describes
    variability in the shape of the cells and their occurrence in clusters. A single
    swelling and a cluster have different counting units.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - kugapdf
  - invamsite
- assessment_id: example
  area: grounding
  topic: Which isolate and time interval do the methods identify?
  outcome: supported
  summary: Pages 190 and 191 identify MAFF520054 and specify a plate incubation of
    10 days in darkness at 25°C. The observation remains tied to this isolate under
    the existing species identifier. The printed temperature resolves the earlier
    rendering ambiguity. It does not establish a threshold or a time of first appearance.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - kugapdf
- assessment_id: structure
  area: evidence
  topic: What is visible in the named sections?
  outcome: supported
  summary: Figure 3a shows lipid bodies and vacuoles in an auxiliary cell. Figure
    3i identifies a Golgi apparatus. Figure 5c shows label on the outer wall. The
    authors leave the role of polyphosphate in the wall open. A count of germ tubes
    in this study would address a different question from a count of auxiliary cells.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - kugapdf
  - auxmarg
- assessment_id: regrowth
  area: scope
  topic: What does the other species tell us about function?
  outcome: supported
  summary: Isolated Scutellospora reticulata cells produced hyphae without colonizing
    roots under the reported conditions. The authors infer resource reallocation.
    They do not directly follow material moving to a spore. The comparison gives no
    independent observation of swelling in Gigaspora.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - declerck
  - kugapdf
- assessment_id: driver
  area: graph
  topic: Which local change initiates the swelling?
  outcome: concern
  summary: The images show the contents and wall of formed cells. The regrowth assay
    starts with isolated cells. These observations cannot establish how a region of
    a hypha expands into an auxiliary cell. No protein in these observations has a
    demonstrated causal role in initiating that transition.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - kugapdf
  - declerck
findings:
- finding_id: swelling-onset
  issue_key: auxiliary-cell-formation-driver
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of local expansion into an auxiliary cell remains open
  description: The microscopy resolves structures in existing cells. It does not identify
    a change that makes a segment of the hypha expand. The other species provides
    evidence about regrowth after cells have formed.
  target_ids:
  - traitmech:000671
  field_paths:
  - causal_graphs
  - discussions#fungal-auxiliary-cell-function
  evidence_ids:
  - kugapdf
  - declerck
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    role: authoritative trait record
actions:
- action_id: check-onset
  description: Look for direct evidence in an identified fungus that links a local
    change in the hypha to the appearance of an auxiliary cell.
  finding_ids:
  - swelling-onset
  target_ids:
  - traitmech:000671
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish initiation of swelling from its later contents, growth of a cluster
    and regrowth after isolation.
  - For a molecular explanation verify the fungal protein identity and its causal
    role in the same transition.
links:
- research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
- research/fungal_auxiliary_cell_formation-evidence-research-2026-12-26.md
- history/records/fungal_auxiliary_cell_formation/2026-12-26T085450Z-codex-381c14.yaml
- research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.json
- research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.md
limitations:
- This review verified the two primary study excerpts. It did not revisit the terminology
  page, culture catalogue, taxonomy entry or sequence analysis cited in the existing
  example.
- The reported plate incubation gives neither the time of first swelling nor a temperature
  requirement. The sections show established cells. They leave the driver of local
  expansion unresolved.
- Only the abstract was checked for Scutellospora. The INVAM comparison used the text
  of the species account. Supplements were outside scope.
- An earlier local receipt for the Kuga abstract recorded pending publication. Registration
  of the other three objects remains unverified. All checks used local material.
tags:
- microbiology
- fungi
- auxiliary-cells
```
