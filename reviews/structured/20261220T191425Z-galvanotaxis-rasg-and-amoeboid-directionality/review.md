# How does RasG affect the direction of amoeboid movement in an electric field?

- Review: 20261220T191425Z-galvanotaxis-rasg-and-amoeboid-directionality
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T04:56:05Z
- Finished UTC: 2026-12-20T19:14:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In Dictyostelium discoideum, cells lacking RasG showed less directional bias in an electric field than wild type. Their speed changed similarly over time. Actin filaments assembled at the front of moving cells.

## Scope And Provenance

Orientation of Dictyostelium discoideum amoebae in an electric field.

Selection: One galvanotaxis record with separate measurements of direction and speed.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5f2ba25055f17c13b1299ee5c6b5fc4d079302dc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000581 | data/traits/physiology/galvanotaxis.yaml | maintained | galvanotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000581 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000581 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000581 | All files match the corrected revision. Only the registration snapshot time changed since the first inspection. Seven archived sources, their catalog records and four ontology releases match the recorded checksums. The archived receipts show deferred publication. This local inspection did not check the remote library. |
| derived-products | passed | True | traitmech:000581 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000581 | The source check verified the ontology, 7 retained files and 6 new excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000581 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000581 | The live reference check passed for the new example UniProtKB:P15064. |
| live-abstract-attempt-1 | passed | False | traitmech:000581 | 2 unresolved, 5 verified in abstracts, 5 absent from abstracts. Four new excerpts matched the original PubMed abstracts. Two others matched the RasG results in the full article. Inherited excerpts are reported separately from this direct check. Europe PMC left two occurrences of the same inherited reference unresolved. The check reported no transport failures. |

## Scientific And Domain Assessments

### Movement in response to an electric field

identity: supported. Targets: traitmech:000581.

The retained parent describes motility. The local term specifies which cue biases active movement. Taxis covers the general response, and the GO cell migration definition specifies molecular cues.

### Separate orientation from speed

graph: supported. Targets: traitmech:000581.

The abstract describes a near loss of directionality. Figure 5 and the accompanying results report mean directedness of 0.17 in cells lacking RasG and 0.36 in wild type, with similar changes in speed. The graph records reduced directional bias.

### Identify the protein in the organism examined

grounding: supported. Targets: traitmech:000581.

The full paper identifies Dictyostelium discoideum. The reviewed entry P15064 links its RasG protein to IPR020849. The graph limits the role in orientation to the studied protein.

### Locate actin assembly in the moving cell

graph: supported. Targets: traitmech:000581.

Zhao and colleagues observed filament assembly at the leading edge. Song and colleagues also report an anterior actin signal. The graph treats assembly as part of the response and leaves its connection to RasG unresolved.

### Distinguish the field from other electrical quantities

grounding: supported. Targets: traitmech:000581.

The electric field is the directional cue. Electric potential and electric energy denote different physical quantities. The field node retains a descriptive label.

### Limit the observation of cathodal movement to the study

evidence: supported. Targets: traitmech:000581.

Shanley and colleagues observed movement toward the cathode. The graph uses this observation as an instance of the broader phenotype without assigning the same direction to other organisms.

### Source coverage and record history

provenance: supported. Targets: traitmech:000581.

Four added excerpts matched original PubMed abstracts. The other two matched the full article by Jeon and colleagues. The abstract and the article count as one study. The first graph and all seven earlier excerpts remain unchanged. The manifest covers the pinned ontology and 7 files selected for the additions. All seven imports had pending publication receipts at the time of the archived library check. Current publication status is unknown. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1242/bio.042457; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=31221628&amp;retmode=xml — Abstract, second sentence | supports | The amoebae biased the direction of movement in an electric field. The authors measured changes in both directionality and speed. |
| source-2 | doi:10.1242/bio.042457; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6679393/fullTextXML — Results, RasG comparison, opening paragraph and Figure 5A–B caption | supports | The authors report directedness of 0.17 ± 0.05 in cells lacking RasG and 0.36 ± 0.06 in wild type. The trajectory speed responses were similar. The reported third group had directedness of 0.42 ± 0.06. |
| source-3 | source:uniprot:P15064-json; https://rest.uniprot.org/uniprotkb/P15064.json — UniProtKB P15064, gene name, organism and entry history | supports | The reviewed protein is Dictyostelium discoideum RasG, gene rasG, locus DDB_G0293434. The archived record is entry version 180 and sequence version 1. |
| source-4 | source:interpro:IPR020849; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020849/ — Metadata, accession, type and name | supports | IPR020849 is the family for Ras-type small GTPases. Its name and accession match the family reference in P15064. |
| source-5 | doi:10.1083/jcb.200112070; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=12045182&amp;retmode=xml — Abstract, comparison of distribution of PHcrac and actin | supports | The authors observed actin assembly at the front of the migrating amoebae. This observation establishes where actin assembled during the response. |
| source-6 | doi:10.1242/jcs.03248; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17077123&amp;retmode=xml — Abstract, first sentence reporting results | supports | The field biased Dictyostelium movement toward the cathode in this study. |
| source-7 | doi:10.1186/s13578-021-00580-x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=34127068&amp;retmode=xml — Abstract, Results, final sentence | supports | The reported front and rear signals differ. The authors relate PTEN signaling to an anterior actin and phosphoinositide distribution and a bias in the orientation of protrusions. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000702, electric field-directed migration, electrotactic, electrotaxis, galvanotactic, galvanotaxis | supports | The parent METPO:1000702 denotes motility. The release search across five names for the directional response found no exact replacement for the local identifier. |
| release-go | GO releases/2026-07-26; go.obo — GO:0016477, GO:0030041, GO:0042330 | supports | Taxis covers a response to an external stimulus. The cell migration definition specifies molecular cues. Actin filament polymerization covers assembly of the filaments seen here. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0001464 | supports | PATO:0001464 identifies electric potential, a scalar quantity. The cue in these studies is an electric field. |
| release-envo | ENVO releases/2026-06-26; envo.obo — ENVO:2000020 | supports | ENVO:2000020 denotes electric energy. The studies describe the direction of a field. |

## Limits And Additional Notes

- The RasG comparison concerns Dictyostelium discoideum. The observed direction toward the cathode is specific to the cited study.
- The identity of the field sensor and the steps connecting RasG to actin assembly remain open. The actin observations establish location during movement.
- Review of the additions covers six excerpts and one new protein example. The earlier graph, seven inherited excerpts and both canonical examples remain unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T191425Z-galvanotaxis-rasg-and-amoeboid-directionality
kind: record
repository: culturebotai/TraitMech
title: How does RasG affect the direction of amoeboid movement in an electric field?
started_at: '2026-12-19T04:56:05Z'
finished_at: '2026-12-20T19:14:25Z'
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
summary: In Dictyostelium discoideum, cells lacking RasG showed less directional bias
  in an electric field than wild type. Their speed changed similarly over time. Actin
  filaments assembled at the front of moving cells.
source:
  git_revision: 5f2ba25055f17c13b1299ee5c6b5fc4d079302dc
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
    sha256: 999a349a892aa69c2c0b11ce87f6ab60a0792cb89b209f455eaba57e8a9ec417
    role: context
  - path: app/dashboard/priority.json
    sha256: 3db90fce908b315efa2de22e8f9202236bbfb5bfb477f2c94df29176232a67bf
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
  - path: data/traits/morphology/motile.yaml
    sha256: 30a0170e8c345d8cff5af44132079765d6b1315a8529a0c8113ce6b996b14c0a
    role: context
  - path: data/traits/physiology/galvanotaxis.yaml
    sha256: c5266cb8002527be20f7bea31623c322cc109e0349b5c08d661ae96d289cc51e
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
  - path: history/records/galvanotaxis/2026-10-03T232431Z-codex-3a5ed2.yaml
    sha256: 3780e6e92cbd546a98e04afeb08f18c48f5eef86ef783668c7d241195baf724d
    role: context
  - path: history/records/galvanotaxis/2026-12-20T165613Z-codex-32e0cc.yaml
    sha256: 03e60a2b6ee502eecb723221e99e5b38c00f8298b5660a464bba3926a202cbe0
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4b756600b35a9420a6ab9c7e15f15d0d93f53f3247b1fb1f1a38e56190e9875c
    role: context
  - path: pages/category/physiology.html
    sha256: 912d32d33c39bdd659ed67f045c2809aba5e980ba9601295189475ad88efce97
    role: context
  - path: pages/data/traits.json
    sha256: 095e2a1921bb6bc6e09526ce5fc5f1761e5c56e7d904a53362572de09ba806aa
    role: context
  - path: pages/traits/physiology/galvanotaxis.html
    sha256: e34e370aba514a33c7581fd629093c7eab452541b9ba6a5ede69805cc6ab6191
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 6a8b5cdb9e05af22247f7a3dbd44300bbc2dada8c498e12b81c5d991e574c024
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 75dd05ba269fa4d9fb10ff3355568288c64401bced24067d8d4743608aa4a4a0
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 26d5fedddaeece891ea43e880d9c84bcba35e55562327ef4cec220b1a8eddbaf
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 7c10050f33f58ee7aa54d9db6434de7cef70d92b75efe3c9bbeb4f3468250b06
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9a4a92836179b723c855418931fe7991f8909175585b6af6072ef3f3f16dedd7
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: b6c9a8d8c78e03ce61a69e874ac7997e478576653cb02f983e89e7279815be7a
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
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/galvanotaxis-causal-research-2026-12-20.md
    sha256: eef758700d0d30d1be63fe4d491c340ab406e22315af6aa79f4dfc1a6db39f0b
    role: context
  - path: research/galvanotaxis-causal-sources-2026-12-20.json
    sha256: 070cf68d36bf5e44b97ac6196aa4cba6ce4f7a54c7c97de62dcd581d42ab4716
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
    role: context
  - path: research/traits/metabolism/cable_bacteria_metabolism-deep-research-falcon.md
    sha256: 48ca40d4b7401830bc64253487dceead5bf4e7d01ca0cf2f167c48f35ac2d3e1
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
  - path: scripts/add_galvanotaxis_trait.py
    sha256: 2328a18d0cba1caca2a3e6a443fe75bd5bc563182b284e1a863daf220a34041c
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: tests/test_add_galvanotaxis_trait.py
    sha256: 829eeee886e51874bc625d79318fbd2cdbbf58a22ea73681a5b4fb9b15aa7dbf
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/galvanotaxis.yaml
  target_id: traitmech:000581
  label: galvanotaxis
  ownership_note: Evaluate whether a separate Dictyostelium polarity graph can be
    supported by electrical orientation and movement observations. Preserve the entire
    existing branch.
scope:
  description: Orientation of Dictyostelium discoideum amoebae in an electric field.
  selection: One galvanotaxis record with separate measurements of direction and speed.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000581
  exclusions:
  - target: Other taxa and generalization beyond the observations
    reason: The amoeba studies do not identify a universal field sensor, a direct
      RasG target or a shared polarity across taxa. The earlier graph is outside this
      scientific review.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000581
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000581
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All files match the corrected revision. Only the registration snapshot
    time changed since the first inspection. Seven archived sources, their catalog
    records and four ontology releases match the recorded checksums. The archived
    receipts show deferred publication. This local inspection did not check the remote
    library.
  target_ids:
  - traitmech:000581
  command: uv run --offline python .temp/causal-20261210/reinspect_amoebafield_m5_v1621.py
    review --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000581
  command: uv run --offline python .temp/causal-20261210/verify_amoebafield_products_v201.py
    amoebafield v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 7 retained files and 6 new excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000581
  command: uv run --offline python .temp/causal-20261210/guard_amoebafield_sources_v1377.py
    verify_amoebafield_categories_sources_v1.py verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000581
  command: uv run --offline python .temp/causal-20261210/guard_prior_inputs_v1018.py
    check_amoebafield_candidates_v201.py amoebafield check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for the new example UniProtKB:P15064.
  target_ids:
  - traitmech:000581
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/amfield-canary-v201 --out .temp/causal-20261210/amfield-canary-uniprot-v201.tsv
    --accession P15064
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 unresolved, 5 verified in abstracts, 5 absent from abstracts. Four new
    excerpts matched the original PubMed abstracts. Two others matched the RasG results
    in the full article. Inherited excerpts are reported separately from this direct
    check. Europe PMC left two occurrences of the same inherited reference unresolved.
    The check reported no transport failures.
  target_ids:
  - traitmech:000581
  command: just verify-snippets --record .temp/causal-20261210/amfield-record-draft-v201.yaml
    --out .temp/causal-20261210/amfield-live-snippets-v201.tsv --delay 45
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1242/bio.042457
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31221628&retmode=xml
    — Abstract, second sentence
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: The amoebae biased the direction of movement in an electric field. The
    authors measured changes in both directionality and speed.
  snapshot_sha256: ccd974356532cb33fe359cc90109c87be74c0e342ec17fff017812dc4b2744d1
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1242/bio.042457
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6679393/fullTextXML
    — Results, RasG comparison, opening paragraph and Figure 5A–B caption
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: The authors report directedness of 0.17 ± 0.05 in cells lacking RasG and
    0.36 ± 0.06 in wild type. The trajectory speed responses were similar. The reported
    third group had directedness of 0.42 ± 0.06.
  snapshot_sha256: 502f3bd7aad73cb5087be05408b1e23b669675e78fd384124fe420e5e24fb58a
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P15064-json
  locator: https://rest.uniprot.org/uniprotkb/P15064.json — UniProtKB P15064, gene
    name, organism and entry history
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: The reviewed protein is Dictyostelium discoideum RasG, gene rasG, locus
    DDB_G0293434. The archived record is entry version 180 and sequence version 1.
  snapshot_sha256: cab925ae7a49c025aebf23173511247efa96fb57f99f29c98707b921628ec5c6
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR020849
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020849/ — Metadata,
    accession, type and name
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: IPR020849 is the family for Ras-type small GTPases. Its name and accession
    match the family reference in P15064.
  snapshot_sha256: 0e30d52cfac50ed19dcdb7594ef91b0fcc1363491904b4cc77c651ebdebb7327
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1083/jcb.200112070
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12045182&retmode=xml
    — Abstract, comparison of distribution of PHcrac and actin
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: The authors observed actin assembly at the front of the migrating amoebae.
    This observation establishes where actin assembled during the response.
  snapshot_sha256: b06d6a0f56136ce419dd08d2cac8c9c8e7108a5dec4986c4a6740b8403262b24
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1242/jcs.03248
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17077123&retmode=xml
    — Abstract, first sentence reporting results
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: The field biased Dictyostelium movement toward the cathode in this study.
  snapshot_sha256: ad33a5f12fbc48cdba22ed790af1d3a0d81fe5cb65571d506e881fa6c1d992b8
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1186/s13578-021-00580-x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34127068&retmode=xml
    — Abstract, Results, final sentence
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: The reported front and rear signals differ. The authors relate PTEN signaling
    to an anterior actin and phosphoinositide distribution and a bias in the orientation
    of protrusions.
  snapshot_sha256: 19163102459db3531ce851a29b144beab458246f826a4cfc2a97b4b9ed560a2c
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000702, electric field-directed migration, electrotactic,
    electrotaxis, galvanotactic, galvanotaxis
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: The parent METPO:1000702 denotes motility. The release search across five
    names for the directional response found no exact replacement for the local identifier.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0016477, GO:0030041, GO:0042330
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: Taxis covers a response to an external stimulus. The cell migration definition
    specifies molecular cues. Actin filament polymerization covers assembly of the
    filaments seen here.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0001464
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: PATO:0001464 identifies electric potential, a scalar quantity. The cue
    in these studies is an electric field.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-envo
  kind: authority
  reference: ENVO releases/2026-06-26
  locator: envo.obo — ENVO:2000020
  accessed_at: '2026-12-20T19:14:25Z'
  support: supports
  summary: ENVO:2000020 denotes electric energy. The studies describe the direction
    of a field.
  snapshot_sha256: 7f5a6580d1b59166da07a54f9aa907a76f86079b7082e089192f04df91fd7d5b
assessments:
- assessment_id: identity
  area: identity
  topic: Movement in response to an electric field
  outcome: supported
  summary: The retained parent describes motility. The local term specifies which
    cue biases active movement. Taxis covers the general response, and the GO cell
    migration definition specifies molecular cues.
  target_ids:
  - traitmech:000581
  evidence_ids:
  - source-5
  - source-6
  - release-go
  - release-metpo
- assessment_id: direction
  area: graph
  topic: Separate orientation from speed
  outcome: supported
  summary: The abstract describes a near loss of directionality. Figure 5 and the
    accompanying results report mean directedness of 0.17 in cells lacking RasG and
    0.36 in wild type, with similar changes in speed. The graph records reduced directional
    bias.
  target_ids:
  - traitmech:000581
  evidence_ids:
  - source-1
  - source-2
  - release-metpo
- assessment_id: protein
  area: grounding
  topic: Identify the protein in the organism examined
  outcome: supported
  summary: The full paper identifies Dictyostelium discoideum. The reviewed entry
    P15064 links its RasG protein to IPR020849. The graph limits the role in orientation
    to the studied protein.
  target_ids:
  - traitmech:000581
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - release-metpo
- assessment_id: leading-edge
  area: graph
  topic: Locate actin assembly in the moving cell
  outcome: supported
  summary: Zhao and colleagues observed filament assembly at the leading edge. Song
    and colleagues also report an anterior actin signal. The graph treats assembly
    as part of the response and leaves its connection to RasG unresolved.
  target_ids:
  - traitmech:000581
  evidence_ids:
  - source-5
  - source-7
  - release-go
  - release-metpo
- assessment_id: field
  area: grounding
  topic: Distinguish the field from other electrical quantities
  outcome: supported
  summary: The electric field is the directional cue. Electric potential and electric
    energy denote different physical quantities. The field node retains a descriptive
    label.
  target_ids:
  - traitmech:000581
  evidence_ids:
  - source-5
  - release-envo
  - release-pato
  - release-metpo
- assessment_id: direction-scope
  area: evidence
  topic: Limit the observation of cathodal movement to the study
  outcome: supported
  summary: Shanley and colleagues observed movement toward the cathode. The graph
    uses this observation as an instance of the broader phenotype without assigning
    the same direction to other organisms.
  target_ids:
  - traitmech:000581
  evidence_ids:
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Four added excerpts matched original PubMed abstracts. The other two matched
    the full article by Jeon and colleagues. The abstract and the article count as
    one study. The first graph and all seven earlier excerpts remain unchanged. The
    manifest covers the pinned ontology and 7 files selected for the additions. All
    seven imports had pending publication receipts at the time of the archived library
    check. Current publication status is unknown. Each record has its own event history
    and a linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000581
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - release-metpo
  - release-go
  - release-pato
  - release-envo
findings: []
actions: []
links:
- research/galvanotaxis-causal-sources-2026-12-20.json
- research/galvanotaxis-causal-research-2026-12-20.md
- history/records/galvanotaxis/2026-12-20T165613Z-codex-32e0cc.yaml
limitations:
- The RasG comparison concerns Dictyostelium discoideum. The observed direction toward
  the cathode is specific to the cited study.
- The identity of the field sensor and the steps connecting RasG to actin assembly
  remain open. The actin observations establish location during movement.
- Review of the additions covers six excerpts and one new protein example. The earlier
  graph, seven inherited excerpts and both canonical examples remain unchanged.
tags:
- microbiology
- microbial-physiology
- galvanotaxis
- primary-evidence
```
