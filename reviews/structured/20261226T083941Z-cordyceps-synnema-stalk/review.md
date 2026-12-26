# How does a knot of hyphae become an upright stalk?

- Review: 20261226T083941Z-cordyceps-synnema-stalk
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T08:30:58Z
- Finished UTC: 2026-12-26T08:39:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Li and colleagues attribute stalk formation in wild-type Cordyceps cicadae strain 2-2 to adhesion during parallel growth from a hyphal knot. The graph describes this physical step. The evidence leaves the molecular basis of adhesion open.

## Scope And Provenance

Review the physical step in stalk assembly, the strain attribution and all six record and edge excerpts.

Selection: The primary Results describe how hyphae extending from a knot stay together. The taxonomy record connects the name in the paper with the current species name.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ce18c8cb61c0c14233744e617cce05a90e800229.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000656 | data/traits/morphology/synnema_formation.yaml | maintained | synnema formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000656 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000656 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000656 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000656 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000656 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000656 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000656 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000656 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000656 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000656 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000656 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000656 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000656 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000656 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000656 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000656 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000656 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000656 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000656 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000656 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000656 | All 268 focused tests passed, including synnema formation, conidiation, the example audit and the physical evidence checks. |
| history recheck | passed | True | traitmech:000656 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000656 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000656 | The corpus example audit passed with ontology resolution disabled. The taxon for the new example was checked separately against the archived UniProt Taxonomy entry. |
| candidate | passed | True | traitmech:000656 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. The three existing record excerpts matched their sources. The three edge excerpts matched both the XML and the PDF text of the primary study. The new species label passed the example check with the archived taxonomy record. |
| product comparison | passed | True | traitmech:000656 | The record and the generated page agree on the physical driver, the edge and its three evidence items. The species in the new example and the publication on the edge agree. The protein audit classified the new graph as physical and attributed no proteins. |
| qc | passed | True | traitmech:000656 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000656 | The 91 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### When has a stalk formed?

identity: supported. Targets: traitmech:000656.

An erect stalk can be recognized before it carries mature spores. Watkinson distinguishes elongation from sporulation. In the Penicillium expansum comparison, the authors describe sporeless stalks. The description of Cephalotrichum lignatile distinguishes parallel hyphae of the stalk from the conidiogenous elements. The trait definition retains the qualification about the fertile form.

### What makes the filaments grow as one stalk?

graph: supported. Targets: traitmech:000656.

Section 3.8 describes hyphae curling and collecting into a knot in wild-type strain 2-2. The authors identify adhesion between parallel growing hyphae as the step that builds a synnema from this knot. This directly supports the edge from parallel_hyphal_adhesion_from_knot to synnema_formation_trait. The account on page 14 places production of conidiophores and conidia on the stalk later in the sequence.

### What does Figure 6 establish?

evidence: supported. Targets: traitmech:000656.

In each row the wild type on the left and the complemented strain on the right have upright structures. Comparable stalks are absent in the middle. These are photographs of whole structures. The statement about adhesion comes from the written Results. The PDF and XML describe the same study. The check did not include supplementary Figure S7.

### Which organism supports the edge?

grounding: supported. Targets: traitmech:000656.

Li and colleagues use the name Isaria cicadae for wild-type strain 2-2. UniProt Taxonomy lists that name under Cordyceps cicadae at species rank, taxon 218633. The BA-001 entry carries another designation. The example keeps 2-2 in its note and cites the publication used on the edge. The earlier example from CBS 209.63 remains a separate observation in Cephalotrichum.

### What could a molecular mechanism add?

scope: supported. Targets: traitmech:000656.

The change in development in the genetic comparison implicates IcFBR1. It does not demonstrate that this protein binds neighboring hyphae directly. The physical edge depends on the description of the wild type alone. Which molecules act at contacts and what first brings the hyphae together remain open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| fruitxml | doi:10.3390/jof8111152; https://pmc-oa-opendata.s3.amazonaws.com/PMC9695133.1/PMC9695133.1.xml — Li et al., Methods 2.1, Results 3.8, Figure 6 caption and Discussion, especially the paragraph on the primary hyphal knot. | supports | The authors identify wild-type strain 2-2 as Isaria cicadae. They describe curling into a knot, followed by parallel extension and adhesion. Conidiophores and conidia appear later on the stalk. |
| fruitpdf | doi:10.3390/jof8111152; https://pmc-oa-opendata.s3.amazonaws.com/PMC9695133.1/PMC9695133.1.pdf — Li et al., page 10, section 3.8 and both rows of Figure 6. The Discussion continues on page 14. | supports | The left column shows upright structures in the wild type. The middle column lacks comparable stalks and the right column shows stalks again. This figure shows the mature outcome. The text describes the intervening contacts between hyphae. The PDF and XML report the same experiment. |
| fruittax | source:uniprot:cordyceps-cicadae-taxonomy-json; https://rest.uniprot.org/taxonomy/search?query=%22Cordyceps%20cicadae%22&amp;format=json&amp;size=20 — UniProt Taxonomy, species 218633 and child entry 903638. | supports | Cordyceps cicadae has the alternative name Isaria cicadae. The name BA-001 on the separate child entry differs from 2-2. Use the species identifier and retain the strain name in the note. |
| stipes | doi:10.1016/j.simyco.2017.09.001; https://pmc-oa-opendata.s3.amazonaws.com/PMC5679026.1/PMC5679026.1.xml — Woudenberg et al., Cephalotrichum lignatile description, specimen examined, notes on CBS 209.63 and Figure 7 caption. | context_only | The description records parallel hyphae. The caption distinguishes synnemata, the tip and the reproductive structures. The specimen is CBS 209.63, a culture from timber. The study leaves the sequence of adhesion events open. |
| stageabstract | doi:10.1099/00221287-87-2-292; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1141857%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Watkinson, indexed scientific abstract, PMID 1141857. | context_only | The study of Penicillium claviforme distinguishes primordium formation, elongation and sporulation. This is a comparison of developmental stages. |
| morphtext | doi:10.3390/ijms21186660; https://pmc-oa-opendata.s3.amazonaws.com/PMC7555563.1/PMC7555563.1.xml — Zetina-Serrano et al., Introduction and Results 2.2.3, including the text referring to Figure 4. | context_only | The authors describe a Penicillium expansum mutant with sporeless stalks. The comparison separates stalk formation from completed conidiation. Only the unmodified Cordyceps strain supports the added example. |

## Limits And Additional Notes

- The graph concerns wild-type strain 2-2. The study names the holding institution. The taxonomy check resolves the species and does not assign a strain accession or a collection site.
- The primary text describes adhesion. Figure 6 shows whole structures. The review did not include supplementary Figure S7. The paper does not establish which molecule holds adjacent hyphae together.
- The comparisons use the text and captions of two articles and one indexed abstract. No comparison supplies a causal edge for Cordyceps.
- One earlier local receipt for the taxonomy source recorded pending publication. Registration of the other five objects remains unverified. All source checks were local.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T083941Z-cordyceps-synnema-stalk
kind: record
repository: CultureBotAI/TraitMech
title: How does a knot of hyphae become an upright stalk?
started_at: '2026-12-26T08:30:58Z'
finished_at: '2026-12-26T08:39:41Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the primary XML, PDF, Figure 6 and taxonomy
    record with the rendered graph and the two species examples.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Li and colleagues attribute stalk formation in wild-type Cordyceps cicadae
  strain 2-2 to adhesion during parallel growth from a hyphal knot. The graph describes
  this physical step. The evidence leaves the molecular basis of adhesion open.
scope:
  description: Review the physical step in stalk assembly, the strain attribution
    and all six record and edge excerpts.
  selection: The primary Results describe how hyphae extending from a knot stay together.
    The taxonomy record connects the name in the paper with the current species name.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000656
  exclusions:
  - target: Molecular assignment
    reason: A developmental phenotype does not establish which molecule holds the
      growing hyphae together.
  - target: Hierarchy and original species determinations
    reason: The review concerns the published wild type and its species identifier.
      It does not reclassify fungal isolates or resolve the broader hierarchy.
source:
  git_revision: ce18c8cb61c0c14233744e617cce05a90e800229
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
    sha256: 9e74bf7a367074211952be4d9d29387e366490f3ac645df9127b92f6bac605a8
    role: context
  - path: app/dashboard/priority.json
    sha256: ca943e269df5f5c7edb332a22e78b541c8530518b9e2ae933a4ee08b607c9841
    role: context
  - path: app/discussions/data.js
    sha256: b5612f13da1e15dab108e464fb8015afd9a808f5866da8d4d39f6c7d2e4acf22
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
  - path: dashboard/coverage.png
    sha256: c68a36f011d0125e648b44b76051bafb561c87f0a013b81f138a5eec88d83794
    role: context
  - path: dashboard/index.html
    sha256: 55e477e7ae5cc3a798959ccd66a4fe047cfcd874ef9e64e9df5c283ac4bf4f94
    role: context
  - path: data/traits/morphology/fungal_conidiation.yaml
    sha256: 8c1c2de7105434f4c284a1eb5caa553babde50fef433ba7f8c6bfe0e39d4f85a
    role: context
  - path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    sha256: 42e6dffb6ce9a17d3f13490c9953c5312fafe616d802e5314649ad603103056f
    role: context
  - path: data/traits/morphology/synnema_formation.yaml
    sha256: 59efaf07ef2f29fa985523f832345937e0fb3b980822ad0ca1094ba571327ac5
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
  - path: history/records/synnema_formation/2026-10-07T024612Z-codex-108ea3.yaml
    sha256: 7e2c3fcdd14775e1857744729a2f89766dafc995cc0a913d3fee6c9cf525c0f5
    role: context
  - path: history/records/synnema_formation/2026-12-26T083143Z-codex-851d97.yaml
    sha256: e843be3e4e90ac09cc8227468de6905f7d3e48e6c5dd259640acea88e351521d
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
    sha256: 607c15d977bd6abe7209b8f1343a55f851e02be071e62c0053fd1f4f447aee0e
    role: context
  - path: pages/category/ecology.html
    sha256: a6a2992bf2e95fc2d5f917ff5c985df0a2942318de60147fdf55c9f6a5c98f8b
    role: context
  - path: pages/category/environment.html
    sha256: 6151c3495a1000700da73f10c25e51c926db9a58c36c8abd0133054043387686
    role: context
  - path: pages/category/genomics.html
    sha256: 6aff422b2632f2f9596d5bb0923f8bf0037ce1936ea3add47041053877cb1267
    role: context
  - path: pages/category/metabolism.html
    sha256: 3c7ca52f30d12b5ca9bcbfc932f2f5f1e34c9bac16855c2176fd7c1683a6ebb7
    role: context
  - path: pages/category/morphology.html
    sha256: 6297b856cf099d08ab5e3cb26b32a0b0497b5b4a905456b92bf6f82fdf833bb8
    role: context
  - path: pages/category/observation.html
    sha256: c87845c795665f8a9cf81258723f1875f69d5e44b8c73a8ec73959090c610628
    role: context
  - path: pages/category/other.html
    sha256: 04c78daf0a60ae290b52d2528061ce45fc9ca9d01bde86ebd6cdee8461fd58f2
    role: context
  - path: pages/category/physiology.html
    sha256: 83c5b946c898424d65e5fd7af2efdeb0cef26bd6084ebdd7b00834343ca2d0fa
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f45dc3928246ba341b16a71799c224666a62d457a3df35184889cc25f66db0f9
    role: context
  - path: pages/category/upper.html
    sha256: 37b1e2055324ef0f6ce62b3f18304355ac9e14db645837ccfab5e2f933fb2940
    role: context
  - path: pages/data/traits.json
    sha256: ed853d24d125c7c857860e971a38651862baf8f66e03efdfcd6e25af80c57a59
    role: context
  - path: pages/graph.html
    sha256: 9a5ab7c4c63ba00e35a14a53cec41707e7eb2883c754be9d060822dd8eb74457
    role: context
  - path: pages/index.html
    sha256: 638f45b4ebc7a5c62db142fc6a51e8dd3d31561232e247409b33a994640359ff
    role: context
  - path: pages/map.html
    sha256: b8180271c6516c45f83f6c43467a289960b1bf29fd9a833559acc5e5d77bfe69
    role: context
  - path: pages/sequence-map.html
    sha256: caa7ba324ad0c9ec9c75911cdddd6d03d3095a7b49d4fc1ad7d993bb8f308522
    role: context
  - path: pages/traits/morphology/synnema_formation.html
    sha256: 7782237b705e9bc38fd6ccede859f2efa68edff748c8f667b7278ba6c40cf7c6
    role: context
  - path: pages/umap.html
    sha256: fb267392a73dddfb19bd7bfb4bf1f593dea1962151800c249269f3eda6c33b98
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
  - path: reports/node_grounding_residual.tsv
    sha256: c5b81b82627143159e66d8b2d42a4d50ef507740560cf0ae966422f58bcb551b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/synnema_formation-causal-research-2026-12-26.md
    sha256: 7ed80c15d682fab4487227ca6e31d482283fc606c86bfc5b920e459796c50e31
    role: context
  - path: research/synnema_formation-causal-sources-2026-12-26.json
    sha256: 324b25d36b3f87100e8c59bdb6c84121d4476f933fb5947a816198bf8ce018f0
    role: context
  - path: research/synnema_formation-mechanism-assessment-2026-12-17.json
    sha256: 58d6e39f8a201298bf4589c4677cac6fbe749b92f9f6a8bf5adb36e0ae68960e
    role: context
  - path: research/synnema_formation-mechanism-assessment-2026-12-17.md
    sha256: fded7e0bb9f7dc6c97f5da38ad67714b0d0a9130fc60e0ac7347d9950677c96b
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_synnema_formation_trait.py
    sha256: b5dedf14bb98bdada69570de4608c5fe68729bfff4c2fef39469aeac7b03bad5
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
  - path: tests/test_add_fungal_conidiation_trait.py
    sha256: 60ca90f97a9076fd9e2e572d905c12641d8b6c7948654e5baa3572095087fc7d
    role: context
  - path: tests/test_add_synnema_formation_trait.py
    sha256: ec7d8b78d68d531d6103f231d7af70e3afb1f0300c559df4ece9e364dbd6987b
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
  path: data/traits/morphology/synnema_formation.yaml
  target_id: traitmech:000656
  label: synnema formation
  ownership_note: Check the morphology of a fungal synnema and distinguish formation
    of an erect stalk from later formation of conidia.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000656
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
  - traitmech:000656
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
  - traitmech:000656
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
  - traitmech:000656
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 268 focused tests passed, including synnema formation, conidiation,
    the example audit and the physical evidence checks.
  target_ids:
  - traitmech:000656
  command: uv run --offline pytest -q --tb=short tests/test_add_synnema_formation_trait.py
    tests/test_add_fungal_conidiation_trait.py tests/test_audit_canonical_examples.py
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
  - traitmech:000656
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000656
  command: just validate-strict data/traits/morphology/synnema_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The corpus example audit passed with ontology resolution disabled. The
    taxon for the new example was checked separately against the archived UniProt
    Taxonomy entry.
  target_ids:
  - traitmech:000656
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. The three existing record excerpts matched
    their sources. The three edge excerpts matched both the XML and the PDF text of
    the primary study. The new species label passed the example check with the archived
    taxonomy record.
  target_ids:
  - traitmech:000656
  command: .venv/bin/python .temp/causal-20261210/synnema-m5-v1643/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record and the generated page agree on the physical driver, the edge
    and its three evidence items. The species in the new example and the publication
    on the edge agree. The protein audit classified the new graph as physical and
    attributed no proteins.
  target_ids:
  - traitmech:000656
  command: .venv/bin/python .temp/causal-20261210/synnema-m5-v1643/verify_products.py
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
  - traitmech:000656
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 91 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000656
  command: .venv/bin/python .temp/causal-20261210/synnema-m5-v1643/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: fruitxml
  kind: primary_source
  reference: doi:10.3390/jof8111152
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9695133.1/PMC9695133.1.xml
    — Li et al., Methods 2.1, Results 3.8, Figure 6 caption and Discussion, especially
    the paragraph on the primary hyphal knot.
  accessed_at: '2026-12-26T08:31:51Z'
  support: supports
  summary: The authors identify wild-type strain 2-2 as Isaria cicadae. They describe
    curling into a knot, followed by parallel extension and adhesion. Conidiophores
    and conidia appear later on the stalk.
  snapshot_sha256: 05b7edfdc4ab07a3d14a8022c1bd47a06e132ac57d71e04a60ecc3fda6a74a80
- evidence_id: fruitpdf
  kind: primary_source
  reference: doi:10.3390/jof8111152
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9695133.1/PMC9695133.1.pdf
    — Li et al., page 10, section 3.8 and both rows of Figure 6. The Discussion continues
    on page 14.
  accessed_at: '2026-12-26T08:31:51Z'
  support: supports
  summary: The left column shows upright structures in the wild type. The middle column
    lacks comparable stalks and the right column shows stalks again. This figure shows
    the mature outcome. The text describes the intervening contacts between hyphae.
    The PDF and XML report the same experiment.
  snapshot_sha256: cbf313c8c5839a6a5f1da2f064c2692eb22274e3b3b519bd378fad0680796092
- evidence_id: fruittax
  kind: database
  reference: source:uniprot:cordyceps-cicadae-taxonomy-json
  locator: https://rest.uniprot.org/taxonomy/search?query=%22Cordyceps%20cicadae%22&format=json&size=20
    — UniProt Taxonomy, species 218633 and child entry 903638.
  accessed_at: '2026-12-26T08:31:51Z'
  support: supports
  summary: Cordyceps cicadae has the alternative name Isaria cicadae. The name BA-001
    on the separate child entry differs from 2-2. Use the species identifier and retain
    the strain name in the note.
  snapshot_sha256: 807b7b3ffe9782d8c61eb3964d46bc313a65924ba0964fe71ffaead90fb4e3bb
- evidence_id: stipes
  kind: primary_source
  reference: doi:10.1016/j.simyco.2017.09.001
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5679026.1/PMC5679026.1.xml
    — Woudenberg et al., Cephalotrichum lignatile description, specimen examined,
    notes on CBS 209.63 and Figure 7 caption.
  accessed_at: '2026-12-26T08:31:51Z'
  support: context_only
  summary: The description records parallel hyphae. The caption distinguishes synnemata,
    the tip and the reproductive structures. The specimen is CBS 209.63, a culture
    from timber. The study leaves the sequence of adhesion events open.
  snapshot_sha256: b70016dcb8cc08cda20ff683ee48e704f8eada3b7d02e8c1f51ae424bef05807
- evidence_id: stageabstract
  kind: primary_source
  reference: doi:10.1099/00221287-87-2-292
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1141857%20AND%20SRC%3AMED&resultType=core&format=json
    — Watkinson, indexed scientific abstract, PMID 1141857.
  accessed_at: '2026-12-26T08:31:51Z'
  support: context_only
  summary: The study of Penicillium claviforme distinguishes primordium formation,
    elongation and sporulation. This is a comparison of developmental stages.
  snapshot_sha256: 3eb51ac596f6520978d7d7576f971cb5cfa0aaef7bca808dbc622ce8de88d9fd
- evidence_id: morphtext
  kind: primary_source
  reference: doi:10.3390/ijms21186660
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7555563.1/PMC7555563.1.xml
    — Zetina-Serrano et al., Introduction and Results 2.2.3, including the text referring
    to Figure 4.
  accessed_at: '2026-12-26T08:31:51Z'
  support: context_only
  summary: The authors describe a Penicillium expansum mutant with sporeless stalks.
    The comparison separates stalk formation from completed conidiation. Only the
    unmodified Cordyceps strain supports the added example.
  snapshot_sha256: 31ca99f64dc196607271571dd79bbc6e325ad82c0f95af5cc342797e2833faa8
assessments:
- assessment_id: identity
  area: identity
  topic: When has a stalk formed?
  outcome: supported
  summary: An erect stalk can be recognized before it carries mature spores. Watkinson
    distinguishes elongation from sporulation. In the Penicillium expansum comparison,
    the authors describe sporeless stalks. The description of Cephalotrichum lignatile
    distinguishes parallel hyphae of the stalk from the conidiogenous elements. The
    trait definition retains the qualification about the fertile form.
  target_ids:
  - traitmech:000656
  evidence_ids:
  - stageabstract
  - morphtext
  - stipes
- assessment_id: bundle
  area: graph
  topic: What makes the filaments grow as one stalk?
  outcome: supported
  summary: Section 3.8 describes hyphae curling and collecting into a knot in wild-type
    strain 2-2. The authors identify adhesion between parallel growing hyphae as the
    step that builds a synnema from this knot. This directly supports the edge from
    parallel_hyphal_adhesion_from_knot to synnema_formation_trait. The account on
    page 14 places production of conidiophores and conidia on the stalk later in the
    sequence.
  target_ids:
  - traitmech:000656
  evidence_ids:
  - fruitxml
  - fruitpdf
- assessment_id: panels
  area: evidence
  topic: What does Figure 6 establish?
  outcome: supported
  summary: In each row the wild type on the left and the complemented strain on the
    right have upright structures. Comparable stalks are absent in the middle. These
    are photographs of whole structures. The statement about adhesion comes from the
    written Results. The PDF and XML describe the same study. The check did not include
    supplementary Figure S7.
  target_ids:
  - traitmech:000656
  evidence_ids:
  - fruitpdf
  - fruitxml
- assessment_id: species
  area: grounding
  topic: Which organism supports the edge?
  outcome: supported
  summary: Li and colleagues use the name Isaria cicadae for wild-type strain 2-2.
    UniProt Taxonomy lists that name under Cordyceps cicadae at species rank, taxon
    218633. The BA-001 entry carries another designation. The example keeps 2-2 in
    its note and cites the publication used on the edge. The earlier example from
    CBS 209.63 remains a separate observation in Cephalotrichum.
  target_ids:
  - traitmech:000656
  evidence_ids:
  - fruittax
  - fruitxml
  - stipes
- assessment_id: limits
  area: scope
  topic: What could a molecular mechanism add?
  outcome: supported
  summary: The change in development in the genetic comparison implicates IcFBR1.
    It does not demonstrate that this protein binds neighboring hyphae directly. The
    physical edge depends on the description of the wild type alone. Which molecules
    act at contacts and what first brings the hyphae together remain open.
  target_ids:
  - traitmech:000656
  evidence_ids:
  - fruitxml
  - fruitpdf
findings: []
actions: []
links:
- research/synnema_formation-causal-sources-2026-12-26.json
- research/synnema_formation-causal-research-2026-12-26.md
- history/records/synnema_formation/2026-12-26T083143Z-codex-851d97.yaml
- research/synnema_formation-mechanism-assessment-2026-12-17.json
- research/synnema_formation-mechanism-assessment-2026-12-17.md
limitations:
- The graph concerns wild-type strain 2-2. The study names the holding institution.
  The taxonomy check resolves the species and does not assign a strain accession or
  a collection site.
- The primary text describes adhesion. Figure 6 shows whole structures. The review
  did not include supplementary Figure S7. The paper does not establish which molecule
  holds adjacent hyphae together.
- The comparisons use the text and captions of two articles and one indexed abstract.
  No comparison supplies a causal edge for Cordyceps.
- One earlier local receipt for the taxonomy source recorded pending publication.
  Registration of the other five objects remains unverified. All source checks were
  local.
tags:
- microbiology
- fungi
- physical-mechanism
```
