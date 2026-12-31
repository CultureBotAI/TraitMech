# Atg7, vacuolar delivery and reporter turnover in yeast

- Review: 20261216T121824Z-proteaphagy-atg7-vacuole
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T01:58:02Z
- Finished UTC: 2026-12-16T12:18:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The yeast experiments support Atg7 involvement in vacuolar delivery of regulatory-particle cargo. The record distinguishes reporter localization from cleavage and limits the conclusion to the tested nutritional and reporter context.

## Scope And Provenance

Entire record, including all nodes and edges, the organism and protein examples, evidence, history, discussions and generated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4a1ef0916a51d5b4261a8a802ac72b13d47b4dd0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000645 | data/traits/physiology/proteaphagy.yaml | maintained | proteaphagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000645 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000645 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000645 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000645 | Both rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000645 | The paired check verified 18 native files and 14 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000645 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000645 | The live reference check passed for UniProtKB:P38862. |
| live-abstract-snippets | passed | False | traitmech:000645 | Four matched abstracts. Four were checked against the source material identified in the manifest. |

## Scientific And Domain Assessments

### Scope of the cargo

identity: supported. Targets: traitmech:000645.

The Rpn1 fusion enters proteasome complexes. Vacuolar accumulation together with processing supports turnover of regulatory-particle cargo. It cannot establish complete degradation of every subunit.

### Contribution of Atg7 to delivery

graph: supported. Targets: traitmech:000645.

The ATG7 deletion retains the fusion and lacks detectable free GFP and vacuolar accumulation in the reported comparison. Table 1 ties the strains to the reported laboratory background. This supports a delivery requirement in that setting while leaving direct receptor activity open.

### Hydrolysis as a distinct step

graph: supported. Targets: traitmech:000645.

The proteolysis comparison retains vacuolar signal despite reduced reporter processing. The interpretation follows the images and qualitative band pattern. The denominator wording in Figure 2 precludes a precise effect size. The study does not assign direct cleavage to Pep4.

### Tag and time dependence

evidence: supported. Targets: traitmech:000645.

The second fluorescent tag can change the distribution of Rpn1. Figure 1c labels and caption differ in time. The graph relies on the localization comparison and avoids a time-specific estimate from that panel.

### Specificity of the interpretation

evidence: supported. Targets: traitmech:000645.

Different nutritional regimes and proteasome damage need separate evidence. The erratum identifies the earlier damage study. Its metadata cannot establish what a corrected image shows. No mechanistic edge uses the corrected panels.

### Atg7 sequence and role

grounding: supported. Targets: traitmech:000645.

The S288c sequence P38862 and family IPR006285 support identity. The experimental genotypes are described separately. The shared role of Atg7 in autophagy does not identify a proteasome receptor.

### Source coverage and record history

provenance: supported. Targets: traitmech:000645.

Eight excerpts matched native sources. The manifest covers 11 files, with 11 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:P38862-json; https://rest.uniprot.org/uniprotkb/P38862.json — P38862, entry 203, sequence 1 | context_only | Reviewed 630-residue Atg7, ATG7/YHR171W, proteome UP000002311, S288c reference taxon 559292, GeneID 856576 and RefSeq NP_012041.1. Its E1-like role in two conjugation systems describes general autophagic machinery. |
| source-2 | source:interpro:IPR006285; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006285/ — metadata.type, name and description | context_only | IPR006285 denotes the Atg7 family. It is suitable for a generic ATG7 protein node. The individual N-terminal domains and the ThiF-related superfamily have different scopes. |
| source-3 | source:pubmed:35294886-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — CommentsCorrections, ErratumFor | context_only | The notice concerns PMID 27477278. The reciprocal ErratumIn relation confirms the identity of the corrected publication. It is separate from the primary Waite study used for the graph. |
| source-4 | doi:10.1016/j.celrep.2016.07.015; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, sentences 2–3 | context_only | The authors distinguish nitrogen-starvation turnover from turnover following particle inactivation in yeast. The inherited contrast is verbatim. |
| source-5 | source:uniprot:UP000002311-json; https://rest.uniprot.org/proteomes/UP000002311.json — Reference proteome and genome assembly | context_only | The S288c assembly GCA_000146045.2 and P38862 use NCBITaxon 559292 and proteome UP000002311. The parent species is Saccharomyces cerevisiae, NCBITaxon 4932. |
| source-6 | doi:10.1016/j.jbc.2021.101494; https://pmc-oa-opendata.s3.amazonaws.com/PMC8732087.1/PMC8732087.1.xml — Results, Figure 4A | context_only | Nitrogen starvation leaves residual Rpn1 processing in the ATG17 deletion. The additional ATG11 deletion removes that residual signal. A single ATG11 deletion in the rapamycin condition shows no detected difference, subject to detection limits. These comparisons do not establish a universal requirement. |
| source-7 | doi:10.1038/s41598-020-75126-1; https://www.nature.com/articles/s41598-020-75126-1.pdf — Figure 1a,b | supports | Under nitrogen starvation, images of the beta5-tagged cells show puncta. The Rpn1-mCherry comparison is in double-tagged strains. That context differs from the 2016 single Rpn1 reporter. |
| source-8 | doi:10.1038/s41598-020-75126-1; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7582879/fullTextXML — Figure 1a,b and Results | supports | In starved atg7 deletion cells Rpn1-mCherry remains nuclear with the tested alpha-subunit reporters. Beta5-GFP redirects it to puncta. Distinguish reporter-specific localization from evidence of an obligatory physiological intermediate. |
| source-9 | doi:10.1074/jbc.m115.699124; https://pmc-oa-opendata.s3.amazonaws.com/PMC4751371.1/PMC4751371.1.pdf — Figure 1A–E, page 3242 | supports | Native gels support incorporation of the tagged proteins into complexes. The Rpn1 reporter yields a time-dependent free-GFP band and vacuolar signal during nitrogen deprivation. Glucose withdrawal and combined deprivation differ. Fluorescence alone cannot prove degradation of a whole 26S complex. |
| source-10 | doi:10.1074/jbc.m115.699124; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4751371/fullTextXML — Table 1, Figures 1–3 | supports | The SUB61-derived Rpn1-GFP comparison includes sJR861 and the ATG7 deletion reporter sJR786. The report links nitrogen starvation to vacuolar localization and free GFP. Free reporter was undetectable with ATG7 deleted. This supports an Atg7 contribution to the tested autophagic flux but does not identify a cargo receptor, a direct physical interaction or a universal starvation pathway. |
| source-11 | source:uniprot:taxonomy-559292-json; https://rest.uniprot.org/taxonomy/559292 — Authority and resolution | context_only | Active strain-level authority 559292 names S. cerevisiae S288c and lists BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory lineage identifier does not identify the exact genomic FLAG, inducible AGY714 derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate or lineage-wide phenotype is implied. |

## Limits And Additional Notes

- Reporter position and nutritional context affect the observations. Genetic involvement of a shared autophagy factor cannot establish selective recognition or direct binding.
- The assay does not resolve all subunits or the uptake of a whole 26S particle. The protease comparison does not identify the enzyme that directly cleaves the fusion.
- The correction record identifies an erratum to an earlier comparison. Its corrected panels were unavailable in the assessed metadata. No edge rests on those panels.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T121824Z-proteaphagy-atg7-vacuole
kind: record
repository: culturebotai/TraitMech
title: Atg7, vacuolar delivery and reporter turnover in yeast
started_at: '2026-12-16T01:58:02Z'
finished_at: '2026-12-16T12:18:24Z'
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
summary: The yeast experiments support Atg7 involvement in vacuolar delivery of regulatory-particle
  cargo. The record distinguishes reporter localization from cleavage and limits the
  conclusion to the tested nutritional and reporter context.
source:
  git_revision: 4a1ef0916a51d5b4261a8a802ac72b13d47b4dd0
  state: git_commit
  inputs:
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
    sha256: 9be9b0981a83142b148a9b16a12d9a05a1a40a67d12d03e383477a47ec07ebc1
    role: context
  - path: app/dashboard/priority.json
    sha256: 7f3ae640ca407c29a0cbe9b4b8bf25214396d73190b11090f642b90e278bdb40
    role: context
  - path: app/discussions/data.js
    sha256: 441cd71803ea2455f25d5d41611a8f8e4896e2c3470be5a69c18bf8f372bc8ed
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 14df64a3e57454d8b5fb66d8318a36d7bd54cf9f7773fc650a330028f275577d
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
    sha256: c3d56405229243c6ba64086ab15b68ee83ab1317c66f70d3ac2294b5d551c077
    role: context
  - path: data/traits/physiology/proteaphagy.yaml
    sha256: 4de03be653eaec9a96c731301886890ba02ace9061817d5cf450e9a073b08371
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
  - path: history/records/proteaphagy/2026-10-06T153355Z-codex-93d2b2.yaml
    sha256: 908de8bf05929b40f131927761935f1e01593e464a2959b6bee6a12d2149b52a
    role: context
  - path: history/records/proteaphagy/2026-12-16T112128Z-codex-2d2c50.yaml
    sha256: 06fe4fa147875d3fd7b3fac000a4668764f3c7536053f6d259be95300f245f65
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 92f367481e72ae1b978b07fef85bf15a46886d5ffc39f45b65328372e9b40061
    role: context
  - path: pages/category/physiology.html
    sha256: 5d66f53ccb140245075480429fcf6e201a7d87ab19ca5806b9b3766434a5a01d
    role: context
  - path: pages/data/traits.json
    sha256: 9c8a1322b8694617efdc635da4bd810b425095a9361c4522efd3178753f73de5
    role: context
  - path: pages/traits/physiology/proteaphagy.html
    sha256: d1811f50f827d445205f2804b4a19149ac375004eb6470a19b526dff0759256c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 84867e808e2bae2b01929c3ef32e4629190259d0deff30c09faaac11af06cefd
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 05942a3ca5d005687a65b855da076a8f42ffcefea2ea5bf699b68910933b71d6
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5ca9dcc145972db2cc9b9bfb133ae6ce7fde2d58831021b12501920a9be556d9
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e7db278645694a7b4198683aa15fdb4b5c87e6107163b7ab515c3f53b083de27
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d72e38b07aa48b1ded6fffbee06e4b8e375ca7fa60fc813267455895bd2026ae
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/proteaphagy-causal-research-2026-12-16.md
    sha256: c94ea2e42ee17e4f90d60060c5e70806d0a90049e7f908f59693fc9fba8d76f1
    role: context
  - path: research/proteaphagy-causal-sources-2026-12-16.json
    sha256: d0ba9175f8da19278e67933e1f9682d50c4fb0692844f471530d31dd085d5518
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_axoneme_internalization-source-verification.json
    sha256: 36ac8e5dfecfdf07e8090c334334277fe84754e6269008aebe364323e97ad49b
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_proteaphagy_trait.py
    sha256: 809d77a3c6541adc2cd69a4c2b8638b822c297a08d4b0845fdec88bcf3f25a09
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
  path: data/traits/physiology/proteaphagy.yaml
  target_id: traitmech:000645
  label: proteaphagy
  ownership_note: Assess the yeast proteasome degradation phenotype. Distinguish core
    and regulatory particles, delivery and degradation, and verify intervening publication
    notices.
scope:
  description: Entire record, including all nodes and edges, the organism and protein
    examples, evidence, history, discussions and generated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000645
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The full fate of every proteasome subunit, the identity of a specific
      receptor and generalization to other nutritional settings require independent
      evidence.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000645
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000645
  command: uv run --offline python .temp/causal-20261210/inspect_turnover_final_v1.py
    turnover v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000645
  command: uv run --offline python .temp/causal-20261210/verify_turnover_products_v1.py
    turnover v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 18 native files and 14 excerpt occurrences across
    the two records.
  target_ids:
  - traitmech:000645
  command: uv run --offline python .temp/causal-20261210/verify_turnover_sources_v1.py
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
  - traitmech:000645
  command: uv run --offline python .temp/causal-20261210/check_turnover_candidates_v1.py
    turnover check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P38862.
  target_ids:
  - traitmech:000645
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/proteaphagy-canary --out .temp/causal-20261210/proteaphagy-canary-uniprot.tsv
    --accession P38862
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: live-abstract-snippets
  status: passed
  required: false
  summary: Four matched abstracts. Four were checked against the source material identified
    in the manifest.
  target_ids:
  - traitmech:000645
  command: just verify-snippets --record .temp/causal-20261210/proteaphagy-record-draft.yaml
    --out .temp/causal-20261210/proteaphagy-live-snippets.tsv --delay 3
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:P38862-json
  locator: https://rest.uniprot.org/uniprotkb/P38862.json — P38862, entry 203, sequence
    1
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: Reviewed 630-residue Atg7, ATG7/YHR171W, proteome UP000002311, S288c reference
    taxon 559292, GeneID 856576 and RefSeq NP_012041.1. Its E1-like role in two conjugation
    systems describes general autophagic machinery.
  snapshot_sha256: a7ce3da4cdff79dece3388020ad9b841c77358bf8c7aa601f4f764401a27967c
- evidence_id: source-2
  kind: database
  reference: source:interpro:IPR006285
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006285/ — metadata.type,
    name and description
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: IPR006285 denotes the Atg7 family. It is suitable for a generic ATG7 protein
    node. The individual N-terminal domains and the ThiF-related superfamily have
    different scopes.
  snapshot_sha256: 3d190179fc2205f15f748a09ca23bd7595d0400c8a1740ff2ca939d299f4b215
- evidence_id: source-3
  kind: database
  reference: source:pubmed:35294886-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — CommentsCorrections,
    ErratumFor
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: The notice concerns PMID 27477278. The reciprocal ErratumIn relation confirms
    the identity of the corrected publication. It is separate from the primary Waite
    study used for the graph.
  snapshot_sha256: a670456676faa1539f4c262958a576202f96ae5929d2f752e5ae6fe84346a855
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1016/j.celrep.2016.07.015
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, sentences
    2–3
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: The authors distinguish nitrogen-starvation turnover from turnover following
    particle inactivation in yeast. The inherited contrast is verbatim.
  snapshot_sha256: 9cdfa365bf77191624a1c3ddb2241260c6cd40836d5ea2b73ef5cb7924bb8002
- evidence_id: source-5
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: https://rest.uniprot.org/proteomes/UP000002311.json — Reference proteome
    and genome assembly
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: The S288c assembly GCA_000146045.2 and P38862 use NCBITaxon 559292 and
    proteome UP000002311. The parent species is Saccharomyces cerevisiae, NCBITaxon
    4932.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1016/j.jbc.2021.101494
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8732087.1/PMC8732087.1.xml
    — Results, Figure 4A
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: Nitrogen starvation leaves residual Rpn1 processing in the ATG17 deletion.
    The additional ATG11 deletion removes that residual signal. A single ATG11 deletion
    in the rapamycin condition shows no detected difference, subject to detection
    limits. These comparisons do not establish a universal requirement.
  snapshot_sha256: b6c36b7bc712be0747ec9da5aa5f193523131768d49b6037667fe2d8a97a91a7
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1038/s41598-020-75126-1
  locator: https://www.nature.com/articles/s41598-020-75126-1.pdf — Figure 1a,b
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: supports
  summary: Under nitrogen starvation, images of the beta5-tagged cells show puncta.
    The Rpn1-mCherry comparison is in double-tagged strains. That context differs
    from the 2016 single Rpn1 reporter.
  snapshot_sha256: 8f534135783e0c37d908235d7086eb590ada439d1641e75cdeb2afe01a4c0a1c
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1038/s41598-020-75126-1
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7582879/fullTextXML
    — Figure 1a,b and Results
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: supports
  summary: In starved atg7 deletion cells Rpn1-mCherry remains nuclear with the tested
    alpha-subunit reporters. Beta5-GFP redirects it to puncta. Distinguish reporter-specific
    localization from evidence of an obligatory physiological intermediate.
  snapshot_sha256: 98fc45c6733dde36c9713a13215e1499ad6d7d15d2ffe999be86085466ebada8
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1074/jbc.m115.699124
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4751371.1/PMC4751371.1.pdf
    — Figure 1A–E, page 3242
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: supports
  summary: Native gels support incorporation of the tagged proteins into complexes.
    The Rpn1 reporter yields a time-dependent free-GFP band and vacuolar signal during
    nitrogen deprivation. Glucose withdrawal and combined deprivation differ. Fluorescence
    alone cannot prove degradation of a whole 26S complex.
  snapshot_sha256: 5f954c5f70a1ed024e9db2fdb82984dce5e94ae74f87c2cfcdfdd0e24883a153
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1074/jbc.m115.699124
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4751371/fullTextXML
    — Table 1, Figures 1–3
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: supports
  summary: The SUB61-derived Rpn1-GFP comparison includes sJR861 and the ATG7 deletion
    reporter sJR786. The report links nitrogen starvation to vacuolar localization
    and free GFP. Free reporter was undetectable with ATG7 deleted. This supports
    an Atg7 contribution to the tested autophagic flux but does not identify a cargo
    receptor, a direct physical interaction or a universal starvation pathway.
  snapshot_sha256: 54378f4b2bdfde699c89b949c34991c110c583188127746169ecc6bb7182a2c2
- evidence_id: source-11
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: https://rest.uniprot.org/taxonomy/559292 — Authority and resolution
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: Active strain-level authority 559292 names S. cerevisiae S288c and lists
    BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory
    lineage identifier does not identify the exact genomic FLAG, inducible AGY714
    derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate
    or lineage-wide phenotype is implied.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
assessments:
- assessment_id: endpoint
  area: identity
  topic: Scope of the cargo
  outcome: supported
  summary: The Rpn1 fusion enters proteasome complexes. Vacuolar accumulation together
    with processing supports turnover of regulatory-particle cargo. It cannot establish
    complete degradation of every subunit.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - source-10
  - source-9
- assessment_id: delivery
  area: graph
  topic: Contribution of Atg7 to delivery
  outcome: supported
  summary: The ATG7 deletion retains the fusion and lacks detectable free GFP and
    vacuolar accumulation in the reported comparison. Table 1 ties the strains to
    the reported laboratory background. This supports a delivery requirement in that
    setting while leaving direct receptor activity open.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - source-9
  - source-10
- assessment_id: cleavage
  area: graph
  topic: Hydrolysis as a distinct step
  outcome: supported
  summary: The proteolysis comparison retains vacuolar signal despite reduced reporter
    processing. The interpretation follows the images and qualitative band pattern.
    The denominator wording in Figure 2 precludes a precise effect size. The study
    does not assign direct cleavage to Pep4.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - source-9
  - source-10
- assessment_id: reporter
  area: evidence
  topic: Tag and time dependence
  outcome: supported
  summary: The second fluorescent tag can change the distribution of Rpn1. Figure
    1c labels and caption differ in time. The graph relies on the localization comparison
    and avoids a time-specific estimate from that panel.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - source-7
  - source-8
- assessment_id: comparison
  area: evidence
  topic: Specificity of the interpretation
  outcome: supported
  summary: Different nutritional regimes and proteasome damage need separate evidence.
    The erratum identifies the earlier damage study. Its metadata cannot establish
    what a corrected image shows. No mechanistic edge uses the corrected panels.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - source-6
  - source-4
  - source-3
- assessment_id: reference
  area: grounding
  topic: Atg7 sequence and role
  outcome: supported
  summary: The S288c sequence P38862 and family IPR006285 support identity. The experimental
    genotypes are described separately. The shared role of Atg7 in autophagy does
    not identify a proteasome receptor.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-11
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Eight excerpts matched native sources. The manifest covers 11 files, with
    11 locally imported with publication pending. Each record has its own event history
    and a linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000645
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
findings: []
actions: []
links:
- research/proteaphagy-causal-sources-2026-12-16.json
- research/proteaphagy-causal-research-2026-12-16.md
- history/records/proteaphagy/2026-12-16T112128Z-codex-2d2c50.yaml
limitations:
- Reporter position and nutritional context affect the observations. Genetic involvement
  of a shared autophagy factor cannot establish selective recognition or direct binding.
- The assay does not resolve all subunits or the uptake of a whole 26S particle. The
  protease comparison does not identify the enzyme that directly cleaves the fusion.
- The correction record identifies an erratum to an earlier comparison. Its corrected
  panels were unavailable in the assessed metadata. No edge rests on those panels.
tags:
- microbiology
- cell-biology
- proteaphagy
- primary-evidence
```
