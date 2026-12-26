# How does extracellular matrix bind hyphae into small cords?

- Review: 20261226T204512Z-agaricus-cord-matrix
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T20:36:14Z
- Finished UTC: 2026-12-26T20:45:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Umar and van Griensven identify the extracellular matrix that holds the hyphae together and directly link its initial production to small cord formation. This supports one physical edge in Agaricus bisporus. The position of first contact and the molecular identity of the adhesive remain open.

## Scope And Provenance

Review the single physical edge, the added species, the eleven excerpts and the distinction between cohesion, first contact and widening.

Selection: The prior review left first contact unresolved. The primary text also makes a distinct claim about how adjacent hyphae remain bound as tissue first forms.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cc10451e68a6062f9e738643b1f15255fbdd9451.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000669 | data/traits/morphology/fungal_mycelial_cord_formation.yaml | maintained | fungal mycelial cord formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000669 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000669 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000669 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000669 | The incremental audit reused the checked inventory. The new physical graph introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000669 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000669 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000669 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000669 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000669 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000669 | The dashboard reflects the new curation timestamp and 964 records with graphs. |
| focused tests | passed | True | traitmech:000669 | All 378 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000669 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000669 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000669 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000669 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000669 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The existing matrix excerpt now supports the causal edge. |
| source check | passed | True | traitmech:000669 | Verified the Cambridge abstract and DOI, the PubMed identifiers and the two PDF terminology passages. Compared early tissue formation with widening and aerial emergence. |
| product comparison | passed | True | traitmech:000669 | The rendered nodes, driver, edge and evidence match the source. Each graph report contains its expected changes, with one local process label left without a more specific ontology identifier. The discussion index reflects the open question. |
| qc | passed | True | traitmech:000669 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000669 | The 118 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000669 | The added species label matches the NCBI Taxonomy ontology from 12 July 2026. All 950 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000669 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000669 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the cord record changed priority, moving from graph construction to further development. |

## Scientific And Domain Assessments

### What distinguishes a cord?

identity: supported. Targets: traitmech:000669.

Aggregation behind a diffuse margin distinguishes this class from growth of a common tip. The definition, identifier and hierarchy remain unchanged. No equivalence between hyphal fusion and cord assembly is assumed.

### Which organism supports the driver?

grounding: supported. Targets: traitmech:000669.

The species in the histology abstract resolves to NCBITaxon:5341. The first edge cites that same source. The other taxon has its own observation of a network of cords.

### Does the matrix explain new cord tissue?

graph: supported. Targets: traitmech:000669.

In fungal_mycelial_cord_formation_matrix, the process early_cord_matrix_cohesion causes the trait outcome fungal_mycelial_cord_formation_trait. The two excerpts jointly identify the binding action and its role in forming minute cords. The direct physical interaction supports biolink:causes. No molecular function, protein or initiating signal is asserted.

### Where do hyphae first touch?

scope: unknown. Targets: traitmech:000669.

An advancing colony can develop cords within its existing network. The abstracts do not place individual matrix deposits relative to a growing tip. That spatial inference is explicit in the scope notes.

### Does a larger cord area measure new bundles?

evidence: supported. Targets: traitmech:000669.

An existing cord can widen and a thin cord can disappear. Surface area integrates more than the birth of cords. No formation rate follows from total area.

### Is ABH3 established as the adhesive?

evidence: unknown. Targets: traitmech:000669.

The evidence for aerial emergence concerns another organism and a different developmental event. Neither that comparison nor the review of leading hyphae resolves the identity of the adhesive.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_mycelial_cord_formation.yaml; Definition and graph fungal_mycelial_cord_formation_matrix | supports | The definition concerns aggregation behind a diffuse advancing margin. The single physical edge addresses cohesion in young cord tissue. The record retains its phenotype parent, proposed status and scope discussion. |
| prior | reviews/structured/20261226T135114Z-fungal-cord-assembly/review.yaml; Earlier assessment of the position of the first contacts | context_only | The earlier review questioned where the first contacts happen. This remains unresolved. The current graph starts with adjacent hyphae and explains why they remain together. |
| margin | DOI:10.1007/s10267-008-0450-4; Boddy et al., review, printed pp. 10 and 11 | context_only | The whole cord develops behind diffuse growing tips. The authors distinguish it from a rhizomorph that extends as an organ. This terminology sets the class boundary. |
| tissue | DOI:10.1017/s0953756297005893; Cambridge abstract, first three sentences and citation metadata | supports | Umar and van Griensven describe loose vegetative hyphae around the first organized cord tissue. They identify the white button mushroom Agaricus bisporus. |
| binding | DOI:10.1017/s0953756297005893; Publisher abstract, sentence four. Graph edge 0, evidence 0. | supports | The authors attribute the cohesion of the hyphae to the semifluid extracellular material. This is the physical action represented by early_cord_matrix_cohesion. |
| formation | DOI:10.1017/s0953756297005893; Publisher abstract, sentences five through seven. Graph edge 0, evidence 1. | supports | The authors explicitly attribute the formation of minute cord tissues to initial matrix production and distinguish later production by differentiated cells. This places the matrix during formation. They do not demonstrate that loss of oxalate crystals causes bundling. |
| network | DOI:10.1016/j.funbio.2026.101799; PubMed 42481120, abstract on directional extension and cord area | context_only | Van Iersel and colleagues report cords arising in the pre-existing network and in newly colonized regions. They separately describe widening. Attributing the matrix observation to the region behind the front is an inference across studies in the same species. |
| branch | DOI:10.5943/mycosphere/9/5/3; Yafetto, review, printed p. 986 | context_only | The branch adhesion model is relevant to the problem of first contact. It supplies no direct demonstration of the adhesive in Agaricus. |
| aerial | DOI:10.1099/00221287-144-8-2345; PubMed 9720057, abstract, localization and functional comparison | context_only | The authors isolated ABH3 from strands of Agaricus. Aerial emergence in Schizophyllum commune does not establish a role in binding neighboring mushroom hyphae. |
| wood | DOI:10.1099/00221287-132-1-203; Dowson et al., abstract on p. 203 | supports | The original example Phanerochaete velutina formed networks of cords. This is independent evidence for the trait. No part of the physical edge is attributed to this fungus. |
| loss | DOI:10.1016/j.mycres.2006.05.013; Wood et al., indexed abstract, PMID 16891104 | context_only | The regression of thin cords complicates interpretation of late counts. |
| taxa | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:5341 and NCBITaxon:194680 | supports | Agaricus bisporus and Phanerochaete velutina both resolve at species rank in separate orders. The first example in the YAML remains the woodland species. The added species carries the DOI supporting the physical edge. |
| archive | Locally available source text and library catalog; Cord terminology, taxon names and publication identifiers | context_only | Other hits included aggregation in fungal mantles, hyphal bundles and a general reference to cord-forming fungi. These were screened for relevance and supply no additional edge evidence. |

## Limits And Additional Notes

- The account of the initial matrix is from the publisher abstract. The full histology and figures were unavailable for this review.
- The matrix study describes early cord tissue. The separate imaging study places some cord formation in the established network. Applying the tissue observation to that spatial setting is an inference. Neither abstract locates the first contact or identifies a common strain.
- The physical explanation concerns cohesion. It leaves the initiation of contact, the composition of the adhesive and the role of any particular protein open.
- An increase in the area occupied by cords can result from widening. It need not measure the number of new cords.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T204512Z-agaricus-cord-matrix
kind: record
repository: CultureBotAI/TraitMech
title: How does extracellular matrix bind hyphae into small cords?
started_at: '2026-12-26T20:36:14Z'
finished_at: '2026-12-26T20:45:12Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the original abstract against the two
    edge excerpts and compared the separate anatomical and colony observations. This
    is a self-review without independent human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Umar and van Griensven identify the extracellular matrix that holds the hyphae
  together and directly link its initial production to small cord formation. This
  supports one physical edge in Agaricus bisporus. The position of first contact and
  the molecular identity of the adhesive remain open.
scope:
  description: Review the single physical edge, the added species, the eleven excerpts
    and the distinction between cohesion, first contact and widening.
  selection: The prior review left first contact unresolved. The primary text also
    makes a distinct claim about how adjacent hyphae remain bound as tissue first
    forms.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000669
  exclusions:
  - target: Reconstruction of the first hyphal contact
    reason: The accessible abstract does not provide the figure sequence or a map
      of individual contacts.
  - target: Generalization across fungi
    reason: The physical claim concerns one species. The other sources set boundaries
      and support separate record observations.
source:
  git_revision: cc10451e68a6062f9e738643b1f15255fbdd9451
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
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
    sha256: c5cabc30d0aa1043f4074d3123893af7fb1665fd79810c8b7ecea85cc61e5a92
    role: context
  - path: app/dashboard/priority.html
    sha256: 00b6e73cbfc41184a4605d9fa32974b79d389cd19350f65bd9e86b67b1c01c1a
    role: context
  - path: app/dashboard/priority.json
    sha256: de647e227a0486b9a72ff772debf5e10eb5d2f5325fd2ab232c457eb17584d49
    role: context
  - path: app/discussions/data.js
    sha256: 8a47aa85472dfb0e9ee94ca2443778be5d22bae3441a53e9f0ae8e16222cd66e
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
    sha256: 4aa6f7865d8d9336ccd072da2997c8ad3ca56f885503effbf65f6a371e0fd46b
    role: context
  - path: dashboard/index.html
    sha256: 3e98dc43f9f7b24f86e3c1dc6217e9d18b640a153b5e16efc5e10c0061d83e0b
    role: context
  - path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    sha256: 94d30fffb3362d466632537457fe09fb2296df9ee075a54bbcf38bf80a66a0d8
    role: target
  - path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    sha256: 534b253b9dd355ca61b85cbf49c1e6d1543f311b5bd44081189e8e5cea9fa461
    role: context
  - path: data/traits/morphology/synnema_formation.yaml
    sha256: 59efaf07ef2f29fa985523f832345937e0fb3b980822ad0ca1094ba571327ac5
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-10-07T221818Z-codex-4b64b2.yaml
    sha256: 56751d53427972c1ce01b00956e4c072aad716bb70c4a2609b2496133ff6d3ba
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-12-26T134536Z-codex-e7752a.yaml
    sha256: 8400006b930ddae1944877bb7da11b10b215211b45a211900f7f38d4013db64a
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-12-26T203938Z-codex-04e04f.yaml
    sha256: c232a712c5edb53daf860bf1c0b4439f7d50ddeec8f7788c947215fc1511dd48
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
    sha256: 6f0b22b9908ecd067caa5fb0579568507e685c8a06b6ee8fa88e34a1c0f4e9a0
    role: context
  - path: pages/category/ecology.html
    sha256: fe8292b69a363ccc7380b801d95d14c0a55465845ccc9b7fb0ae09738a62c0c2
    role: context
  - path: pages/category/environment.html
    sha256: 02d597163e9bc2c5982697d18186153c080aede4e211930ed1f5adffb80458ed
    role: context
  - path: pages/category/genomics.html
    sha256: 3f6e58d81093761015d7f253b54bdbe42b99f32d5f6bafabe1e3cf1834f266f1
    role: context
  - path: pages/category/metabolism.html
    sha256: 751abac0373ed485f559de0c8077857c239f69f84a3372d03b5252ee5449c592
    role: context
  - path: pages/category/morphology.html
    sha256: 0f0bb6517d063f1902e0af2705927823d5b0f9104d502184f32860ccef36b2a6
    role: context
  - path: pages/category/observation.html
    sha256: 5cf8c60da3e058e5fbe8785ac534ce069ae0ef72a0d89cf70192b5171419c108
    role: context
  - path: pages/category/other.html
    sha256: 189c1054eb3b2590bded46d46e0cc9bc8896471d892179342adcf44169169c85
    role: context
  - path: pages/category/physiology.html
    sha256: b89d53c7e591a4c703dd7a883707054a9c6967201fd55648d84e860dc0627746
    role: context
  - path: pages/category/quantitative_property.html
    sha256: d0ccdc39834103fa84f854dbaba51822ef1219b602436c472499bc8ce3b92ac7
    role: context
  - path: pages/category/upper.html
    sha256: 4e870508ca21741d322c68989a44dafaecdffd97e1e4fee8f6302476e834296a
    role: context
  - path: pages/data/traits.json
    sha256: c6497ee73a6c374fa02b1b9d8536b09e0f8c8fa4a2be3fc9075f49f1c6b8bf5a
    role: context
  - path: pages/graph.html
    sha256: 23f426cef0b1993bd84cb33ebfbc0bdd2fe022109bedef2752be11097bed9057
    role: context
  - path: pages/index.html
    sha256: b14aca5348b52b78f3cf51dadf03d12bf074e7baf1ae4153c892245705085d5b
    role: context
  - path: pages/map.html
    sha256: 21d76053fba241cda6ee1c7d651c845b3de342d54589517849bba204985649e2
    role: context
  - path: pages/sequence-map.html
    sha256: 14207b536e1c109e31dcd23aafb9b11162b3aedf082f42f34892ebb2df318660
    role: context
  - path: pages/traits/morphology/fungal_mycelial_cord_formation.html
    sha256: a5c110e91fd8078c8fc475e287fed1494f500cfdd6e6e1a5fb0e63c565eb4644
    role: context
  - path: pages/umap.html
    sha256: 4cb33e47d5ebaf2af138de0c6da2845e1561acd3e3daf09638a1c8f175d86a3d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0001b5b4a89ed542545db8d9b15cc2e66c7985324898c0daa911ae41dc58ab68
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ee9bfe753455a3385c751178d34b40cd0efaeaa7cc149d1d3473e12e58a6eb85
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1fc61b1725ac770719fdbf490d4e3422008e968c6ec21bd4fb510751fe758eff
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b128c32828a1defa1a624a67cf823e9f29f57779d45ddc95c21375ee1fccef73
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/fungal_mycelial_cord_formation-assembly-research-2026-12-26.md
    sha256: b5b741161291746e1ceaccc6aebdce5a503ba12010d9989dec29e943d4e6706c
    role: context
  - path: research/fungal_mycelial_cord_formation-assembly-sources-2026-12-26.json
    sha256: 4d9d85764264fb772ba202c50c69a207d4552301c5219c378a5165aacb78bea7
    role: context
  - path: research/fungal_mycelial_cord_formation-cohesion-research-2026-12-26.md
    sha256: 589262852d113b55e65ff8596b8da9dc94d9323dc2cd01e362d07edabd87847e
    role: context
  - path: research/fungal_mycelial_cord_formation-cohesion-sources-2026-12-26.json
    sha256: c07cc703355033a2368f9830c8aec1b7be84866dbd4d0a32c05dc150aa4cd03f
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
    sha256: c1919bdc99c87c8d5a4a5bfa2a5270cc328568164a4fba543157d4a377716dc5
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.json
    sha256: fa276b9d697d4332d6c9c0c3868cb6221ffe1072456dcfa897886c321f8ceff2
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.md
    sha256: 4cf981ef0f4560093b39a4b2a112703a525bc26686bd135f09714cfd3e04724e
    role: context
  - path: research/fungal_rhizomorph_formation-field-sources-2026-12-26.json
    sha256: 3cee69952cb883431519d8a1c4324dc33f70d9bdc7eb69b01eff677224e341a1
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.md
    sha256: d6dc5c312a32e6bb07e77cbcad5c1a7d439cfc853362a7ed5d8f34a88d35517f
    role: context
  - path: reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.yaml
    sha256: 84ef679b27ec5fca6dc82955f650fb0034eb8ce7cc8e40bafddf0ec7f9839ab5
    role: context
  - path: reviews/structured/20261226T135114Z-fungal-cord-assembly/review.md
    sha256: c0f5f63281391171a7e2f241f8e34d90f7f63e373235c3727e95c9df79bbeec2
    role: context
  - path: reviews/structured/20261226T135114Z-fungal-cord-assembly/review.yaml
    sha256: e021ae17be98908fc576df312172413a733b9ae9022d6dff61503ee08f34f7d8
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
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
  - path: tests/test_add_fungal_mycelial_cord_formation_trait.py
    sha256: 0f12ec4102ea0eb95f320140f15cc97f5f954ba42238b605a8548786b44cf338
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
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
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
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
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
  target_id: traitmech:000669
  label: fungal mycelial cord formation
  ownership_note: Check whether the physical basis of cohesion in young Agaricus cords
    explains their formation behind a diffuse growing margin. Separate newly formed
    cords from thickening or differentiation.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The new physical graph
    introduces no protein or accession.
  target_ids:
  - traitmech:000669
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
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
  - traitmech:000669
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
  - traitmech:000669
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 964 records with
    graphs.
  target_ids:
  - traitmech:000669
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 378 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_fungal_mycelial_cord_formation_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000669
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000669
  command: just validate-strict data/traits/morphology/fungal_mycelial_cord_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000669
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. The existing matrix excerpt now supports
    the causal edge.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-matrix-m5-v1714/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the Cambridge abstract and DOI, the PubMed identifiers and the
    two PDF terminology passages. Compared early tissue formation with widening and
    aerial emergence.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-matrix-m5-v1714/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered nodes, driver, edge and evidence match the source. Each graph
    report contains its expected changes, with one local process label left without
    a more specific ontology identifier. The discussion index reflects the open question.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-matrix-m5-v1714/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000669
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 118 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-matrix-m5-v1714/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The added species label matches the NCBI Taxonomy ontology from 12 July
    2026. All 950 example IDs resolved. The same 91 label warnings occur on other
    records before and after this change.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-matrix-m5-v1714/resolve.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the cord record changed priority, moving from graph
    construction to further development.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-matrix-m5-v1714/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_mycelial_cord_formation.yaml
  locator: Definition and graph fungal_mycelial_cord_formation_matrix
  accessed_at: '2026-12-26T20:45:12Z'
  support: supports
  summary: The definition concerns aggregation behind a diffuse advancing margin.
    The single physical edge addresses cohesion in young cord tissue. The record retains
    its phenotype parent, proposed status and scope discussion.
  snapshot_sha256: 94d30fffb3362d466632537457fe09fb2296df9ee075a54bbcf38bf80a66a0d8
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T135114Z-fungal-cord-assembly/review.yaml
  locator: Earlier assessment of the position of the first contacts
  accessed_at: '2026-12-26T20:45:12Z'
  support: context_only
  summary: The earlier review questioned where the first contacts happen. This remains
    unresolved. The current graph starts with adjacent hyphae and explains why they
    remain together.
  snapshot_sha256: e021ae17be98908fc576df312172413a733b9ae9022d6dff61503ee08f34f7d8
- evidence_id: margin
  kind: authority
  reference: DOI:10.1007/s10267-008-0450-4
  locator: Boddy et al., review, printed pp. 10 and 11
  accessed_at: '2026-12-26T20:45:12Z'
  support: context_only
  summary: The whole cord develops behind diffuse growing tips. The authors distinguish
    it from a rhizomorph that extends as an organ. This terminology sets the class
    boundary.
  snapshot_sha256: 38067e2170556657078bf49236186d73a0507b8e90220f9ee438aa394880b8e7
- evidence_id: tissue
  kind: primary_source
  reference: DOI:10.1017/s0953756297005893
  locator: Cambridge abstract, first three sentences and citation metadata
  accessed_at: '2026-12-26T20:45:12Z'
  support: supports
  summary: Umar and van Griensven describe loose vegetative hyphae around the first
    organized cord tissue. They identify the white button mushroom Agaricus bisporus.
  snapshot_sha256: 15123c9cab393eae3223f77a18ccea919d7e26e70f823985f48f9fac437c1f6f
- evidence_id: binding
  kind: primary_source
  reference: DOI:10.1017/s0953756297005893
  locator: Publisher abstract, sentence four. Graph edge 0, evidence 0.
  accessed_at: '2026-12-26T20:45:12Z'
  support: supports
  summary: The authors attribute the cohesion of the hyphae to the semifluid extracellular
    material. This is the physical action represented by early_cord_matrix_cohesion.
  snapshot_sha256: 15123c9cab393eae3223f77a18ccea919d7e26e70f823985f48f9fac437c1f6f
- evidence_id: formation
  kind: primary_source
  reference: DOI:10.1017/s0953756297005893
  locator: Publisher abstract, sentences five through seven. Graph edge 0, evidence
    1.
  accessed_at: '2026-12-26T20:45:12Z'
  support: supports
  summary: The authors explicitly attribute the formation of minute cord tissues to
    initial matrix production and distinguish later production by differentiated cells.
    This places the matrix during formation. They do not demonstrate that loss of
    oxalate crystals causes bundling.
  snapshot_sha256: 15123c9cab393eae3223f77a18ccea919d7e26e70f823985f48f9fac437c1f6f
- evidence_id: network
  kind: primary_source
  reference: DOI:10.1016/j.funbio.2026.101799
  locator: PubMed 42481120, abstract on directional extension and cord area
  accessed_at: '2026-12-26T20:45:12Z'
  support: context_only
  summary: Van Iersel and colleagues report cords arising in the pre-existing network
    and in newly colonized regions. They separately describe widening. Attributing
    the matrix observation to the region behind the front is an inference across studies
    in the same species.
  snapshot_sha256: 742a59f1f5c60ff9eb96a8260b4550672b21b395f4b858af2399ca9104bacdba
- evidence_id: branch
  kind: authority
  reference: DOI:10.5943/mycosphere/9/5/3
  locator: Yafetto, review, printed p. 986
  accessed_at: '2026-12-26T20:45:12Z'
  support: context_only
  summary: The branch adhesion model is relevant to the problem of first contact.
    It supplies no direct demonstration of the adhesive in Agaricus.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: aerial
  kind: primary_source
  reference: DOI:10.1099/00221287-144-8-2345
  locator: PubMed 9720057, abstract, localization and functional comparison
  accessed_at: '2026-12-26T20:45:12Z'
  support: context_only
  summary: The authors isolated ABH3 from strands of Agaricus. Aerial emergence in
    Schizophyllum commune does not establish a role in binding neighboring mushroom
    hyphae.
  snapshot_sha256: 7075cba94e89d784d17b528e766be3e7028d20873449acc96a57a9546729e18f
- evidence_id: wood
  kind: primary_source
  reference: DOI:10.1099/00221287-132-1-203
  locator: Dowson et al., abstract on p. 203
  accessed_at: '2026-12-26T20:45:12Z'
  support: supports
  summary: The original example Phanerochaete velutina formed networks of cords. This
    is independent evidence for the trait. No part of the physical edge is attributed
    to this fungus.
  snapshot_sha256: 3b3fb0b1368d4422c2c02e36bc6ce730b9f1d1cbad6920161ee61c6e50b928b7
- evidence_id: loss
  kind: primary_source
  reference: DOI:10.1016/j.mycres.2006.05.013
  locator: Wood et al., indexed abstract, PMID 16891104
  accessed_at: '2026-12-26T20:45:12Z'
  support: context_only
  summary: The regression of thin cords complicates interpretation of late counts.
  snapshot_sha256: e96becb287503c334e8c237f4df3290f5d43edb49d745072ea7af398bb890acc
- evidence_id: taxa
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:5341 and NCBITaxon:194680
  accessed_at: '2026-12-26T20:45:12Z'
  support: supports
  summary: Agaricus bisporus and Phanerochaete velutina both resolve at species rank
    in separate orders. The first example in the YAML remains the woodland species.
    The added species carries the DOI supporting the physical edge.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: archive
  kind: search
  reference: Locally available source text and library catalog
  locator: Cord terminology, taxon names and publication identifiers
  accessed_at: '2026-12-26T20:45:12Z'
  support: context_only
  summary: Other hits included aggregation in fungal mantles, hyphal bundles and a
    general reference to cord-forming fungi. These were screened for relevance and
    supply no additional edge evidence.
  snapshot_sha256: 5bd9e714b9ead09b0636d50cffda4fcfcfae6dd7e015c845367e82e897a920fc
  search_scope: Screened 4,966 worktree extractions including ignored files and 1,486
    additional library objects for mycelial cords, strands, hyphal bundles, related
    terminology, taxa and article identifiers. No fresh acquisition or OCR. Coverage
    excludes uncached objects and unsupported formats.
assessments:
- assessment_id: identity
  area: identity
  topic: What distinguishes a cord?
  outcome: supported
  summary: Aggregation behind a diffuse margin distinguishes this class from growth
    of a common tip. The definition, identifier and hierarchy remain unchanged. No
    equivalence between hyphal fusion and cord assembly is assumed.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - record
  - margin
  - branch
- assessment_id: grounding
  area: grounding
  topic: Which organism supports the driver?
  outcome: supported
  summary: The species in the histology abstract resolves to NCBITaxon:5341. The first
    edge cites that same source. The other taxon has its own observation of a network
    of cords.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - taxa
  - tissue
  - wood
- assessment_id: driver
  area: graph
  topic: Does the matrix explain new cord tissue?
  outcome: supported
  summary: In fungal_mycelial_cord_formation_matrix, the process early_cord_matrix_cohesion
    causes the trait outcome fungal_mycelial_cord_formation_trait. The two excerpts
    jointly identify the binding action and its role in forming minute cords. The
    direct physical interaction supports biolink:causes. No molecular function, protein
    or initiating signal is asserted.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - record
  - binding
  - formation
- assessment_id: location
  area: scope
  topic: Where do hyphae first touch?
  outcome: unknown
  summary: An advancing colony can develop cords within its existing network. The
    abstracts do not place individual matrix deposits relative to a growing tip. That
    spatial inference is explicit in the scope notes.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - prior
  - margin
  - network
  - tissue
- assessment_id: measurement
  area: evidence
  topic: Does a larger cord area measure new bundles?
  outcome: supported
  summary: An existing cord can widen and a thin cord can disappear. Surface area
    integrates more than the birth of cords. No formation rate follows from total
    area.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - network
  - loss
- assessment_id: protein
  area: evidence
  topic: Is ABH3 established as the adhesive?
  outcome: unknown
  summary: The evidence for aerial emergence concerns another organism and a different
    developmental event. Neither that comparison nor the review of leading hyphae
    resolves the identity of the adhesive.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - aerial
  - branch
  - archive
findings: []
actions: []
links:
- research/fungal_mycelial_cord_formation-cohesion-sources-2026-12-26.json
- research/fungal_mycelial_cord_formation-cohesion-research-2026-12-26.md
- history/records/fungal_mycelial_cord_formation/2026-12-26T203938Z-codex-04e04f.yaml
- reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.yaml
- research/fungal_mycelial_cord_formation-assembly-sources-2026-12-26.json
- reviews/structured/20261226T135114Z-fungal-cord-assembly/review.yaml
limitations:
- The account of the initial matrix is from the publisher abstract. The full histology
  and figures were unavailable for this review.
- The matrix study describes early cord tissue. The separate imaging study places
  some cord formation in the established network. Applying the tissue observation
  to that spatial setting is an inference. Neither abstract locates the first contact
  or identifies a common strain.
- The physical explanation concerns cohesion. It leaves the initiation of contact,
  the composition of the adhesive and the role of any particular protein open.
- An increase in the area occupied by cords can result from widening. It need not
  measure the number of new cords.
tags:
- microbiology
- fungi
- physical-mechanism
- mycelial-cords
```
