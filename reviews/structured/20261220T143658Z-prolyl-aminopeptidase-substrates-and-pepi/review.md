# Which peptides release proline through prolyl aminopeptidase activity?

- Review: 20261220T143658Z-prolyl-aminopeptidase-substrates-and-pepi
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T04:08:51Z
- Finished UTC: 2026-12-20T14:36:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Prolyl aminopeptidases release proline from the amino terminus of a peptide. The tested enzymes differed in the lengths of peptides they could cleave.

## Scope And Provenance

N-terminal proline cleavage by microbial prolyl aminopeptidases.

Selection: One cellular activity record with direct peptide specificity evidence and a second protein family.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 736565ee80fbd30775148c4285fe83c3ae373eb3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000166 | data/traits/physiology/prolyl_aminopeptidase_activity.yaml | maintained | prolyl aminopeptidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000166 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000166 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000166 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000166 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000166 | The source check verified the ontology, 8 retained files and 5 new excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000166 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000166 | The live reference check passed for the new example UniProtKB:P52278. |
| live-abstract-attempt-1 | passed | False | traitmech:000166 | 10 verified in abstracts, 2 absent from abstracts. Europe PMC matched four of the five added excerpts and six of seven inherited DOI excerpts. The yeast product statement matched the retained indexed discussion. The inherited enzyme panel matched the original article XML in the Amygdalobacter indicium species description. |

## Scientific And Domain Assessments

### Keep the activity distinct from the substrate and product

identity: supported. Targets: traitmech:000166.

The record describes a phenotype. GO:0004177 covers a wider range of aminopeptidases, and the former proline-specific term GO:0016804 is obsolete. The local identifier and parent remain appropriate.

### Place the dairy enzyme in its documented family

grounding: supported. Targets: traitmech:000166.

The study and P52278 share a publication and accession Z56283. UniProt lists IPR005945 for this enzyme. The pre-existing node uses IPR005944. A second node preserves the distinction between families and limits the activity claim to characterized members.

### Locate proline in the peptide

graph: supported. Targets: traitmech:000166.

The comparison of reversed dipeptides in yeast and the negative results with internal proline in the ATCC 9614 study place proline at the free amino terminus. CHEBI:16670 identifies peptides in general. The description supplies the sequence restriction.

### Keep the length preference specific to each enzyme

graph: supported. Targets: traitmech:000166.

Both lactobacilli cleaved short peptides beginning with proline. The enzyme from Propionibacterium freudenreichii also cleaved longer fragments. These studies support a common position requirement across the examples.

### Connect cleavage to the released amino acid

graph: supported. Targets: traitmech:000166.

The yeast paper explicitly describes release of proline from the amino terminus. Its PubMed abstract confirms the position, while the product statement comes from the indexed discussion. The existing output specifies L-proline.

### Distinguish the diagnostic panel from the peptide studies

evidence: supported. Targets: traitmech:000166.

The preserved proline arylamidase passage occurs in the species description. The diagnostic observation cannot establish the substrate length preference or identify PepI in that organism.

### Source coverage and record history

provenance: supported. Targets: traitmech:000166.

Four added excerpts matched original PubMed abstracts and one matched the indexed yeast article extract. The latter and the yeast abstract represent the same study. All ten inherited excerpts were retained. The enzyme panel also matched separate archived article XML. The manifest covers the pinned ontology and 8 files selected for the additions. Their library counts are 8 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/13500872-142-12-3459; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=9004508&amp;retmode=xml — Abstract, substrate specificity of purified PepI | supports | Among the peptides examined, the purified enzyme cleaved only peptides of two or three residues that started with proline. |
| source-2 | source:uniprot:P52278-json; https://rest.uniprot.org/uniprotkb/P52278.json — Entry 112, organism, gene names, reference and EMBL link | supports | The reviewed entry for Lactobacillus helveticus (taxon 1587) names pip, with pepI as a synonym. It links PMID 9004508 and the same Z56283 accession as the paper. |
| source-3 | source:interpro:IPR005945; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005945/ — Metadata, accession, name, type and member databases | supports | IPR005945 names the Proline-specific peptidase family. The entry includes NCBIfam TIGR01250. |
| source-4 | source:interpro:IPR005944; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005944/ — Metadata, accession, name, type and member databases | supports | IPR005944 names the Proline iminopeptidase family. The entry includes NCBIfam TIGR01249. |
| source-5 | doi:10.1099/00221287-140-3-537; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8012576&amp;retmode=xml — Abstract, peptide specificity | supports | The CNRZ 397 enzyme acted on short peptides with proline in the first position. |
| source-6 | doi:10.1002/(sici)1521-3803(20000301)44:2&lt;102::aid-food102&gt;3.0.co;2-z; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=10795576&amp;retmode=xml — Abstract, positive substrates | supports | The enzyme from P. freudenreichii ATCC 9614 hydrolyzed Pro-X dipeptides and two longer peptide fragments that started with proline. |
| source-7 | doi:10.1128/aem.69.1.227-232.2003; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=12513999&amp;retmode=xml — Abstract, substrate specificity | supports | The authors report that the yeast enzyme acted only on substrates with a proline at the amino terminus. |
| source-8 | DOI:10.1128/AEM.69.1.227-232.2003; https://pmc.ncbi.nlm.nih.gov/articles/PMC152443/ — Discussion, proline release and peptide length | supports | The authors identify proline as the released residue. The enzyme also acted on a peptide of six residues. |
| release-metpo | METPO 2026-06-12; metpo.owl — prolyl aminopeptidase activity, proline aminopeptidase, Pro-X aminopeptidase, proline iminopeptidase, proline arylamidase | supports | The exact label and synonym search supports retaining the local activity record under phenotype. |
| release-go | GO releases/2026-07-26; go.obo — GO:0004177, GO:0016804 | supports | GO:0016804 is obsolete. Its replacement GO:0004177 denotes the broader aminopeptidase activity. |
| release-chebi | CHEBI 254; chebi.obo — CHEBI:16670, CHEBI:17203 | supports | CHEBI:16670 covers peptides in general. CHEBI:17203 identifies L-proline. |
| archived-panel | DOI:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML — Description of Amygdalobacter indicium sp. nov., body paragraph 40 in XML document order | supports | The Amygdalobacter indicium species description lists proline arylamidase among the observed enzyme activities. |

## Limits And Additional Notes

- The length preferences apply to the tested preparations and substrate panels. The reports do not establish a common length cutoff.
- The article names an industrial strain of Lactobacillus helveticus. The UniProt example uses the species assignment in the entry.
- The yeast product statement was verified in an indexed article excerpt. The archived PubMed abstract supports positional specificity. An original full-text file was unavailable in this retrieval.
- The original protein and canonical examples remain unchanged. One inherited excerpt was checked against archived article XML. The review of new evidence covers five excerpts and the new protein example.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T143658Z-prolyl-aminopeptidase-substrates-and-pepi
kind: record
repository: culturebotai/TraitMech
title: Which peptides release proline through prolyl aminopeptidase activity?
started_at: '2026-12-19T04:08:51Z'
finished_at: '2026-12-20T14:36:58Z'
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
summary: Prolyl aminopeptidases release proline from the amino terminus of a peptide.
  The tested enzymes differed in the lengths of peptides they could cleave.
source:
  git_revision: 736565ee80fbd30775148c4285fe83c3ae373eb3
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
    sha256: e73fedaf4081d30d227b4e254d0cae1e029c1e241560406460e54656113e3a45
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
  - path: data/traits/physiology/prolyl_aminopeptidase_activity.yaml
    sha256: 08f5c8bb3f25a3bfa6257c6261afa3102cd0901d01b76a3062c2e835a9c705eb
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
  - path: history/records/prolyl_aminopeptidase_activity/2026-09-12T110740Z-codex-c2a886.yaml
    sha256: 72288fdb019de38ff2f3840b2e774b4dd7b61116f17df74e3f3b58d5e365058a
    role: context
  - path: history/records/prolyl_aminopeptidase_activity/2026-12-20T133355Z-codex-f497ba.yaml
    sha256: 00b8a36144ff7368fc1b1763d0612f20eb4f4b7861143bbd6e15635b5aa4e76f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: dbaa90668831ad747f92d8b9e08536bf49aa78b4082103e636e7d2487a77dd77
    role: context
  - path: pages/category/physiology.html
    sha256: e7e3cf40958ecb5a3b95fc50d1e666c6275eada3b31f92cda7f7fc1e0c18dba1
    role: context
  - path: pages/data/traits.json
    sha256: 0f1f7941aca503e20a93c7247f3007de1826998a3382b0b8324efb664986d27a
    role: context
  - path: pages/traits/physiology/prolyl_aminopeptidase_activity.html
    sha256: 7c10137076f67d1c2ac0a0398917bd422593170cc8bfe8243b7050c3261b8166
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e32f6eac1967c347e0db17e7f54b123c5ba951c92b284c5198fd2b1163a4c50a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 6ffc8ad9bf663f78989ab44e434ccb7b74b946f674ce2547688312be961234a9
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: f9fa10dd4c9b85a74c8b1fa3376cd4d7dbd424f205c1929a3d91e5c0ee90bf4e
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
    sha256: d15ae8d007ac2b1d9bfcbc0314714ea58ad9bbe4f37cf12195a3a8d95061c856
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c84ec74f6312dff6772931216af34c8af92b34f02b63283d21fdd6696ec22513
    role: context
  - path: research/phenylalanine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 861d6d3a133810b46a105d19b4988d341186a07fe88d8f4c33b9f8a4bd4c05c0
    role: context
  - path: research/prolyl_aminopeptidase_activity-causal-research-2026-12-20.md
    sha256: 8dd489946deb73b4d64cb6bb22534bd4afc6d0dfbd3ddc50c553e3d1bc476fa9
    role: context
  - path: research/prolyl_aminopeptidase_activity-causal-sources-2026-12-20.json
    sha256: 230999d032b5eb06beb9e095df331d546ef08b682565eaac6faaba0f42102080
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
  - path: scripts/add_prolyl_aminopeptidase_activity_trait.py
    sha256: 74a1ca671b21958e20f745207d6029d664786d281643f74fbb43fe15ab3346ed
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
targets:
- kind: maintained
  path: data/traits/physiology/prolyl_aminopeptidase_activity.yaml
  target_id: traitmech:000166
  label: prolyl aminopeptidase activity
  ownership_note: Assess direct evidence for a dairy bacterium's N-terminal proline
    cleavage and the appropriate scope of its peptide specificity.
scope:
  description: N-terminal proline cleavage by microbial prolyl aminopeptidases.
  selection: One cellular activity record with direct peptide specificity evidence
    and a second protein family.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000166
  exclusions:
  - target: Family-wide or physiological substrate assignment
    reason: The evidence establishes cleavage by particular enzymes. It does not establish
      this activity in every family member or identify the natural peptide substrates
      in each organism.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000166
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000166
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000166
  command: uv run --offline python .temp/causal-20261210/inspect_terminalproline_final_v1.py
    terminalproline v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000166
  command: uv run --offline python .temp/causal-20261210/verify_terminalproline_products_v1.py
    terminalproline v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 8 retained files and 5 new excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000166
  command: uv run --offline python .temp/causal-20261210/verify_terminalproline_categories_sources_v1010.py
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
  - traitmech:000166
  command: uv run --offline python .temp/causal-20261210/check_terminalproline_candidates_v1010.py
    terminalproline check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for the new example UniProtKB:P52278.
  target_ids:
  - traitmech:000166
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/pepdairy-canary --out .temp/causal-20261210/pepdairy-canary-uniprot.tsv
    --accession P52278
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 10 verified in abstracts, 2 absent from abstracts. Europe PMC matched four
    of the five added excerpts and six of seven inherited DOI excerpts. The yeast
    product statement matched the retained indexed discussion. The inherited enzyme
    panel matched the original article XML in the Amygdalobacter indicium species
    description.
  target_ids:
  - traitmech:000166
  command: just verify-snippets --record .temp/causal-20261210/pepdairy-record-draft.yaml
    --out .temp/causal-20261210/pepdairy-live-snippets.tsv --delay 74
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/13500872-142-12-3459
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9004508&retmode=xml
    — Abstract, substrate specificity of purified PepI
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: Among the peptides examined, the purified enzyme cleaved only peptides
    of two or three residues that started with proline.
  snapshot_sha256: cca442fdd38a963ea9b8906b6b582f1397ef938674bf0c3be02c72babe737e56
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P52278-json
  locator: https://rest.uniprot.org/uniprotkb/P52278.json — Entry 112, organism, gene
    names, reference and EMBL link
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: The reviewed entry for Lactobacillus helveticus (taxon 1587) names pip,
    with pepI as a synonym. It links PMID 9004508 and the same Z56283 accession as
    the paper.
  snapshot_sha256: 9bbef4a1d3826384cefd48199edbfa8390a89bbba1db246c11233108bc3f01ae
- evidence_id: source-3
  kind: database
  reference: source:interpro:IPR005945
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005945/ — Metadata,
    accession, name, type and member databases
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: IPR005945 names the Proline-specific peptidase family. The entry includes
    NCBIfam TIGR01250.
  snapshot_sha256: 681b0f4baa296a528326702836adff091988e9ddea8b9ee3770b5378f37ce7d7
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR005944
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005944/ — Metadata,
    accession, name, type and member databases
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: IPR005944 names the Proline iminopeptidase family. The entry includes NCBIfam
    TIGR01249.
  snapshot_sha256: 4637b40d0595572d17663639af7735e3aefd59295255fb15f4a371f94fc5ff6e
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1099/00221287-140-3-537
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8012576&retmode=xml
    — Abstract, peptide specificity
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: The CNRZ 397 enzyme acted on short peptides with proline in the first position.
  snapshot_sha256: 5a934e5590d66773a71372075659641dadaef6456c498db3a6993e4c899c749d
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1002/(sici)1521-3803(20000301)44:2<102::aid-food102>3.0.co;2-z
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10795576&retmode=xml
    — Abstract, positive substrates
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: The enzyme from P. freudenreichii ATCC 9614 hydrolyzed Pro-X dipeptides
    and two longer peptide fragments that started with proline.
  snapshot_sha256: 96a1f7e40c4e8de8a08593466086440a920f2bd6be094328b8b8b4ddc9969772
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/aem.69.1.227-232.2003
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12513999&retmode=xml
    — Abstract, substrate specificity
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: The authors report that the yeast enzyme acted only on substrates with
    a proline at the amino terminus.
  snapshot_sha256: 49d93e017fea203426aa388481184195ee511d4308b17280f7537c3444da9ade
- evidence_id: source-8
  kind: primary_source
  reference: DOI:10.1128/AEM.69.1.227-232.2003
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC152443/ — Discussion, proline
    release and peptide length
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: The authors identify proline as the released residue. The enzyme also acted
    on a peptide of six residues.
  snapshot_sha256: 547a232e9e64c0eb6082e1e9daebb790f915412e44f718a6db877265910c40a2
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — prolyl aminopeptidase activity, proline aminopeptidase, Pro-X
    aminopeptidase, proline iminopeptidase, proline arylamidase
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: The exact label and synonym search supports retaining the local activity
    record under phenotype.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0004177, GO:0016804
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: GO:0016804 is obsolete. Its replacement GO:0004177 denotes the broader
    aminopeptidase activity.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: release-chebi
  kind: authority
  reference: CHEBI 254
  locator: chebi.obo — CHEBI:16670, CHEBI:17203
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: CHEBI:16670 covers peptides in general. CHEBI:17203 identifies L-proline.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: archived-panel
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
    — Description of Amygdalobacter indicium sp. nov., body paragraph 40 in XML document
    order
  accessed_at: '2026-12-20T13:32:01.340497Z'
  support: supports
  summary: The Amygdalobacter indicium species description lists proline arylamidase
    among the observed enzyme activities.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
assessments:
- assessment_id: identity
  area: identity
  topic: Keep the activity distinct from the substrate and product
  outcome: supported
  summary: The record describes a phenotype. GO:0004177 covers a wider range of aminopeptidases,
    and the former proline-specific term GO:0016804 is obsolete. The local identifier
    and parent remain appropriate.
  target_ids:
  - traitmech:000166
  evidence_ids:
  - release-go
  - source-2
  - release-metpo
- assessment_id: protein
  area: grounding
  topic: Place the dairy enzyme in its documented family
  outcome: supported
  summary: The study and P52278 share a publication and accession Z56283. UniProt
    lists IPR005945 for this enzyme. The pre-existing node uses IPR005944. A second
    node preserves the distinction between families and limits the activity claim
    to characterized members.
  target_ids:
  - traitmech:000166
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-3
  - release-metpo
- assessment_id: input
  area: graph
  topic: Locate proline in the peptide
  outcome: supported
  summary: The comparison of reversed dipeptides in yeast and the negative results
    with internal proline in the ATCC 9614 study place proline at the free amino terminus.
    CHEBI:16670 identifies peptides in general. The description supplies the sequence
    restriction.
  target_ids:
  - traitmech:000166
  evidence_ids:
  - source-7
  - source-8
  - source-6
  - release-chebi
  - release-metpo
- assessment_id: length
  area: graph
  topic: Keep the length preference specific to each enzyme
  outcome: supported
  summary: Both lactobacilli cleaved short peptides beginning with proline. The enzyme
    from Propionibacterium freudenreichii also cleaved longer fragments. These studies
    support a common position requirement across the examples.
  target_ids:
  - traitmech:000166
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - release-metpo
- assessment_id: product
  area: graph
  topic: Connect cleavage to the released amino acid
  outcome: supported
  summary: The yeast paper explicitly describes release of proline from the amino
    terminus. Its PubMed abstract confirms the position, while the product statement
    comes from the indexed discussion. The existing output specifies L-proline.
  target_ids:
  - traitmech:000166
  evidence_ids:
  - source-8
  - source-7
  - source-2
  - release-chebi
  - release-metpo
- assessment_id: panel
  area: evidence
  topic: Distinguish the diagnostic panel from the peptide studies
  outcome: supported
  summary: The preserved proline arylamidase passage occurs in the species description.
    The diagnostic observation cannot establish the substrate length preference or
    identify PepI in that organism.
  target_ids:
  - traitmech:000166
  evidence_ids:
  - archived-panel
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Four added excerpts matched original PubMed abstracts and one matched the
    indexed yeast article extract. The latter and the yeast abstract represent the
    same study. All ten inherited excerpts were retained. The enzyme panel also matched
    separate archived article XML. The manifest covers the pinned ontology and 8 files
    selected for the additions. Their library counts are 8 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000166
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - release-metpo
  - release-go
  - release-chebi
  - archived-panel
findings: []
actions: []
links:
- research/prolyl_aminopeptidase_activity-causal-sources-2026-12-20.json
- research/prolyl_aminopeptidase_activity-causal-research-2026-12-20.md
- research/phenylalanine_arylamidase_activity-causal-sources-2026-12-13.json
- history/records/prolyl_aminopeptidase_activity/2026-12-20T133355Z-codex-f497ba.yaml
limitations:
- The length preferences apply to the tested preparations and substrate panels. The
  reports do not establish a common length cutoff.
- The article names an industrial strain of Lactobacillus helveticus. The UniProt
  example uses the species assignment in the entry.
- The yeast product statement was verified in an indexed article excerpt. The archived
  PubMed abstract supports positional specificity. An original full-text file was
  unavailable in this retrieval.
- The original protein and canonical examples remain unchanged. One inherited excerpt
  was checked against archived article XML. The review of new evidence covers five
  excerpts and the new protein example.
tags:
- microbiology
- microbial-physiology
- prolyl_aminopeptidase_activity
- primary-evidence
```
