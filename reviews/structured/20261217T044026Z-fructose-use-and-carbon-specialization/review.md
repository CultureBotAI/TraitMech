# Why growth on fructose is only part of the story

- Review: 20261217T044026Z-fructose-use-and-carbon-specialization
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T19:33:43Z
- Finished UTC: 2026-12-17T04:40:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The transport study explains how a yeast grows on one of the carbon sources it can use. The independent survey establishes a narrow carbon profile for a named isolate using a comparison with randomized profiles.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a7d091fbf5683c8a1715d86cd5ed84d365370290.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000177 | data/traits/other/specialist.yaml | maintained | specialist |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000177 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000177 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000177 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000177 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000177 | The source check verified 17 retained files and 10 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000177 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000177 | The live reference check passed for UniProtKB:C5DSI4. |
| live-abstract-attempt-1 | failed | False | traitmech:000177 | 10 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000177 | 10 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000177 | 10 unresolved. The abstract service could not resolve the five DOIs in three attempts. On the final attempt all five requests returned HTTP 503. The abstract check therefore supplies no verification. All ten excerpts were checked directly against the retained sources. The strain measurements were checked independently in the original workbooks. |

## Scientific And Domain Assessments

### Which dimension the survey measures

identity: supported. Targets: traitmech:000177.

The two ecological definitions cover several dimensions of a niche. Figure 3 classifies carbon use independently of nitrogen use. Both are narrower questions than the range of habitats a yeast occupies.

### Which substrates supported isolate 34863

identity: supported. Targets: traitmech:000177.

The row in each classification workbook has the same 25 numeric measurements as the rate table. Fructose, mannose and glucose gave positive carbon responses. Allantoin belongs to the nitrogen comparison.

### How fructose uptake supports growth

graph: supported. Targets: traitmech:000177.

ZrFsy1 transports fructose in the heterologous assay. Figures 8 and 9 compare native growth of UL4 and S1. The difference is most apparent at low fructose concentrations. Other proteins can also transport fructose.

### How the gene maps to the protein

grounding: supported. Targets: traitmech:000177.

The locus and Gene ID in the study match C5DSI4. All 564 residues match CAR26745.1, and the proteome identifies CBS 732.

### Source coverage and record history

provenance: supported. Targets: traitmech:000177.

All 10 excerpt occurrences matched the retained sources. The manifest covers 17 files, with 17 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/femsec/fiaa240; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, opening sentences | supports | The paper distinguishes broad and narrow niche requirements along environmental axes including resource use. Interactions can modify realised niches. |
| source-2 | doi:10.1038/s41559-023-02027-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC10172124.1/PMC10172124.1.xml — Abstract, Results on social niche breadth and Methods | supports | The score uses variation in the composition of communities in which a taxon occurs. It is distinct from laboratory growth across carbon sources. |
| source-3 | doi:10.1126/science.adj4503; https://pmc.ncbi.nlm.nih.gov/articles/PMC11298794/ — Results on carbon niche breadth and Methods | supports | The researchers measured resource use across 853 yeasts. They distinguished three carbon breadth classes by comparing the measurements with randomized growth data. Carbon and nitrogen breadth were evaluated separately. |
| source-4 | doi:10.1126/science.adj4503; https://jlsteenwyk.com/publication_pdfs/2024_Opulente_and_LaBella_etal_Science.pdf — Printed page 3 and page 10, methods | context_only | The authors report 853 yeast strains tested for growth on 18 carbon sources and six nitrogen sources. Carbon classifications comprise 110 specialists, 648 standard strains and 95 generalists. The Figshare description counts species. |
| source-5 | source:figshare:article-22806455-v2-json; https://api.figshare.com/v2/articles/22806455/versions/2 — File list, identifiers 41164340 and 54122423 | context_only | The repository lists an archive of carbon and nitrogen classifications together with an updated workbook. The computed and supplied MD5 digests match for both. |
| source-6 | source:figshare:file-41164340-zip; https://ndownloader.figshare.com/files/41164340 — Sheet1, columns E and F | context_only | Of 853 rows, 110 are carbon specialists, 648 standard and 95 generalists. The nitrogen counts are 99, 669 and 85 respectively. The counts refer to rows. |
| source-7 | source:figshare:file-54122423-xlsx; https://ndownloader.figshare.com/files/54122423 — Sheet1, rows 3 to 856 | context_only | The updated workbook has 854 distinct identifiers with 111 carbon specialists, 648 standard cases and 95 generalists. All 853 old profiles recur. A Saturnispora entry with identifier 38678 is additional. |
| source-8 | source:figshare:article-22840730-v1-json; https://api.figshare.com/v2/articles/22840730/versions/1 — Files for version 1 | context_only | The deposit supplies five objects, including the README, raw phenotype data, yeast growth rates, normalized rates and curve fits. |
| source-9 | source:figshare:file-43206309-txt; https://ndownloader.figshare.com/files/43206309 — File Structure and Description | context_only | The authors describe replicate optical density readings and identify grofit as the tool used to calculate average growth rates by strain and resource. |
| source-10 | source:figshare:file-40705427-xlsx; https://ndownloader.figshare.com/files/40705427 — GrowthRates_Yeasts row 105 | context_only | Debaryomyces hansenii 34659 has positive values for 13 carbon sources and two nitrogen sources. Its carbon class is Generalist in both tables. |
| source-11 | doi:10.1371/journal.pone.0068165; https://pmc-oa-opendata.s3.amazonaws.com/PMC3699521.1/PMC3699521.1.xml — Results, gene assignment and specificity | supports | The paper assigns ZrFSY1 to ZYRO0C00374g in CBS 732. Uptake measurements in a transporter-deficient Saccharomyces host support high-affinity, low-capacity fructose uptake. |
| source-12 | doi:10.1371/journal.pone.0068165; https://pmc-oa-opendata.s3.amazonaws.com/PMC3699521.1/PMC3699521.1.pdf — Pages 5–6, Figures 3–5 | context_only | The growth and first symport plots use a Saccharomyces host. Figure 5 separately reports pH responses in CBS 732. |
| source-13 | doi:10.1099/mic.0.044446-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract | supports | The authors distinguish fructose-specific ZrFfz1 and dual glucose/fructose ZrFfz2. Relative fructose preference and the number of carbon sources used are different observations. |
| source-14 | source:uniprot:C5DSI4-json; https://rest.uniprot.org/uniprotkb/C5DSI4.json — Entry 81, sequence 1 | context_only | The unreviewed entry for ZYRO0C00374p has 564 residues and a cross-reference to the sugar transporter-like family. The record is assigned to Zygosaccharomyces rouxii. |
| source-15 | source:ncbi:CAR26745.1-genpept; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Source, CDS and translation | context_only | The record identifies chromosome C of Zygosaccharomyces rouxii CBS 732 as the source of CAR26745.1. All 564 residues match C5DSI4. |
| source-16 | source:uniprot:proteome-UP000008536-json; https://rest.uniprot.org/proteomes/UP000008536.json — Taxonomy and components | context_only | The proteome names CBS 732 and lists CU928175 as chromosome C. Its taxonomic identifier is the species 4956. |
| source-17 | source:uniprot:ZYRO0C00374g-CAR26745-json; https://rest.uniprot.org/uniprotkb/search — Protein and gene cross-references | context_only | C5DSI4 matches the study by locus ZYRO0C00374g, EMBL translation CAR26745.1 and Gene ID 8202866. The entry uses the submitted label ZYRO0C00374p. |

## Limits And Additional Notes

- The native comparison concerns growth of UL4 and S1 at low fructose availability. It supplies no explanation for a missing response on another carbon source.
- The reference proteome comes from CBS 732. The survey lists isolate 34863. The records do not establish that these stocks are identical.
- The label applies to the carbon comparison. The same isolate falls in the standard group for nitrogen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T044026Z-fructose-use-and-carbon-specialization
kind: record
repository: culturebotai/TraitMech
title: Why growth on fructose is only part of the story
started_at: '2026-12-16T19:33:43Z'
finished_at: '2026-12-17T04:40:26Z'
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
summary: The transport study explains how a yeast grows on one of the carbon sources
  it can use. The independent survey establishes a narrow carbon profile for a named
  isolate using a comparison with randomized profiles.
source:
  git_revision: a7d091fbf5683c8a1715d86cd5ed84d365370290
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
    sha256: 7156ce75fb26d04f9e20958d0be2d316554a9378edef08e7634e42279352027f
    role: context
  - path: app/dashboard/priority.json
    sha256: e1e35a2570eccdd600ec2d21cdd725239f61e1be7daedfee142e5289b3d543e5
    role: context
  - path: app/discussions/data.js
    sha256: 248575c815e41bbc684cbf3514fa852c4d03b95622d21b66e5fe5eaf17e1a0cb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/other/generalist.yaml
    sha256: 8ffb164656488cbe4dbc9c0d821ec57a93b6ec64dba1298a387466cd2b9868d3
    role: context
  - path: data/traits/other/specialist.yaml
    sha256: d6261a4ec7f7ee6c6aa6b3bd77371b034258d0e7afa6f99adf6a6238d72d3281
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
  - path: history/records/generalist/2026-09-12T223530Z-codex-3448f9.yaml
    sha256: 57440f748783b6cca0b3b48af6d2ceb4ad7a925d9b6a71d9c8ee7876036d7ec9
    role: context
  - path: history/records/specialist/2026-09-13T170541Z-codex-12f2dc.yaml
    sha256: 3c2ac9de69273dd8a7b6f51263e242fe8e933164f82a904c12e391b4fc77ec84
    role: context
  - path: history/records/specialist/2026-12-17T031747Z-codex-275860.yaml
    sha256: fe6f3ee9d8e5ab85c1607c7e996951e44d14350e052ec7d74ae750900e873146
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a4f72f335af0bf5d82dc8b0fa581f10b99b8085d3f7ceaa83970576831d242d3
    role: context
  - path: pages/category/physiology.html
    sha256: f289d336a8781bc0f079413275696cf0b1ddfca4ce69771b623bf4fd007cebd5
    role: context
  - path: pages/data/traits.json
    sha256: 4049336c0ce9379c7358ab4615516472b08bd3e4fd297d92198a6b7b49367b3d
    role: context
  - path: pages/traits/other/specialist.html
    sha256: 9afce4cf0ec59b9dac73deee63f1ea16f4009e784d9e3c7181cced62e89869c7
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 08c94cde6f1b17d43d8775791f56a1a37cdb05a42fb28feaddf9e286db639ecc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f599a811955cb881b42e959a3b19526ab889e767b1d945463e80efeafa9a7f53
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c16dd4ad54a279041d3845200ada973ad8b845cb359575b02f3ca04194f6019e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 263774918da5b20d9d5177358939ad9c59e01179ec2189f5aa15e91d28d3646c
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c481276d8347b2f0fd92188f4ee3082c6945ae1590095bfd3468cb78dd80a29e
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6f4dec928f80d18c256f02c365f832eda38a38642c69258321820fdb102a6529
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
    sha256: 1d7e94b482e1e490d94c7ad1a116022991f4e6681f3c422253c3ebf9d85498ce
    role: context
  - path: research/specialist-causal-research-2026-12-17.md
    sha256: daab8fdaa0fb588c1faa59968665bca2022089a632ff202ffa86252443c7298d
    role: context
  - path: research/specialist-causal-sources-2026-12-17.json
    sha256: e50c737b213719df129592cad2ba696a886b0bf4c353910544450027aac873fc
    role: context
  - path: research/traits/environment/delta_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 597d06b40aad795251170d7b6e29c775c8e0c288cd32e155626e59950709f4e0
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
  - path: scripts/add_generalist_trait.py
    sha256: 55655f2cee4c6b2cd800cedd6f1fc5d3333ed047e02261036ba42b8d9deec6c5
    role: context
  - path: scripts/add_specialist_trait.py
    sha256: 8139598e3d9c014459664ae28757c9c17b96037df3ee4605bd1645fa96384594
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
  path: data/traits/other/specialist.yaml
  target_id: traitmech:000177
  label: specialist
  ownership_note: Check narrow resource use against a measured comparison and distinguish
    substrate restriction from broad claims about all habitats.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000177
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: This assessment leaves habitat restriction, substrate losses and the cause
      of negative growth responses open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000177
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000177
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000177
  command: uv run --offline python .temp/causal-20261210/inspect_breadth_final_v1.py
    breadth v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000177
  command: uv run --offline python .temp/causal-20261210/verify_breadth_products_v1.py
    breadth v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 17 retained files and 10 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000177
  command: uv run --offline python .temp/causal-20261210/verify_breadth_resources_sources_v1.py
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
  - traitmech:000177
  command: uv run --offline python .temp/causal-20261210/check_breadth_candidates_v1.py
    breadth check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:C5DSI4.
  target_ids:
  - traitmech:000177
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/breadthspec-canary-v2 --out .temp/causal-20261210/breadthspec-canary-uniprot-v2.tsv
    --accession C5DSI4
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 10 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000177
  command: just verify-snippets --record .temp/causal-20261210/breadthspec-record-draft-v2.yaml
    --out .temp/causal-20261210/breadthspec-live-snippets.tsv --delay 160
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 10 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000177
  command: just verify-snippets --record .temp/causal-20261210/breadthspec-record-draft-v2.yaml
    --out .temp/causal-20261210/breadthspec-live-snippets-v2.tsv --delay 216
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 10 unresolved. The abstract service could not resolve the five DOIs in
    three attempts. On the final attempt all five requests returned HTTP 503. The
    abstract check therefore supplies no verification. All ten excerpts were checked
    directly against the retained sources. The strain measurements were checked independently
    in the original workbooks.
  target_ids:
  - traitmech:000177
  command: just verify-snippets --record .temp/causal-20261210/breadthspec-record-draft-v2.yaml
    --out .temp/causal-20261210/breadthspec-live-snippets-v3.tsv --delay 288
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1093/femsec/fiaa240
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, opening
    sentences
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: supports
  summary: The paper distinguishes broad and narrow niche requirements along environmental
    axes including resource use. Interactions can modify realised niches.
  snapshot_sha256: 135acdd20843cac2ac461cfdfe1b1b0ccdb25afbfd5c6eba635b1ffcf9353a48
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41559-023-02027-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10172124.1/PMC10172124.1.xml
    — Abstract, Results on social niche breadth and Methods
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: supports
  summary: The score uses variation in the composition of communities in which a taxon
    occurs. It is distinct from laboratory growth across carbon sources.
  snapshot_sha256: 71dfd219178606dc6d12a214bf84261fc7a119cc909ff468399625a87f25c1ec
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1126/science.adj4503
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11298794/ — Results on carbon
    niche breadth and Methods
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: supports
  summary: The researchers measured resource use across 853 yeasts. They distinguished
    three carbon breadth classes by comparing the measurements with randomized growth
    data. Carbon and nitrogen breadth were evaluated separately.
  snapshot_sha256: ebde21efd1f98d6d381a23cc4f29f7f9ec2efa4f879c5cd54cf80b867d5f8f8f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1126/science.adj4503
  locator: https://jlsteenwyk.com/publication_pdfs/2024_Opulente_and_LaBella_etal_Science.pdf
    — Printed page 3 and page 10, methods
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The authors report 853 yeast strains tested for growth on 18 carbon sources
    and six nitrogen sources. Carbon classifications comprise 110 specialists, 648
    standard strains and 95 generalists. The Figshare description counts species.
  snapshot_sha256: 80dd47d8ed1a4532775b2fcb244a0c6bcbc2902429ff3bbe34ac6b20be6970b2
- evidence_id: source-5
  kind: database
  reference: source:figshare:article-22806455-v2-json
  locator: https://api.figshare.com/v2/articles/22806455/versions/2 — File list, identifiers
    41164340 and 54122423
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The repository lists an archive of carbon and nitrogen classifications
    together with an updated workbook. The computed and supplied MD5 digests match
    for both.
  snapshot_sha256: 747b1736f4a16ea2ccd2690e318822b4bbd87ec5d8c24bf40396c9d925fc6e79
- evidence_id: source-6
  kind: database
  reference: source:figshare:file-41164340-zip
  locator: https://ndownloader.figshare.com/files/41164340 — Sheet1, columns E and
    F
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: Of 853 rows, 110 are carbon specialists, 648 standard and 95 generalists.
    The nitrogen counts are 99, 669 and 85 respectively. The counts refer to rows.
  snapshot_sha256: 2d124ced10f08e6d9baeff27f86b939a511c9ec1a9c7936c04b44f09fb5925c9
- evidence_id: source-7
  kind: database
  reference: source:figshare:file-54122423-xlsx
  locator: https://ndownloader.figshare.com/files/54122423 — Sheet1, rows 3 to 856
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The updated workbook has 854 distinct identifiers with 111 carbon specialists,
    648 standard cases and 95 generalists. All 853 old profiles recur. A Saturnispora
    entry with identifier 38678 is additional.
  snapshot_sha256: 3dd9ee5c59c4cde2891ddeaed63afb8901763fb67466f30492683f8ff80c2306
- evidence_id: source-8
  kind: database
  reference: source:figshare:article-22840730-v1-json
  locator: https://api.figshare.com/v2/articles/22840730/versions/1 — Files for version
    1
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The deposit supplies five objects, including the README, raw phenotype
    data, yeast growth rates, normalized rates and curve fits.
  snapshot_sha256: 1ac8dd9aceedf81ecf7c2ce254b4aa50acf68def21bad58cae87036b41655544
- evidence_id: source-9
  kind: database
  reference: source:figshare:file-43206309-txt
  locator: https://ndownloader.figshare.com/files/43206309 — File Structure and Description
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The authors describe replicate optical density readings and identify grofit
    as the tool used to calculate average growth rates by strain and resource.
  snapshot_sha256: e33266360ae5272b2ee2a3fafb4f022cf4d0f416419229256bda3834283dc239
- evidence_id: source-10
  kind: database
  reference: source:figshare:file-40705427-xlsx
  locator: https://ndownloader.figshare.com/files/40705427 — GrowthRates_Yeasts row
    105
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: Debaryomyces hansenii 34659 has positive values for 13 carbon sources and
    two nitrogen sources. Its carbon class is Generalist in both tables.
  snapshot_sha256: cff951ba3ca303af9909b15136de2f2997df7dc7f2991f4bdb7b3ce68d0cfe0b
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1371/journal.pone.0068165
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3699521.1/PMC3699521.1.xml
    — Results, gene assignment and specificity
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: supports
  summary: The paper assigns ZrFSY1 to ZYRO0C00374g in CBS 732. Uptake measurements
    in a transporter-deficient Saccharomyces host support high-affinity, low-capacity
    fructose uptake.
  snapshot_sha256: 8097c30cb33001ededea5204cc675afa164abaa12198f90d2a37245fa00eb237
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1371/journal.pone.0068165
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3699521.1/PMC3699521.1.pdf
    — Pages 5–6, Figures 3–5
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The growth and first symport plots use a Saccharomyces host. Figure 5 separately
    reports pH responses in CBS 732.
  snapshot_sha256: 611dd4c8eec8edbf44d675b087643c033c72a3e5200d38d52deb0ec103deb38c
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1099/mic.0.044446-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: supports
  summary: The authors distinguish fructose-specific ZrFfz1 and dual glucose/fructose
    ZrFfz2. Relative fructose preference and the number of carbon sources used are
    different observations.
  snapshot_sha256: 0669f05185ace4818f82491875c16319d6a5298359cc4ccbc6924c106fb3e84d
- evidence_id: source-14
  kind: database
  reference: source:uniprot:C5DSI4-json
  locator: https://rest.uniprot.org/uniprotkb/C5DSI4.json — Entry 81, sequence 1
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The unreviewed entry for ZYRO0C00374p has 564 residues and a cross-reference
    to the sugar transporter-like family. The record is assigned to Zygosaccharomyces
    rouxii.
  snapshot_sha256: e9a6ec139ad0e0ed0f259e0c30b7c6fbc1983fafb9a1e99d11de384a432e80c6
- evidence_id: source-15
  kind: database
  reference: source:ncbi:CAR26745.1-genpept
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Source, CDS
    and translation
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The record identifies chromosome C of Zygosaccharomyces rouxii CBS 732
    as the source of CAR26745.1. All 564 residues match C5DSI4.
  snapshot_sha256: 8b76a42d331af51864c2947221e02099ba1a0f96e73ed4c82c2fbc049b51c4c4
- evidence_id: source-16
  kind: database
  reference: source:uniprot:proteome-UP000008536-json
  locator: https://rest.uniprot.org/proteomes/UP000008536.json — Taxonomy and components
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: The proteome names CBS 732 and lists CU928175 as chromosome C. Its taxonomic
    identifier is the species 4956.
  snapshot_sha256: c55068cabcf0baa3b6d8854daa44e0baa751e2b0db979d0f77be11ed38fe090d
- evidence_id: source-17
  kind: database
  reference: source:uniprot:ZYRO0C00374g-CAR26745-json
  locator: https://rest.uniprot.org/uniprotkb/search — Protein and gene cross-references
  accessed_at: '2026-12-17T03:14:56.205795Z'
  support: context_only
  summary: C5DSI4 matches the study by locus ZYRO0C00374g, EMBL translation CAR26745.1
    and Gene ID 8202866. The entry uses the submitted label ZYRO0C00374p.
  snapshot_sha256: 20e8f413541351f6231f1fae74e439b0d9c705ecd30039f8e51f6d69602d3bc2
assessments:
- assessment_id: breadth
  area: identity
  topic: Which dimension the survey measures
  outcome: supported
  summary: The two ecological definitions cover several dimensions of a niche. Figure
    3 classifies carbon use independently of nitrogen use. Both are narrower questions
    than the range of habitats a yeast occupies.
  target_ids:
  - traitmech:000177
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: profile
  area: identity
  topic: Which substrates supported isolate 34863
  outcome: supported
  summary: The row in each classification workbook has the same 25 numeric measurements
    as the rate table. Fructose, mannose and glucose gave positive carbon responses.
    Allantoin belongs to the nitrogen comparison.
  target_ids:
  - traitmech:000177
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
- assessment_id: capacity
  area: graph
  topic: How fructose uptake supports growth
  outcome: supported
  summary: ZrFsy1 transports fructose in the heterologous assay. Figures 8 and 9 compare
    native growth of UL4 and S1. The difference is most apparent at low fructose concentrations.
    Other proteins can also transport fructose.
  target_ids:
  - traitmech:000177
  evidence_ids:
  - source-11
  - source-12
  - source-13
- assessment_id: identity
  area: grounding
  topic: How the gene maps to the protein
  outcome: supported
  summary: The locus and Gene ID in the study match C5DSI4. All 564 residues match
    CAR26745.1, and the proteome identifies CBS 732.
  target_ids:
  - traitmech:000177
  evidence_ids:
  - source-14
  - source-15
  - source-16
  - source-17
  - source-11
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 10 excerpt occurrences matched the retained sources. The manifest covers
    17 files, with 17 awaiting receipt verification. Each record has its own event
    history and a linked source revision. The check compared generated pages and search
    entries with the written records.
  target_ids:
  - traitmech:000177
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
- research/specialist-causal-sources-2026-12-17.json
- research/specialist-causal-research-2026-12-17.md
- history/records/specialist/2026-12-17T031747Z-codex-275860.yaml
limitations:
- The native comparison concerns growth of UL4 and S1 at low fructose availability.
  It supplies no explanation for a missing response on another carbon source.
- The reference proteome comes from CBS 732. The survey lists isolate 34863. The records
  do not establish that these stocks are identical.
- The label applies to the carbon comparison. The same isolate falls in the standard
  group for nitrogen.
tags:
- microbiology
- carbon-niche-breadth
- specialist
- primary-evidence
```
