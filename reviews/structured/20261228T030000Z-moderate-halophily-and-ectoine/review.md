# Moderate halophily, growth limits and ectoine accumulation

- Review: 20261228T030000Z-moderate-halophily-and-ectoine
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T02:46:59Z
- Finished UTC: 2026-12-28T03:00:00Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The reported minimum for K-15 varies with temperature. Kushneria aurantia A10 has a documented growth interval and optimum. The corrected ectoine reference supports a separate comparison of osmotic responses. The lower limit for DSM 2581 remains unresolved.

## Scope And Provenance

Check the direct parent, example, reported salt concentrations, osmotic responses and chemical identities in both graphs.

Selection: The earlier graph linked ectoine to moderate halophily. The chemical identifier and the basis for identifying a salt requirement needed separate checks.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9bfad197e3224cf950417d127434da483603b22a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000623 | data/traits/environment/moderately_halophilic.yaml | maintained | moderately halophilic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000623 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000623 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000623 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000623 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000623 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000623 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000623 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000623 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000623 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | METPO:1000623 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000623 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000623 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000623 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000623 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000623 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000623 | The discussion index gained two open questions about the lower limits of growth for A10 and DSM 2581. |
| validate history | passed | True | METPO:1000623 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000623 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000623 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000623 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000623 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000623 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000623 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000623 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000623 | All 991 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000623 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000623 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000623 | All 24 excerpts matched twelve passages. The source inventory covers eleven previous edges, the earlier evidence entry and the previous example. It records which earlier citations could be checked. |
| rendered | passed | True | METPO:1000623 | The generated page shows sixteen nodes across two graphs, seventeen edges and one example. The check covered the HTML and embedded data. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000623 | All 991 examples resolved. The 88 existing label differences elsewhere are unchanged. The name Kushneria aurantia agrees with the archived taxonomy. |
| qc | passed | True | METPO:1000623 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000623 | All 145 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000623 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000623 | Only three rows changed. The revised record has sixteen nodes and seventeen edges and retains CURATE_ROOT. Halophilic has one direct child and halophily preference has eight. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### What distinguishes moderate halophily in this classification?

identity: supported. Targets: METPO:1000623.

The definition uses a requirement for sodium chloride. The hierarchy now places moderate halophily under halophilic. Measuring growth at more than one temperature can give different lower limits for the same isolate.

### How far does the temperature comparison extend?

evidence: supported. Targets: METPO:1000623.

The two isolates share the stated minimum at 30 °C. The reported change at 25 °C applies only to K-15. The formulation containing 1 M NaCl describes the medium and cannot substitute for the measured minimum.

### How precisely do the growth observations identify the lower limit?

scope: concern. Targets: METPO:1000623.

A10 has a measured interval and an explicit classification. Its lowest reported positive concentration is half its optimum. QX-1 has a separate negative observation at zero. An optimum by itself, as reported for DSM 17733, leaves the minimum undetermined.

### How does the example relate to the strain comparisons?

grounding: supported. Targets: METPO:1000623.

The species reference resolves to Kushneria aurantia. The note restricts the measurement to A10. QX-1 is a separate comparison under the name used in its paper. The graph keeps the historical strain names K-15 and K-17.

### Does the low salt result identify the lower limit of DSM 2581?

graph: concern. Targets: METPO:1000623.

The paper that identifies DSM 2581 uses two different descriptions of salt preference. The 0.05 M result comes from a separate abstract without a strain identifier. Neither establishes that minimum for DSM 2581.

### Which chemical does the osmotic response involve?

grounding: supported. Targets: METPO:1000623.

The revised identifier resolves to ectoine. The earlier identifier denotes a different chemical. Separate nodes preserve the two other solutes detected in Halomonas campisalis.

### Does the solute comparison establish the cause of a salt requirement?

graph: supported. Targets: METPO:1000623.

The 500 mM concentration concerns ectoine inside cells. The optima describe extracellular NaCl under different growth conditions. The observations support osmotic adjustment and leave the cause of salt dependence open. Neither graph assigns a transporter.

### Which parts of the earlier synthesis were checked?

provenance: supported. Targets: METPO:1000623.

The source inventory distinguishes rechecked passages from inherited leads. The updated graphs use excerpts from archived sources. The rendered page carries the strain and measurement limits forward.

## Findings

### lower-limit: The lower growth limits remain uncertain for A10 and DSM 2581

minor / open / confirmed; issue key: moderately-halophilic-strain-minima.

The A10 abstract gives the reported positive interval. For DSM 2581 the ectoine evidence concerns high salinity. A lower limit from an unidentified strain cannot settle the classification of DSM 2581.

## Recommended Actions And Acceptance Checks

### check-lower-limits

Check the strain designations and reported negative and positive growth observations in any available primary records.

- Distinguish the lowest reported growth concentration from a demonstrated threshold for A10.
- Require a strain identifier before assigning a lower limit to DSM 2581.
- Keep salt units, medium and temperature with each reported minimum. Require direct evidence before linking a protein to a growth requirement.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/moderately_halophilic.yaml; Definition, example, two graphs and questions | supports | The revised record distinguishes a measured minimum for growth from an optimum and from accumulation of a solute. |
| previous | reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml; Halophilic, growth and salt dependence | supports | The parent review compares growth intervals that share an upper limit and differ at the lower end. |
| background | research/traits/environment/moderately_halophilic-deep-research-falcon.md; Earlier synthesis on moderate halophily | supports | The synthesis supplied leads about compatible solutes. A mechanism for a lower growth limit needs evidence specific to that endpoint. |
| minimum | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=542132&amp;retmode=xml; PMID 542132, abstract, salt requirement and temperature | supports | K-15 and K-17 had a reported minimum of 0.5 M NaCl at 30 °C. The abstract reports a lower minimum of 0.2 M at 25 °C for K-15 alone. |
| range | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=19196785&amp;retmode=xml; PMID 19196785, abstract, strain A10 and its growth interval | supports | The description identifies A10 as moderately halophilic and gives 5–17.5% NaCl by weight per volume for growth and 10% for the optimum. |
| species | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=504092,735518&amp;retmode=xml; NCBI taxonomy record 504092 | supports | The archived species name is Kushneria aurantia. The growth measurements refer to A10. |
| negative | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=33860341&amp;retmode=xml; PMID 33860341, title and abstract, QX-1 | supports | The organism grew at 3–25% NaCl by weight per volume. The optimum was 7%. The authors explicitly report no growth without NaCl. |
| optimum | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16738096&amp;retmode=xml; PMID 16738096, abstract, DSM 17733 | supports | The authors give an optimum of 3% NaCl by weight per volume. The lower limit remains unspecified in the abstract. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&amp;retmode=xml; NCBI taxonomy entries for 2729617 and 2746 | supports | The QX-1 paper uses Halomonas maris, listed under Vreelandella maris. Halomonas elongata has its own species entry. |
| reported | https://pmc-oa-opendata.s3.amazonaws.com/PMC10294990.1/PMC10294990.1.xml; PMC10294990, abstract, introduction and methods | supports | The methods identify 1H9T as DSM 2581. The abstract describes the strain as moderately halophilic and the introduction describes it as halotolerant. |
| interval | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=10721487&amp;retmode=xml; PMID 10721487, abstract, species comparison on complex media | supports | The reported interval for Halomonas elongata begins at 0.05 M salt. The abstract leaves the strain unspecified. |
| organic | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20849449&amp;retmode=xml; PMID 20849449, abstract, ectoine metabolism in DSM 2581 | supports | The authors link ectoine synthesis and accumulation to high salinity and describe regulation with external salt levels. |
| internal | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17651393&amp;retmode=xml; PMID 17651393, abstract, external NaCl and organic solutes | supports | The authors report up to 500 mM ectoine in the cytoplasm of Halomonas campisalis. They detected hydroxyectoine and glycine betaine as well. The reported optima of 20 and 30 g per litre refer to external NaCl. |
| balance | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29529204&amp;retmode=xml; PMID 29529204, review abstract, examples of osmotic adjustment | supports | The review describes Halomonas elongata as an example of a bacterium that synthesizes organic osmotic solutes. |
| metpo | https://w3id.org/metpo/releases/2026-06-12/metpo.owl; METPO:1000623, definition and immediate superclass | supports | The definition refers to a NaCl requirement of about 0.2 M or more. Halophilic is the direct parent. Halophily preference is one level higher. |
| chemical | https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:27592; Pinned ChEBI entries 27592, 27500, 49432 and 17750 | supports | ChEBI identifies 27592 as ectoine and 27500 as 4-aminobenzenesulfonic acid. The entries for 5-hydroxyectoine and glycine betaine are distinct. |
| inventory | research/moderately_halophilic-ectoine-sources-2026-12-28.json; Source locations and previous claims | supports | The inventory explains the decisions on all eleven earlier edges, the record evidence and the organism example. Each prior reference has a verification flag. |
| display | pages/traits/environment/moderately_halophilic.html; Growth and osmotic response graphs, parent and discussions | supports | The rendered page links to halophilic as the parent and displays both questions alongside the two graphs. |

## Limits And Additional Notes

- The growth minima for K-15 and K-17 use the historical strain names. No modern taxon or protein reference is assigned to either strain.
- The A10 abstract leaves the concentrations tested below the lowest reported growth value unresolved.
- Apart from the Leandro et al. article sections, literature checks used archived titles and abstracts. Earlier references marked as unchecked are unresolved.
- The class describes a growth requirement. The solute comparison does not establish a protein mechanism for that requirement. No direct sequence or transporter assignment is made.
- The author checked the work against local records. Earlier sources outside the inventory remain unverified in this review. The product checker skipped 122 entries. The two optional priority failures also occur on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T030000Z-moderate-halophily-and-ectoine
kind: record
repository: CultureBotAI/TraitMech
title: Moderate halophily, growth limits and ectoine accumulation
started_at: '2026-12-28T02:46:59Z'
finished_at: '2026-12-28T03:00:00Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked strain descriptions, chemical identifiers,
    cited passages and rendered graphs against the local source commit.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The reported minimum for K-15 varies with temperature. Kushneria aurantia
  A10 has a documented growth interval and optimum. The corrected ectoine reference
  supports a separate comparison of osmotic responses. The lower limit for DSM 2581
  remains unresolved.
scope:
  description: Check the direct parent, example, reported salt concentrations, osmotic
    responses and chemical identities in both graphs.
  selection: The earlier graph linked ectoine to moderate halophily. The chemical
    identifier and the basis for identifying a salt requirement needed separate checks.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000623
  exclusions:
  - target: Protein mechanism for a lower salt requirement
    reason: The checked evidence does not link a protein directly to the lower growth
      threshold in these strains.
source:
  git_revision: 9bfad197e3224cf950417d127434da483603b22a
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
    sha256: 9afd4b3da48cc5d7e2e766d3550484416ad7ac832ef0111e130ba4fd7a25b3eb
    role: context
  - path: app/dashboard/priority.json
    sha256: a89be3b7c7c9e732599469616e4c371582d7cba1182888fa6cdf709282390c6c
    role: context
  - path: app/discussions/data.js
    sha256: b489d8277c029be9d79f98dc6261e1c5aad1f8a5220d1fd69e0304a8ff313394
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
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
    sha256: 5ca41806e6c613003a27931bd04748c9af350fefb4b9ba3b334a13e4636ca5b8
    role: context
  - path: data/traits/environment/euryhaline.yaml
    sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
    role: context
  - path: data/traits/environment/extremely_halophilic.yaml
    sha256: 15bf8267ffc4b393d3db1a13fa0738240dc94f5f017cce8322783f297f35d0f0
    role: context
  - path: data/traits/environment/halophilic.yaml
    sha256: 349a76a9304f2af9ab5e3d640d5835ea998d285d0005c57c26cbc7ea7ef81d8b
    role: context
  - path: data/traits/environment/halophily_preference.yaml
    sha256: 3c478a6fc62a966b490ddb3ab315f1a70c64fd1e38cba2dd1e2d215c1c461f9e
    role: context
  - path: data/traits/environment/halotolerant.yaml
    sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
    role: context
  - path: data/traits/environment/moderately_halophilic.yaml
    sha256: 5aa10ed443ef04efdf6ab916190acc3c9064a5d72a020702c67b9aaf5c258fe4
    role: target
  - path: data/traits/environment/nacl_delta_high.yaml
    sha256: 530c6c9c382ea8d074721fdfd739274c791daa92fa59617dd03abd1b0f13b031
    role: context
  - path: data/traits/environment/nacl_optimum.yaml
    sha256: 9e2bfb535f7a481a58be94b4eb3a1896f46ab592bf49bd3f60c87f506b1721f4
    role: context
  - path: data/traits/environment/nacl_range.yaml
    sha256: 91d05d0176baec1c5c9455fab5e88d521fed53cba51d9a8c4e8b50761b6d1344
    role: context
  - path: data/traits/environment/non_halophilic.yaml
    sha256: d992ae2092eb41b4cb59c1a1d71e975664ee17eb75defede412b020efdaf7168
    role: context
  - path: data/traits/environment/slightly_halophilic.yaml
    sha256: 439a1c6cc793eb4a66f9ce16ebd843e808d7dad7f763db81937f4fa65340edba
    role: context
  - path: data/traits/environment/temperature_delta.yaml
    sha256: 2006a9593328a78956c469a201979e46786da3241871bf4315ea9d77c06b4b9d
    role: context
  - path: data/traits/environment/temperature_optimum_mid4.yaml
    sha256: 907f34e5e9b5659e35f3c177aba4443e4f77996c36061c7bd12df055e6e0ee23
    role: context
  - path: data/traits/environment/xerophilic.yaml
    sha256: fe9f7b5a52d673ffee8aa0f1b6ffd682120667f48ee7776721ff1b84c0d0d932
    role: context
  - path: data/traits/other/osmotic_tolerance.yaml
    sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/halophilic/2026-12-28T023724Z-codex-1b0d31.yaml
    sha256: aa748278e3d0b23ca1610bb0cb801b2d089d834ffcd3641dcbc7b6dd91bdd624
    role: context
  - path: history/records/moderately_halophilic/2026-12-28T025135Z-codex-799765.yaml
    sha256: 32222e40afa90ee8532cc3cd6e4f6fbddf957b4706bb6fabe5bff414aa5b8a48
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
    sha256: 6f8cf2613c5ce98ec3101e825de1bb686edfe4842d6301f54e9425a10f7e5e6f
    role: context
  - path: pages/category/ecology.html
    sha256: 7a8a043e44a66b673509c92a28bf7c134928528f286b11fbdf7ca6ea92480707
    role: context
  - path: pages/category/environment.html
    sha256: 6535bb6891bade9c69fcd71b28656acd3ed6041a7ef572af347daaab64c41fbd
    role: context
  - path: pages/category/genomics.html
    sha256: 7c1e218e955723351ea27841ecbfe6dc488a709e74654f226f263b147e1ddb96
    role: context
  - path: pages/category/metabolism.html
    sha256: 423425ee1882971938d9a4ae6c02d11b34353a1543ef8bcfc764761eeb60b79d
    role: context
  - path: pages/category/morphology.html
    sha256: 58bdb4e13aa037bb2764aee8bcac96cbfa1bb90209c42313fa76c457cd23ee89
    role: context
  - path: pages/category/observation.html
    sha256: 53e7bad7ac79e4f4958082424a60042ebf9024590c0d0ed71e1d22f5a9567f22
    role: context
  - path: pages/category/other.html
    sha256: 424d43628288eddf3df7c82092f2d1adb1b5dc803c6cf6d38125a13a864a38e8
    role: context
  - path: pages/category/physiology.html
    sha256: 3ddbb593f9ae3dfcb55d927d7ac76e1125fc80f026d83fa0d8c0f585a4451fd8
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 5a1d7e7c2b55225f5eb5650413088d704cb64da55da7c02815f805b3c16afd86
    role: context
  - path: pages/category/upper.html
    sha256: 2c5502da05735e8fc92c4f189cb3d0136063ef08af1092a605ba6fde094cc5bb
    role: context
  - path: pages/data/traits.json
    sha256: d53ecfd40f493e1a885d5b1a3f2485cfe459ad9913c38945a69552d3be2c2be9
    role: context
  - path: pages/graph.html
    sha256: ffe4b3bbe0444bbdbccd043799b75f9a47bf8e69342460fc6b963edcb08922ab
    role: context
  - path: pages/index.html
    sha256: f3be87ddab6b52bcccb553978f765185111cdba71f22ed005b10e20ed158714e
    role: context
  - path: pages/map.html
    sha256: 8dc05f91c770e0430dbd9f9a9da36a2df473ff178cadaa381fe7abe9b3a9fae4
    role: context
  - path: pages/sequence-map.html
    sha256: d0e2873e88c54ce5738b84ee0ab90dd349e21209b49c010c215f3c02abd2a6fc
    role: context
  - path: pages/traits/environment/halophilic.html
    sha256: 1f6e6f4c957f695ccf47c5d93cddc22feba6129795eef1d5cb325cd49c55ee93
    role: context
  - path: pages/traits/environment/halophily_preference.html
    sha256: 423a9a82b4d61580f70f220ccb08b77d15e2494e5c567e06fa9e6cfcef2068af
    role: context
  - path: pages/traits/environment/moderately_halophilic.html
    sha256: e65007d50ba2c3d48205cccaeffdb7bd3c77bd8149cf02ee66f83fe991b9c110
    role: context
  - path: pages/umap.html
    sha256: 713dd33c57c8008495006d5efde618fbd10b48a38f46490a916b5d36bb74ff92
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 4a78b5d88a851c572b8c104cddd686639e8cf8efba9eeb64296ccf09f370be0a
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5b69091391c98075889cc9313bb83b03831e8c3c38df80866427b685adcf23fe
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: db72d8d2890f5e5c0d4b00adb303e18b64de78986b6d798f427929c905ec462b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9e60be62dd5ed403488a31321743f5d2b8e537385e56e1b6260cd4d6132ca8c4
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 58ebb29e1a1cb85c5667960565d5930e4718984376d23ef04882b1f99d155514
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/euryhaline-breadth-research-2026-12-28.md
    sha256: eec436db6eb395d2e198b96ccd7cfc6a86cdc9aacef3dad9b56e5f51e76bcee5
    role: context
  - path: research/euryhaline-breadth-sources-2026-12-28.json
    sha256: a73fa396adc0496a5cf60482da80665c7b073a23ee945fda1dc9cb8dc41dcd4a
    role: context
  - path: research/halophilic-salt-research-2026-12-28.md
    sha256: c382ac7a6af5fb8799d5977253d61465c292eed8d36fc29cf9afc17fcc180267
    role: context
  - path: research/halophilic-salt-sources-2026-12-28.json
    sha256: 5e8b421deac4030135a4896b06919ef52f8f0798542b52ce0511fd046ef2c8fd
    role: context
  - path: research/halophily_preference-causal-research-2026-12-20.md
    sha256: aaad8eff019b8ced87735a2c853081417a3802b47bb625a865108fea6d1e8fdd
    role: context
  - path: research/halophily_preference-causal-sources-2026-12-20.json
    sha256: 3d4fb61350c27eb513aaafbfef94f7f3112a69fa861a2276c03a75be7674cc9f
    role: context
  - path: research/halotolerant-yeast-research-2026-12-26.md
    sha256: f73a8df5282fd94437367e66611e1742f8949e19f07cd3008a24ca6b8a7ae78c
    role: context
  - path: research/halotolerant-yeast-sources-2026-12-26.json
    sha256: 5918c6d540f95770b2a29874d5fb35c8138b70a00fbf74b94e9b5fd5955471d2
    role: context
  - path: research/moderately_halophilic-ectoine-research-2026-12-28.md
    sha256: fc74239ab6c67c1943da0a662ca7ebd68df1a832d6cbd2d64dd0ea6094906c38
    role: context
  - path: research/moderately_halophilic-ectoine-sources-2026-12-28.json
    sha256: 2060f49f1961920970331d6ad1e24f7fac484da84c08eb4ff2cf51b95f0019c7
    role: context
  - path: research/nacl_delta_high-causal-research-2026-12-19.md
    sha256: 67c5c92f20cdbdab77f5971b721ded2448111394f3cda2b874178e03172fdf26
    role: context
  - path: research/nacl_delta_high-causal-sources-2026-12-19.json
    sha256: f21cd7e1e461d22dbd5681696514950447506cc31255be2dd8610af5033bf9a7
    role: context
  - path: research/nacl_range-causal-sources-2026-12-19.json
    sha256: d274660001e177e55e64cc58cdb28c85a9e271bbb17fd76ad1c445f4061e4fe0
    role: context
  - path: research/temperature_delta-causal-sources-2026-12-19.json
    sha256: 107b9a553711eca998f25507d4711b0e0ae54a5239c2164914c4c73a56262164
    role: context
  - path: research/traits/environment/moderately_halophilic-deep-research-falcon.md
    sha256: e5ba1fa8e8cb2eb1e903270df206145f8ae5ed823b53ec887023366aa9fd75cc
    role: context
  - path: reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.md
    sha256: 4d64960133889ecf14ee907a29caaf7f6f7131a9d1411dcc770e3a1076b0c5c4
    role: context
  - path: reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml
    sha256: 9d62346454e0d11f3809ed1ed02df88077e3acbaeadffaa4572095d6198ab3f6
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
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
  target_id: METPO:1000623
  path: data/traits/environment/moderately_halophilic.yaml
  label: moderately halophilic
  ownership_note: Check ectoine identity, growth minima, and osmolyte comparisons.
    Keep taxon names and strain measurements separate.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - METPO:1000623
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about the lower limits of
    growth for A10 and DSM 2581.
  target_ids:
  - METPO:1000623
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000623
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
  - METPO:1000623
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
  - METPO:1000623
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000623
  command: just validate data/traits/environment/moderately_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000623
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - METPO:1000623
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - METPO:1000623
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000623
  command: just validate-strict data/traits/environment/moderately_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 991 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000623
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
  - METPO:1000623
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed graph, coverage, predicate, discussion and excerpt
    checks. Validation rejected the deletion of a subject, predicate or evidence reference
    and the use of an invalid scope.
  target_ids:
  - METPO:1000623
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 24 excerpts matched twelve passages. The source inventory covers eleven
    previous edges, the earlier evidence entry and the previous example. It records
    which earlier citations could be checked.
  target_ids:
  - METPO:1000623
  command: Compare the reported measurements and check excerpts in archived abstracts
    and full text
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page shows sixteen nodes across two graphs, seventeen edges
    and one example. The check covered the HTML and embedded data. It did not exercise
    browser interactions.
  target_ids:
  - METPO:1000623
  command: Compare the generated graphs and discussion text with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 991 examples resolved. The 88 existing label differences elsewhere
    are unchanged. The name Kushneria aurantia agrees with the archived taxonomy.
  target_ids:
  - METPO:1000623
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000623
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 145 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000623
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
  - METPO:1000623
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only three rows changed. The revised record has sixteen nodes and seventeen
    edges and retains CURATE_ROOT. Halophilic has one direct child and halophily preference
    has eight. Both revisions yield the same 20 pH and salinity recommendations and
    both fail the same assertions.
  target_ids:
  - METPO:1000623
  command: Compare the priority data and repeat both failed assertions on the parent
    and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/moderately_halophilic.yaml
  locator: Definition, example, two graphs and questions
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The revised record distinguishes a measured minimum for growth from an
    optimum and from accumulation of a solute.
  snapshot_sha256: 5aa10ed443ef04efdf6ab916190acc3c9064a5d72a020702c67b9aaf5c258fe4
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml
  locator: Halophilic, growth and salt dependence
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The parent review compares growth intervals that share an upper limit and
    differ at the lower end.
  snapshot_sha256: 9d62346454e0d11f3809ed1ed02df88077e3acbaeadffaa4572095d6198ab3f6
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/moderately_halophilic-deep-research-falcon.md
  locator: Earlier synthesis on moderate halophily
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The synthesis supplied leads about compatible solutes. A mechanism for
    a lower growth limit needs evidence specific to that endpoint.
  snapshot_sha256: e5ba1fa8e8cb2eb1e903270df206145f8ae5ed823b53ec887023366aa9fd75cc
- evidence_id: minimum
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=542132&retmode=xml
  locator: PMID 542132, abstract, salt requirement and temperature
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: K-15 and K-17 had a reported minimum of 0.5 M NaCl at 30 °C. The abstract
    reports a lower minimum of 0.2 M at 25 °C for K-15 alone.
  snapshot_sha256: c02f1f0a666f59619a87417c7c3ff0051fbf5a3cfaef536bc4b7b690997a51da
- evidence_id: range
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19196785&retmode=xml
  locator: PMID 19196785, abstract, strain A10 and its growth interval
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The description identifies A10 as moderately halophilic and gives 5–17.5%
    NaCl by weight per volume for growth and 10% for the optimum.
  snapshot_sha256: 64655c1032f88bd30b55162abc661881a42a48202cf7cf51faf20b599c01a79a
- evidence_id: species
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=504092,735518&retmode=xml
  locator: NCBI taxonomy record 504092
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The archived species name is Kushneria aurantia. The growth measurements
    refer to A10.
  snapshot_sha256: cb29827764b648e634b7886f437d3f000c33c18181ed3de21e720099b1167d05
- evidence_id: negative
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33860341&retmode=xml
  locator: PMID 33860341, title and abstract, QX-1
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The organism grew at 3–25% NaCl by weight per volume. The optimum was 7%.
    The authors explicitly report no growth without NaCl.
  snapshot_sha256: e42d3c9928e322bc9a6fef1e6b1a6bea077eb050949e409fa60488957c14f817
- evidence_id: optimum
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16738096&retmode=xml
  locator: PMID 16738096, abstract, DSM 17733
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The authors give an optimum of 3% NaCl by weight per volume. The lower
    limit remains unspecified in the abstract.
  snapshot_sha256: 10e5a1b1cbae7dffff197c5e2b88c9d3c31c9a4ae38fcd3423f3da5c4daeae2d
- evidence_id: names
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&retmode=xml
  locator: NCBI taxonomy entries for 2729617 and 2746
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The QX-1 paper uses Halomonas maris, listed under Vreelandella maris. Halomonas
    elongata has its own species entry.
  snapshot_sha256: 6a2db60773070bd888a9330ebf05b910fef8cfa99f064c90867745f91330c69b
- evidence_id: reported
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC10294990.1/PMC10294990.1.xml
  locator: PMC10294990, abstract, introduction and methods
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The methods identify 1H9T as DSM 2581. The abstract describes the strain
    as moderately halophilic and the introduction describes it as halotolerant.
  snapshot_sha256: 622a60302d4a7707c634d9420921e4bd32dbc140146163f9f6c41144e2b988e7
- evidence_id: interval
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10721487&retmode=xml
  locator: PMID 10721487, abstract, species comparison on complex media
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The reported interval for Halomonas elongata begins at 0.05 M salt. The
    abstract leaves the strain unspecified.
  snapshot_sha256: dc216eb08a5bb7b2d4910dd196e206c811a8463ca9f69c90a79b90ccc042cd9e
- evidence_id: organic
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20849449&retmode=xml
  locator: PMID 20849449, abstract, ectoine metabolism in DSM 2581
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The authors link ectoine synthesis and accumulation to high salinity and
    describe regulation with external salt levels.
  snapshot_sha256: 2a7b5c4fe560d7f81ae67f919295c7c281840f869fd10cfab9aaf31a3980d214
- evidence_id: internal
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17651393&retmode=xml
  locator: PMID 17651393, abstract, external NaCl and organic solutes
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The authors report up to 500 mM ectoine in the cytoplasm of Halomonas campisalis.
    They detected hydroxyectoine and glycine betaine as well. The reported optima
    of 20 and 30 g per litre refer to external NaCl.
  snapshot_sha256: 02b868254bbab6bff847072089f8b0d87c52710dd5b81754b1c366f25fb1424d
- evidence_id: balance
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29529204&retmode=xml
  locator: PMID 29529204, review abstract, examples of osmotic adjustment
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The review describes Halomonas elongata as an example of a bacterium that
    synthesizes organic osmotic solutes.
  snapshot_sha256: 134fb6c1adf489db9a2520d1af05c83af59fcabd84721fe4a9c7837b3496ff07
- evidence_id: metpo
  kind: database
  reference: https://w3id.org/metpo/releases/2026-06-12/metpo.owl
  locator: METPO:1000623, definition and immediate superclass
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The definition refers to a NaCl requirement of about 0.2 M or more. Halophilic
    is the direct parent. Halophily preference is one level higher.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:27592
  locator: Pinned ChEBI entries 27592, 27500, 49432 and 17750
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: ChEBI identifies 27592 as ectoine and 27500 as 4-aminobenzenesulfonic acid.
    The entries for 5-hydroxyectoine and glycine betaine are distinct.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: inventory
  kind: record_content
  reference: research/moderately_halophilic-ectoine-sources-2026-12-28.json
  locator: Source locations and previous claims
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The inventory explains the decisions on all eleven earlier edges, the record
    evidence and the organism example. Each prior reference has a verification flag.
  snapshot_sha256: 2060f49f1961920970331d6ad1e24f7fac484da84c08eb4ff2cf51b95f0019c7
- evidence_id: display
  kind: record_content
  reference: pages/traits/environment/moderately_halophilic.html
  locator: Growth and osmotic response graphs, parent and discussions
  accessed_at: '2026-12-28T03:00:00Z'
  support: supports
  summary: The rendered page links to halophilic as the parent and displays both questions
    alongside the two graphs.
  snapshot_sha256: e65007d50ba2c3d48205cccaeffdb7bd3c77bd8149cf02ee66f83fe991b9c110
assessments:
- assessment_id: identity
  area: identity
  topic: What distinguishes moderate halophily in this classification?
  outcome: supported
  summary: The definition uses a requirement for sodium chloride. The hierarchy now
    places moderate halophily under halophilic. Measuring growth at more than one
    temperature can give different lower limits for the same isolate.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - record
  - metpo
  - previous
  - minimum
- assessment_id: temperature
  area: evidence
  topic: How far does the temperature comparison extend?
  outcome: supported
  summary: The two isolates share the stated minimum at 30 °C. The reported change
    at 25 °C applies only to K-15. The formulation containing 1 M NaCl describes the
    medium and cannot substitute for the measured minimum.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - minimum
  - record
- assessment_id: threshold
  area: scope
  topic: How precisely do the growth observations identify the lower limit?
  outcome: concern
  summary: A10 has a measured interval and an explicit classification. Its lowest
    reported positive concentration is half its optimum. QX-1 has a separate negative
    observation at zero. An optimum by itself, as reported for DSM 17733, leaves the
    minimum undetermined.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - range
  - negative
  - optimum
- assessment_id: taxon
  area: grounding
  topic: How does the example relate to the strain comparisons?
  outcome: supported
  summary: The species reference resolves to Kushneria aurantia. The note restricts
    the measurement to A10. QX-1 is a separate comparison under the name used in its
    paper. The graph keeps the historical strain names K-15 and K-17.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - range
  - species
  - names
  - minimum
  - negative
- assessment_id: strain
  area: graph
  topic: Does the low salt result identify the lower limit of DSM 2581?
  outcome: concern
  summary: The paper that identifies DSM 2581 uses two different descriptions of salt
    preference. The 0.05 M result comes from a separate abstract without a strain
    identifier. Neither establishes that minimum for DSM 2581.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - reported
  - interval
  - organic
  - record
- assessment_id: chemical
  area: grounding
  topic: Which chemical does the osmotic response involve?
  outcome: supported
  summary: The revised identifier resolves to ectoine. The earlier identifier denotes
    a different chemical. Separate nodes preserve the two other solutes detected in
    Halomonas campisalis.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - chemical
  - organic
  - internal
- assessment_id: response
  area: graph
  topic: Does the solute comparison establish the cause of a salt requirement?
  outcome: supported
  summary: The 500 mM concentration concerns ectoine inside cells. The optima describe
    extracellular NaCl under different growth conditions. The observations support
    osmotic adjustment and leave the cause of salt dependence open. Neither graph
    assigns a transporter.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - organic
  - internal
  - balance
  - record
- assessment_id: review
  area: provenance
  topic: Which parts of the earlier synthesis were checked?
  outcome: supported
  summary: The source inventory distinguishes rechecked passages from inherited leads.
    The updated graphs use excerpts from archived sources. The rendered page carries
    the strain and measurement limits forward.
  target_ids:
  - METPO:1000623
  evidence_ids:
  - background
  - inventory
  - display
findings:
- finding_id: lower-limit
  issue_key: moderately-halophilic-strain-minima
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lower growth limits remain uncertain for A10 and DSM 2581
  description: The A10 abstract gives the reported positive interval. For DSM 2581
    the ectoine evidence concerns high salinity. A lower limit from an unidentified
    strain cannot settle the classification of DSM 2581.
  target_ids:
  - METPO:1000623
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#moderately-halophilic-lower-bound
  - discussions#moderately-halophilic-ectoine-and-growth
  evidence_ids:
  - range
  - reported
  - interval
  - organic
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/moderately_halophilic.yaml
    role: authoritative trait record
actions:
- action_id: check-lower-limits
  description: Check the strain designations and reported negative and positive growth
    observations in any available primary records.
  finding_ids:
  - lower-limit
  target_ids:
  - METPO:1000623
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/moderately_halophilic.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish the lowest reported growth concentration from a demonstrated threshold
    for A10.
  - Require a strain identifier before assigning a lower limit to DSM 2581.
  - Keep salt units, medium and temperature with each reported minimum. Require direct
    evidence before linking a protein to a growth requirement.
links:
- research/moderately_halophilic-ectoine-sources-2026-12-28.json
- research/moderately_halophilic-ectoine-research-2026-12-28.md
- history/records/moderately_halophilic/2026-12-28T025135Z-codex-799765.yaml
- data/traits/environment/halophilic.yaml
- research/halophilic-salt-sources-2026-12-28.json
- research/traits/environment/moderately_halophilic-deep-research-falcon.md
- reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml
- research/halophilic-salt-research-2026-12-28.md
limitations:
- The growth minima for K-15 and K-17 use the historical strain names. No modern taxon
  or protein reference is assigned to either strain.
- The A10 abstract leaves the concentrations tested below the lowest reported growth
  value unresolved.
- Apart from the Leandro et al. article sections, literature checks used archived
  titles and abstracts. Earlier references marked as unchecked are unresolved.
- The class describes a growth requirement. The solute comparison does not establish
  a protein mechanism for that requirement. No direct sequence or transporter assignment
  is made.
- The author checked the work against local records. Earlier sources outside the inventory
  remain unverified in this review. The product checker skipped 122 entries. The two
  optional priority failures also occur on the parent revision.
tags:
- microbiology
- halophily
- ectoine
- osmotic-balance
```
