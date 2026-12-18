# How microbes persist inside a host cell

- Review: 20261218T182200Z-residence-in-nodule-cells-and-ciliates
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T16:00:39Z
- Finished UTC: 2026-12-18T18:22:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Endosymbiosis describes where a partner lives. Medicago shows how the host forms a compartment and supports bacterial development. Paramecium shows how a resident population can persist while individual algae turn over.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9ccb275770d7648115b2b7e35465706db4af04d3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000045 | data/traits/ecology/endosymbiosis.yaml | maintained | endosymbiosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000045 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000045 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000045 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000045 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000045 | The source check verified the ontology, 10 retained files and 22 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000045 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000045 | The live reference check passed for UniProtKB:G7IWJ5. |
| live-abstract-attempt-1 | passed | False | traitmech:000045 | 11 verified in abstracts, 11 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | passed | False | traitmech:000045 | 11 verified in abstracts, 11 absent from abstracts. The full reports supply the observations on enclosure, the DNF1 locus and algal turnover. The profile describes Buchnera. Each passage was checked against its original article or indexed abstract. |

## Scientific And Domain Assessments

### Residence within a host

identity: supported. Targets: traitmech:000045.

The broad association and its intracellular form are distinct. A reduced genome is a feature of the aphid example. The plant and ciliate studies do not require that feature.

### Enclosure and development

graph: supported. Targets: traitmech:000045.

Host vesicle transport affects formation of the interface. The plant DNF1 study separates bacterial development from initial release. Microscopy independently places mature bacteroids within nodule cells.

### A stable population can turn over

graph: supported. Targets: traitmech:000045.

Cell division and host digestion occurred while the algal count per ciliate remained approximately constant. The NC64A association provides separate evidence for persistence.

### The plant subunit and the complex

grounding: supported. Targets: traitmech:000045.

The published Medtr3g027890 locus connects DNF1 to the reference proteome and the SPC3 family. The graph attributes the comparison to a host subunit and leaves the critical cargo unspecified.

### Source coverage and record history

provenance: supported. Targets: traitmech:000045.

All 22 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 10 external files. External file counts are 10 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/femsle/fnz148; https://pmc-oa-opendata.s3.amazonaws.com/PMC6638607.1/PMC6638607.1.xml — Introduction, opening paragraph | supports | Symbiosis includes interactions with contrasting signs of fitness effects. Mutualism specifies positive effects for both partners. |
| source-2 | doi:10.1073/pnas.1200407109; https://pmc.ncbi.nlm.nih.gov/articles/PMC3361388/ — Paragraph 14 in the retained HTML | supports | Rhizobia leave threads in developing nodule cells. A host membrane encloses the released bacteria. |
| source-3 | doi:10.1126/science.1184096; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, location | supports | The authors describe a plant membrane around released rhizobia and identify this compartment as the symbiosome. |
| source-4 | doi:10.1038/srep46264; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5385875/fullTextXML — Body paragraph 18, zero-based | supports | The paper connects the plant DNF1 name to Medtr3g027890 and describes its product as a component of the signal peptidase complex. |
| source-5 | source:uniprot:G7IWJ5-json; https://rest.uniprot.org/uniprotkb/G7IWJ5.json — Entry identity | context_only | The native record, version 62 and sequence version 1, carries locus MTR_3g027890 and identifies signal peptidase complex subunit 3. Its taxon is Medicago truncatula. |
| source-6 | source:interpro:ipr007653-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007653/ — Family | context_only | The InterPro SPC3 entry represents subunit 3 of the signal peptidase complex. |
| source-7 | doi:10.1139/m81-006; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, regions of the nodule | supports | The central zone contains bacteroids in host cells. Bacteria continue to enter recently formed tissue. |
| source-8 | doi:10.1126/sciadv.adz0004; https://pmc-oa-opendata.s3.amazonaws.com/PMC12571070.1/PMC12571070.1.xml — Figure 1A and associated text | supports | Individual Chlorella variabilis cells lie within the ciliate Paramecium bursaria, each enclosed in a host membrane. The study identifies NIES-2891 as a host line. |
| source-9 | doi:10.1007/s00709-016-1073-9; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, identity and persistence | supports | The investigators recovered Chlorella variabilis NC64A from Paramecium bursaria after more than a year of association. The population remained present over that interval. |
| source-10 | doi:10.1099/mic.0.001127; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, host and transmission | supports | The profile identifies Buchnera aphidicola as an obligate aphid endosymbiont. The lineage is transmitted maternally. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000105 | supports | The METPO release marks the corresponding label obsolete. The TraitMech identifier and its placement are local curation decisions. |

## Limits And Additional Notes

- The evidence concerns intracellular examples. It does not establish that all symbionts in host tissues occupy the same compartment.
- The vesicle transport comparison concerns two proteins together. The phenotype occurred in only some nodules. G7IWJ5 is an unreviewed plant entry linked to DNF1 by the published locus.
- An approximately constant number of algae per host does not establish the fate of each cell. The persistence and turnover observations concern different algal isolates.
- The Buchnera profile describes a reduced genome. The relative contributions of drift and changes in selection remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T182200Z-residence-in-nodule-cells-and-ciliates
kind: record
repository: culturebotai/TraitMech
title: How microbes persist inside a host cell
started_at: '2026-12-17T16:00:39Z'
finished_at: '2026-12-18T18:22:00Z'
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
summary: Endosymbiosis describes where a partner lives. Medicago shows how the host
  forms a compartment and supports bacterial development. Paramecium shows how a resident
  population can persist while individual algae turn over.
source:
  git_revision: 9ccb275770d7648115b2b7e35465706db4af04d3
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
    sha256: 7060c98524384f35e43a95201d49add37dcd17b1bbca6b506a41b6a1ad86be57
    role: context
  - path: app/dashboard/priority.json
    sha256: 533d5e26db0985ed6efcd405516a051a94af3f9adfdf4aa4caeda96bc800989a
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
  - path: data/traits/ecology/endosymbiosis.yaml
    sha256: c8a2cf24a59301ac44c83da534415627c670eb0b6d01397952729b82377234ed
    role: target
  - path: data/traits/ecology/mutualism.yaml
    sha256: 70aab73b2849a2aa6b518741c4e9322f1ba0fdb0c1bff054b7ff1f7706e86b34
    role: context
  - path: data/traits/ecology/nitrogen_fixing_symbiosis.yaml
    sha256: 699ab7700248b4bd50e0aac630014fda00bd84d37cbfbd359898c7b4945cb194
    role: context
  - path: data/traits/ecology/symbiosis.yaml
    sha256: 375d7b205ec2274a07df6df59dcd5ea5874d69e87f6ad77e04cc9391475c6bc3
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
  - path: history/records/endosymbiosis/2026-12-18T171255Z-codex-f64d87.yaml
    sha256: 88a87ab1bb3a962dfd547b1fc264d26089c578bf73ef76cc3e68256ffd4453be
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 096f4b43f470d9d529d39a76a7103b00048d829b479b75456271ace1cd76b510
    role: context
  - path: pages/category/physiology.html
    sha256: 613f09381610dfc3ffb3bd511ce2ed037a53dbb4c2ea0ca178a5cf509c258b02
    role: context
  - path: pages/data/traits.json
    sha256: 0757a7e04d584a8c09d49a1ac7ac8c199ac5402b054cf7f799f19dfcf3cf0577
    role: context
  - path: pages/traits/ecology/endosymbiosis.html
    sha256: 55836f58c924e9d7b14cb19f7ed92b0d93a12b538088ac5822afc970d87ff873
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 07933371cfe394af6718963d7d05f135a69d436ef486e1bc5d163e6d5a1cd8d3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ede2e0ea4cc4bf1563938447f146ede9136da645d36b2fed207b2a4504a84c5f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f0afd2ed7e20b840f744e247b428f040fbe1dc410f9da47064e84cd5dfe2795b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a14d473ae88f6be318615a80940c51712ad83c07136d17e0631f5e5a7054f8c3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1bf180061676f1f9b638597d399470c969f440ebce6f60086c1d52e57fef1d28
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: bc5c8d5e234869fa9c69c8d73f9f0e30d2f3af82b6ca0789a5cbb98691e3a38f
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
    sha256: c5597274f25d8ad52d7cf782722c7d88902cfb4c008b8eebde7a84b56663c481
    role: context
  - path: research/endosymbiosis-causal-research-2026-12-18.md
    sha256: 3dcfa84714da34f8c3a9ee904ff8c153445767d78fc29d7ee4054aa58e3c5140
    role: context
  - path: research/endosymbiosis-causal-sources-2026-12-18.json
    sha256: 10f385d226932de7550fb8c5da846f1dde1e804dc196501ef94befa5d9e7147c
    role: context
  - path: research/kleptoplasty-mechanism-assessment-2026-12-17.json
    sha256: 91187f5a6a1a80d654b71777d7a06d92849de4eda7183b430a42310a468c465e
    role: context
  - path: research/traits/ecology/commensalism-deep-research-falcon.md
    sha256: b690aef666c96ae1bc710ff5fb96c3455592f2a4ad3985c5b9bff0ec79da9dc5
    role: context
  - path: research/traits/ecology/endosymbiosis-deep-research-falcon.md
    sha256: 820d08acd650d7cc907ed2174a4d3c8e91b1b72807e5de0ea1d22cf3b08dab8d
    role: context
  - path: research/traits/ecology/gut_associated-deep-research-falcon.md
    sha256: 4c1e69c7ba863ad8299bc05dcfb4db9790c82838d83c8a654a9c5a16bb150e65
    role: context
  - path: research/traits/ecology/habitat_association-deep-research-falcon.md
    sha256: bd97f0253fd544c285291b6d381deb9291940a3fa192388f36c831d01abcb078
    role: context
  - path: research/traits/ecology/host_associated-deep-research-falcon.md
    sha256: be2003c3d9bb1d574f9b2c1e5f22faa7af65e8fa0ddc04d84bc5dbc776cd99d6
    role: context
  - path: research/traits/ecology/mutualism-deep-research-falcon.md
    sha256: c4b37cc9fc2ea802718472e672ff92a6a712dab64832ea0c860263c2ee6d5bd1
    role: context
  - path: research/traits/ecology/nitrogen_fixing_symbiosis-deep-research-falcon.md
    sha256: 572ea0c6910655f00cbb4e862082f151761d4f59f05599d7aaeef3d073b2539d
    role: context
  - path: research/traits/ecology/nutritional_fungal_mycoparasitism-source-verification.json
    sha256: c3f4956b4b5af4ac2d89f681028610c51b9cab3a6c1a6821a09d8eec5c3a6e98
    role: context
  - path: research/traits/ecology/parasitism-deep-research-falcon.md
    sha256: c5a8eab006bf8895b993ca3d153dbea75b2aedc525cfeab1fc061af7255b54de
    role: context
  - path: research/traits/ecology/symbiosis-deep-research-falcon.md
    sha256: fb384daaf8fba83204067f2578993093867475e8a4ae8dfa0f89cd91d8097b3b
    role: context
  - path: research/traits/environment/microaerophilic-deep-research-falcon.md
    sha256: 447fca1601ce0ccde6343ebf39b645630250bf2d3d320d9a3611e86d515da70c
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
  - path: research/traits/genomics/gc_mid2-deep-research-falcon.md
    sha256: 4575b05d23c93a7d2d6ce83b15fe0a919589f39bdc1a4756e0e831a1417085b6
    role: context
  - path: research/traits/genomics/pangenome_openness-deep-research-falcon.md
    sha256: d1173c72e181c7f6dc4ac7b8136303aa6b534e2984a33c6ac582a72407ed0674
    role: context
  - path: research/traits/metabolism/syntrophy-deep-research-falcon.md
    sha256: 001464829806e8abe1925b9bcfbbc87e94c38a9f0b829731dcbd314ee54e11c2
    role: context
  - path: research/traits/physiology/nematode_repelling_activity-source-verification.json
    sha256: 4e3f2529c9123d3612d62775fb3d5e850cdc9cde88d871b7c0dc8c05f7d8c48b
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
  - path: reviews/structured/20261031T105000Z-cycle8-stage5-remediated-records-review/review.yaml
    sha256: 6447930891221aad5c8f5913cb27c72a8cf3467a29bc1fda86f822c537c43ec2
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
  - path: scripts/add_cytoplasmic_predation_trait.py
    sha256: 3b09dbec145dafbed9804b3ba32acbbed9257e527f10b60d0f36134d5a556343
    role: context
  - path: scripts/add_fungal_arbuscule_formation_trait.py
    sha256: cf6b652d611c1326259ade640e3a729710d5cce22e6bdd7b59925f87dfce1098
    role: context
  - path: scripts/add_fungal_hartig_net_formation_trait.py
    sha256: 836d708804e9bf18f8e91d6aede36c5b1f4d9b673b0f3e00092ca688e49214a9
    role: context
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
    role: context
  - path: scripts/add_hyphal_anastomosis_trait.py
    sha256: 6b4782d18c88a4d2f6f1da9d27b3f0885be66e10ec156010dc08c012771b5786
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
    role: context
  - path: scripts/add_kin_discrimination_trait.py
    sha256: 1ea5936f04c3c1aab36e2c5415ec448fdc89b2b71e3ab7329e887ef179d64d60
    role: context
  - path: scripts/add_nutritional_fungal_mycoparasitism_trait.py
    sha256: 7c15ae326bc8e6db252be661ecc7ad7d9288c372dc43e613f0fb1607801a2b23
    role: context
  - path: scripts/add_periplasmic_predation_trait.py
    sha256: c83649a2c376180778e11432aa1e3d10594218338b52717184526bdb2eedcdc2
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
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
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
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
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
  path: data/traits/ecology/endosymbiosis.yaml
  target_id: traitmech:000045
  label: endosymbiosis
  ownership_note: Check evidence of an intracellular association. Separate maintenance
    of a resident population from the case of an individual cell, and distinguish
    location from genome reduction.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000045
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Genome reduction was previously part of the graph. The observations of
      residence cannot establish the proposed evolutionary pathway. The question and
      its comparison remain attached to the trait.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000045
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000045
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000045
  command: uv run --offline python .temp/causal-20261210/inspect_symbioses_final_v1.py
    partners v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000045
  command: uv run --offline python .temp/causal-20261210/verify_symbioses_products_v1.py
    partners v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 10 retained files and 22 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000045
  command: uv run --offline python .temp/causal-20261210/verify_symbioses_associations_sources_v1.py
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
  - traitmech:000045
  command: uv run --offline python .temp/causal-20261210/check_symbioses_candidates_v1.py
    partners check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:G7IWJ5.
  target_ids:
  - traitmech:000045
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/insidehost-canary-v2 --out .temp/causal-20261210/insidehost-canary-uniprot-v2.tsv
    --accession G7IWJ5
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 11 verified in abstracts, 11 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000045
  command: just verify-snippets --record .temp/causal-20261210/insidehost-record-draft.yaml
    --out .temp/causal-20261210/insidehost-live-snippets.tsv --delay 28
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: passed
  required: false
  summary: 11 verified in abstracts, 11 absent from abstracts. The full reports supply
    the observations on enclosure, the DNF1 locus and algal turnover. The profile
    describes Buchnera. Each passage was checked against its original article or indexed
    abstract.
  target_ids:
  - traitmech:000045
  command: just verify-snippets --record .temp/causal-20261210/insidehost-record-draft-v2.yaml
    --out .temp/causal-20261210/insidehost-live-snippets-v2.tsv --delay 28
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1093/femsle/fnz148
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6638607.1/PMC6638607.1.xml
    — Introduction, opening paragraph
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: Symbiosis includes interactions with contrasting signs of fitness effects.
    Mutualism specifies positive effects for both partners.
  snapshot_sha256: d50e6b23011ccf0f3b94c56fcfecf14eb42088a57cf93432b609d4f2751fb466
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.1200407109
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3361388/ — Paragraph 14 in the
    retained HTML
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: Rhizobia leave threads in developing nodule cells. A host membrane encloses
    the released bacteria.
  snapshot_sha256: f66f179736cc06aa6eff4288b0d773e9e90dc40f1924ef678330c850fabc64c3
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1126/science.1184096
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, location
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: The authors describe a plant membrane around released rhizobia and identify
    this compartment as the symbiosome.
  snapshot_sha256: a924e5f833de876ee76142a4503f4b73f69a96ca299c6372c5a5da6928b4aa5f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/srep46264
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5385875/fullTextXML
    — Body paragraph 18, zero-based
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: The paper connects the plant DNF1 name to Medtr3g027890 and describes its
    product as a component of the signal peptidase complex.
  snapshot_sha256: d9278006eb74e19caa4455a6d7d13cd6c03502017f801fb27cea6b0f7160a2c7
- evidence_id: source-5
  kind: database
  reference: source:uniprot:G7IWJ5-json
  locator: https://rest.uniprot.org/uniprotkb/G7IWJ5.json — Entry identity
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: context_only
  summary: The native record, version 62 and sequence version 1, carries locus MTR_3g027890
    and identifies signal peptidase complex subunit 3. Its taxon is Medicago truncatula.
  snapshot_sha256: a8181c879a1c76129e380ee9baa58002615425c4b8d39af42c9f3b6948f53c10
- evidence_id: source-6
  kind: database
  reference: source:interpro:ipr007653-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007653/ — Family
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: context_only
  summary: The InterPro SPC3 entry represents subunit 3 of the signal peptidase complex.
  snapshot_sha256: 0a72f9700595c12cea964097a59fe8f3a93f5e7fdc15c929f96a669c58ba248d
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1139/m81-006
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, regions
    of the nodule
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: The central zone contains bacteroids in host cells. Bacteria continue to
    enter recently formed tissue.
  snapshot_sha256: 27ea24d250dbc48ebda13411f976b8d4cce98015891ca96c8c7b38248982f3db
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1126/sciadv.adz0004
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12571070.1/PMC12571070.1.xml
    — Figure 1A and associated text
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: Individual Chlorella variabilis cells lie within the ciliate Paramecium
    bursaria, each enclosed in a host membrane. The study identifies NIES-2891 as
    a host line.
  snapshot_sha256: 82e72b2ff641e101024a917082309d81f478826f47b8f5b7fee30eea08ec4ad4
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1007/s00709-016-1073-9
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, identity
    and persistence
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: The investigators recovered Chlorella variabilis NC64A from Paramecium
    bursaria after more than a year of association. The population remained present
    over that interval.
  snapshot_sha256: 8b27df051b05fd22db499f55fc533688579806d77812de9b853fb8f09fb0ada5
- evidence_id: source-10
  kind: authority
  reference: doi:10.1099/mic.0.001127
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, host
    and transmission
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: The profile identifies Buchnera aphidicola as an obligate aphid endosymbiont.
    The lineage is transmitted maternally.
  snapshot_sha256: fa42b8d51b6d8470d1b1844bff5d43f8d29b1a8737984a16c33c511df8c44fcc
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000105
  accessed_at: '2026-12-18T17:09:00.839239Z'
  support: supports
  summary: The METPO release marks the corresponding label obsolete. The TraitMech
    identifier and its placement are local curation decisions.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: location
  area: identity
  topic: Residence within a host
  outcome: supported
  summary: The broad association and its intracellular form are distinct. A reduced
    genome is a feature of the aphid example. The plant and ciliate studies do not
    require that feature.
  target_ids:
  - traitmech:000045
  evidence_ids:
  - source-1
  - source-2
  - source-9
  - source-10
  - release-metpo
- assessment_id: development
  area: graph
  topic: Enclosure and development
  outcome: supported
  summary: Host vesicle transport affects formation of the interface. The plant DNF1
    study separates bacterial development from initial release. Microscopy independently
    places mature bacteroids within nodule cells.
  target_ids:
  - traitmech:000045
  evidence_ids:
  - source-2
  - source-3
  - source-7
  - release-metpo
- assessment_id: turnover
  area: graph
  topic: A stable population can turn over
  outcome: supported
  summary: Cell division and host digestion occurred while the algal count per ciliate
    remained approximately constant. The NC64A association provides separate evidence
    for persistence.
  target_ids:
  - traitmech:000045
  evidence_ids:
  - source-8
  - source-9
  - release-metpo
- assessment_id: identity
  area: grounding
  topic: The plant subunit and the complex
  outcome: supported
  summary: The published Medtr3g027890 locus connects DNF1 to the reference proteome
    and the SPC3 family. The graph attributes the comparison to a host subunit and
    leaves the critical cargo unspecified.
  target_ids:
  - traitmech:000045
  evidence_ids:
  - source-3
  - source-4
  - source-5
  - source-6
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 22 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 10 external files. External file counts are 10 locally
    imported with publication pending. Each record has its own event history and a
    linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000045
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
findings: []
actions: []
links:
- research/endosymbiosis-causal-sources-2026-12-18.json
- research/endosymbiosis-causal-research-2026-12-18.md
- history/records/endosymbiosis/2026-12-18T171255Z-codex-f64d87.yaml
limitations:
- The evidence concerns intracellular examples. It does not establish that all symbionts
  in host tissues occupy the same compartment.
- The vesicle transport comparison concerns two proteins together. The phenotype occurred
  in only some nodules. G7IWJ5 is an unreviewed plant entry linked to DNF1 by the
  published locus.
- An approximately constant number of algae per host does not establish the fate of
  each cell. The persistence and turnover observations concern different algal isolates.
- The Buchnera profile describes a reduced genome. The relative contributions of drift
  and changes in selection remain open.
tags:
- microbiology
- microbial-ecology
- endosymbiosis
- primary-evidence
```
