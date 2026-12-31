# Restricted salinity tolerance in cultures and genome distributions in an estuary

- Review: 20261228T042724Z-stenohaline-cultures-and-estuarine-genomes
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T04:16:15Z
- Finished UTC: 2026-12-28T04:27:24Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The response of YX04-3 at two salinities and the narrow NaCl interval for SY-6 support different aspects of restricted tolerance. Wu et al. classified genomes by relative abundance. The studies leave the cause of the growth limits open.

## Scope And Provenance

Check growth, survival and abundance evidence, identities, field classifications and proposed osmotic mechanisms.

Selection: The earlier graph combined the classification with general osmotic responses. Six edges lacked excerpts. A further excerpt needed verification against the original paper.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7f3a907484a269e42e6107dfcf6750aa0b53f339.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000626 | data/traits/environment/stenohaline.yaml | maintained | stenohaline |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000626 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000626 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000626 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000626 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000626 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000626 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000626 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000626 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000626 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | METPO:1000626 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000626 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000626 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000626 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000626 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000626 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000626 | The discussion index gained two open questions about the limits of survival evidence and the interpretation of field abundance. |
| validate history | passed | True | METPO:1000626 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000626 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000626 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000626 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000626 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000626 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000626 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000626 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000626 | All 996 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000626 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000626 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000626 | All 26 excerpts matched 15 passages in four publications. The inventory accounts for 16 earlier edges, the earlier evidence entry and the existing example. |
| rendered | passed | True | METPO:1000626 | The generated page shows twelve nodes across two graphs, twelve edges and two examples. The check covered the HTML and embedded data. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000626 | All 996 examples resolved. The 88 existing label differences elsewhere are unchanged. Both example names agree with the archived taxonomy. |
| qc | passed | True | METPO:1000626 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000626 | All 166 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000626 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000626 | Only the row for the selected record changed. The revised record now has twelve nodes and twelve edges and moved from CURATE_ROOT to ALREADY_DEEP. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### What does the term cover?

identity: supported. Targets: METPO:1000626.

The label, definition and direct parent agree with the ontology. The term distinguishes a narrow range from a low optimum. The ecological definition does not impose a common numerical threshold for different salts.

### What do the two examples establish?

grounding: supported. Targets: METPO:1000626.

YX04-3 illustrates the response at one lower salinity. SY-6 provides a narrow growth interval. The species names match the archived taxonomy. The references leave the full survival response unresolved in both cases.

### How do the growth observations bear on survival?

graph: supported. Targets: METPO:1000626.

In stenohaline_narrow_salinity_tolerance, edges 1 to 3 separate an optical density curve from the interpretation of viability. The strain comparison uses the same two salinities. Panel A ends a day earlier than panel B. Panels C to E cannot establish photochemical failure in YX04-3.

### Does a growth peak establish narrow tolerance?

evidence: supported. Targets: METPO:1000626.

Edges 4 and 5 distinguish growth rates over a series from the position of a peak. The positive growth rates for RS9907 at 15 and 50 PSU constrain the interpretation of the maximum at 36 PSU. The WH5701 results support a broad interval despite the inconsistent temperature labels. The RNA sample substitution leaves the growth data intact.

### Which quantities support the interval calculation?

graph: supported. Targets: METPO:1000626.

Edges 6 to 8 use endpoints expressed in the same units. Their difference is 0.5 percentage points. The low NaCl delta category describes this calculation. It does not specify a tolerance threshold for all environmental salts.

### Can the estuary survey locate the growth limits of an isolate?

graph: supported. Targets: METPO:1000626.

All four edges of estuarine_salinity_and_relative_abundance describe the categories used in a single survey. Genome copies per million reads determine the distribution across station groups. The order of magnitude criterion concerns means across samples. Neither the mean nor the category supplies a growth curve.

### Did the authors identify a causal channel?

scope: concern. Targets: METPO:1000626.

The clades differed in several channel genes. The comparison leaves the effect of a single channel unresolved. The independent field study reports opposing patterns of water channel gene abundance in two phyla. A common causal path from transport to a narrow range would overstate both studies.

### What did the source and product checks cover?

provenance: supported. Targets: METPO:1000626.

A second XML parser confirmed the 26 excerpts. I compared the graphs and discussions with the generated page and the source inventory. The two representations of each figure and article belong to the same study. The history retains the limits of the earlier citations.

## Findings

### scope: The cellular basis and full survival interval remain open

minor / open / confirmed; issue key: stenohaline-range-and-survival.

The YX04-3 experiment covers two salinities. Its growth readout cannot establish the fraction of viable cells or the effect of a particular channel. The interval for SY-6 concerns NaCl and growth. Neither comparison identifies the boundaries of survival after salinity changes.

## Recommended Actions And Acceptance Checks

### check-evidence-for-range-and-survival

Review direct evidence for growth and survival over a wider salinity series in the same strain before attributing a limit to a channel or a pattern of field abundance.

- Identify strain, salt composition, timescale and readout.
- Keep reported survival separate from measurements of optical density.
- Require strain-specific evidence for a causal link between a protein and the tolerance interval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/stenohaline.yaml; Definition, parent, examples, both graphs and two open questions | supports | The culture comparisons address growth across salinities. The field classification uses a distribution of genome abundances. |
| previous | reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml; Related review of salinity breadth and the WH5701 comparison | supports | The euryhaline review identified a mismatch between the temperature key and the text. I checked the plot and both parts of the article again. |
| background | research/traits/environment/stenohaline-deep-research-falcon.md; Earlier report on stenohaline microorganisms | supports | The report identifies the two culture conditions and a proposed role for mechanosensitive channels. Its suggested mechanisms require evidence in the same organism. |
| paired | https://pmc-oa-opendata.s3.amazonaws.com/PMC9948718.1/PMC9948718.1.xml; PMID 36622156, growth methods and Results on the two isolates and channel genes | supports | Xia et al. used optical density to follow growth. Their survival statement applies to YX04-3. The channel comparison spans two clades. |
| supplement | https://pmc-oa-opendata.s3.amazonaws.com/PMC9948718.1/msystems.01106-22-s0003.docx; DOI 10.1128/msystems.01106-22.3, Figure S3A through E | supports | Panel A shows about 0.06 at 13 ppt and 0.51 at 32 ppt on day 9. Both curves rise through day 10 in panel B. The other panels concern HK05. |
| field | https://pmc-oa-opendata.s3.amazonaws.com/PMC11200988.1/PMC11200988.1.xml; PMID 38918820, Methods on relative abundance, Results on genome counts and Discussion of Figure 6 | supports | The study assigns 33, 36 and 44 genomes to the three stenohaline categories. Those genomes and 14 euryhaline genomes account for all 127. The pattern of COG0580 abundance differs across phyla. |
| series | https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/PMC12834511.1.xml; PMID 41587387, Methods on acclimation and RNA sampling, Results on the growth series | supports | RS9907 grew across the eight reported salinities at 28 °C. For WH5701 a cold condition that yielded a positive rate at 50 PSU proved unstable for the RNA comparison. |
| plot | https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/EMI4-18-e70273-g002.jpg; Figure 1a to d, growth rate, photochemical yield and temperature keys | supports | The growth rates are positive at both ends of the plotted series. The WH5701 key gives 28 and 20 °C while the caption gives 30 and 15 °C. |
| soil | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24523444&amp;retmode=xml; PMID 24523444, PubMed abstract, species and salt interval | supports | Han et al. report growth of SY-6 from 0 to 0.5% NaCl by weight per volume. The optimum of 0.01% lies within the interval. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1979153,69042,290398,2746&amp;retmode=xml; Archived NCBI taxonomy, entry 1979153 | supports | The entry matches the Synechococcus sp. YX04-3 name used in the culture study. |
| type | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=575322,1182451,718002,1520782,245174,75750&amp;retmode=xml; Archived NCBI taxonomy, entry 575322 | supports | The species name is Sphingomonas oligoaromativorans. The study identifies SY-6 as the type strain. |
| metpo | https://w3id.org/metpo/releases/2026-06-12/metpo.owl; METPO:1000626 and its direct superclass | supports | The direct parent is halophily preference. The definition includes a narrow range and inability to survive significant changes in environmental salt levels. |
| inventory | research/stenohaline-limits-sources-2026-12-28.json; Source list, observations, earlier edges and comparison of readouts | supports | The inventory accounts for all 16 prior edges and locates every excerpt in the archived sources. It separates individual growth observations from the rule for classifying genomes. |
| display | pages/traits/environment/stenohaline.html; Graphs, evidence, parent link and open questions | supports | Both examples and all twelve edges appear in the rendered page. The graph data preserve the evidence and scope notes. |

## Limits And Additional Notes

- The two tests for YX04-3 leave both salinity limits and the fraction of cells capable of recovery open.
- The SY-6 abstract reports a range in percent weight per volume. The full paper and underlying measurements were unavailable for this comparison.
- Figure 1 and the text disagree on the two WH5701 temperatures. A condition used for growth was replaced in the RNA comparison.
- The grouped abundance of a genome cannot establish the growth range of an isolate. The published counts were checked arithmetically. No raw metagenome reanalysis.
- Genome comparisons leave the effect of individual channels open. The earlier general references mmbr.00181-23 and femsml/uqad020 were not reverified here.
- The author checked the work against local records. Earlier sources outside the inventory remain unverified in this review. The product checker skipped 122 entries. The two optional priority failures also occur on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T042724Z-stenohaline-cultures-and-estuarine-genomes
kind: record
repository: CultureBotAI/TraitMech
title: Restricted salinity tolerance in cultures and genome distributions in an estuary
started_at: '2026-12-28T04:16:15Z'
finished_at: '2026-12-28T04:27:24Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived papers and figures with the
    committed record, checked the genome counts and verified the rendered graphs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The response of YX04-3 at two salinities and the narrow NaCl interval for
  SY-6 support different aspects of restricted tolerance. Wu et al. classified genomes
  by relative abundance. The studies leave the cause of the growth limits open.
scope:
  description: Check growth, survival and abundance evidence, identities, field classifications
    and proposed osmotic mechanisms.
  selection: The earlier graph combined the classification with general osmotic responses.
    Six edges lacked excerpts. A further excerpt needed verification against the original
    paper.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000626
  exclusions:
  - target: A single protein mechanism for restricted tolerance
    reason: The culture studies and field survey do not isolate a causal effect of
      a protein on the full tolerance interval.
source:
  git_revision: 7f3a907484a269e42e6107dfcf6750aa0b53f339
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
    sha256: 66f881c1ef239c640c25c724bf501815a5d18b22ad2efc2b6dfdfd507498249c
    role: context
  - path: app/dashboard/priority.json
    sha256: 9baa27c89ec6e95170e01a203c22ef9185b37c591e86cc604c0cc56df1e29d2b
    role: context
  - path: app/discussions/data.js
    sha256: 5051263c3f6ea1faa1f2dbb391a3cf284bfcfb4d3320e0d0e9b26c4474353155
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
  - path: dashboard/coverage.png
    sha256: c906c44dd3658bde9acc9c41d9a9cff16bb9e49048a6f84e958ad82626633041
    role: context
  - path: dashboard/index.html
    sha256: 3377a38c9e322a8db6c99e51cc322ebad165c9d576612a60076afd34c5b10a5a
    role: context
  - path: data/traits/environment/euryhaline.yaml
    sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
    role: context
  - path: data/traits/environment/extremely_halophilic.yaml
    sha256: c54d54c14733acd6966c29b5735544fc43c3e63e9999c83a058479a9cf843452
    role: context
  - path: data/traits/environment/growth_range_phenotype_with_numerical_limits.yaml
    sha256: ec6c64a86f0ac4a368063b0df4dcc0d7ea467da92ea7a54a08769f2330c02af8
    role: context
  - path: data/traits/environment/halophily_preference.yaml
    sha256: 3c478a6fc62a966b490ddb3ab315f1a70c64fd1e38cba2dd1e2d215c1c461f9e
    role: context
  - path: data/traits/environment/halotolerant.yaml
    sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
    role: context
  - path: data/traits/environment/moderately_halophilic.yaml
    sha256: 5aa10ed443ef04efdf6ab916190acc3c9064a5d72a020702c67b9aaf5c258fe4
    role: context
  - path: data/traits/environment/nacl_delta_high.yaml
    sha256: 530c6c9c382ea8d074721fdfd739274c791daa92fa59617dd03abd1b0f13b031
    role: context
  - path: data/traits/environment/nacl_delta_low.yaml
    sha256: e8d2845729d570ec62cac74315f293713e91310f74084eefc884b4f9f3f65676
    role: context
  - path: data/traits/environment/nacl_optimum.yaml
    sha256: 9e2bfb535f7a481a58be94b4eb3a1896f46ab592bf49bd3f60c87f506b1721f4
    role: context
  - path: data/traits/environment/nacl_optimum_low.yaml
    sha256: a9b900654e82cbcc49f3f87c6f85ed252e5ddeb80a2333f6ac0d63986b9fd953
    role: context
  - path: data/traits/environment/nacl_range.yaml
    sha256: 91d05d0176baec1c5c9455fab5e88d521fed53cba51d9a8c4e8b50761b6d1344
    role: context
  - path: data/traits/environment/salinity_phenotype_with_numerical_limits.yaml
    sha256: 0900a84c45baf9637658bac83c47fc61c46d41c021e672998d749bace25d801c
    role: context
  - path: data/traits/environment/slightly_halophilic.yaml
    sha256: fc707facd01680a564715a9343aa73611fa79f201cb42bab571602c4fd61ae02
    role: context
  - path: data/traits/environment/stenohaline.yaml
    sha256: 5e91a9bbdd419b06941ada9d1f22b8eee7ef3441bdbe906de26d1ec736f03cfd
    role: target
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
  - path: history/records/stenohaline/2026-08-26T100455Z-codex-c70b581.yaml
    sha256: 76e4b695ebb9fda4a04e474694f8f0918fe390db7bc5b4f36c7c38d56bf46314
    role: context
  - path: history/records/stenohaline/2026-12-28T042052Z-codex-c2ac81.yaml
    sha256: 6a7558178348cbfe30716a59f10f52df26898ba4aa2e37a66efdd16aa16034f6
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
    sha256: 6743ace8719aae50828fdde2960594b0d395c1ccd8fa5da4bc8000173698b6d7
    role: context
  - path: pages/category/ecology.html
    sha256: 1f2141e5801f1348ecc698a7879b50ab90d545437ddec4f44c47d4360852f158
    role: context
  - path: pages/category/environment.html
    sha256: 96c6c0abecc481c016249b10294b2340309398ceec8735d549099eef36ee4e60
    role: context
  - path: pages/category/genomics.html
    sha256: 4913ccecc2d7b9a88025a4f9f31ebc6668e8a9c66f89c1e8835107632fc1b1da
    role: context
  - path: pages/category/metabolism.html
    sha256: d376e9ff1a5c8e1860b42e409b6a06415c3b3777e774a62ac5de1fe823d7dd2d
    role: context
  - path: pages/category/morphology.html
    sha256: 0a0c93ba4144c4e5c96d65e08e0b50bc91e434c9e68a396c482600b50a2adfeb
    role: context
  - path: pages/category/observation.html
    sha256: 7c0cb1b58d6b6aa9a6779f2f0aeaa7335e7df32da8e371c71c72c04fdd9df7d1
    role: context
  - path: pages/category/other.html
    sha256: 001f987c224ff3dcb59ee99711ede36bb7238ffb6e01a6c94fb1fc54145e4f08
    role: context
  - path: pages/category/physiology.html
    sha256: ed82c1092cd599dceb230e8638c2deb9af51680e54709244dfbbccb44cf96eaf
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 531c3ef69c07ffb48fc5f9ca9d76a6a6c302240052737de04a6c2badee0cc52c
    role: context
  - path: pages/category/upper.html
    sha256: 235e5b5afee68b8dd98ef915d87095a914e5a2cb2bc395635b51fb3c2b0bdf31
    role: context
  - path: pages/data/traits.json
    sha256: b42b695ea35d0d2f5f1bad668684744fc366a1fc0c7149dd77027b5adf321128
    role: context
  - path: pages/graph.html
    sha256: 2dc6379718fa325eb47bf7f501d82ac0b828cbea6ac1abe48e527e6c27ac6f38
    role: context
  - path: pages/index.html
    sha256: 1f99425da9f49c2877efd899fc750a9e942c6749b8939508bc983d7315f7e46d
    role: context
  - path: pages/map.html
    sha256: 30df95e15db0820a2ae260e65a411bb4005c0ddd752db59db4b34efb2308550e
    role: context
  - path: pages/sequence-map.html
    sha256: e2b66271a85c9c9e1c72ccce0d6adf4b03c4b6b23eeb2e9eec3ba6e63fc6582a
    role: context
  - path: pages/traits/environment/halophily_preference.html
    sha256: 6f5e90c15de7c1082b8942e7276f19ae6e1170e118c6059ec6e1324a36986d3f
    role: context
  - path: pages/traits/environment/stenohaline.html
    sha256: af363b6d550490074a18adf594d920ea2a33d0dbc4a7d1e7a138735c6f14446e
    role: context
  - path: pages/umap.html
    sha256: 00bd84b2452c9906ea0f5b493fba161f5105a262f6c238b1d844e675ebb6fd27
    role: context
  - path: proposals/metpo_traitmech_v7/metpo_proposal_classes_robot.tsv
    sha256: 99e779afa894363b32966bd15415417035d246970aab02931ce896f37c910a73
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6c07309b9a830ad1278122dabb80be36d07c346f01712ed6e3b0f7863026113
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a5c6511b8d48f1a8d57e60e98f6839ba206675fa00770387bfc9cb685510af3b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9555a6bfadbd20b7158398c1bf2dc2ab72334d10760fe6791896083a435502d7
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 59ba8e288ada26ad52e48331f1568c1dc2cfd9a0f13a983570141c3805d7841f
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
  - path: research/delta_phenotype_with_numerical_limits-causal-sources-2026-12-19.json
    sha256: 3714fefef5cf7a23c2e3be81429fb9b89071618616b17c45680dc9b1119c9554
    role: context
  - path: research/euryhaline-breadth-research-2026-12-28.md
    sha256: eec436db6eb395d2e198b96ccd7cfc6a86cdc9aacef3dad9b56e5f51e76bcee5
    role: context
  - path: research/euryhaline-breadth-sources-2026-12-28.json
    sha256: a73fa396adc0496a5cf60482da80665c7b073a23ee945fda1dc9cb8dc41dcd4a
    role: context
  - path: research/extremely_halophilic-salt-research-2026-12-28.md
    sha256: 0127271cd5815ae30faf6047c85491a96e920907b64bb86ac9a176e51bd81837
    role: context
  - path: research/extremely_halophilic-salt-sources-2026-12-28.json
    sha256: cf063ed2c7affc5918d15885f55a07b24c8e175e28daff63959cd3b9e9058b3b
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
  - path: research/nacl_delta_low-causal-research-2026-12-19.md
    sha256: 4c6ce90369c716f4d4677334bc924fd46a3bef286c8f9bbabe7070a4f5dc0d52
    role: context
  - path: research/nacl_delta_low-causal-sources-2026-12-19.json
    sha256: 59f31d306be46d32852b492da924feabc047ab13650a44eb2c1fb0eb9be8c698
    role: context
  - path: research/nacl_optimum_low-causal-research-2026-12-19.md
    sha256: fb11c500fc25b0400b6ac8e9a7cf86c4528f0161f4eb4c4bcb553a7e7fb2e590
    role: context
  - path: research/nacl_optimum_low-causal-sources-2026-12-19.json
    sha256: d6d4d4296dfd9b4ca4f42347a4fca07f513f8440c18f046aae0facab0e7a47e1
    role: context
  - path: research/nacl_range-causal-sources-2026-12-19.json
    sha256: d274660001e177e55e64cc58cdb28c85a9e271bbb17fd76ad1c445f4061e4fe0
    role: context
  - path: research/non_halophilic-growth-research-2026-12-28.md
    sha256: e60e4ece2e5ff3d16d410427539a6f8da0b77c9df4ef9e74ea165988f94fbf51
    role: context
  - path: research/non_halophilic-growth-sources-2026-12-28.json
    sha256: 4a2c56baf5f7ab9a332a497e47f59c6c88f168850ea477aff58e817a2635f43a
    role: context
  - path: research/salinity_phenotype_with_numerical_limits-causal-research-2026-12-19.md
    sha256: 99d2e91785c656a77b7ad9b731f854c40bb70906f15379b106ac0c33c2db5f49
    role: context
  - path: research/salinity_phenotype_with_numerical_limits-causal-sources-2026-12-19.json
    sha256: fd6b7f56a8bb919a7628e491441e2cb3009d237850d5e8068035b3768b032b6d
    role: context
  - path: research/slightly_halophilic-growth-research-2026-12-28.md
    sha256: ed902b14fd3dfec918c881803d60d47338dbb11eff92ba5d3fe02a73f93437d4
    role: context
  - path: research/slightly_halophilic-growth-sources-2026-12-28.json
    sha256: cb43489beb493a66ec19c88272ddca512a7e345a3f30c82255cf4288dd1ffcfb
    role: context
  - path: research/stenohaline-limits-research-2026-12-28.md
    sha256: 371290e94d09d11306132c8b24d9656f596f9b5515ab4e4fc3d8f0892e4b03fc
    role: context
  - path: research/stenohaline-limits-sources-2026-12-28.json
    sha256: f347a911a4f21e6bf5dc92f443b29b81da5e0f29ba3c0d2daeeec8d8bc5f6aa7
    role: context
  - path: research/temperature_delta-causal-sources-2026-12-19.json
    sha256: 107b9a553711eca998f25507d4711b0e0ae54a5239c2164914c4c73a56262164
    role: context
  - path: research/traits/environment/stenohaline-deep-research-falcon.md
    sha256: eda4a2f2874a4e1b2c6779db6fc388a4b53ea598aafd202595112558f7d96121
    role: context
  - path: reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.md
    sha256: cba3cbcad57bf392df134c3c7873b0192963476633c2fc421875c727ef53eed8
    role: context
  - path: reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml
    sha256: 9322ec5b5792fd48eb10ef4e1f129b863b7dcfe6a780ff3be8d019f59cdd557d
    role: context
  - path: reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.md
    sha256: 4d64960133889ecf14ee907a29caaf7f6f7131a9d1411dcc770e3a1076b0c5c4
    role: context
  - path: reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml
    sha256: 9d62346454e0d11f3809ed1ed02df88077e3acbaeadffaa4572095d6198ab3f6
    role: context
  - path: reviews/structured/20261228T030000Z-moderate-halophily-and-ectoine/review.yaml
    sha256: 0c9e9e20bce7c1ef80cdc550eb8ef6a3f2a53dd529eaa940d25d2310323f0313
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
  target_id: METPO:1000626
  path: data/traits/environment/stenohaline.yaml
  label: stenohaline
  ownership_note: Check breadth of growth in marine cyanobacteria against the strain
    comparisons, salinity series, field evidence and causal claims about osmotic responses.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - METPO:1000626
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about the limits of survival
    evidence and the interpretation of field abundance.
  target_ids:
  - METPO:1000626
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000626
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
  - METPO:1000626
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
  - METPO:1000626
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000626
  command: just validate data/traits/environment/stenohaline.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000626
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
  - METPO:1000626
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
  - METPO:1000626
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000626
  command: just validate-strict data/traits/environment/stenohaline.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 996 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000626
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
  - METPO:1000626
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
  - METPO:1000626
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 26 excerpts matched 15 passages in four publications. The inventory
    accounts for 16 earlier edges, the earlier evidence entry and the existing example.
  target_ids:
  - METPO:1000626
  command: Reparse the XML and check figure captions, units and the genome totals
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page shows twelve nodes across two graphs, twelve edges and
    two examples. The check covered the HTML and embedded data. It did not exercise
    browser interactions.
  target_ids:
  - METPO:1000626
  command: Compare the generated graphs and discussion text with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 996 examples resolved. The 88 existing label differences elsewhere
    are unchanged. Both example names agree with the archived taxonomy.
  target_ids:
  - METPO:1000626
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000626
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 166 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000626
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
  - METPO:1000626
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the row for the selected record changed. The revised record now has
    twelve nodes and twelve edges and moved from CURATE_ROOT to ALREADY_DEEP. Both
    revisions yield the same 20 pH and salinity recommendations and both fail the
    same assertions.
  target_ids:
  - METPO:1000626
  command: Compare the priority data and repeat both failed assertions on the parent
    and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/stenohaline.yaml
  locator: Definition, parent, examples, both graphs and two open questions
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The culture comparisons address growth across salinities. The field classification
    uses a distribution of genome abundances.
  snapshot_sha256: 5e91a9bbdd419b06941ada9d1f22b8eee7ef3441bdbe906de26d1ec736f03cfd
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml
  locator: Related review of salinity breadth and the WH5701 comparison
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The euryhaline review identified a mismatch between the temperature key
    and the text. I checked the plot and both parts of the article again.
  snapshot_sha256: 9322ec5b5792fd48eb10ef4e1f129b863b7dcfe6a780ff3be8d019f59cdd557d
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/stenohaline-deep-research-falcon.md
  locator: Earlier report on stenohaline microorganisms
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The report identifies the two culture conditions and a proposed role for
    mechanosensitive channels. Its suggested mechanisms require evidence in the same
    organism.
  snapshot_sha256: eda4a2f2874a4e1b2c6779db6fc388a4b53ea598aafd202595112558f7d96121
- evidence_id: paired
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9948718.1/PMC9948718.1.xml
  locator: PMID 36622156, growth methods and Results on the two isolates and channel
    genes
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: Xia et al. used optical density to follow growth. Their survival statement
    applies to YX04-3. The channel comparison spans two clades.
  snapshot_sha256: f28275571d51960e2e0f1bc0ab89e02fe7bfffd47827030e2ee76caf40776765
- evidence_id: supplement
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9948718.1/msystems.01106-22-s0003.docx
  locator: DOI 10.1128/msystems.01106-22.3, Figure S3A through E
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: Panel A shows about 0.06 at 13 ppt and 0.51 at 32 ppt on day 9. Both curves
    rise through day 10 in panel B. The other panels concern HK05.
  snapshot_sha256: d59462c749fda1f78373a8f8c6bb05d1cb04fbbe9916d29d2c691d1fdb601dfd
- evidence_id: field
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11200988.1/PMC11200988.1.xml
  locator: PMID 38918820, Methods on relative abundance, Results on genome counts
    and Discussion of Figure 6
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The study assigns 33, 36 and 44 genomes to the three stenohaline categories.
    Those genomes and 14 euryhaline genomes account for all 127. The pattern of COG0580
    abundance differs across phyla.
  snapshot_sha256: 380bcc5d8982298ff7de2e32f01b4b93768a046d026a0460de8dabac54948250
- evidence_id: series
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/PMC12834511.1.xml
  locator: PMID 41587387, Methods on acclimation and RNA sampling, Results on the
    growth series
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: RS9907 grew across the eight reported salinities at 28 °C. For WH5701 a
    cold condition that yielded a positive rate at 50 PSU proved unstable for the
    RNA comparison.
  snapshot_sha256: 772bb795d709d2e7351b6567d624d614ed08e0d4d9dd7f2f5a140396f39a5f33
- evidence_id: plot
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/EMI4-18-e70273-g002.jpg
  locator: Figure 1a to d, growth rate, photochemical yield and temperature keys
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The growth rates are positive at both ends of the plotted series. The WH5701
    key gives 28 and 20 °C while the caption gives 30 and 15 °C.
  snapshot_sha256: ab9910ee2b562ce80c8d66ecdbdf73f99c974dada4a1bff6cc1fc0c1bc19ff43
- evidence_id: soil
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24523444&retmode=xml
  locator: PMID 24523444, PubMed abstract, species and salt interval
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: Han et al. report growth of SY-6 from 0 to 0.5% NaCl by weight per volume.
    The optimum of 0.01% lies within the interval.
  snapshot_sha256: 4f1e5beba7bcedd9ddc2c55c8d625a5ccd5942ff8f9619568bb45658e589c49b
- evidence_id: names
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1979153,69042,290398,2746&retmode=xml
  locator: Archived NCBI taxonomy, entry 1979153
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The entry matches the Synechococcus sp. YX04-3 name used in the culture
    study.
  snapshot_sha256: 69e08716f6ef9895959fad9d597aee178319500f001fb978491adabd4a4b0f01
- evidence_id: type
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=575322,1182451,718002,1520782,245174,75750&retmode=xml
  locator: Archived NCBI taxonomy, entry 575322
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The species name is Sphingomonas oligoaromativorans. The study identifies
    SY-6 as the type strain.
  snapshot_sha256: ff3802019e0e2390daddaaa74529c14298b68ee52c2178b820d6ad74fa3b9051
- evidence_id: metpo
  kind: database
  reference: https://w3id.org/metpo/releases/2026-06-12/metpo.owl
  locator: METPO:1000626 and its direct superclass
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The direct parent is halophily preference. The definition includes a narrow
    range and inability to survive significant changes in environmental salt levels.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: inventory
  kind: record_content
  reference: research/stenohaline-limits-sources-2026-12-28.json
  locator: Source list, observations, earlier edges and comparison of readouts
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: The inventory accounts for all 16 prior edges and locates every excerpt
    in the archived sources. It separates individual growth observations from the
    rule for classifying genomes.
  snapshot_sha256: f347a911a4f21e6bf5dc92f443b29b81da5e0f29ba3c0d2daeeec8d8bc5f6aa7
- evidence_id: display
  kind: record_content
  reference: pages/traits/environment/stenohaline.html
  locator: Graphs, evidence, parent link and open questions
  accessed_at: '2026-12-28T04:27:24Z'
  support: supports
  summary: Both examples and all twelve edges appear in the rendered page. The graph
    data preserve the evidence and scope notes.
  snapshot_sha256: af363b6d550490074a18adf594d920ea2a33d0dbc4a7d1e7a138735c6f14446e
assessments:
- assessment_id: identity
  area: identity
  topic: What does the term cover?
  outcome: supported
  summary: The label, definition and direct parent agree with the ontology. The term
    distinguishes a narrow range from a low optimum. The ecological definition does
    not impose a common numerical threshold for different salts.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - metpo
  - field
  - record
- assessment_id: examples
  area: grounding
  topic: What do the two examples establish?
  outcome: supported
  summary: YX04-3 illustrates the response at one lower salinity. SY-6 provides a
    narrow growth interval. The species names match the archived taxonomy. The references
    leave the full survival response unresolved in both cases.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - paired
  - names
  - soil
  - type
  - record
- assessment_id: culture
  area: graph
  topic: How do the growth observations bear on survival?
  outcome: supported
  summary: In stenohaline_narrow_salinity_tolerance, edges 1 to 3 separate an optical
    density curve from the interpretation of viability. The strain comparison uses
    the same two salinities. Panel A ends a day earlier than panel B. Panels C to
    E cannot establish photochemical failure in YX04-3.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - paired
  - supplement
  - record
- assessment_id: acclimation
  area: evidence
  topic: Does a growth peak establish narrow tolerance?
  outcome: supported
  summary: Edges 4 and 5 distinguish growth rates over a series from the position
    of a peak. The positive growth rates for RS9907 at 15 and 50 PSU constrain the
    interpretation of the maximum at 36 PSU. The WH5701 results support a broad interval
    despite the inconsistent temperature labels. The RNA sample substitution leaves
    the growth data intact.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - series
  - plot
  - previous
- assessment_id: interval
  area: graph
  topic: Which quantities support the interval calculation?
  outcome: supported
  summary: Edges 6 to 8 use endpoints expressed in the same units. Their difference
    is 0.5 percentage points. The low NaCl delta category describes this calculation.
    It does not specify a tolerance threshold for all environmental salts.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - soil
  - metpo
  - record
- assessment_id: abundance
  area: graph
  topic: Can the estuary survey locate the growth limits of an isolate?
  outcome: supported
  summary: All four edges of estuarine_salinity_and_relative_abundance describe the
    categories used in a single survey. Genome copies per million reads determine
    the distribution across station groups. The order of magnitude criterion concerns
    means across samples. Neither the mean nor the category supplies a growth curve.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - field
  - inventory
  - record
- assessment_id: causation
  area: scope
  topic: Did the authors identify a causal channel?
  outcome: concern
  summary: The clades differed in several channel genes. The comparison leaves the
    effect of a single channel unresolved. The independent field study reports opposing
    patterns of water channel gene abundance in two phyla. A common causal path from
    transport to a narrow range would overstate both studies.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - paired
  - field
  - background
  - inventory
- assessment_id: review
  area: provenance
  topic: What did the source and product checks cover?
  outcome: supported
  summary: A second XML parser confirmed the 26 excerpts. I compared the graphs and
    discussions with the generated page and the source inventory. The two representations
    of each figure and article belong to the same study. The history retains the limits
    of the earlier citations.
  target_ids:
  - METPO:1000626
  evidence_ids:
  - inventory
  - display
  - record
findings:
- finding_id: scope
  issue_key: stenohaline-range-and-survival
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The cellular basis and full survival interval remain open
  description: The YX04-3 experiment covers two salinities. Its growth readout cannot
    establish the fraction of viable cells or the effect of a particular channel.
    The interval for SY-6 concerns NaCl and growth. Neither comparison identifies
    the boundaries of survival after salinity changes.
  target_ids:
  - METPO:1000626
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#stenohaline-limits-and-recovery
  - discussions#stenohaline-abundance-and-tolerance
  evidence_ids:
  - record
  - metpo
  - paired
  - supplement
  - field
  - soil
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/stenohaline.yaml
    role: authoritative trait record
actions:
- action_id: check-evidence-for-range-and-survival
  description: Review direct evidence for growth and survival over a wider salinity
    series in the same strain before attributing a limit to a channel or a pattern
    of field abundance.
  finding_ids:
  - scope
  target_ids:
  - METPO:1000626
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/stenohaline.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify strain, salt composition, timescale and readout.
  - Keep reported survival separate from measurements of optical density.
  - Require strain-specific evidence for a causal link between a protein and the tolerance
    interval.
links:
- research/stenohaline-limits-sources-2026-12-28.json
- research/stenohaline-limits-research-2026-12-28.md
- history/records/stenohaline/2026-12-28T042052Z-codex-c2ac81.yaml
- data/traits/environment/euryhaline.yaml
- research/euryhaline-breadth-sources-2026-12-28.json
- research/traits/environment/stenohaline-deep-research-falcon.md
- reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml
- research/euryhaline-breadth-research-2026-12-28.md
- research/nacl_delta_low-causal-sources-2026-12-19.json
limitations:
- The two tests for YX04-3 leave both salinity limits and the fraction of cells capable
  of recovery open.
- The SY-6 abstract reports a range in percent weight per volume. The full paper and
  underlying measurements were unavailable for this comparison.
- Figure 1 and the text disagree on the two WH5701 temperatures. A condition used
  for growth was replaced in the RNA comparison.
- The grouped abundance of a genome cannot establish the growth range of an isolate.
  The published counts were checked arithmetically. No raw metagenome reanalysis.
- Genome comparisons leave the effect of individual channels open. The earlier general
  references mmbr.00181-23 and femsml/uqad020 were not reverified here.
- The author checked the work against local records. Earlier sources outside the inventory
  remain unverified in this review. The product checker skipped 122 entries. The two
  optional priority failures also occur on the parent revision.
tags:
- microbiology
- salinity
- estuary
- growth
```
