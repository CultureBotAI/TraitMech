# Which protein converts lysine to cadaverine?

- Review: 20261220T154242Z-cada-identity-and-lysine-reaction-balance
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T06:48:34Z
- Finished UTC: 2026-12-20T15:42:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

CadA illustrates how a cell can exhibit lysine decarboxylase activity. The graph follows the two inputs and two outputs of the charged reaction.

## Scope And Provenance

Lysine decarboxylase activity, the charged reaction and the identity of the enzyme in E. coli K-12.

Selection: One enzyme phenotype with a reviewed bacterial example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 923c5e5efed3251810c9a22ee85bd673858195f7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000153 | data/traits/physiology/lysine_decarboxylase_activity.yaml | maintained | lysine decarboxylase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000153 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000153 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000153 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000153 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000153 | The source check verified the ontology, 6 retained files and 12 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000153 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000153 | The live reference check passed for UniProtKB:P0A9H3. |
| live-abstract-attempt-1 | passed | False | traitmech:000153 | 3 verified in abstracts, 1 absent from abstracts. Europe PMC verified three excerpts in the abstract. The fourth occurs in the article title, which was checked directly in the PubMed XML. Eight URL excerpts were checked in the original database files. |

## Scientific And Domain Assessments

### Keep the phenotype and enzyme activity distinct

identity: supported. Targets: traitmech:000153.

The trait describes a cell with an active enzyme. GO:0008923 identifies the molecular function, so its use is confined to the activity node. The exact phenotype cross-reference remains open.

### Tie the example to one organism study

graph: supported. Targets: traitmech:000153.

Moreau identifies CadA in the title and reports the production of cadaverine in the abstract. The species and K-12 examples represent one observation at two taxonomic levels.

### Resolve the two protein family annotations

grounding: supported. Targets: traitmech:000153.

UniProtKB:P0A9H3 lists two NCBIfam matches. NF011929 agrees with the gene name cadA and the reviewed protein name. NF011928 describes LdcC. The previous InterPro family covers enzymes with several substrates.

### Assign the catalytic role to CadA

graph: supported. Targets: traitmech:000153.

The reviewed CadB entry identifies an antiporter. The graph retains CadB in the scope explanation and uses only CadA as an example of the enzyme.

### Balance the four chemical participants

graph: supported. Targets: traitmech:000153.

One lysinium ion and one proton yield a cadaverine dication and carbon dioxide. Each side contains six carbons, sixteen hydrogens, two nitrogens and two oxygens, with charge +2.

### Source coverage and record history

provenance: supported. Targets: traitmech:000153.

All twelve excerpts match retained sources. The review uses the original PubMed title and abstract, two reviewed protein entries, two protein family records and the enzyme nomenclature entry. The manifest covers the pinned ontology and 6 external files. External file counts are 6 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:p0a9h3-json; https://rest.uniprot.org/uniprotkb/P0A9H3.json — Entry identity | supports | P0A9H3 identifies the reviewed lysine decarboxylase in taxon 83333 and proteome UP000000625. The entry version is 146 and the sequence version is 1. |
| source-2 | doi:10.1128/jb.01306-06; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Title and abstract | supports | The study identifies CadA as an E. coli lysine decarboxylase and reports cadaverine as a product. Both inherited excerpts occur verbatim. |
| source-3 | source:uniprot:p0aae8-json; https://rest.uniprot.org/uniprotkb/P0AAE8.json — Recommended name and gene | context_only | The reviewed record for cadB in taxon 83333 identifies an antiporter. Entry version 142 has sequence version 1. |
| source-4 | source:iubmb:ec-4-1-1-18-html; https://iubmb.qmul.ac.uk/enzyme/EC4/1/1/18.html — Reaction | supports | The enzyme converts L-lysine into cadaverine and carbon dioxide. |
| source-5 | source:ncbi:NF011929-family-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011929 — Family accession and description | supports | NCBI describes the inducible lysine decarboxylase family under NF011929. |
| source-6 | source:ncbi:NF011928-family-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011928 — Family accession and description | context_only | NCBI describes the constitutive LdcC family under NF011928. |
| release-metpo | METPO 2026-06-12; metpo.owl — lysine decarboxylase activity | supports | The organismal phenotype retains its local identifier under phenotype. |
| release-go | GO releases/2026-07-26; go.obo — GO:0008923 | supports | GO:0008923 identifies the function with EC 4.1.1.18 and RHEA:22352. |
| release-chebi | CHEBI 254; chebi.obo — CHEBI:15378, CHEBI:16526, CHEBI:18019, CHEBI:18127, CHEBI:32551, CHEBI:58384 | supports | The two charged reactants and two products conserve all atoms and total charge. |

## Limits And Additional Notes

- The two taxon examples describe a single report on E. coli.
- The family assignment uses the reviewed gene name and protein function. The same accession has a second profile match.
- The primary evidence was checked in the article title and abstract. The exact chemical forms come from the reviewed reaction and ChEBI.
- RHEA:22352 is cross-referenced by UniProtKB and GO. The direct Rhea table request returned HTTP 403, so it contributes no retained source file.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T154242Z-cada-identity-and-lysine-reaction-balance
kind: record
repository: culturebotai/TraitMech
title: Which protein converts lysine to cadaverine?
started_at: '2026-12-19T06:48:34Z'
finished_at: '2026-12-20T15:42:42Z'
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
summary: CadA illustrates how a cell can exhibit lysine decarboxylase activity. The
  graph follows the two inputs and two outputs of the charged reaction.
source:
  git_revision: 923c5e5efed3251810c9a22ee85bd673858195f7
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
    sha256: 1af2441e23e2a50a7c66a4ab0887b91fbd9129816c0b87c6c521f47070d66d7d
    role: context
  - path: app/dashboard/priority.json
    sha256: ed6d5b7822d6fa519799e0259f79a577f4d3636f862aef98eba652476d835d69
    role: context
  - path: app/discussions/data.js
    sha256: 75efd8ad98bba31e801ae95a295c149a6ef40d08ec7b5d63ac7d1fe0af90c7d3
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/physiology/lysine_decarboxylase_activity.yaml
    sha256: 461606dcda894b76c57d20c2190558ebb50ebb2ddb233ec4f51f429fb7976d91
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
  - path: history/records/lysine_decarboxylase_activity/2026-09-12T013623Z-codex-494607.yaml
    sha256: 12601d0fa68a260d266d5886b612039f8047da19eca18a33bf9b22d2260252d4
    role: context
  - path: history/records/lysine_decarboxylase_activity/2026-12-20T144437Z-codex-932ec9.yaml
    sha256: 62c45b03dba93ab7a4f2eb91a26a57ca56042aba9dd80a6be09f792a8290c520
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 410a7e16d0445042ac368cf03ae787a669861a0f7449198d89ae07b8f07c4d70
    role: context
  - path: pages/category/physiology.html
    sha256: 84073f82ee539acc14fc6e8a5839c472170eade3b306e17169635a39971fc7cd
    role: context
  - path: pages/data/traits.json
    sha256: 3b8740470d68ffc72aeb5de46cd3a1b8945f3f2d1a6bc9a07c7bbb81fce50178
    role: context
  - path: pages/traits/physiology/lysine_decarboxylase_activity.html
    sha256: 6de7953322de3582ab748f4eb1ec880badc22073557934ef7caea16bcb3a357f
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2b82ad37d6606d663e4cd5a164c9e378f23673215eb7e58f359b250d106ba556
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 360bbf2b9eb8a75fc85d9d68490560a33f7b868b0985e3f2c3cf6c02bfedaad2
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 4fd37711a5feac8f4b1b97c8899d0f25bec4bd872149bbb9889f27d16193537c
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ba68e7241d0b04666e9229fcb5da8d02bda90796902728e769f52c72e1dc2595
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 608a2145a94968afd4a8384bf67e651f225889113107896d4dca993f5e75ad56
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b9962e8d958c298c496a22f06a5badca7832ca1e6a745cc6c2b36365d35f7f75
    role: context
  - path: research/lysine_decarboxylase_activity-causal-research-2026-12-20.md
    sha256: 95fa6d1a8cb942887cdb6b79f727fee75e00e9e674a42167a48061d7b2da2262
    role: context
  - path: research/lysine_decarboxylase_activity-causal-sources-2026-12-20.json
    sha256: c9788cde6737f67860cf1803435018c578535b12062ab158b26bba6cbfc59106
    role: context
  - path: research/traits/environment/acidotolerant-deep-research-falcon.md
    sha256: f83edcf4abd962ba42afdcdf1900bc7911a65f2b5b15ac7604bf1404ec038080
    role: context
  - path: research/traits/environment/ph_delta_low-deep-research-falcon.md
    sha256: dcf1920a4c3c9d77ae345348ad321d0e00d6238feb9e630377cf84765c9c9d69
    role: context
  - path: research/traits/environment/ph_delta_mid1-deep-research-falcon.md
    sha256: bb57bc018563a36061b87067734760d2a3ae450afc4afa3fa8024750d0a213d7
    role: context
  - path: research/traits/environment/ph_delta_mid2-deep-research-falcon.md
    sha256: d70701ea00860695ea7b9cb166b211629d8a8644f91e0b6ffa15bbed2d99ca9c
    role: context
  - path: research/traits/environment/ph_optimum-deep-research-falcon.md
    sha256: 6b756e567fe79929db824f9301fa0e418d8cebd836842ac1a72a070d731a9bbd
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
  - path: scripts/add_enzyme_activity_groundings.py
    sha256: 66d294260af1fda0d56ed43cadfc19e76789719d4558e0c093b10b766a32289f
    role: context
  - path: scripts/add_lysine_decarboxylase_activity_trait.py
    sha256: a8fb60bf65b804d18e299857f41ca4221f4e1f2e1221f4bf62ad9aa5fc23f092
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 213fdf7ac7a462e1f6bf4ce1d1d8f9b9a0497bbf1bb8a715636606d3b3adf126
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
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/finalize_metpo_2026_06_12_review.py
    sha256: b850b386183b2d86647dada43f7f157059017dbb881f7e1fb2e220ae697d3bea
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
  path: data/traits/physiology/lysine_decarboxylase_activity.yaml
  target_id: traitmech:000153
  label: lysine decarboxylase activity
  ownership_note: Check the chemical species that enter and leave the lysine decarboxylase
    reaction. Distinguish the existing catalyst example from the neighboring transport
    annotation.
scope:
  description: Lysine decarboxylase activity, the charged reaction and the identity
    of the enzyme in E. coli K-12.
  selection: One enzyme phenotype with a reviewed bacterial example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000153
  exclusions:
  - target: Transport and wider physiological responses
    reason: Transport and environmental responses fall outside this enzyme graph.
      The occurrence of cadaverine alone does not identify the enzyme that produced
      it.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000153
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000153
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000153
  command: uv run --offline python .temp/causal-20261210/inspect_lysinebalance_final_v1.py
    lysinebalance v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000153
  command: uv run --offline python .temp/causal-20261210/verify_lysinebalance_products_v1.py
    lysinebalance v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 6 retained files and 12 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000153
  command: uv run --offline python .temp/causal-20261210/verify_lysinebalance_categories_sources_v1.py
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
  - traitmech:000153
  command: uv run --offline python .temp/causal-20261210/guard_prior_inputs_v1018.py
    check_lysinebalance_candidates_v1.py lysinebalance check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P0A9H3.
  target_ids:
  - traitmech:000153
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/lysreaction-canary --out .temp/causal-20261210/lysreaction-canary-uniprot.tsv
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 3 verified in abstracts, 1 absent from abstracts. Europe PMC verified three
    excerpts in the abstract. The fourth occurs in the article title, which was checked
    directly in the PubMed XML. Eight URL excerpts were checked in the original database
    files.
  target_ids:
  - traitmech:000153
  command: just verify-snippets --record .temp/causal-20261210/lysreaction-record-draft.yaml
    --out .temp/causal-20261210/lysreaction-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:p0a9h3-json
  locator: https://rest.uniprot.org/uniprotkb/P0A9H3.json — Entry identity
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: supports
  summary: P0A9H3 identifies the reviewed lysine decarboxylase in taxon 83333 and
    proteome UP000000625. The entry version is 146 and the sequence version is 1.
  snapshot_sha256: e332f324741dfefbfa8ac119eb58a67e7560fcfcce88ba91b71c0c88a6068605
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.01306-06
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Title and abstract
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: supports
  summary: The study identifies CadA as an E. coli lysine decarboxylase and reports
    cadaverine as a product. Both inherited excerpts occur verbatim.
  snapshot_sha256: 168b8ebb1fd080ee91ce96e68c869895d91c22550556fb31b268cea40d26de51
- evidence_id: source-3
  kind: database
  reference: source:uniprot:p0aae8-json
  locator: https://rest.uniprot.org/uniprotkb/P0AAE8.json — Recommended name and gene
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: context_only
  summary: The reviewed record for cadB in taxon 83333 identifies an antiporter. Entry
    version 142 has sequence version 1.
  snapshot_sha256: 712d60734b7fc344e77ffe77927fbc6f73be671662591301d216f7970b49ae1b
- evidence_id: source-4
  kind: database
  reference: source:iubmb:ec-4-1-1-18-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC4/1/1/18.html — Reaction
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: supports
  summary: The enzyme converts L-lysine into cadaverine and carbon dioxide.
  snapshot_sha256: 46b2eaefaee24b18eda96a5bdee59586fa471a66b9e3c2cbeed5fb3ca1a0a773
- evidence_id: source-5
  kind: database
  reference: source:ncbi:NF011929-family-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011929 — Family accession
    and description
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: supports
  summary: NCBI describes the inducible lysine decarboxylase family under NF011929.
  snapshot_sha256: 92f7291c95b97f560a30c502baa0f3db84da09914bd531b612d881dffbe8aba0
- evidence_id: source-6
  kind: database
  reference: source:ncbi:NF011928-family-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011928 — Family accession
    and description
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: context_only
  summary: NCBI describes the constitutive LdcC family under NF011928.
  snapshot_sha256: 8d282e3245eee155b30bb21ada9486db5e1dced922314991565bd7fa33af8fc0
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — lysine decarboxylase activity
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: supports
  summary: The organismal phenotype retains its local identifier under phenotype.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0008923
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: supports
  summary: GO:0008923 identifies the function with EC 4.1.1.18 and RHEA:22352.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: release-chebi
  kind: authority
  reference: CHEBI 254
  locator: chebi.obo — CHEBI:15378, CHEBI:16526, CHEBI:18019, CHEBI:18127, CHEBI:32551,
    CHEBI:58384
  accessed_at: '2026-12-20T14:42:30.518160Z'
  support: supports
  summary: The two charged reactants and two products conserve all atoms and total
    charge.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
assessments:
- assessment_id: identity
  area: identity
  topic: Keep the phenotype and enzyme activity distinct
  outcome: supported
  summary: The trait describes a cell with an active enzyme. GO:0008923 identifies
    the molecular function, so its use is confined to the activity node. The exact
    phenotype cross-reference remains open.
  target_ids:
  - traitmech:000153
  evidence_ids:
  - release-metpo
  - release-go
  - source-4
- assessment_id: observed
  area: graph
  topic: Tie the example to one organism study
  outcome: supported
  summary: Moreau identifies CadA in the title and reports the production of cadaverine
    in the abstract. The species and K-12 examples represent one observation at two
    taxonomic levels.
  target_ids:
  - traitmech:000153
  evidence_ids:
  - source-2
  - source-1
  - release-metpo
- assessment_id: family
  area: grounding
  topic: Resolve the two protein family annotations
  outcome: supported
  summary: UniProtKB:P0A9H3 lists two NCBIfam matches. NF011929 agrees with the gene
    name cadA and the reviewed protein name. NF011928 describes LdcC. The previous
    InterPro family covers enzymes with several substrates.
  target_ids:
  - traitmech:000153
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - release-metpo
- assessment_id: product
  area: graph
  topic: Assign the catalytic role to CadA
  outcome: supported
  summary: The reviewed CadB entry identifies an antiporter. The graph retains CadB
    in the scope explanation and uses only CadA as an example of the enzyme.
  target_ids:
  - traitmech:000153
  evidence_ids:
  - source-2
  - source-1
  - source-3
  - release-metpo
- assessment_id: balance
  area: graph
  topic: Balance the four chemical participants
  outcome: supported
  summary: One lysinium ion and one proton yield a cadaverine dication and carbon
    dioxide. Each side contains six carbons, sixteen hydrogens, two nitrogens and
    two oxygens, with charge +2.
  target_ids:
  - traitmech:000153
  evidence_ids:
  - source-4
  - source-1
  - release-go
  - release-chebi
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All twelve excerpts match retained sources. The review uses the original
    PubMed title and abstract, two reviewed protein entries, two protein family records
    and the enzyme nomenclature entry. The manifest covers the pinned ontology and
    6 external files. External file counts are 6 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000153
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - release-metpo
  - release-go
  - release-chebi
findings: []
actions: []
links:
- research/lysine_decarboxylase_activity-causal-sources-2026-12-20.json
- research/lysine_decarboxylase_activity-causal-research-2026-12-20.md
- history/records/lysine_decarboxylase_activity/2026-12-20T144437Z-codex-932ec9.yaml
limitations:
- The two taxon examples describe a single report on E. coli.
- The family assignment uses the reviewed gene name and protein function. The same
  accession has a second profile match.
- The primary evidence was checked in the article title and abstract. The exact chemical
  forms come from the reviewed reaction and ChEBI.
- RHEA:22352 is cross-referenced by UniProtKB and GO. The direct Rhea table request
  returned HTTP 403, so it contributes no retained source file.
tags:
- microbiology
- microbial-physiology
- lysine_decarboxylase_activity
- primary-evidence
```
