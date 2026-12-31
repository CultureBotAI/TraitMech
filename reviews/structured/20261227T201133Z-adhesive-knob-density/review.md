# Can counts per area tell us how a knob forms at a fungal tip?

- Review: 20261227T201133Z-adhesive-knob-density
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T19:59:55Z
- Finished UTC: 2026-12-27T20:11:33Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The plot counts knobs per square centimetre. The photographs do not follow one identified tip across the observations. The captions distinguish a bulb on a stalk from its surface coat. The species names can be reconciled while the identity of the stocks and the cause of knob formation remain open.

## Scope And Provenance

Check the units and species attribution of the reported measurements and their bearing on knob formation.

Selection: The prior review resolved the source of two stock designations. It left open how to attribute observations of development to an individual tip.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1bbf6849306977e443d84b567f6b1f2bccbe5a0c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000679 | data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml | maintained | fungal adhesive-knob trap formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000679 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000679 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000679 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000679 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000679 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000679 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000679 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000679 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000679 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000679 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000679 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000679 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000679 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000679 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000679 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000679 | The discussion now distinguishes counts per area from observations of individual tips. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000679 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000679 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000679 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000679 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000679 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000679 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000679 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000679 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000679 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000679 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000679 | The trial passed. The validator rejected a missing source reference and an invalid support value. |
| source check | passed | True | traitmech:000679 | All five excerpts match. Figure 4A of Lei et al. gives counts per square centimetre. I verified the JPEG against the archive and checked the printed stock label in the Su paper on three pages. |
| rendered | passed | True | traitmech:000679 | The updated discussion and all five excerpts appear on the trait page. The citation report gained one reference for this record. The example and the other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000679 | The full SQLite file matches its pinned checksum. All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000679 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000679 | All 115 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000679 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000679 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows were identical. The adhesive knob record still lacks a causal graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What does a count per area measure?

evidence: supported. Targets: traitmech:000679.

A count per square centimetre describes the number of visible structures over an area. More hyphae in a field could change the count even with the same fraction of knob-bearing tips. The plot alone does not say whether hyphal coverage changed.

### Do the images follow a developing tip?

evidence: concern. Targets: traitmech:000679.

The figure allows comparison across times. Without a way to identify a tip from one view to the next, the reader cannot tell which knobs are new or which have persisted.

### What do the numbers in the captions describe?

consistency: supported. Targets: traitmech:000679.

The reference to one knob counts a structure. The two lengths describe the maximum reported thickness of the surface layer and a scale bar. Neither gives a bulb diameter or a rate of expansion.

### Which observations can share a species name?

consistency: supported. Targets: traitmech:000679.

Both querci names in the older account map to the same species entry. The species in Figure 1D of Ji et al. differs from the one in the Su stock list. The latter paper labels its graph with a third species. Keep the name mappings separate from the assignment of the plotted observations.

### Do the names establish stock identity?

evidence: concern. Targets: traitmech:000679.

Only the more specific taxonomy entry identifies the existing example. A synonym at species rank cannot establish equivalence between the materials in the two studies. No new stock was assigned.

### Do these observations establish the cause of knob formation?

graph: unknown. Targets: traitmech:000679.

The papers locate the knob on the stalk, describe its surface and count structures in fields. A per-area count cannot identify the developmental path of an individual tip. The earlier finding on attribution also remains open.

## Findings

### strain: The reference proteome and the study material have different strain designations

major / open / confirmed; issue key: adhesive-knob-strain-attribution.

The density plot concerns the material examined by Lei et al. The checked taxonomic records identify CBS 200.50 and its species. They do not resolve the different stock designations. The plot leaves the origin of a knob at an individual tip unresolved.

## Recommended Actions And Acceptance Checks

### keep-sources-distinct

Retain the source strain with each observation and keep the existing morphology citation specific to CBS 200.50.

- Require primary evidence for the role of any proposed protein in its stated source taxon.
- Use a culture identity cross-reference before treating different strain labels as equivalent. A shared species name alone is insufficient.
- Check the species in each caption and distinguish counts per area from observations of an identified hyphal tip. Preserve the distinction between a surface measurement and a change in the shape of the tip.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml; Phenotype, example and open question on knob development | supports | The record distinguishes apical knobs from columns. It names CBS 200.50 as an example and retains an open question on how a knob develops. |
| figures | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13101506/fullTextXML; Lei et al. (2026), Figure 4A caption and Results | supports | The caption identifies what the authors counted. They report the number of knobs per square centimetre. |
| area | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13101506/supplementaryFiles; Lei et al., aem.02446-25.f004.jpg, Figure 4A and C | supports | The vertical axis in A specifies area. Panel C presents fields at the corresponding times, with no labels that follow an individual tip through the images. |
| bulb | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML; Ji et al. (2020), Introduction and Figure 1D caption | supports | The authors describe an adhesive bulb on a stalk. They identify the species in D as Dactylellina entomopaga. |
| single | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML; Ji et al., Figure 1H caption | supports | The authors refer to a single knob. The caption gives no cell count or strain designation. |
| layer | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML; Ji et al., Figure 2E and Results on surface material | supports | The upper value given for the layer on the surface is 20 µm. The caption also gives a 10 µm scale bar. |
| stock-list | https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Flam.12557; Su et al. (2016), pages 1, 3 and 4, stock list and Figure 1 caption | supports | The text names Dactylellina phymatopaga YMF1.01474 as a knob producer. The printed number contains a centred dot. The graph identifies Arthrobotrys oligospora. |
| parent-taxon | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=430498&amp;retmode=xml; NCBI Taxonomy 430498, scientific name and synonyms | supports | Monacrosporium haptotylum is listed under Dactylellina haptotyla. |
| strain | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1284197&amp;retmode=xml; NCBI Taxonomy 1284197, scientific name, parent and other names | supports | The entry for CBS 200.50 links the earlier species name to the current strain name. Its parent is taxon 430498. |
| names | https://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl; NCBI Taxonomy, pinned SQLite release, terms 321852, 315950 and 1796067, labels and related synonyms | supports | Dactylellina entomopaga is a related synonym of Arthrobotrys entomopaga. The two querci names map to Orbilia quercus. Dactylellina phymatopaga has a separate species entry. |
| prior | reviews/structured/20261226T093815Z-adhesive-knob-strain-names/review.yaml; Open finding on the study material | context_only | The earlier review distinguishes the study material from CBS 200.50. Shared membership in a species cannot identify an individual stock. |

## Limits And Additional Notes

- This review concerns morphology, figure attribution and taxonomy. The earlier review covers the distinct stocks. The full molecular evidence was outside this comparison.
- I checked the 2005 names as they appear in the record. I could not reread that article or the 2013 paper. A reference to the latter in a bibliography does not verify the original text.
- For Ji et al. I checked the main text and captions. The original images and supplemental methods were unavailable in this pass. I inspected the published JPEG for Lei et al. and the printed stock numbers for Su et al.
- The local search included ignored files and nested archives. It can miss image-only material, uncached papers, unsupported formats and large archive members. The historical label for the ZIP names a document inside it. I checked the archive and its figure separately.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T201133Z-adhesive-knob-density
kind: record
repository: CultureBotAI/TraitMech
title: Can counts per area tell us how a knob forms at a fungal tip?
started_at: '2026-12-27T19:59:55Z'
finished_at: '2026-12-27T20:11:33Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the published plot and the photographed
    fields, traced the printed stock numbers on three pages and checked the names
    in a dated taxonomy release.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The plot counts knobs per square centimetre. The photographs do not follow
  one identified tip across the observations. The captions distinguish a bulb on a
  stalk from its surface coat. The species names can be reconciled while the identity
  of the stocks and the cause of knob formation remain open.
scope:
  description: Check the units and species attribution of the reported measurements
    and their bearing on knob formation.
  selection: The prior review resolved the source of two stock designations. It left
    open how to attribute observations of development to an individual tip.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000679
  exclusions:
  - target: Other fungal structures
    reason: The comparison of the adjacent entries in the stock list is limited to
      their identity.
source:
  git_revision: 1bbf6849306977e443d84b567f6b1f2bccbe5a0c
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
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: cb09ad288cec8a552b860d3e6c42410b0b2593617adec3ac8dcb49c09d31e42a
    role: context
  - path: app/discussions/data.js
    sha256: 00ad41f753d4f5cadcbc896e9c5958e3cfb18f1d7cd87a90587b60a827be54d0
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
    sha256: 60d935d68ee2a73c153d84fcaa9bc283d0b057a4fff8322b491ae19ba15a10a6
    role: context
  - path: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
    sha256: 822dc93a2bb46b8e6332314555b82e07dbf11c3e1a89090dc6eed4f58e394eda
    role: context
  - path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    sha256: 4ffe994f7c6e4f6c1c8ca27acff09d1ef83694bfff3eb8208260a4394d4bc5f8
    role: target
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
  - path: history/records/fungal_adhesive_knob_trap_formation/2026-10-08T113608Z-codex-0dc81e.yaml
    sha256: 07d113051be7a5d57d95c9ef6daa2e915875293f551a1ad58e44f5f0511b0be9
    role: context
  - path: history/records/fungal_adhesive_knob_trap_formation/2026-10-13T133327Z-codex-ccfd0e.yaml
    sha256: 4c55a00dd5e39eedc4c6f52e386fcec73496d1276e70af0d7186723bde816a6a
    role: context
  - path: history/records/fungal_adhesive_knob_trap_formation/2026-12-27T200533Z-codex-3427ca.yaml
    sha256: b47345a4ca93e9636751875404648d4b0fea467e03f876787c7862a42695f915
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
    sha256: 2c8d4a32ab717764508de7e0fe24b7f76af16a62ebcd5c8c345bc6660a26dc77
    role: context
  - path: pages/category/ecology.html
    sha256: d2edaa2f8e916e2fc8dcd29d4109577ed6f326afb6623ac29d0731e0d635d955
    role: context
  - path: pages/category/environment.html
    sha256: efbc596b58ed4a7a5886cb9fc736344d6d6af051c6e94a2549b44c8f1bd8b219
    role: context
  - path: pages/category/genomics.html
    sha256: 58720f26ff6b8972f116512b3d6c3c46439b6a61847bd3dc97549ded50839dac
    role: context
  - path: pages/category/metabolism.html
    sha256: 2e06964c0a0ceec9d3344b9d20dcd8b7b2370db4cb8ae7ad5bc94fb581dcccea
    role: context
  - path: pages/category/morphology.html
    sha256: d0ca36c6ca5d4a0e884a69d5affbe70ee8f456d8c4cc2564faf0526b7bd5c7be
    role: context
  - path: pages/category/observation.html
    sha256: 9a2802b7404d9dbff53dc6bd06706c02a195130d2089940b495bb45b02d6a54e
    role: context
  - path: pages/category/other.html
    sha256: 8b4b7a4ec0f46db06e77a31bccc065e092280718702a257c8409b672b514529f
    role: context
  - path: pages/category/physiology.html
    sha256: f5f42b496c154f9eb7a827dc377621b8656d7254af83d4eac2cc47e337eca599
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 9205233ad23907e1d9e3251e99f0df49e351165d39b603fab9633db5b760d2b2
    role: context
  - path: pages/category/upper.html
    sha256: b247128fbc23f33527d3c534754241e011b5a63b64cbc4a04219f60e04c8c942
    role: context
  - path: pages/data/traits.json
    sha256: c638613cb23454326ee3d7001eef34448c2eb56408250a415aef0c0cca271d00
    role: context
  - path: pages/graph.html
    sha256: 78cd3ef03741f5a71660a9d851405f6fd959aaa8e23b4f0cca97b19b299ea0c2
    role: context
  - path: pages/index.html
    sha256: 21dc03e05b196752cc79cdbc717e4ea9c0e336b0472c433fc040960d9d2ad795
    role: context
  - path: pages/map.html
    sha256: 04cd971b06fe3eba3c7ceba42d4aabc8c2f150a6d0107dd9dbfba856704d5604
    role: context
  - path: pages/sequence-map.html
    sha256: a65f8cb49df509cc52978b781563636a69ebb31fc91839bc9d8d9474f69d5939
    role: context
  - path: pages/traits/morphology/fungal_adhesive_knob_trap_formation.html
    sha256: 9298abbc597f26651f487fc4f6d9e36c885a934c51b74c711de9daec5d637b3c
    role: context
  - path: pages/umap.html
    sha256: 631f6a6854e4e2e2d21b60430b4dc412ef6459491bdb0a44730411d633d8fba4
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
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/fungal_adhesive_column_trap_formation-shape-research-2026-12-27.md
    sha256: e0db89dda556ebec7758c7b357e2c835edac42bc69e2b4fa7fec6ae4e0f11b1a
    role: context
  - path: research/fungal_adhesive_column_trap_formation-shape-sources-2026-12-27.json
    sha256: 8e12447b839427feea9fe92432cafbe02c68078571a8782159e324a997bd389d
    role: context
  - path: research/fungal_adhesive_knob_trap_formation-shape-research-2026-12-27.md
    sha256: 701ea9485cedcd8aa8419f29424aeb94dcb826456761762fc4a2666623a9f1a1
    role: context
  - path: research/fungal_adhesive_knob_trap_formation-shape-sources-2026-12-27.json
    sha256: dbd132b97a60b5848972810c8196ab5875b1521ed78673e31ac4e4ba807769ee
    role: context
  - path: reviews/structured/20261226T093815Z-adhesive-knob-strain-names/review.md
    sha256: 2718e7830ec980ce200defcf3905ceb4e8a0822b1f6caa7f9aac1c645fe31a40
    role: context
  - path: reviews/structured/20261226T093815Z-adhesive-knob-strain-names/review.yaml
    sha256: 06fe1a5fc365e399eb9edc66b8808801a051429f6ff12300a4f137beb1ecca6a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_adhesive_knob_trait.py
    sha256: c3db7e4c15b388943ee52ba5e532551a163013165a1e8c1b7cdf095cd8edc859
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: tests/test_add_adhesive_knob_trait.py
    sha256: b4030f3b8a51b91197ee20c6dea3152a4e42ce6ca834db5aceeb8c8ba455a1cd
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
  target_id: traitmech:000679
  path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
  label: fungal adhesive-knob trap formation
  ownership_note: Determine whether the published observations distinguish the initial
    appearance of a knob from the shape and coat of a mature structure. Limit this
    review to descriptive morphology, taxonomy and figure attribution.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000679
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion now distinguishes counts per area from observations of individual
    tips. All 1,075 other discussions are unchanged.
  target_ids:
  - traitmech:000679
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000679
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
  - traitmech:000679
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
  - traitmech:000679
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000679
  command: just validate data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000679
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
  - traitmech:000679
  command: uv run --offline pytest -q --tb=short tests/test_add_adhesive_knob_trait.py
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
  - traitmech:000679
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000679
  command: just validate-strict data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000679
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
  - traitmech:000679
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
  - traitmech:000679
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All five excerpts match. Figure 4A of Lei et al. gives counts per square
    centimetre. I verified the JPEG against the archive and checked the printed stock
    label in the Su paper on three pages.
  target_ids:
  - traitmech:000679
  command: Check the species names, figure legends and the units on the axes against
    the archived originals
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The updated discussion and all five excerpts appear on the trait page.
    The citation report gained one reference for this record. The example and the
    other 1,129 records are unchanged.
  target_ids:
  - traitmech:000679
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The full SQLite file matches its pinned checksum. All 979 examples resolve.
    All 88 label differences on other records are identical before and after the change.
  target_ids:
  - traitmech:000679
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000679
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 115 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000679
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
  - traitmech:000679
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority rows were identical. The adhesive knob record still lacks a causal
    graph. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000679
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
  locator: Phenotype, example and open question on knob development
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The record distinguishes apical knobs from columns. It names CBS 200.50
    as an example and retains an open question on how a knob develops.
  snapshot_sha256: 4ffe994f7c6e4f6c1c8ca27acff09d1ef83694bfff3eb8208260a4394d4bc5f8
- evidence_id: figures
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13101506/fullTextXML
  locator: Lei et al. (2026), Figure 4A caption and Results
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The caption identifies what the authors counted. They report the number
    of knobs per square centimetre.
  snapshot_sha256: 013d1f586c2f74202d0c0644bece2b537d6918644372e7eb3ae677f4a7ca2db3
- evidence_id: area
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13101506/supplementaryFiles
  locator: Lei et al., aem.02446-25.f004.jpg, Figure 4A and C
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The vertical axis in A specifies area. Panel C presents fields at the corresponding
    times, with no labels that follow an individual tip through the images.
  snapshot_sha256: b471182c9a35448d76615d9f7e63059d05a79d67aab6748242ec00a054c0ac02
- evidence_id: bulb
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML
  locator: Ji et al. (2020), Introduction and Figure 1D caption
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The authors describe an adhesive bulb on a stalk. They identify the species
    in D as Dactylellina entomopaga.
  snapshot_sha256: 9d157e3002877b800895da5de05e24026b27cee29e1e93ee723a9abfe2e02452
- evidence_id: single
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML
  locator: Ji et al., Figure 1H caption
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The authors refer to a single knob. The caption gives no cell count or
    strain designation.
  snapshot_sha256: 9d157e3002877b800895da5de05e24026b27cee29e1e93ee723a9abfe2e02452
- evidence_id: layer
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML
  locator: Ji et al., Figure 2E and Results on surface material
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The upper value given for the layer on the surface is 20 µm. The caption
    also gives a 10 µm scale bar.
  snapshot_sha256: 9d157e3002877b800895da5de05e24026b27cee29e1e93ee723a9abfe2e02452
- evidence_id: stock-list
  kind: primary_source
  reference: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Flam.12557
  locator: Su et al. (2016), pages 1, 3 and 4, stock list and Figure 1 caption
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The text names Dactylellina phymatopaga YMF1.01474 as a knob producer.
    The printed number contains a centred dot. The graph identifies Arthrobotrys oligospora.
  snapshot_sha256: 515880bfe9b8c3f78a540c8ce031b869f9926458845ca45474149256a6eb5737
- evidence_id: parent-taxon
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=430498&retmode=xml
  locator: NCBI Taxonomy 430498, scientific name and synonyms
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: Monacrosporium haptotylum is listed under Dactylellina haptotyla.
  snapshot_sha256: be17cb64e9f30f1600f74ee1e11eb8f3e6a55a210b2096498b17488caefb143b
- evidence_id: strain
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1284197&retmode=xml
  locator: NCBI Taxonomy 1284197, scientific name, parent and other names
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: The entry for CBS 200.50 links the earlier species name to the current
    strain name. Its parent is taxon 430498.
  snapshot_sha256: dcb8a1ee06083d5825c55610529316f66576f44ba7804c2947d9a7be3d9435c9
- evidence_id: names
  kind: authority
  reference: https://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBI Taxonomy, pinned SQLite release, terms 321852, 315950 and 1796067,
    labels and related synonyms
  accessed_at: '2026-12-27T20:11:33Z'
  support: supports
  summary: Dactylellina entomopaga is a related synonym of Arthrobotrys entomopaga.
    The two querci names map to Orbilia quercus. Dactylellina phymatopaga has a separate
    species entry.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T093815Z-adhesive-knob-strain-names/review.yaml
  locator: Open finding on the study material
  accessed_at: '2026-12-27T20:11:33Z'
  support: context_only
  summary: The earlier review distinguishes the study material from CBS 200.50. Shared
    membership in a species cannot identify an individual stock.
  snapshot_sha256: 06fe1a5fc365e399eb9edc66b8808801a051429f6ff12300a4f137beb1ecca6a
assessments:
- assessment_id: denominator
  area: evidence
  topic: What does a count per area measure?
  outcome: supported
  summary: A count per square centimetre describes the number of visible structures
    over an area. More hyphae in a field could change the count even with the same
    fraction of knob-bearing tips. The plot alone does not say whether hyphal coverage
    changed.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - figures
  - area
- assessment_id: time
  area: evidence
  topic: Do the images follow a developing tip?
  outcome: concern
  summary: The figure allows comparison across times. Without a way to identify a
    tip from one view to the next, the reader cannot tell which knobs are new or which
    have persisted.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - figures
  - area
- assessment_id: units
  area: consistency
  topic: What do the numbers in the captions describe?
  outcome: supported
  summary: The reference to one knob counts a structure. The two lengths describe
    the maximum reported thickness of the surface layer and a scale bar. Neither gives
    a bulb diameter or a rate of expansion.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - single
  - layer
  - bulb
- assessment_id: identity
  area: consistency
  topic: Which observations can share a species name?
  outcome: supported
  summary: Both querci names in the older account map to the same species entry. The
    species in Figure 1D of Ji et al. differs from the one in the Su stock list. The
    latter paper labels its graph with a third species. Keep the name mappings separate
    from the assignment of the plotted observations.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - names
  - record
  - bulb
  - stock-list
- assessment_id: scope
  area: evidence
  topic: Do the names establish stock identity?
  outcome: concern
  summary: Only the more specific taxonomy entry identifies the existing example.
    A synonym at species rank cannot establish equivalence between the materials in
    the two studies. No new stock was assigned.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - parent-taxon
  - strain
  - names
  - prior
- assessment_id: development
  area: graph
  topic: Do these observations establish the cause of knob formation?
  outcome: unknown
  summary: The papers locate the knob on the stalk, describe its surface and count
    structures in fields. A per-area count cannot identify the developmental path
    of an individual tip. The earlier finding on attribution also remains open.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - record
  - figures
  - area
  - bulb
  - prior
findings:
- finding_id: strain
  issue_key: adhesive-knob-strain-attribution
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The reference proteome and the study material have different strain designations
  description: The density plot concerns the material examined by Lei et al. The checked
    taxonomic records identify CBS 200.50 and its species. They do not resolve the
    different stock designations. The plot leaves the origin of a knob at an individual
    tip unresolved.
  target_ids:
  - traitmech:000679
  field_paths:
  - causal_graphs
  - discussions#adhesive-knob-mechanism
  evidence_ids:
  - record
  - prior
  - strain
  - parent-taxon
  - area
  - figures
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    role: authoritative trait record
actions:
- action_id: keep-sources-distinct
  description: Retain the source strain with each observation and keep the existing
    morphology citation specific to CBS 200.50.
  finding_ids:
  - strain
  target_ids:
  - traitmech:000679
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Require primary evidence for the role of any proposed protein in its stated source
    taxon.
  - Use a culture identity cross-reference before treating different strain labels
    as equivalent. A shared species name alone is insufficient.
  - Check the species in each caption and distinguish counts per area from observations
    of an identified hyphal tip. Preserve the distinction between a surface measurement
    and a change in the shape of the tip.
links:
- research/fungal_adhesive_knob_trap_formation-shape-sources-2026-12-27.json
- research/fungal_adhesive_knob_trap_formation-shape-research-2026-12-27.md
- history/records/fungal_adhesive_knob_trap_formation/2026-12-27T200533Z-codex-3427ca.yaml
- research/fungal_adhesive_column_trap_formation-shape-sources-2026-12-27.json
- research/fungal_adhesive_column_trap_formation-shape-research-2026-12-27.md
- data/traits/morphology/fungal_nematode_trap_formation.yaml
- data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
- data/traits/morphology/fungal_adhesive_net_trap_formation.yaml
- data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
- reviews/structured/20261226T093815Z-adhesive-knob-strain-names/review.yaml
limitations:
- This review concerns morphology, figure attribution and taxonomy. The earlier review
  covers the distinct stocks. The full molecular evidence was outside this comparison.
- I checked the 2005 names as they appear in the record. I could not reread that article
  or the 2013 paper. A reference to the latter in a bibliography does not verify the
  original text.
- For Ji et al. I checked the main text and captions. The original images and supplemental
  methods were unavailable in this pass. I inspected the published JPEG for Lei et
  al. and the printed stock numbers for Su et al.
- The local search included ignored files and nested archives. It can miss image-only
  material, uncached papers, unsupported formats and large archive members. The historical
  label for the ZIP names a document inside it. I checked the archive and its figure
  separately.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- fungi
- morphology
```
