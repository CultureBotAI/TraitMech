# Outer dynein arms and upward swimming in Chlamydomonas

- Review: 20261220T065808Z-gravitaxis-chlamydomonas-outer-arm
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-20T06:05:52Z
- Finished UTC: 2026-12-20T06:58:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The outer gamma heavy chain contributes to outer-arm assembly and the normal beat frequency. Both mutant groups swim slowly and differ in gravitaxis. The available comparisons leave the direct effect of frequency on upward bias open.

## Scope And Provenance

Review the definition, all three organism examples, the six relationships, two dynein references and their supporting studies.

Selection: The earlier graph represented inner arm I1. The gravity comparison also includes a mutant with an outer-arm defect.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e1c644c3b8a00e490a616eefce87a212b804dd30.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000584 | data/traits/physiology/gravitaxis.yaml | maintained | gravitaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000584 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000584 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000584 | The 15 excerpts match JATS paragraphs, indexed abstracts and a caption verified against the printed figure. The arm comparison and reference sequence number were checked against the original images. |
| candidate | passed | True | traitmech:000584 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000584 | The seven nodes and six edges agree with the rendered graph. The new GO term and two predicate uses explain the grounding changes. The protein audit adds Q39575 and retains Q9SMH3. |
| committed-inputs | passed | True | traitmech:000584 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000584 | Ten excerpts matched Europe PMC abstracts. Four others matched JATS text, and one matched the caption of Figure 7C in the PDF. |
| Live UniProt comparison | passed | True | traitmech:000584 | Both reviewed dynein chains matched accession, species, status, entry version and sequence version. |

## Scientific And Domain Assessments

### How is gravitaxis recognized?

identity: supported. Targets: traitmech:000584.

Directional bias during active swimming fits the definition. Speed, passive settling and collective pattern spacing alone cannot establish that bias. The upward swimming examples retain their organism-specific scope.

### What does the inner arm explain?

graph: supported. Targets: traitmech:000584.

The DHC1 product helps assemble inner arm I1. The stroke can change while the frequency stays close to normal. The structural study establishes motility effects. The directional comparison supplies the upward response.

### What does the gamma chain contribute?

graph: supported. Targets: traitmech:000584.

The outer arms are missing from oda2. The partial arms and residual motility in oda2-t support a contribution of the retained tail to assembly. Loss of the arms lowers beat frequency. The two mutant labels describe distinct samples.

### Does swimming speed account for direction?

evidence: supported. Targets: traitmech:000584.

Both mutant groups show low speeds. The response is strong in ida1 and weak in oda2. The data leave the separate contributions of beat frequency, stroke shape and passive turning open. Motile cells can have directional defects.

### What does Q39575 establish?

grounding: supported. Targets: traitmech:000584.

The 1994 sequence citation matches the ODA2 accession at species rank. The reference has 4485 residues. Figure 2A labels the endpoint 4486. The assignment covers the intact chain without assuming agreement of the figure coordinates or identity of the mutant stocks.

### Which terms are specific enough?

grounding: supported. Targets: traitmech:000584.

The GO assembly terms identify the inner and outer arm processes separately. The two heavy chains share the family annotation IPR026983. The gamma chain therefore retains a descriptive label and a separate protein example.

### How do the other organisms inform scope?

provenance: supported. Targets: traitmech:000584.

The Euglena article and supplement refer to one study. Its example remains separate from the Chlamydomonas mechanism. The old proteome query cannot resolve the Euglena protein. The Paramecium study offers a separate physical explanation.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chlamytaxon | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json — NCBI taxon 3055, rank and preferred name | supports | The algal species agrees with both protein references. The taxon identity does not identify individual experimental strains. |
| cam2entry | source:uniprot:B5THA2-json; https://rest.uniprot.org/uniprotkb/B5THA2.json — UniProt B5THA2, historical Euglena example | supports | This unreviewed calmodulin entry remains separate from the Chlamydomonas dyneins. |
| dhc1entry | source:uniprot:Q9SMH3-json; https://rest.uniprot.org/uniprotkb/Q9SMH3.json — UniProt Q9SMH3, entry 129, sequence 1 | supports | The inner-arm alpha chain and its locus aliases support the existing I1 assignment. |
| dyneinquery | source:uniprot:3055-DHC1-PF9-IDA1-ODA2-DHC15-json; https://rest.uniprot.org/uniprotkb/search — Q39575 and Q9SMH3, gene names, references, family assignments and entry histories | supports | The two reviewed proteins represent distinct motors. The ODA2 sequence has 4485 residues. Its sequence citation is the Wilkerson paper. Both entries carry IPR026983. |
| kage2015med | doi:10.2108/zs150015; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mutant swimming and directional comparisons | supports | Both mutant groups swim slowly. In ida1 altered stroke shape accompanies a strong upward bias. In oda2 a lower beat frequency accompanies a weak gravitactic response. |
| liu2008med | doi:10.1128/ec.00102-08; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, gamma-chain comparison | supports | The original oda2 mutant lacks the outer arms. The truncated-chain comparison retains partial assembly. |
| mutant2003med | doi:10.1093/pcp/pcg134; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, gtx1 and gtx2 | supports | The authors report motile cells with deficient gravitaxis. Motility does not establish directional control. |
| myster1997med | doi:10.1091/mbc.8.4.607; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, inner-arm assembly | supports | The role of DHC1 in assembly of I1 is supported by the structural and biochemical findings for pf9-3. |
| myster1999pdf | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf — Table II and Figures 7 and 8 | supports | The earlier study compared I1 structure and motility. The speed of pf9-3 fell while beat frequency remained close to wild type. |
| myster1999xml | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml — JATS text, locus identity and motility | supports | PF9 and IDA1 identify the inner-arm locus. The stroke and swimming findings support the earlier branch. |
| nas2018pdf | doi:10.1038/s41598-018-26046-8; https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.pdf — Figure 4, swimming directions in Euglena | supports | The controls show upward bias under the reported conditions. The protein interaction evidence leaves the route to movement open. |
| nas2018si | source:pmc:PMC5954063-41598_2018_26046_MOESM1_ESM-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/41598_2018_26046_MOESM1_ESM.pdf — Supplementary Figure 6, directional plots | supports | The supplement supports the earlier Euglena example and belongs to the same study as the main article. |
| nas2018xml | doi:10.1038/s41598-018-26046-8; https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.xml — JATS text, gravitaxis in Euglena gracilis | supports | This independent example supports the definition. The dynein assignment remains specific to the Chlamydomonas comparison. |
| par2011abstract | doi:10.1242/jeb.050666; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mechanical explanation of upward swimming | supports | Paramecium trajectories support another example of upward swimming. Body shape could contribute to its orientation. |
| proteomes | source:uniprot:proteomes-3039-json; https://rest.uniprot.org/proteomes/search — Historical proteome query for taxon 3039 | supports | The empty result cannot establish an absence of proteins. File identity, the archived query and library metadata were checked separately from publication status. |
| pubmed20 | doi:10.1242/jeb.205989; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, passive reorientation | supports | The analysis implicates drag on flagella in passive turning. It does not resolve why the two mutants differ. |
| video1999med | doi:10.1086/314205; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, computer analysis of trajectories | supports | Analysis of directional bias in Chlamydomonas distinguishes orientation from swimming speed. |
| gammapub | DOI:10.1242/jcs.107.3.497; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7516341&amp;retmode=xml — Abstract, complete and partial sequences | supports | The gamma heavy chain of the outer arm has the complete sequence assignment. The same paper also reports partial sequences of other chains. |
| armpdf | DOI:10.1128/ec.00102-08; https://kyutech.repo.nii.ac.jp/record/5162/files/Eukaryotic%20Cell-2008-Liu-1136-45.pdf — Pages 1136, 1138 and 1141–1143, Figures 1, 2 and 5–7 | supports | Figures 1 and 2 distinguish the mutant samples. Figures 5 and 6 show residual outer arms in oda2-t. Figure 7 separates swimming speed, beat frequency and measurements of isolated axonemes. Figure 2A ends at 4486. |
| earlier | reviews/structured/20261216T171929Z-gravitaxis-chlamydomonas-waveform/review.yaml; Prior full record review | supports | The first review traces the role of inner-arm dynein and distinguishes upward swimming from passive reorientation and bioconvection. |
| go | Gene Ontology; GO:0036157, GO:0036158, GO:0036159, GO:0060294 and GO:0048060 | supports | The terms distinguish the two assembly processes, the motor complex, flagellar propulsion and movement away from the source of gravity. |

## Limits And Additional Notes

- The 2015 abstract describes gravity-relative swimming. Independent motility and structure measurements come from other studies.
- The comparison does not separate beat frequency from all other effects of arm loss or verify identical stocks across studies.
- The terminal label in Figure 2A and the UniProt reference length differ by one. The assignment identifies the chain without transferring residue positions.
- The passive reorientation result and the physiological contribution remain distinct. Neither dynein is established as a gravity sensor.
- The Chlamydomonas graph does not resolve the Euglena protein assignments or the mechanics of Paramecium. The three organism examples retain their original study boundaries.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T065808Z-gravitaxis-chlamydomonas-outer-arm
kind: record
repository: culturebotai/TraitMech
title: Outer dynein arms and upward swimming in Chlamydomonas
started_at: '2026-12-20T06:05:52Z'
finished_at: '2026-12-20T06:58:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the earlier excerpts, inspected the journal
    figures and matched both reference chains to the taxon and primary citations.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The outer gamma heavy chain contributes to outer-arm assembly and the normal
  beat frequency. Both mutant groups swim slowly and differ in gravitaxis. The available
  comparisons leave the direct effect of frequency on upward bias open.
source:
  git_revision: e1c644c3b8a00e490a616eefce87a212b804dd30
  state: git_commit
  inputs:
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
    sha256: 5ef92e838b7e16879be47da6927d0a8a76fc1bdf7c526ab0a3231bc92630a0a3
    role: context
  - path: app/dashboard/priority.json
    sha256: 7f0723c5115a17b4fd901d2069491fffc0c39bddc7aab26ba04e12c6ef2dba65
    role: context
  - path: app/discussions/data.js
    sha256: 0963eada296a8fcccfebe918989399b1dfdfab71af18f4cb7ce3b960a7333137
    role: context
  - path: data/traits/physiology/gravitaxis.yaml
    sha256: ff19ad3baa656304bf730eeabf64c90f198e7e17938b7bbd2da9de03ba118198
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
  - path: history/records/gravitaxis/2026-10-04T022236Z-codex-1a0ec7.yaml
    sha256: f0650b3b7dbb9416f0e0e61b32091b3014fef834210d7db74bc662ead23267fb
    role: context
  - path: history/records/gravitaxis/2026-12-16T162339Z-codex-e6ea87.yaml
    sha256: 8582967c0f5133d2c871845efc6ac070cd65cc34f48362c80f199c7bccddf2eb
    role: context
  - path: history/records/gravitaxis/2026-12-20T060618Z-codex-1265d1.yaml
    sha256: 64838a98323996a191022d7dd50354896a36c1546462d5778ec3cc00895c6d8d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 2fcc88e18eea67f186f4f4dfc6c020bdb85ce0c8c85c657aab75b272ababe53c
    role: context
  - path: pages/category/physiology.html
    sha256: 67d4babf227eeb40ea67de634638c9b3119047f68d67f282b25fbf6190b619e3
    role: context
  - path: pages/data/traits.json
    sha256: edbf21f92baaf23a631f8927841d06dde8b2b88ced4cd644332d170e4662defc
    role: context
  - path: pages/traits/physiology/gravitaxis.html
    sha256: 06392b5c416569f3e991a7089668f5227438fe3df007b4baa53bc8e60854770e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1e7bc3ebd2da8c847d0391fc664becb77f46e343df00dcdae82e6a992ce10d05
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d2f02b402b404d6b7118b9af4a82789fc931fd23ba2568ccfb98292ad1135e80
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 301ed2ae092c172287e07ac9ec0aafe83597f72376af6a620804765e986d3826
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b89959470f9ac09c9b1b3f57be667a9f43124a07edbf35d69e03af8be91be7f5
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: e1e356f7bd70c3de86adafa159f2bc286bc5662ad362ca2e002bbf18b3b7363f
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 57bb40f0a32cd052f2a172f672b2b6c7996c514eb56bd9fc25814885be061e9a
    role: context
  - path: research/gravitaxis-causal-research-2026-12-16.md
    sha256: ee44816809abf7b7ca3a6e2028b063d80174da8f4bddf4e36a40e51d4688bc2f
    role: context
  - path: research/gravitaxis-causal-research-2026-12-20.md
    sha256: e6c16abbb3e2b851fe707a0bf5f2449faaa29fc8e6ddfc858a414597bfaee424
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-16.json
    sha256: 9c72e97856358dd17b35fd9e399e5350fb12912040a0a8f218b5d26677e88e54
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-20.json
    sha256: 5b91c8b42227509dc89e4eb6ce65d1ba16db770d6b5e74d024e1e12ac4d00be6
    role: context
  - path: reviews/structured/20261216T171929Z-gravitaxis-chlamydomonas-waveform/review.yaml
    sha256: 0d4671b07a0bcd1843333a7e517869bdd2a2317eeec48772b164596414bb1bca
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/gravitaxis.yaml
  target_id: traitmech:000584
  label: gravitaxis
  ownership_note: Compare the outer-arm evidence with the inner-arm reference and
    the independent observation of a weak gravitactic response in oda2.
scope:
  description: Review the definition, all three organism examples, the six relationships,
    two dynein references and their supporting studies.
  selection: The earlier graph represented inner arm I1. The gravity comparison also
    includes a mutant with an outer-arm defect.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000584
  exclusions:
  - target: Assignment of a gravity receptor or of exact mutant sequences across studies
    reason: The evidence resolves motor contributions without isolating gravity perception
      or authenticating individual stocks across studies.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000584
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000584
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: The 15 excerpts match JATS paragraphs, indexed abstracts and a caption
    verified against the printed figure. The arm comparison and reference sequence
    number were checked against the original images.
  target_ids:
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/verify_outerbeat_sources_v250.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/check_outerarm_candidates_v257.py
    outerarm check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The seven nodes and six edges agree with the rendered graph. The new GO
    term and two predicate uses explain the grounding changes. The protein audit adds
    Q39575 and retains Q9SMH3.
  target_ids:
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/verify_outerarm_products_v257.py
    outerarm v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000584
  command: uv run --offline python .temp/causal-20261210/inspect_outerarm_final_v1.py
    outerarm v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Ten excerpts matched Europe PMC abstracts. Four others matched JATS text,
    and one matched the caption of Figure 7C in the PDF.
  target_ids:
  - traitmech:000584
  command: just verify-snippets --record .temp/causal-20261210/outerbeat-record-draft.yaml
    --out .temp/causal-20261210/outerbeat-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: Both reviewed dynein chains matched accession, species, status, entry version
    and sequence version.
  target_ids:
  - traitmech:000584
  command: just audit-uniprot --traits-dir .temp/causal-20261210/outerarm-joint-pilot250-candidates
    --out .temp/causal-20261210/outerbeat-canary-uniprot.tsv --accession Q9SMH3,Q39575
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: chlamytaxon
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json — NCBI taxon 3055, rank and
    preferred name
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The algal species agrees with both protein references. The taxon identity
    does not identify individual experimental strains.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: cam2entry
  kind: database
  reference: source:uniprot:B5THA2-json
  locator: https://rest.uniprot.org/uniprotkb/B5THA2.json — UniProt B5THA2, historical
    Euglena example
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: This unreviewed calmodulin entry remains separate from the Chlamydomonas
    dyneins.
  snapshot_sha256: 70f27e3a7cf425fd6e3fa3461c078bbf253df788602e8c16f9ef508da2a21e01
- evidence_id: dhc1entry
  kind: database
  reference: source:uniprot:Q9SMH3-json
  locator: https://rest.uniprot.org/uniprotkb/Q9SMH3.json — UniProt Q9SMH3, entry
    129, sequence 1
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The inner-arm alpha chain and its locus aliases support the existing I1
    assignment.
  snapshot_sha256: 00ef23a156b891dbf6d8ee098bb8158ea51beaeb2d239f626ceccbee509357c6
- evidence_id: dyneinquery
  kind: database
  reference: source:uniprot:3055-DHC1-PF9-IDA1-ODA2-DHC15-json
  locator: https://rest.uniprot.org/uniprotkb/search — Q39575 and Q9SMH3, gene names,
    references, family assignments and entry histories
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The two reviewed proteins represent distinct motors. The ODA2 sequence
    has 4485 residues. Its sequence citation is the Wilkerson paper. Both entries
    carry IPR026983.
  snapshot_sha256: 99c64fad18293db1f223d7cd04a0ad47aa11b9ffe31fbf1c12ebdffb2795e25f
- evidence_id: kage2015med
  kind: primary_source
  reference: doi:10.2108/zs150015
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mutant
    swimming and directional comparisons
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: Both mutant groups swim slowly. In ida1 altered stroke shape accompanies
    a strong upward bias. In oda2 a lower beat frequency accompanies a weak gravitactic
    response.
  snapshot_sha256: fd4550f1c9f0110f4f13c201a60630843b956a78846d8760ab9ed5013c37f354
- evidence_id: liu2008med
  kind: primary_source
  reference: doi:10.1128/ec.00102-08
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, gamma-chain
    comparison
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The original oda2 mutant lacks the outer arms. The truncated-chain comparison
    retains partial assembly.
  snapshot_sha256: d28cbe29672eaddc339029b55c04ce7664823eb6ceb2e12126870afb230c1363
- evidence_id: mutant2003med
  kind: primary_source
  reference: doi:10.1093/pcp/pcg134
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, gtx1
    and gtx2
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The authors report motile cells with deficient gravitaxis. Motility does
    not establish directional control.
  snapshot_sha256: fe2f276d9dc333333295e60535c5bbf0afe55e049874482dd0bfdd222e97d31a
- evidence_id: myster1997med
  kind: primary_source
  reference: doi:10.1091/mbc.8.4.607
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, inner-arm
    assembly
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The role of DHC1 in assembly of I1 is supported by the structural and biochemical
    findings for pf9-3.
  snapshot_sha256: 83ebff660ddf9b762159c1c0c7470580f4224ea9e61b773cf88dc919ed68a92b
- evidence_id: myster1999pdf
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf
    — Table II and Figures 7 and 8
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The earlier study compared I1 structure and motility. The speed of pf9-3
    fell while beat frequency remained close to wild type.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: myster1999xml
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml
    — JATS text, locus identity and motility
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: PF9 and IDA1 identify the inner-arm locus. The stroke and swimming findings
    support the earlier branch.
  snapshot_sha256: 55ddabac60b4f08565aa844ba37a6dc573351e58a92ecc51685f0478a17a53f8
- evidence_id: nas2018pdf
  kind: primary_source
  reference: doi:10.1038/s41598-018-26046-8
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.pdf
    — Figure 4, swimming directions in Euglena
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The controls show upward bias under the reported conditions. The protein
    interaction evidence leaves the route to movement open.
  snapshot_sha256: e78bf0219f7144c4aed61a7f4d33889e598a5d7a3a87983e4f93a6673603aa27
- evidence_id: nas2018si
  kind: primary_source
  reference: source:pmc:PMC5954063-41598_2018_26046_MOESM1_ESM-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/41598_2018_26046_MOESM1_ESM.pdf
    — Supplementary Figure 6, directional plots
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The supplement supports the earlier Euglena example and belongs to the
    same study as the main article.
  snapshot_sha256: 4cac861d453112e3afa83b6c34c15bf1fce721fceae41d7263ec4c4c937c87f8
- evidence_id: nas2018xml
  kind: primary_source
  reference: doi:10.1038/s41598-018-26046-8
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5954063.1/PMC5954063.1.xml
    — JATS text, gravitaxis in Euglena gracilis
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: This independent example supports the definition. The dynein assignment
    remains specific to the Chlamydomonas comparison.
  snapshot_sha256: d0f81d9f0edd777a16bfc6cd400c3ecae555dbbc896a4cd3b4296704e9fb9fa4
- evidence_id: par2011abstract
  kind: primary_source
  reference: doi:10.1242/jeb.050666
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mechanical
    explanation of upward swimming
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: Paramecium trajectories support another example of upward swimming. Body
    shape could contribute to its orientation.
  snapshot_sha256: 64fbfaede8f592355e483a2d01ad8108af7e3c336c0a6486b34def05468a6a46
- evidence_id: proteomes
  kind: database
  reference: source:uniprot:proteomes-3039-json
  locator: https://rest.uniprot.org/proteomes/search — Historical proteome query for
    taxon 3039
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The empty result cannot establish an absence of proteins. File identity,
    the archived query and library metadata were checked separately from publication
    status.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: pubmed20
  kind: primary_source
  reference: doi:10.1242/jeb.205989
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, passive
    reorientation
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The analysis implicates drag on flagella in passive turning. It does not
    resolve why the two mutants differ.
  snapshot_sha256: 18041260f8c2a3efffbc3fcf5190ddbdd5b095262053c9a753d151e675d4b25f
- evidence_id: video1999med
  kind: primary_source
  reference: doi:10.1086/314205
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, computer
    analysis of trajectories
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: Analysis of directional bias in Chlamydomonas distinguishes orientation
    from swimming speed.
  snapshot_sha256: 99b26a5c994424d45558d3cda32642fbce49beceece8097030c254d2d0c823d7
- evidence_id: gammapub
  kind: primary_source
  reference: DOI:10.1242/jcs.107.3.497
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7516341&retmode=xml
    — Abstract, complete and partial sequences
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The gamma heavy chain of the outer arm has the complete sequence assignment.
    The same paper also reports partial sequences of other chains.
  snapshot_sha256: 4b56dc9bec31cd6524026cab4effe06d5c8a204c266443051e3dd0c4150cb3fb
- evidence_id: armpdf
  kind: primary_source
  reference: DOI:10.1128/ec.00102-08
  locator: https://kyutech.repo.nii.ac.jp/record/5162/files/Eukaryotic%20Cell-2008-Liu-1136-45.pdf
    — Pages 1136, 1138 and 1141–1143, Figures 1, 2 and 5–7
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: Figures 1 and 2 distinguish the mutant samples. Figures 5 and 6 show residual
    outer arms in oda2-t. Figure 7 separates swimming speed, beat frequency and measurements
    of isolated axonemes. Figure 2A ends at 4486.
  snapshot_sha256: 26f6f3b835524cd401e5114ebb053ea7c8f2ee63295b4a8fbe6078d35cdef778
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261216T171929Z-gravitaxis-chlamydomonas-waveform/review.yaml
  locator: Prior full record review
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The first review traces the role of inner-arm dynein and distinguishes
    upward swimming from passive reorientation and bioconvection.
  snapshot_sha256: 0d4671b07a0bcd1843333a7e517869bdd2a2317eeec48772b164596414bb1bca
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: GO:0036157, GO:0036158, GO:0036159, GO:0060294 and GO:0048060
  accessed_at: '2026-12-20T06:05:52Z'
  support: supports
  summary: The terms distinguish the two assembly processes, the motor complex, flagellar
    propulsion and movement away from the source of gravity.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: direction
  area: identity
  topic: How is gravitaxis recognized?
  outcome: supported
  summary: Directional bias during active swimming fits the definition. Speed, passive
    settling and collective pattern spacing alone cannot establish that bias. The
    upward swimming examples retain their organism-specific scope.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - kage2015med
  - video1999med
  - nas2018xml
  - par2011abstract
- assessment_id: inner
  area: graph
  topic: What does the inner arm explain?
  outcome: supported
  summary: The DHC1 product helps assemble inner arm I1. The stroke can change while
    the frequency stays close to normal. The structural study establishes motility
    effects. The directional comparison supplies the upward response.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - dhc1entry
  - myster1997med
  - myster1999pdf
  - myster1999xml
  - kage2015med
  - earlier
- assessment_id: outer
  area: graph
  topic: What does the gamma chain contribute?
  outcome: supported
  summary: The outer arms are missing from oda2. The partial arms and residual motility
    in oda2-t support a contribution of the retained tail to assembly. Loss of the
    arms lowers beat frequency. The two mutant labels describe distinct samples.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - liu2008med
  - armpdf
- assessment_id: causal
  area: evidence
  topic: Does swimming speed account for direction?
  outcome: supported
  summary: Both mutant groups show low speeds. The response is strong in ida1 and
    weak in oda2. The data leave the separate contributions of beat frequency, stroke
    shape and passive turning open. Motile cells can have directional defects.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - kage2015med
  - mutant2003med
  - pubmed20
  - video1999med
- assessment_id: sequence
  area: grounding
  topic: What does Q39575 establish?
  outcome: supported
  summary: The 1994 sequence citation matches the ODA2 accession at species rank.
    The reference has 4485 residues. Figure 2A labels the endpoint 4486. The assignment
    covers the intact chain without assuming agreement of the figure coordinates or
    identity of the mutant stocks.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - gammapub
  - dyneinquery
  - chlamytaxon
  - armpdf
- assessment_id: classes
  area: grounding
  topic: Which terms are specific enough?
  outcome: supported
  summary: The GO assembly terms identify the inner and outer arm processes separately.
    The two heavy chains share the family annotation IPR026983. The gamma chain therefore
    retains a descriptive label and a separate protein example.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - go
  - dyneinquery
  - armpdf
- assessment_id: boundaries
  area: provenance
  topic: How do the other organisms inform scope?
  outcome: supported
  summary: The Euglena article and supplement refer to one study. Its example remains
    separate from the Chlamydomonas mechanism. The old proteome query cannot resolve
    the Euglena protein. The Paramecium study offers a separate physical explanation.
  target_ids:
  - traitmech:000584
  evidence_ids:
  - nas2018xml
  - nas2018pdf
  - nas2018si
  - cam2entry
  - proteomes
  - par2011abstract
findings: []
actions: []
links:
- research/gravitaxis-causal-sources-2026-12-20.json
- research/gravitaxis-causal-research-2026-12-20.md
- history/records/gravitaxis/2026-12-20T060618Z-codex-1265d1.yaml
- research/gravitaxis-causal-sources-2026-12-16.json
- reviews/structured/20261216T171929Z-gravitaxis-chlamydomonas-waveform/review.yaml
limitations:
- The 2015 abstract describes gravity-relative swimming. Independent motility and
  structure measurements come from other studies.
- The comparison does not separate beat frequency from all other effects of arm loss
  or verify identical stocks across studies.
- The terminal label in Figure 2A and the UniProt reference length differ by one.
  The assignment identifies the chain without transferring residue positions.
- The passive reorientation result and the physiological contribution remain distinct.
  Neither dynein is established as a gravity sensor.
- The Chlamydomonas graph does not resolve the Euglena protein assignments or the
  mechanics of Paramecium. The three organism examples retain their original study
  boundaries.
tags:
- microbiology
- algae
- gravitaxis
```
