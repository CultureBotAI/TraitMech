# What do the figures tell us about the cells in an adhesive column?

- Review: 20261227T195742Z-adhesive-column-counts
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T19:46:12Z
- Finished UTC: 2026-12-27T19:57:42Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The papers distinguish whole columns from knobs by the arrangement of their cells. The counts refer to whole structures and the thickness measurements refer to surface material. The origin of the row and the scope of a possible single-cell exception remain open.

## Scope And Provenance

Check what each figure measures and whether the observation applies to the formation of an adhesive column in the named fungus.

Selection: The previous review left open how to interpret the cell count and whether the available figures explain how a column forms.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 23f247b4e2b2f9cef808d6b43927b9f704febe7f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000681 | data/traits/morphology/fungal_adhesive_column_trap_formation.yaml | maintained | fungal adhesive-column trap formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000681 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000681 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000681 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000681 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000681 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000681 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000681 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000681 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000681 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000681 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000681 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000681 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000681 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000681 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000681 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000681 | Two discussions now distinguish counts of whole structures from counts of their cells and clarify which species each figure shows. All 1,074 other discussions are unchanged. |
| validate history | passed | True | traitmech:000681 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000681 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000681 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000681 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000681 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000681 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000681 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000681 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000681 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000681 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000681 | The trial passed. The validator rejected a missing source reference and an invalid support value. |
| source check | passed | True | traitmech:000681 | All five excerpts match. The 2012 image marks columns with arrows. The graph in the same paper has no separate curve for columns. |
| rendered | passed | True | traitmech:000681 | Both updated discussions and all five excerpts appear on the trait page. The example and the other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000681 | All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000681 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000681 | All 110 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000681 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000681 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows were identical. The adhesive column record still lacks a causal graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which counts apply to one column?

evidence: supported. Targets: traitmech:000681.

The curves count traps and adhering nematodes. The arrows and the plural in the other caption identify whole columns. None gives the number of cells in a column.

### Does the 2016 graph identify the column example?

consistency: supported. Targets: traitmech:000681.

The figure caption identifies another species. The mention of a D. cionopaga strain elsewhere in the article cannot change that attribution.

### Can the word branch identify a column?

consistency: supported. Targets: traitmech:000681.

Two studies use different names for structures in M. haptotylum. The taxonomy confirms a shared species name but supplies no strain match or evidence of a row of cells. The column example belongs to a different species.

### Does thickness resolve the difference between the forms?

evidence: supported. Targets: traitmech:000681.

The text and caption agree within the reported range for columns. The network ranges share only one endpoint. The measurements describe the surface and give no count of internal cross-walls.

### When does a solitary cell count as a column?

evidence: concern. Targets: traitmech:000681.

The main text distinguishes a row of cells from a terminal bulb on a stalk. A count of one without the shape and position of the cell leaves the reported exception unresolved. Retain the definition pending clarification.

### Do the figures explain the origin of the row?

graph: unknown. Targets: traitmech:000681.

The image shows the final shape. The graph combines different structures. Neither establishes a sequence of divisions or its cause in the identified column example.

## Findings

### column-development-gap: A column-specific molecular development path remains unresolved

major / open / confirmed; issue key: adhesive-column-protein-development-gap.

The mixed counts and the still image of D. cionopaga leave the origin of a column unresolved. A graph labelled with another species and a comparison of surface thickness cannot supply that missing evidence.

## Recommended Actions And Acceptance Checks

### resolve-column-development

Resolve the open finding on column development using published evidence for the named fungus. Keep the earlier review linked for its full criteria.

- Confirm which observation belongs to which species and isolate. Retain the earlier requirements for a supported causal account and a verified example for any molecular claim.
- Check the primary figures and applicable supplements. Separate evidence of formation from observations of the final structure. Leave any unsupported step open.
- Validate any change through the guarded writer, preserve both histories, regenerate affected products and repeat the scientific review.
- Verify the species and the shape shown in each figure. Distinguish counts of columns from counts of their component cells. Resolve the position and surface of any reported solitary cell before changing the definition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_adhesive_column_trap_formation.yaml; Definition and the two open discussions | supports | The record describes a row of cells with an adhesive surface. The existing example is Dactylellina cionopaga AS 3.6776. The new passages clarify the identity of the structures the studies counted. |
| curves | https://www.jstage.jst.go.jp/article/bbb/advpub/0/advpub_120173/_pdf/-char/en; Yu et al., Introduction, Figure 1B and caption | supports | The Introduction refers to knobs in M. haptotylum. The two curves give the mean numbers of traps and adhering nematodes. The caption describes both columns and a two-dimensional network for AS 3.6776. |
| arrows | https://www.jstage.jst.go.jp/article/bbb/advpub/0/advpub_120173/_pdf/-char/en; Yu et al., Figure 5B and caption | supports | The two white arrows identify examples of columns. I could not distinguish the cross-walls well enough to count the cells within either column. |
| species | https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Flam.12557; Su et al., Figure 1 and description of the strains | supports | The graph names Arthrobotrys oligospora. The paper also lists D. cionopaga YMF1.01472, a separate entry. |
| forms | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML; Ji et al., Introduction and Figure 1C–D and G–H | supports | The authors describe a row of cells for columns and a terminal bulb on a stalk for knobs. The caption to G refers to several columns and H shows a single knob. |
| layers | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML; Ji et al., Results and Figure 2C–E | supports | For columns the text gives about 1–2 µm of surface material and the caption gives about 2 µm. For networks the two ranges are 0.2–0.4 µm in the text and about 0.1–0.2 µm in the caption. |
| wording | https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1006017&amp;type=manuscript; Lebrigand et al., Introduction, comparison of fungal structures | supports | The phrase adhesive branches refers to Monacrosporium haptotylum. |
| column-name | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=47266&amp;retmode=xml; NCBI Taxonomy, taxon 47266, rank and names | supports | D. cionopaga is the species associated with the column example. The taxon includes the historical name Monacrosporium cionopagum. |
| knob-name | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=430498&amp;retmode=xml; NCBI Taxonomy, taxon 430498, rank and names | supports | Monacrosporium haptotylum is listed under Dactylellina haptotyla. The two introductory comparisons refer to the same species. |
| stock | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1284197&amp;retmode=xml; NCBI Taxonomy, taxon 1284197, name and lineage | supports | The more specific entry for CBS 200.50 corresponds to the example in the knob record. Neither introductory comparison names this stock. |
| prior | reviews/structured/20261213T235314Z-adhesive-column-molecular-gap/review.yaml; Finding on column development and scope of the definition | context_only | The earlier review records the discrepancy between a row of cells and a description allowing one or more cells. It leaves column development open. |

## Limits And Additional Notes

- The new comparison uses four archived articles and three NCBI Taxonomy entries. The single-cell wording comes from the earlier review of the supplement. I could not recheck that page in this pass.
- I inspected the 2012 plot and fluorescence panel directly. I used the published text and captions for the 2020 comparison. Overlap limits the detail visible in the 2012 panel.
- The local search included ignored files and nested archives. It cannot cover uncached objects, unsupported formats, large skipped members or all text in images.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T195742Z-adhesive-column-counts
kind: record
repository: CultureBotAI/TraitMech
title: What do the figures tell us about the cells in an adhesive column?
started_at: '2026-12-27T19:46:12Z'
finished_at: '2026-12-27T19:57:42Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the species names, the units on the graph
    and the arrows in the micrograph against the original figure captions and taxonomy
    records.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The papers distinguish whole columns from knobs by the arrangement of their
  cells. The counts refer to whole structures and the thickness measurements refer
  to surface material. The origin of the row and the scope of a possible single-cell
  exception remain open.
scope:
  description: Check what each figure measures and whether the observation applies
    to the formation of an adhesive column in the named fungus.
  selection: The previous review left open how to interpret the cell count and whether
    the available figures explain how a column forms.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000681
  exclusions:
  - target: Other fungal structures
    reason: Knobs, rings and networks serve as comparisons only.
source:
  git_revision: 23f247b4e2b2f9cef808d6b43927b9f704febe7f
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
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
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: cb09ad288cec8a552b860d3e6c42410b0b2593617adec3ac8dcb49c09d31e42a
    role: context
  - path: app/discussions/data.js
    sha256: c2c1de7115c24dadfef3c4c28bd0baed235ecde6c6d14a1cb1d37add6fb4065e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: f28008b3218f7c08bb0a50e249d57db3203250666285dc0abd700f8dc8f1264f
    role: context
  - path: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
    sha256: 822dc93a2bb46b8e6332314555b82e07dbf11c3e1a89090dc6eed4f58e394eda
    role: target
  - path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    sha256: d831c127afa8763deab1e0a98c717382db6ecfac61ab98dbc9cdd735091725d5
    role: context
  - path: data/traits/morphology/fungal_adhesive_net_trap_formation.yaml
    sha256: c9e841977179d81cb05871681552547a155ff17210a48f903707f78807001218
    role: context
  - path: data/traits/morphology/fungal_nematode_trap_formation.yaml
    sha256: 78d5d0ef7799ec97128b594d26067c98bfc1779c620dcb06ad7e01b6d7dee48f
    role: context
  - path: data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
    sha256: 9e80618a7b3115656184be653afe5052f29b58e5e56a64cbb349ae26d0af76e1
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/fungal_adhesive_column_trap_formation/2026-10-08T135713Z-claude-code-9de31b.yaml
    sha256: 9daab8e0bf8c7f751b20c04d36c3392d204e65473cde06dfdcb26346151abb2f
    role: context
  - path: history/records/fungal_adhesive_column_trap_formation/2026-10-08T140037Z-codex-066d2a.yaml
    sha256: 4a6c56c510b3fe4ae03ac04e19a2356a08fc8139fdf4e6a966aafee6b5fb7cf4
    role: context
  - path: history/records/fungal_adhesive_column_trap_formation/2026-10-13T133330Z-codex-56172e.yaml
    sha256: 6976c2ced1dbfe2bc205220f9f9459ebf1ea2c7cea7fc320e79858083cc99c7f
    role: context
  - path: history/records/fungal_adhesive_column_trap_formation/2026-12-13T233227Z-codex-236997.yaml
    sha256: 787c16ef2e71b6250fc7f75bfb66b2810566387b26c7e7606fbe4ba31f741395
    role: context
  - path: history/records/fungal_adhesive_column_trap_formation/2026-12-27T195129Z-codex-177156.yaml
    sha256: 0cdd38b42e402353df01c4ebe45ce8e27f286c006cacfac768d14005c11b3702
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: fe6097380f7a1a645f735d23071d35892e104604eb69d01ee021871ade606ca9
    role: context
  - path: pages/category/ecology.html
    sha256: 9ea0cd2a31bc3bef9dcf29559371548b18c6811077e27bfbb3aad3ac3a2cacc4
    role: context
  - path: pages/category/environment.html
    sha256: 54196b5cf17782d192a9b899b0e1dd3c7d37bbaa247ba67c62bf13908385135b
    role: context
  - path: pages/category/genomics.html
    sha256: 8478d5acff899bf9ddac5f5946eda1e640dee364cb461ea3652d3ad274d201d3
    role: context
  - path: pages/category/metabolism.html
    sha256: 2d8a70f98bb37b10b3a5901cb4117ae3505398109187c8de45ae8517a8b15ead
    role: context
  - path: pages/category/morphology.html
    sha256: e6475457f8e2ad463f1434a38ef46472298f52675061656335075b6ceeca8f98
    role: context
  - path: pages/category/observation.html
    sha256: e1848a9e38c88e4657f2bb89a0c5fb0b1e199318e9524d335a600ae5840322ec
    role: context
  - path: pages/category/other.html
    sha256: 3d35bd9a21c880ccc465f82180a45b314fc569a8510e2976bd535ea923d71962
    role: context
  - path: pages/category/physiology.html
    sha256: 9b9d192f06fd491bf91193bc676f842f6e5d63bc34f104192b535cbf01f16e32
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 7848df071c91069f34774c3271ae110cb7c79dda2856a86c5c77d0c5d1078580
    role: context
  - path: pages/category/upper.html
    sha256: e1b9c0fb6984c560b805f20569ce04cb537915596b8004ee500c58b28fc170c5
    role: context
  - path: pages/data/traits.json
    sha256: d8f6b5faef076a9ae281c52bd5de0e292ab07dfae05ff769c36a7ce5205596f0
    role: context
  - path: pages/graph.html
    sha256: d42a9f29698063cfff7aae7335bcf6d6b747464ca1133b6731b75bcfe0ff377f
    role: context
  - path: pages/index.html
    sha256: c884c4ebaaa76290aa8cc1781cb8411086b41a6a81d2efb1c844a2e485bbe6a3
    role: context
  - path: pages/map.html
    sha256: e13916825540ce97a3d954f29b12facbd7b8387df697f33950d9d6822d7cb25a
    role: context
  - path: pages/sequence-map.html
    sha256: 270f0d1e6237eb6f84df30170ce2e06cf64a083f704170b35498ff045c22e1cb
    role: context
  - path: pages/traits/morphology/fungal_adhesive_column_trap_formation.html
    sha256: 81ef70fd168e75dab393f4ccdeeae36bb2b09b688352f2ad1f02c2dc529bc311
    role: context
  - path: pages/umap.html
    sha256: cc2a17a036e2be2d38de2d8c4fc9c436bb99994f62d8dafddba19aeadffddff6
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4f6366799c56b01a54f40a99a7d5b77511a5fcff321d2e7039273dd8538ae5de
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b716a55e57bc9cf5c4106b639be21bcd9f9bdcb6732c79bf1ee070a80ab2d88b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 58a2e89d55841a113fcce60896f148e25cbadce830c0022792f46a539fb87f31
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: e03b641a232209dd86772e09b3d968d599c515c10d3208b3d730e66352b2addf
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/fungal_adhesive_column_trap_formation-causal-research-2026-12-13.md
    sha256: b29e0f91dcbb724a636a98db182ad7d34076531227d6ca8fb30d273826c6d04b
    role: context
  - path: research/fungal_adhesive_column_trap_formation-causal-sources-2026-12-13.json
    sha256: ac2d4366af76ee32a0f1d72654cb80acbfd6557574fe012e26f277dd43c24ba5
    role: context
  - path: research/fungal_adhesive_column_trap_formation-shape-research-2026-12-27.md
    sha256: e0db89dda556ebec7758c7b357e2c835edac42bc69e2b4fa7fec6ae4e0f11b1a
    role: context
  - path: research/fungal_adhesive_column_trap_formation-shape-sources-2026-12-27.json
    sha256: 8e12447b839427feea9fe92432cafbe02c68078571a8782159e324a997bd389d
    role: context
  - path: reviews/structured/20261213T235314Z-adhesive-column-molecular-gap/review.md
    sha256: bce4ed4f4d0f3dff45d3435b604b55d52e3720c7a89b7b40d16cd563cb611641
    role: context
  - path: reviews/structured/20261213T235314Z-adhesive-column-molecular-gap/review.yaml
    sha256: f4f4e8b9aae2ce1f3168c45dbae87a0a75a333f3da3fd5c54b3df63eec2cba49
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_adhesive_column_trait.py
    sha256: c80ea2ef0d9c43c6e6d8c0466cd874c20f9beb2d4afa235fd69b4f6e1e547729
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_adhesive_column_trait.py
    sha256: b0028d943a1e1cbf31bd66364e0e1147ffff1e99435a2fe971ecef3226c186cb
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
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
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
  target_id: traitmech:000681
  path: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
  label: fungal adhesive-column trap formation
  ownership_note: Assess the natural-history evidence for the morphology of individual
    columns, alternative forms in the same material and the boundary with apical knobs.
    Restrict this review to structural observations and identity.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000681
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: Two discussions now distinguish counts of whole structures from counts
    of their cells and clarify which species each figure shows. All 1,074 other discussions
    are unchanged.
  target_ids:
  - traitmech:000681
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000681
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000681
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000681
  command: just validate data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000681
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 407 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000681
  command: uv run --offline pytest -q --tb=short tests/test_add_adhesive_column_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000681
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000681
  command: just validate-strict data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000681
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000681
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference and
    an invalid support value.
  target_ids:
  - traitmech:000681
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All five excerpts match. The 2012 image marks columns with arrows. The
    graph in the same paper has no separate curve for columns.
  target_ids:
  - traitmech:000681
  command: Check the species names, figure legends and the units on the axes against
    the archived originals
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both updated discussions and all five excerpts appear on the trait page.
    The example and the other 1,129 records are unchanged.
  target_ids:
  - traitmech:000681
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 979 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000681
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000681
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 110 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000681
  command: Native review inspection and local Git blob comparison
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
  - traitmech:000681
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority rows were identical. The adhesive column record still lacks a causal
    graph. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000681
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
  locator: Definition and the two open discussions
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: The record describes a row of cells with an adhesive surface. The existing
    example is Dactylellina cionopaga AS 3.6776. The new passages clarify the identity
    of the structures the studies counted.
  snapshot_sha256: 822dc93a2bb46b8e6332314555b82e07dbf11c3e1a89090dc6eed4f58e394eda
- evidence_id: curves
  kind: primary_source
  reference: https://www.jstage.jst.go.jp/article/bbb/advpub/0/advpub_120173/_pdf/-char/en
  locator: Yu et al., Introduction, Figure 1B and caption
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: The Introduction refers to knobs in M. haptotylum. The two curves give
    the mean numbers of traps and adhering nematodes. The caption describes both columns
    and a two-dimensional network for AS 3.6776.
  snapshot_sha256: 25a6de38dc02581d6b9b771d494fac3550fd36bb2d3a15bcb2a7fdc5498911df
- evidence_id: arrows
  kind: primary_source
  reference: https://www.jstage.jst.go.jp/article/bbb/advpub/0/advpub_120173/_pdf/-char/en
  locator: Yu et al., Figure 5B and caption
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: The two white arrows identify examples of columns. I could not distinguish
    the cross-walls well enough to count the cells within either column.
  snapshot_sha256: 25a6de38dc02581d6b9b771d494fac3550fd36bb2d3a15bcb2a7fdc5498911df
- evidence_id: species
  kind: primary_source
  reference: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Flam.12557
  locator: Su et al., Figure 1 and description of the strains
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: The graph names Arthrobotrys oligospora. The paper also lists D. cionopaga
    YMF1.01472, a separate entry.
  snapshot_sha256: 515880bfe9b8c3f78a540c8ce031b869f9926458845ca45474149256a6eb5737
- evidence_id: forms
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML
  locator: Ji et al., Introduction and Figure 1C–D and G–H
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: The authors describe a row of cells for columns and a terminal bulb on
    a stalk for knobs. The caption to G refers to several columns and H shows a single
    knob.
  snapshot_sha256: 9d157e3002877b800895da5de05e24026b27cee29e1e93ee723a9abfe2e02452
- evidence_id: layers
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML
  locator: Ji et al., Results and Figure 2C–E
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: For columns the text gives about 1–2 µm of surface material and the caption
    gives about 2 µm. For networks the two ranges are 0.2–0.4 µm in the text and about
    0.1–0.2 µm in the caption.
  snapshot_sha256: 9d157e3002877b800895da5de05e24026b27cee29e1e93ee723a9abfe2e02452
- evidence_id: wording
  kind: primary_source
  reference: https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1006017&type=manuscript
  locator: Lebrigand et al., Introduction, comparison of fungal structures
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: The phrase adhesive branches refers to Monacrosporium haptotylum.
  snapshot_sha256: a2453a534299da12b0e1929a0ae2706dc4b18a06867d471fe899f622a377ddbb
- evidence_id: column-name
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=47266&retmode=xml
  locator: NCBI Taxonomy, taxon 47266, rank and names
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: D. cionopaga is the species associated with the column example. The taxon
    includes the historical name Monacrosporium cionopagum.
  snapshot_sha256: 6f68b4b63706238ff4a7df40881c7cdc511402b6ef07957dd743162d5e17e1e4
- evidence_id: knob-name
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=430498&retmode=xml
  locator: NCBI Taxonomy, taxon 430498, rank and names
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: Monacrosporium haptotylum is listed under Dactylellina haptotyla. The two
    introductory comparisons refer to the same species.
  snapshot_sha256: be17cb64e9f30f1600f74ee1e11eb8f3e6a55a210b2096498b17488caefb143b
- evidence_id: stock
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1284197&retmode=xml
  locator: NCBI Taxonomy, taxon 1284197, name and lineage
  accessed_at: '2026-12-27T19:57:42Z'
  support: supports
  summary: The more specific entry for CBS 200.50 corresponds to the example in the
    knob record. Neither introductory comparison names this stock.
  snapshot_sha256: dcb8a1ee06083d5825c55610529316f66576f44ba7804c2947d9a7be3d9435c9
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261213T235314Z-adhesive-column-molecular-gap/review.yaml
  locator: Finding on column development and scope of the definition
  accessed_at: '2026-12-27T19:57:42Z'
  support: context_only
  summary: The earlier review records the discrepancy between a row of cells and a
    description allowing one or more cells. It leaves column development open.
  snapshot_sha256: f4f4e8b9aae2ce1f3168c45dbae87a0a75a333f3da3fd5c54b3df63eec2cba49
assessments:
- assessment_id: units
  area: evidence
  topic: Which counts apply to one column?
  outcome: supported
  summary: The curves count traps and adhering nematodes. The arrows and the plural
    in the other caption identify whole columns. None gives the number of cells in
    a column.
  target_ids:
  - traitmech:000681
  evidence_ids:
  - curves
  - arrows
  - forms
- assessment_id: labels
  area: consistency
  topic: Does the 2016 graph identify the column example?
  outcome: supported
  summary: The figure caption identifies another species. The mention of a D. cionopaga
    strain elsewhere in the article cannot change that attribution.
  target_ids:
  - traitmech:000681
  evidence_ids:
  - species
  - column-name
  - record
- assessment_id: branch
  area: consistency
  topic: Can the word branch identify a column?
  outcome: supported
  summary: Two studies use different names for structures in M. haptotylum. The taxonomy
    confirms a shared species name but supplies no strain match or evidence of a row
    of cells. The column example belongs to a different species.
  target_ids:
  - traitmech:000681
  evidence_ids:
  - wording
  - curves
  - knob-name
  - stock
  - column-name
- assessment_id: surface
  area: evidence
  topic: Does thickness resolve the difference between the forms?
  outcome: supported
  summary: The text and caption agree within the reported range for columns. The network
    ranges share only one endpoint. The measurements describe the surface and give
    no count of internal cross-walls.
  target_ids:
  - traitmech:000681
  evidence_ids:
  - layers
  - forms
- assessment_id: one-cell
  area: evidence
  topic: When does a solitary cell count as a column?
  outcome: concern
  summary: The main text distinguishes a row of cells from a terminal bulb on a stalk.
    A count of one without the shape and position of the cell leaves the reported
    exception unresolved. Retain the definition pending clarification.
  target_ids:
  - traitmech:000681
  evidence_ids:
  - prior
  - record
  - forms
  - arrows
- assessment_id: development
  area: graph
  topic: Do the figures explain the origin of the row?
  outcome: unknown
  summary: The image shows the final shape. The graph combines different structures.
    Neither establishes a sequence of divisions or its cause in the identified column
    example.
  target_ids:
  - traitmech:000681
  evidence_ids:
  - record
  - curves
  - arrows
  - species
  - prior
findings:
- finding_id: column-development-gap
  issue_key: adhesive-column-protein-development-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: A column-specific molecular development path remains unresolved
  description: The mixed counts and the still image of D. cionopaga leave the origin
    of a column unresolved. A graph labelled with another species and a comparison
    of surface thickness cannot supply that missing evidence.
  target_ids:
  - traitmech:000681
  field_paths:
  - causal_graphs
  - discussions#adhesive-column-strains-and-mechanism
  evidence_ids:
  - record
  - curves
  - arrows
  - species
  - layers
  - prior
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
    role: authoritative trait record
actions:
- action_id: resolve-column-development
  description: Resolve the open finding on column development using published evidence
    for the named fungus. Keep the earlier review linked for its full criteria.
  finding_ids:
  - column-development-gap
  target_ids:
  - traitmech:000681
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Confirm which observation belongs to which species and isolate. Retain the earlier
    requirements for a supported causal account and a verified example for any molecular
    claim.
  - Check the primary figures and applicable supplements. Separate evidence of formation
    from observations of the final structure. Leave any unsupported step open.
  - Validate any change through the guarded writer, preserve both histories, regenerate
    affected products and repeat the scientific review.
  - Verify the species and the shape shown in each figure. Distinguish counts of columns
    from counts of their component cells. Resolve the position and surface of any
    reported solitary cell before changing the definition.
links:
- research/fungal_adhesive_column_trap_formation-shape-sources-2026-12-27.json
- research/fungal_adhesive_column_trap_formation-shape-research-2026-12-27.md
- history/records/fungal_adhesive_column_trap_formation/2026-12-27T195129Z-codex-177156.yaml
- research/fungal_adhesive_column_trap_formation-causal-sources-2026-12-13.json
- research/fungal_adhesive_column_trap_formation-causal-research-2026-12-13.md
- data/traits/morphology/fungal_nematode_trap_formation.yaml
- data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
- data/traits/morphology/fungal_adhesive_net_trap_formation.yaml
- data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
- reviews/structured/20261213T235314Z-adhesive-column-molecular-gap/review.yaml
limitations:
- The new comparison uses four archived articles and three NCBI Taxonomy entries.
  The single-cell wording comes from the earlier review of the supplement. I could
  not recheck that page in this pass.
- I inspected the 2012 plot and fluorescence panel directly. I used the published
  text and captions for the 2020 comparison. Overlap limits the detail visible in
  the 2012 panel.
- The local search included ignored files and nested archives. It cannot cover uncached
  objects, unsupported formats, large skipped members or all text in images.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- fungi
- morphology
```
