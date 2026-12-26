# Can free-living freshwater bacteria require an external nutrient?

- Review: 20261226T141303Z-free-living-host-scope
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T14:04:42Z
- Finished UTC: 2026-12-26T14:13:03Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two free-living freshwater isolates required external heme. The revised graph drops the universal requirement for metabolic independence. It describes habitat and life stages separately from an experimental effect of trehalose. One of the 27 evidence occurrences still needs verification.

## Scope And Provenance

Review host independence, habitat associations and the evidence for the retained stress response.

Selection: The existing graph treated complete metabolic capacity as a requirement. The archived freshwater study directly tests that assumption.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f3df25d2d193408424dfa0651ae46a6fbdb8b46e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000048 | data/traits/ecology/free_living.yaml | maintained | free-living |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000048 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000048 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000048 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000048 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000048 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000048 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000048 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000048 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000048 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000048 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000048 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000048 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000048 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000048 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000048 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000048 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000048 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000048 | The structural canonical example audit passed with live resolution disabled. The two taxon identifiers were also compared with a local NCBI response. |
| discussion and provenance tests | passed | True | traitmech:000048 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000048 | Of 27 evidence occurrences, 26 matched local sources. An earlier excerpt had no independent source check. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000048 | Compared the indexed abstracts, two journal articles and a taxonomic response with the claims in the record. Checked that the earlier graph required metabolic independence and that a published counterexample meets the ecological definition. |
| product comparison | passed | True | traitmech:000048 | Checked the rendered graph, examples and evidence, graph coverage, changes in grounding counts and the priority change for this record. Confirmed that the resolved discussion and earlier trehalose edge were preserved. |
| qc | passed | True | traitmech:000048 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000048 | The 97 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does life outside a host require complete metabolic independence?

identity: supported. Targets: traitmech:000048.

The acI study classifies the freshwater bacteria as free-living and reports an external heme requirement in two isolates. This counterexample rules out the former universal requirement.

### Do the examples preserve the scope of the original names?

nomenclature: supported. Targets: traitmech:000048.

The archived taxonomy maps the earlier Caulobacter name to C. vibrioides. The Pseudomonas example reports species usage in the cited work and leaves the current assignment of a particular strain open.

### What do the habitat associations support?

graph: supported. Targets: traitmech:000048.

Measurements of relative abundance in soil and water describe distribution. Rhizobia can live outside a host during part of their life cycle. The graph retains the ecological classification and separates these associations from experimental effects.

### Which statements about osmotic stress were checked against primary evidence?

evidence: concern. Targets: traitmech:000048.

A genomic comparison suggests possible stress responses. The Ledermann study gives experimental evidence under specific conditions. The older passage attached to the same edge remains unchecked.

## Findings

### retained-excerpt: One citation on the trehalose edge still needs verification

minor / open / confirmed; issue key: free-living-trehalose-retained-excerpt.

The two references on this edge were inherited unchanged. The passage from DOI 10.1128/AEM.02483-09 has not been checked against the original text in this review. The separate Ledermann passage supports a limited experimental claim.

## Recommended Actions And Acceptance Checks

### check-excerpt

Check the inherited passage against the cited article and review its scope on the existing edge.

- Compare the quotation and its attribution with the original passage in DOI 10.1128/AEM.02483-09. Correct or remove any unsupported text.
- Keep the experimental effect limited to the organisms and conditions supported by the source. Preserve the distinction between nutrient dependence and dependence on a host.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| biogeog | doi:10.1038/nrmicro1341; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16415926&amp;retmode=xml — Indexed review abstract on the distribution of microorganisms. | supports | The review uses the free-living classification in discussing geographical variation. |
| cbgenome | doi:10.1073/pnas.061029298; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=11259647&amp;retmode=xml — Indexed abstract, opening sentences. | supports | The organism named Caulobacter crescentus in the article grows in a dilute aquatic environment. |
| terrestrial | doi:10.1038/s41396-018-0257-z; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=30108303&amp;retmode=xml — Indexed abstract, environmental comparison. | supports | Many abundant species occurred in both soil and water. Their relative abundance varied between these settings. |
| envnames | source:ncbi:taxonomy-free-living-environmental-examples-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=155892,303&amp;retmode=xml — Archived NCBI Taxonomy records 155892 and 303, names and ranks. | supports | The first entry includes Caulobacter crescentus among the names for Caulobacter vibrioides. The second identifies Pseudomonas putida at species rank. |
| soilmicrobe | doi:10.1111/j.1462-2920.2004.00734.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=15560824&amp;retmode=xml — Indexed abstract on the ecological range of Pseudomonas putida. | supports | The authors discuss life in soil and association with plants. The example follows the species name in the paper. |
| saprophytes | doi:10.1038/nrmicro.2017.171; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29379215&amp;retmode=xml — Indexed review abstract, first paragraph. | supports | Rhizobia live in soil as well as in symbiosis with legumes. |
| rhizosoil | doi:10.1098/rsos.181124; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=30662731&amp;retmode=xml — Indexed abstract, distinction between nodules and the free-living stage. | supports | The authors consider fitness outside a host as a separate part of the life cycle. |
| exceptions | doi:10.1073/pnas.2102750118; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=34785591&amp;retmode=xml — Indexed abstract, acI classification and growth comparison. | supports | The authors identify acI as a free-living freshwater lineage and describe two isolates that required external heme. This directly contradicts the previous graph requirement for complete metabolic capacity. |
| niches | doi:10.1371/journal.pone.0287947; https://pmc-oa-opendata.s3.amazonaws.com/PMC10732464.1/PMC10732464.1.xml — Published article body, comparative genomic analysis of six type strains. | supports | The authors report gene clusters and discuss possible stress responses. The comparison supports genomic potential and an ecological interpretation. It does not test every predicted function. |
| ledermann2021xml | doi:10.1128/mBio.00390-21; https://pmc-oa-opendata.s3.amazonaws.com/PMC8092242.1/PMC8092242.1.xml — Published article, results on osmotic stress and the free-living comparison. | supports | The experimental comparison supports a role for trehalose under the reported conditions. It cannot establish a requirement for all organisms living outside hosts. |
| retained | data/traits/ecology/free_living.yaml; causal_graphs[0].edges[13].evidence[1] | context_only | The retained edge also cites DOI 10.1128/AEM.02483-09. Its presence in the record establishes the attribution only. The article passage was not independently verified. |

## Limits And Additional Notes

- Seven references were checked in their indexed abstracts. Two article texts and one archived taxonomy response were checked separately. The review makes no new strain assignment.
- One pre-existing excerpt on the retained trehalose edge, DOI 10.1128/AEM.02483-09, was preserved without fresh verification. The other excerpt on the edge was checked in the original article. The historical discussion remains unchanged.
- The ten local catalog queries returned no matching records. The earlier publication receipts were pending. No new retrieval, registration or external check was attempted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T141303Z-free-living-host-scope
kind: record
repository: CultureBotAI/TraitMech
title: Can free-living freshwater bacteria require an external nutrient?
started_at: '2026-12-26T14:04:42Z'
finished_at: '2026-12-26T14:13:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the earlier graph with archived primary
    evidence, checked the two names against archived taxonomy and distinguished direct
    observations from genome annotations.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two free-living freshwater isolates required external heme. The revised graph
  drops the universal requirement for metabolic independence. It describes habitat
  and life stages separately from an experimental effect of trehalose. One of the
  27 evidence occurrences still needs verification.
scope:
  description: Review host independence, habitat associations and the evidence for
    the retained stress response.
  selection: The existing graph treated complete metabolic capacity as a requirement.
    The archived freshwater study directly tests that assumption.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000048
  exclusions:
  - target: Strain reclassification
    reason: The archived taxonomic response covers the two species examples. The current
      designation of individual strains was outside this review.
source:
  git_revision: f3df25d2d193408424dfa0651ae46a6fbdb8b46e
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
    sha256: bbe4dbe41655934d6db1904052469b99cbeb2ba49446153882d006d6e0d03630
    role: context
  - path: app/dashboard/priority.json
    sha256: f0976e8bb3b5885fb3b575048060885d346a4e790f3de94c6a673d3e8a0f2ab1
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
    sha256: 8df678fe74d67400b4a07430597ddd32784d554eb69819b63b73901afdf1e6fb
    role: context
  - path: data/traits/ecology/free_living.yaml
    sha256: c6898cc285b9e3c241f100d6c1aa1cbd6f5bb3edcb65a571c6dfb5359ff068fc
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
  - path: history/records/free_living/2026-08-31T204506Z-claude-code-ca81b1.yaml
    sha256: 0c2d8296d829bf97b806e44163c6138eac07431dbedc34e99a70bcbb191c7fe4
    role: context
  - path: history/records/free_living/2026-12-26T140717Z-codex-3cdddc.yaml
    sha256: e771f993be6d7edb573a7dca04942c147c6f66bf1fb4d1ae27d38845b9d3b232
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
    sha256: 4529c793838dfeeeb7e456b0377021648804aba5b0bcd0d851d7fb8c70aa15c2
    role: context
  - path: pages/category/ecology.html
    sha256: 67d74bc96d1b22ddc2ba47b5e2d39732ef120cb89ad4ae8663a7eac0a27d533f
    role: context
  - path: pages/category/environment.html
    sha256: 33eeeea91d188127f16560a0fad3dc06edca5ab2b3f81ccfb9883aa278429c77
    role: context
  - path: pages/category/genomics.html
    sha256: 41993b82eaae7700075d0c52c0ee0110720253fd447e5615acf94b18a192fa72
    role: context
  - path: pages/category/metabolism.html
    sha256: 95fc0ab0ac1a2debcdb68fde08f27fb06df49aad5238012d122a85f1e01a36d5
    role: context
  - path: pages/category/morphology.html
    sha256: f49f3ef4aeb6ab608ea6e1f04cb80d07fb41e421633fbf27f8ad7256b1c1993b
    role: context
  - path: pages/category/observation.html
    sha256: 73605fd9fba44e36ea1592cd9d02c2ba9dc0a9a48d3f32b6aa810ec56a0c5a43
    role: context
  - path: pages/category/other.html
    sha256: 9f206fabf6f8a6461e6c7b3dd380d46d8f0caab9e2fe8099074b5c079dd5f760
    role: context
  - path: pages/category/physiology.html
    sha256: 369038981338e83485d9e00175343aaeb8987995a07a931d63a74ad0e4ab2bd7
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 5c1b3f13e11286c48ed33a7952f58ea1a37bf37b67bb96d2f553204122fcc2ad
    role: context
  - path: pages/category/upper.html
    sha256: 93076b96ae972fc9bd2b45a9f9e327461d9e1c5df622e203156b6073c73ac603
    role: context
  - path: pages/data/traits.json
    sha256: 098407264ad6146d2ac4507e05128406df694116847b084a808a20e410b6c4be
    role: context
  - path: pages/graph.html
    sha256: 58536f5b08b0426694a242bae016f185c29025e98bc7542d81df4675cb027ac4
    role: context
  - path: pages/index.html
    sha256: da18ddfcc0b8c971bd5a6441568f39d85a1b3f30e91f2878d1b12cddab668e34
    role: context
  - path: pages/map.html
    sha256: 0c31afd4d0fe246da891a6d056990ec74a274ec1ac5991e4623ccdaad2a275e0
    role: context
  - path: pages/sequence-map.html
    sha256: dad583376a6c1bf3d87b18744783c9cc17425eb8c67a62d2031a5ba7f9f374fc
    role: context
  - path: pages/traits/ecology/free_living.html
    sha256: 508bd8f90006d199cc70e06b3c1b0b978d899fb03fdabe27d40ad1c1331cca66
    role: context
  - path: pages/umap.html
    sha256: 36417294da34c4a7cb39da87aa2eac4ccc08f5ec5f66f360b061662e6b7d82e8
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 34a7ac8f2aec4593a7139875419b3bdae4680ea17f384d1df0b1b2ee1a70cd36
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 724910be32858114b4edcededee79c28e538e293e6943945c4d7cc1ff839f960
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: df25ad5313261ff337962fbc2df64d91fccb20d3099ae91eb6d2008ee421de1f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: fc488756f5934686082852c6b96443bf9ecfab114b3e625b41db7344a09c7895
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/free_living-habitat-research-2026-12-26.md
    sha256: ee96a881a75a728a7007f8761a92202902b12510ea813c8bb5c1526621b3b6e4
    role: context
  - path: research/free_living-habitat-sources-2026-12-26.json
    sha256: 707ee4cc198b8d59789b97ecdb8359ee3470190d3c2594072c23aef846ae68aa
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/connect_free_living_trehalose_osmotic.py
    sha256: 7b39fbf6fdae76a319dd88115888ac66137c1cbc5e798d1aaaaa35692df26252
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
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
  path: data/traits/ecology/free_living.yaml
  target_id: traitmech:000048
  label: free-living
  ownership_note: Distinguish the host-independent phase of a microbe from an association
    with a plant at a different stage. Check the environmental evidence at strain
    and species level and preserve the resolved discussion.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000048
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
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
  - traitmech:000048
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
  - traitmech:000048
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
  - traitmech:000048
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000048
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000048
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000048
  command: just validate-strict data/traits/ecology/free_living.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The two taxon identifiers were also compared with a local NCBI response.
  target_ids:
  - traitmech:000048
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
  - traitmech:000048
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Of 27 evidence occurrences, 26 matched local sources. An earlier excerpt
    had no independent source check. The guarded round trip, graph, predicate, example,
    snippet and discussion checks passed.
  target_ids:
  - traitmech:000048
  command: .venv/bin/python .temp/causal-20261210/free-living-scope-m5-v1677/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the indexed abstracts, two journal articles and a taxonomic response
    with the claims in the record. Checked that the earlier graph required metabolic
    independence and that a published counterexample meets the ecological definition.
  target_ids:
  - traitmech:000048
  command: .venv/bin/python .temp/causal-20261210/free-living-scope-m5-v1677/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered graph, examples and evidence, graph coverage, changes
    in grounding counts and the priority change for this record. Confirmed that the
    resolved discussion and earlier trehalose edge were preserved.
  target_ids:
  - traitmech:000048
  command: .venv/bin/python .temp/causal-20261210/free-living-scope-m5-v1677/verify_products.py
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
  - traitmech:000048
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 97 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000048
  command: .venv/bin/python .temp/causal-20261210/free-living-scope-m5-v1677/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: biogeog
  kind: prior_review
  reference: doi:10.1038/nrmicro1341
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16415926&retmode=xml
    — Indexed review abstract on the distribution of microorganisms.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The review uses the free-living classification in discussing geographical
    variation.
  snapshot_sha256: 68f671400b3ceac0386e395285277e3770a6069ac934970876bd03f24718110a
- evidence_id: cbgenome
  kind: primary_source
  reference: doi:10.1073/pnas.061029298
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11259647&retmode=xml
    — Indexed abstract, opening sentences.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The organism named Caulobacter crescentus in the article grows in a dilute
    aquatic environment.
  snapshot_sha256: 00f47244228dde84048aef2969a71d4454cbffd418f7cc6541ab172d1bd8d283
- evidence_id: terrestrial
  kind: primary_source
  reference: doi:10.1038/s41396-018-0257-z
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30108303&retmode=xml
    — Indexed abstract, environmental comparison.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: Many abundant species occurred in both soil and water. Their relative abundance
    varied between these settings.
  snapshot_sha256: 061a95cca7d0824be642cda83e6868c9e8c95e1952f517395a07e0eaf805a871
- evidence_id: envnames
  kind: database
  reference: source:ncbi:taxonomy-free-living-environmental-examples-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=155892,303&retmode=xml
    — Archived NCBI Taxonomy records 155892 and 303, names and ranks.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The first entry includes Caulobacter crescentus among the names for Caulobacter
    vibrioides. The second identifies Pseudomonas putida at species rank.
  snapshot_sha256: e405f790c4afc9fd664ddc5013e2f0f7c50ab8f2b47ed48ecb8fd094b6722713
- evidence_id: soilmicrobe
  kind: primary_source
  reference: doi:10.1111/j.1462-2920.2004.00734.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15560824&retmode=xml
    — Indexed abstract on the ecological range of Pseudomonas putida.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The authors discuss life in soil and association with plants. The example
    follows the species name in the paper.
  snapshot_sha256: a0350c22ca41095a6493ff1e2264edd7208fea23d637e263d2a43026faf39576
- evidence_id: saprophytes
  kind: prior_review
  reference: doi:10.1038/nrmicro.2017.171
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29379215&retmode=xml
    — Indexed review abstract, first paragraph.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: Rhizobia live in soil as well as in symbiosis with legumes.
  snapshot_sha256: eace0ff0eb26f8238e15f69bed1aa3270fff261486489b230e1751e6ca4930c4
- evidence_id: rhizosoil
  kind: primary_source
  reference: doi:10.1098/rsos.181124
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30662731&retmode=xml
    — Indexed abstract, distinction between nodules and the free-living stage.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The authors consider fitness outside a host as a separate part of the life
    cycle.
  snapshot_sha256: 9e0b9ecf0ef7c101c19751a1e082fa08ff7d530508a044272ba015956cbc6b2f
- evidence_id: exceptions
  kind: primary_source
  reference: doi:10.1073/pnas.2102750118
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34785591&retmode=xml
    — Indexed abstract, acI classification and growth comparison.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The authors identify acI as a free-living freshwater lineage and describe
    two isolates that required external heme. This directly contradicts the previous
    graph requirement for complete metabolic capacity.
  snapshot_sha256: f4139cac0b59f84c19c3850392289de497da8fef8b6552f5d8b33fb675b8a43a
- evidence_id: niches
  kind: primary_source
  reference: doi:10.1371/journal.pone.0287947
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10732464.1/PMC10732464.1.xml
    — Published article body, comparative genomic analysis of six type strains.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The authors report gene clusters and discuss possible stress responses.
    The comparison supports genomic potential and an ecological interpretation. It
    does not test every predicted function.
  snapshot_sha256: da95c030eac759a87d2877c204556401717e57cee3b056400b0cfe6f0b961533
- evidence_id: ledermann2021xml
  kind: primary_source
  reference: doi:10.1128/mBio.00390-21
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8092242.1/PMC8092242.1.xml
    — Published article, results on osmotic stress and the free-living comparison.
  accessed_at: '2026-12-26T14:04:42Z'
  support: supports
  summary: The experimental comparison supports a role for trehalose under the reported
    conditions. It cannot establish a requirement for all organisms living outside
    hosts.
  snapshot_sha256: aee2f8c4b7cfe0078e486489d31f83620de096561bb21c4821f4d96295d0a653
- evidence_id: retained
  kind: record_content
  reference: data/traits/ecology/free_living.yaml
  locator: causal_graphs[0].edges[13].evidence[1]
  accessed_at: '2026-12-26T14:13:03Z'
  support: context_only
  summary: The retained edge also cites DOI 10.1128/AEM.02483-09. Its presence in
    the record establishes the attribution only. The article passage was not independently
    verified.
  snapshot_sha256: c6898cc285b9e3c241f100d6c1aa1cbd6f5bb3edcb65a571c6dfb5359ff068fc
assessments:
- assessment_id: meaning
  area: identity
  topic: Does life outside a host require complete metabolic independence?
  outcome: supported
  summary: The acI study classifies the freshwater bacteria as free-living and reports
    an external heme requirement in two isolates. This counterexample rules out the
    former universal requirement.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - exceptions
  - biogeog
- assessment_id: examples
  area: nomenclature
  topic: Do the examples preserve the scope of the original names?
  outcome: supported
  summary: The archived taxonomy maps the earlier Caulobacter name to C. vibrioides.
    The Pseudomonas example reports species usage in the cited work and leaves the
    current assignment of a particular strain open.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - cbgenome
  - envnames
  - soilmicrobe
- assessment_id: role
  area: graph
  topic: What do the habitat associations support?
  outcome: supported
  summary: Measurements of relative abundance in soil and water describe distribution.
    Rhizobia can live outside a host during part of their life cycle. The graph retains
    the ecological classification and separates these associations from experimental
    effects.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - terrestrial
  - saprophytes
  - rhizosoil
- assessment_id: support
  area: evidence
  topic: Which statements about osmotic stress were checked against primary evidence?
  outcome: concern
  summary: A genomic comparison suggests possible stress responses. The Ledermann
    study gives experimental evidence under specific conditions. The older passage
    attached to the same edge remains unchecked.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - niches
  - ledermann2021xml
  - retained
findings:
- finding_id: retained-excerpt
  issue_key: free-living-trehalose-retained-excerpt
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: One citation on the trehalose edge still needs verification
  description: The two references on this edge were inherited unchanged. The passage
    from DOI 10.1128/AEM.02483-09 has not been checked against the original text in
    this review. The separate Ledermann passage supports a limited experimental claim.
  target_ids:
  - traitmech:000048
  field_paths:
  - causal_graphs#free_living_environmental_habitat
  evidence_ids:
  - retained
  - ledermann2021xml
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/ecology/free_living.yaml
    role: authoritative trait record
actions:
- action_id: check-excerpt
  description: Check the inherited passage against the cited article and review its
    scope on the existing edge.
  finding_ids:
  - retained-excerpt
  target_ids:
  - traitmech:000048
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/ecology/free_living.yaml
    role: authoritative trait record
  acceptance_checks:
  - Compare the quotation and its attribution with the original passage in DOI 10.1128/AEM.02483-09.
    Correct or remove any unsupported text.
  - Keep the experimental effect limited to the organisms and conditions supported
    by the source. Preserve the distinction between nutrient dependence and dependence
    on a host.
links:
- research/free_living-habitat-sources-2026-12-26.json
- research/free_living-habitat-research-2026-12-26.md
- history/records/free_living/2026-12-26T140717Z-codex-3cdddc.yaml
limitations:
- Seven references were checked in their indexed abstracts. Two article texts and
  one archived taxonomy response were checked separately. The review makes no new
  strain assignment.
- One pre-existing excerpt on the retained trehalose edge, DOI 10.1128/AEM.02483-09,
  was preserved without fresh verification. The other excerpt on the edge was checked
  in the original article. The historical discussion remains unchanged.
- The ten local catalog queries returned no matching records. The earlier publication
  receipts were pending. No new retrieval, registration or external check was attempted.
tags:
- microbiology
- ecology
- free-living
```
