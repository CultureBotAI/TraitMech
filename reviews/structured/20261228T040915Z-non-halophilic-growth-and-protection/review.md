# Low salt optima, viable counts and osmotic protection

- Review: 20261228T040915Z-non-halophilic-growth-and-protection
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T03:57:21Z
- Finished UTC: 2026-12-28T04:09:15Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

TAPY6 grew best without NaCl and SY-6 at a low positive concentration. A separate comparison ranks viable counts in four media. Peptide use and ectoine accumulation illustrate osmotic protection. The cause of the low optima remains open.

## Scope And Provenance

Check growth endpoints, salt conventions, example identities and the limits of osmoprotection as evidence of a preferred concentration.

Selection: The earlier graph had three disconnected components. Four edges lacked excerpts. One example cited a genome paper. The selected articles distinguish optima from growth intervals and viable counts.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 99f367e1721ed26037770e1f3e3445d69d8069e8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000624 | data/traits/environment/non_halophilic.yaml | maintained | non halophilic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000624 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000624 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000624 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000624 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000624 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000624 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000624 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000624 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000624 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | METPO:1000624 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000624 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000624 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000624 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000624 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000624 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000624 | The discussion index gained two open questions about measurement of salt preference and the causes of low salt optima. |
| validate history | passed | True | METPO:1000624 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000624 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000624 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000624 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000624 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000624 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000624 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000624 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000624 | All 995 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000624 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000624 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000624 | All 30 excerpts matched twelve passages. The inventory accounts for the ten earlier edges, three earlier evidence entries and two original examples. |
| rendered | passed | True | METPO:1000624 | The generated page shows nineteen nodes across two graphs, twenty-one edges and three examples. The check covered the HTML and embedded data. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000624 | All 995 examples resolved. The 88 existing label differences elsewhere are unchanged. All three example names agree with the archived taxonomy. |
| qc | passed | True | METPO:1000624 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000624 | All 163 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000624 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000624 | Only the row for the selected record changed. The revised record now has nineteen nodes and twenty-one edges and moved from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### Does the definition impose a fixed salt threshold?

identity: supported. Targets: METPO:1000624.

The definition, direct parent and synonym agree with METPO. A numerical low optimum is a related measurement. BactoTraits uses an inclusive 1% boundary. The soil study uses a value below 2%. Neither convention replaces the qualitative definition.

### Which strain assignments can be checked?

grounding: supported. Targets: METPO:1000624.

The two type strain designations agree with the taxonomy records. The Escherichia coli example identifies BW25113 in the note and uses a species identifier. The updated name for QX-1 appears in the contrast only.

### Do the edges distinguish requirement from preference?

graph: supported. Targets: METPO:1000624.

In growth_without_a_preference_for_elevated_salinity, edges 2 to 7 separate the interval and optimum. The upper endpoint for SY-6 is fifty times its optimum. Edge 11 concerns failure of QX-1 to grow without NaCl. Growth at zero alone does not determine the concentration at which growth peaks.

### What did the viable counts measure?

evidence: concern. Targets: METPO:1000624.

Edges 8 and 9 in the growth graph rank viable counts at a single time. Zero refers to the supplement. The data leave both the total concentration and the maximum growth rate unresolved.

### Can the soil isolates provide additional numerical examples?

scope: concern. Targets: METPO:1000624.

Five grams per litre equals half a gram per 100 mL. The Results describe an upper endpoint ten times as large. The text reports different times for the three isolates. The figure cited in the Discussion has the temperature caption. No isolate from this comparison was promoted.

### What do the two osmotic responses establish?

graph: concern. Targets: METPO:1000624.

Edges 5 and 6 of non_halophilic_salt_stress_response relate ectoine to the halophile. Edges 7 to 10 address uptake of peptides, release of proline and protection. Those processes can help cells withstand stress. They do not establish the cause of a low optimum in the three examples. Both graphs retain observational scope.

### Does the genome citation support a Bacillus example?

evidence: concern. Targets: METPO:1000624.

The recorded title identifies a genome paper. Its phenotype evidence was not verified. The osmoprotection paper supports peptide use but does not close this gap. The earlier Bacillus example was removed and the archive retains the reason.

### How were the source claims checked?

provenance: supported. Targets: METPO:1000624.

A separate parser located the thirty excerpts in twelve archived passages. The inventory lists the ten prior edges and decisions on all five earlier record and example citations. The generated page and both embedded graphs agree with the record.

## Findings

### scope: The cause of the low optima remains open

minor / open / confirmed; issue key: non-halophilic-growth-optima-and-protection.

Two type strain descriptions supply optima. The viable count comparison ranks four media. The osmotic protection studies concern different organisms and cannot establish what sets the optima in the two type strains.

## Recommended Actions And Acceptance Checks

### check-direct-evidence-of-preference

Check strain-specific evidence linking a physiological process to a low salt optimum. Resolve the concentration scale in the soil study before considering its isolates as additional examples.

- Separate measured total salt from the amount added.
- Distinguish an optimum from an upper endpoint and from a final viable count.
- Require direct evidence for the proposed cause in the organism whose optimum is reported.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/non_halophilic.yaml; Definition, parent, examples and both graphs | supports | The record compares the salinity for optimal growth with the concentrations at which growth is possible. The second graph distinguishes protection from salt preference. |
| previous | reviews/structured/20261228T034606Z-extreme-halophily-and-solute-measurements/review.yaml; Related review of growth limits and the optimum of extreme halophiles | supports | The distinction between a growth interval and an optimum also applies here. The related record uses a different criterion for membership. |
| background | research/traits/environment/non_halophilic-deep-research-falcon.md; Earlier report on non-halophilic organisms | supports | The report provided leads for osmotic responses. Its suggested mechanisms require separate support in the organisms used as examples. |
| fresh | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=30320544&amp;retmode=xml; PMID 30320544, indexed abstract, type strain and optimum | supports | Sheu et al. place the optimum of Flavobacterium riviphilum TAPY6 in the absence of NaCl. |
| soil | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24523444&amp;retmode=xml; PMID 24523444, indexed abstract, interval and optimum | supports | Sphingomonas oligoaromativorans SY-6 grew between 0 and 0.5% NaCl with an optimum of 0.01% by weight per volume. |
| counts | https://pmc-oa-opendata.s3.amazonaws.com/PMC8415458.1/PMC8415458.1.xml; PMC8415458, Bacterial Growth and Figure 2B caption | supports | The highest viable count in Escherichia coli BW25113 at 24 hours occurred without extra NaCl. The caption reports three independent replicates and log-transformed colony counts. |
| fungi | https://pmc-oa-opendata.s3.amazonaws.com/PMC6563132.1/PMC6563132.1.xml; PMC6563132, Introduction, salt requirements and osmotic stress | supports | The authors describe fungi that tolerate high salinity while growing best without salt. They discuss hydrophilic solutes in the response to osmotic stress. |
| kyto | https://pmc-oa-opendata.s3.amazonaws.com/PMC3035214.1/PMC3035214.1.xml; PMC3035214, Table 1, Salinity and attribution to reference 1 | supports | The table describes Kytococcus sedentarius 541 as nonhalophilic with growth up to 10% NaCl. The entry explicitly attributes that information to an earlier source. |
| cutoffs | https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml; PMC12966283, Table 1, salinity rows | supports | BactoTraits separates the optimum and the preference class and uses an inclusive 1% boundary for non-halophily. |
| units | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML; PMC8286177, Methods, Results, captions of Figures 5 and 6 and Discussion | supports | The detailed Methods end at 5.0 g/L but the Results describe growth up to 5%. The Discussion cites Figure 5 for salinity and uses a cutoff below 2% for nonhalophiles. Figure 6 has the NaCl caption. |
| contrast | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=33860341&amp;retmode=xml; PMID 33860341, QX-1 abstract, salt requirement | supports | Growth of QX-1 required NaCl and peaked at 7%. The isolate supplies an explicit contrast with low salt optima. |
| proline | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=23144141&amp;retmode=xml; PMID 23144141, abstract, osmotic response of Bacillus subtilis | supports | Protection by several peptides depended on import and cleavage. The study distinguishes proline at the amino terminus from other placements. Its abstract gives no salt optimum. |
| ectoine | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20849449&amp;retmode=xml; PMID 20849449, abstract, Halomonas elongata DSM 2581 | supports | The authors call the organism halophilic and describe accumulation of ectoine at high salinity. The minimum requirement remains open. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&amp;retmode=xml; Archived NCBI taxonomy response, species 1834036, 562, 1423 and 2729617 | supports | The names agree with the first and third examples at species level. The response lists strain TAPY6 and records the synonym Halomonas maris for Vreelandella maris. |
| type | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=575322,1182451,718002,1520782,245174,75750&amp;retmode=xml; Archived NCBI taxonomy, species 575322, type material | supports | Strain SY-6 and KACC 12948 occur in the species entry for Sphingomonas oligoaromativorans. |
| genome | https://rest.uniprot.org/uniprotkb/O34645.json; UniProtKB O34645, citation with PMID 9384377 | supports | The citation title identifies the genome study. The citation metadata alone does not supply a growth optimum for Bacillus subtilis. |
| metpo | https://w3id.org/metpo/releases/2026-06-12/metpo.owl; METPO:1000624, definition, related synonym and direct superclass | supports | The direct parent is halophily preference. The definition states that elevated salt is neither required nor preferred for growth. It supplies no numerical cutoff. |
| inventory | research/non_halophilic-growth-sources-2026-12-28.json; References, earlier graph and calculations | supports | The inventory records the decision on each previous edge, the original units and the converted concentrations. It distinguishes the earlier references checked as abstracts from those that remain unresolved. |
| display | pages/traits/environment/non_halophilic.html; Embedded graphs, hierarchy and discussions | supports | The page links to the direct parent and shows the three examples, two comparisons and two open questions. |

## Limits And Additional Notes

- Two type strain abstracts give the optima, without complete growth curves or measurement errors.
- The numerical cutoffs vary across sources. The conflicting soil study units remain unresolved.
- The E. coli readout ranks viable counts in one comparison. No independent review of the original images or raw data.
- The salt preference of B. subtilis and the earlier citations PMID 11583854, JB.00778-11 and mmbr.00181-23 need primary verification.
- The osmotic protection studies do not establish the basis of non-halophily in the three examples.
- The author checked the work against local records. Earlier sources outside the inventory remain unverified in this review. The product checker skipped 122 entries. The two optional priority failures also occur on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T040915Z-non-halophilic-growth-and-protection
kind: record
repository: CultureBotAI/TraitMech
title: Low salt optima, viable counts and osmotic protection
started_at: '2026-12-28T03:57:21Z'
finished_at: '2026-12-28T04:09:15Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived observations with the committed
    record, checked the unit conversions by a second calculation and verified the
    rendered graphs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: TAPY6 grew best without NaCl and SY-6 at a low positive concentration. A
  separate comparison ranks viable counts in four media. Peptide use and ectoine accumulation
  illustrate osmotic protection. The cause of the low optima remains open.
scope:
  description: Check growth endpoints, salt conventions, example identities and the
    limits of osmoprotection as evidence of a preferred concentration.
  selection: The earlier graph had three disconnected components. Four edges lacked
    excerpts. One example cited a genome paper. The selected articles distinguish
    optima from growth intervals and viable counts.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000624
  exclusions:
  - target: A shared molecular explanation of low salt preference
    reason: The studies concern different organisms and do not establish one pathway
      across the class.
source:
  git_revision: 99f367e1721ed26037770e1f3e3445d69d8069e8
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
    sha256: b44a2c2c343ca9bfd0ea5f5996246da7b83ec640f8caf3c176ccb037ee8d1d03
    role: context
  - path: app/dashboard/priority.json
    sha256: cb804a5855dde7b84a23ffbe02e567ad460af4d748c1001fbd23d2cd35e3dbf9
    role: context
  - path: app/discussions/data.js
    sha256: fc952bbae28cebb258d6b2fa4f4b88bb5cdbe4d7dfc2ba13abdc12e3b4e6f737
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
    sha256: 57256831d620e1a4172202987c2a68d30c5276ee6e8008c10dc30132eee03a83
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
    role: context
  - path: data/traits/environment/nacl_delta_high.yaml
    sha256: 530c6c9c382ea8d074721fdfd739274c791daa92fa59617dd03abd1b0f13b031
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
  - path: data/traits/environment/non_halophilic.yaml
    sha256: 9548c78da43fe093b1063fc193371f80b3842e072e02ebe6300ca8b726f0c3e3
    role: target
  - path: data/traits/environment/salinity_phenotype_with_numerical_limits.yaml
    sha256: 0900a84c45baf9637658bac83c47fc61c46d41c021e672998d749bace25d801c
    role: context
  - path: data/traits/environment/slightly_halophilic.yaml
    sha256: fc707facd01680a564715a9343aa73611fa79f201cb42bab571602c4fd61ae02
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
  - path: history/records/non_halophilic/2026-10-03T171053Z-codex-5ed01d.yaml
    sha256: 3743269b1284c9faa41eac09b93bc2974405447be04124c09098a5d9e7a36ab3
    role: context
  - path: history/records/non_halophilic/2026-12-28T040244Z-codex-4dfb4f.yaml
    sha256: 68c5de076cbe7e796fbf4e67cf314474617aed4f986a6b14e3fb078ea5da60e3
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
    sha256: bf68115fad1bb8bb9f631920c1dbffcbbe20af894a6609f8fec57b35db6c114e
    role: context
  - path: pages/category/ecology.html
    sha256: c437c8f7eab5616e10917a82f3bbf47599a866ced42686482c71cd597ff52485
    role: context
  - path: pages/category/environment.html
    sha256: dbe8fc9ac113aa232207e7781c27571893af29ef4ccefe407fb702273213dbd0
    role: context
  - path: pages/category/genomics.html
    sha256: ac856bf2912a4be73807d1a8836ff686b077ff187e82d4d47c17a97709fd0db1
    role: context
  - path: pages/category/metabolism.html
    sha256: 66cdc302e5bf88440c31a07a817b2a1b4bc0068ca19a56d8f9066525e825fdb5
    role: context
  - path: pages/category/morphology.html
    sha256: 2f87dbc3081d6343d6c977fefa071bb020b5916dfc781946d3bbdb2a779d3bee
    role: context
  - path: pages/category/observation.html
    sha256: c0b738bc9a55cc8540a4f6fd1eb29c238c5a0c82a03a0686b99b3d8d48c5bf28
    role: context
  - path: pages/category/other.html
    sha256: 0e389f978154b023ce9c5be69af3f4766f277da692e072a4a5d661d35495504f
    role: context
  - path: pages/category/physiology.html
    sha256: 4b3148e6c25d29491240def115239e45705b343de221cf21fdce15e1427563c1
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 42f05de464f0911df7b4b26f8a05dcfc92bbcd82343426305ea46ccbffc9284f
    role: context
  - path: pages/category/upper.html
    sha256: c2688482c3b2c7259ba53b8ef90b6896d5ea67cba68663cc3554e4abbc3eaa21
    role: context
  - path: pages/data/traits.json
    sha256: 593875684e356a3194ad012f49645fafa69ee4e8d9a8ebd7114d7602705b2667
    role: context
  - path: pages/graph.html
    sha256: 95d99f47d2522c7ac9b7966094fcf5f4540af04da437e1500c7075469c08a9b7
    role: context
  - path: pages/index.html
    sha256: 6fae3d1dfdd34a1729ae8ef6c2861b8f9f31340bae899f0308c4750b881e20bf
    role: context
  - path: pages/map.html
    sha256: 1ab60fe2a2102a2720c031716388c87b3d812ea1aedd381c1ae5266009c1ddb1
    role: context
  - path: pages/sequence-map.html
    sha256: 002ffd5dc50c5414d53cf8d7efd1dc3772d41071f7d30263450f537e8e692717
    role: context
  - path: pages/traits/environment/halophily_preference.html
    sha256: 6f5e90c15de7c1082b8942e7276f19ae6e1170e118c6059ec6e1324a36986d3f
    role: context
  - path: pages/traits/environment/non_halophilic.html
    sha256: a1ba6e4082ae5c9bff0ffd1dfbf58d3a07fe3b0919100695e08c4cee254a0a42
    role: context
  - path: pages/umap.html
    sha256: 6cfd082733052a8cce60f6bd36cab26163222608bf134671b4f005f4cf01730c
    role: context
  - path: proposals/metpo_traitmech_v7/metpo_proposal_classes_robot.tsv
    sha256: 99e779afa894363b32966bd15415417035d246970aab02931ce896f37c910a73
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 323e969a1dc762e47918a2670ed395eaf5bba0913908f9980765d031b23dcb87
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 296d2dfcde2541efb431f2a214b66fb8cecc929a45ef7f149af4ef6070aed63a
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 50380b0eeb974994fde62cde3d8bd465eac9674ae8b44e8ac7c46754edcfc69d
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a3b84c4cb2534d917ff099a7673f27e99d9865b96e6b1431ca7c6e89be9f9712
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c686bb2a518f4dda58f00a1e767644d6c748d88ae32bbfaeab81b1811f8ab570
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
  - path: research/temperature_delta-causal-sources-2026-12-19.json
    sha256: 107b9a553711eca998f25507d4711b0e0ae54a5239c2164914c4c73a56262164
    role: context
  - path: research/traits/environment/non_halophilic-deep-research-falcon.md
    sha256: 515dbec3b058e39fd9ac811392d4d97989e30da65fca1274e2a9eff35a5d772e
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
  - path: reviews/structured/20261228T034606Z-extreme-halophily-and-solute-measurements/review.md
    sha256: cdd22fb01288b4dc56de7048b37b5b0b78c61b9062d3d8ad94ed8fe07b068cc0
    role: context
  - path: reviews/structured/20261228T034606Z-extreme-halophily-and-solute-measurements/review.yaml
    sha256: e942e35d6c6d7392fcfa48aacada6ccf4ccd41db2a4b6608a4892330853e3236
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
  target_id: METPO:1000624
  path: data/traits/environment/non_halophilic.yaml
  label: non halophilic
  ownership_note: Compare direct evidence of low salinity optima with no added salt
    controls, growth in salt and protection under osmotic stress. Verify taxonomy,
    growth readouts and the claim made by each edge.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - METPO:1000624
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about measurement of salt
    preference and the causes of low salt optima.
  target_ids:
  - METPO:1000624
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000624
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
  - METPO:1000624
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
  - METPO:1000624
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000624
  command: just validate data/traits/environment/non_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000624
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
  - METPO:1000624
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
  - METPO:1000624
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000624
  command: just validate-strict data/traits/environment/non_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 995 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000624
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
  - METPO:1000624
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
  - METPO:1000624
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 30 excerpts matched twelve passages. The inventory accounts for the
    ten earlier edges, three earlier evidence entries and two original examples.
  target_ids:
  - METPO:1000624
  command: Reparse the XML, compare the measured endpoints and check the units and
    figure references
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page shows nineteen nodes across two graphs, twenty-one edges
    and three examples. The check covered the HTML and embedded data. It did not exercise
    browser interactions.
  target_ids:
  - METPO:1000624
  command: Compare the generated graphs and discussion text with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 995 examples resolved. The 88 existing label differences elsewhere
    are unchanged. All three example names agree with the archived taxonomy.
  target_ids:
  - METPO:1000624
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000624
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 163 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000624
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
  - METPO:1000624
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the row for the selected record changed. The revised record now has
    nineteen nodes and twenty-one edges and moved from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP.
    Both revisions yield the same 20 pH and salinity recommendations and both fail
    the same assertions.
  target_ids:
  - METPO:1000624
  command: Compare the priority data and repeat both failed assertions on the parent
    and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/non_halophilic.yaml
  locator: Definition, parent, examples and both graphs
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The record compares the salinity for optimal growth with the concentrations
    at which growth is possible. The second graph distinguishes protection from salt
    preference.
  snapshot_sha256: 9548c78da43fe093b1063fc193371f80b3842e072e02ebe6300ca8b726f0c3e3
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261228T034606Z-extreme-halophily-and-solute-measurements/review.yaml
  locator: Related review of growth limits and the optimum of extreme halophiles
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The distinction between a growth interval and an optimum also applies here.
    The related record uses a different criterion for membership.
  snapshot_sha256: e942e35d6c6d7392fcfa48aacada6ccf4ccd41db2a4b6608a4892330853e3236
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/non_halophilic-deep-research-falcon.md
  locator: Earlier report on non-halophilic organisms
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The report provided leads for osmotic responses. Its suggested mechanisms
    require separate support in the organisms used as examples.
  snapshot_sha256: 515dbec3b058e39fd9ac811392d4d97989e30da65fca1274e2a9eff35a5d772e
- evidence_id: fresh
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30320544&retmode=xml
  locator: PMID 30320544, indexed abstract, type strain and optimum
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: Sheu et al. place the optimum of Flavobacterium riviphilum TAPY6 in the
    absence of NaCl.
  snapshot_sha256: 84ac8ab9111696a7d02581fadb54e0396341811ea87d8ccd2501282cfc6c11d0
- evidence_id: soil
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24523444&retmode=xml
  locator: PMID 24523444, indexed abstract, interval and optimum
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: Sphingomonas oligoaromativorans SY-6 grew between 0 and 0.5% NaCl with
    an optimum of 0.01% by weight per volume.
  snapshot_sha256: 4f1e5beba7bcedd9ddc2c55c8d625a5ccd5942ff8f9619568bb45658e589c49b
- evidence_id: counts
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC8415458.1/PMC8415458.1.xml
  locator: PMC8415458, Bacterial Growth and Figure 2B caption
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The highest viable count in Escherichia coli BW25113 at 24 hours occurred
    without extra NaCl. The caption reports three independent replicates and log-transformed
    colony counts.
  snapshot_sha256: 4e11bda75578ea47a195091f04b044e1b6dc3acc2f30014e983f50889f17e2c7
- evidence_id: fungi
  kind: database
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6563132.1/PMC6563132.1.xml
  locator: PMC6563132, Introduction, salt requirements and osmotic stress
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The authors describe fungi that tolerate high salinity while growing best
    without salt. They discuss hydrophilic solutes in the response to osmotic stress.
  snapshot_sha256: 6fb335164ddbca85f90da9e5521caa906e173abb0ee94b45dbdce8d5225b069f
- evidence_id: kyto
  kind: database
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC3035214.1/PMC3035214.1.xml
  locator: PMC3035214, Table 1, Salinity and attribution to reference 1
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The table describes Kytococcus sedentarius 541 as nonhalophilic with growth
    up to 10% NaCl. The entry explicitly attributes that information to an earlier
    source.
  snapshot_sha256: d0ecd57115afccf04efacb60f379e64297d8a3b877fc97ca0bd0e553e6018076
- evidence_id: cutoffs
  kind: database
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml
  locator: PMC12966283, Table 1, salinity rows
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: BactoTraits separates the optimum and the preference class and uses an
    inclusive 1% boundary for non-halophily.
  snapshot_sha256: 04ba060a5a4b672c8c6af821c65d007ca72cd6bfad52933a1e5925f007e0f3ca
- evidence_id: units
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML
  locator: PMC8286177, Methods, Results, captions of Figures 5 and 6 and Discussion
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The detailed Methods end at 5.0 g/L but the Results describe growth up
    to 5%. The Discussion cites Figure 5 for salinity and uses a cutoff below 2% for
    nonhalophiles. Figure 6 has the NaCl caption.
  snapshot_sha256: 233c3e19323c48ff662ae8b0a73996106c27a0e6f6a0aaef0b69a1ab227eb1fc
- evidence_id: contrast
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33860341&retmode=xml
  locator: PMID 33860341, QX-1 abstract, salt requirement
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: Growth of QX-1 required NaCl and peaked at 7%. The isolate supplies an
    explicit contrast with low salt optima.
  snapshot_sha256: e42d3c9928e322bc9a6fef1e6b1a6bea077eb050949e409fa60488957c14f817
- evidence_id: proline
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23144141&retmode=xml
  locator: PMID 23144141, abstract, osmotic response of Bacillus subtilis
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: Protection by several peptides depended on import and cleavage. The study
    distinguishes proline at the amino terminus from other placements. Its abstract
    gives no salt optimum.
  snapshot_sha256: bd573dc13daf853b2c533b275c388585964dcd825195defddb69fde9b8ed9145
- evidence_id: ectoine
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20849449&retmode=xml
  locator: PMID 20849449, abstract, Halomonas elongata DSM 2581
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The authors call the organism halophilic and describe accumulation of ectoine
    at high salinity. The minimum requirement remains open.
  snapshot_sha256: 2a7b5c4fe560d7f81ae67f919295c7c281840f869fd10cfab9aaf31a3980d214
- evidence_id: names
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&retmode=xml
  locator: Archived NCBI taxonomy response, species 1834036, 562, 1423 and 2729617
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The names agree with the first and third examples at species level. The
    response lists strain TAPY6 and records the synonym Halomonas maris for Vreelandella
    maris.
  snapshot_sha256: 6a2db60773070bd888a9330ebf05b910fef8cfa99f064c90867745f91330c69b
- evidence_id: type
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=575322,1182451,718002,1520782,245174,75750&retmode=xml
  locator: Archived NCBI taxonomy, species 575322, type material
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: Strain SY-6 and KACC 12948 occur in the species entry for Sphingomonas
    oligoaromativorans.
  snapshot_sha256: ff3802019e0e2390daddaaa74529c14298b68ee52c2178b820d6ad74fa3b9051
- evidence_id: genome
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/O34645.json
  locator: UniProtKB O34645, citation with PMID 9384377
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The citation title identifies the genome study. The citation metadata alone
    does not supply a growth optimum for Bacillus subtilis.
  snapshot_sha256: 87749ee13adc97fd0e589bbffdc70c994eeebeb730cc31ef4b509a0b6b08fcc7
- evidence_id: metpo
  kind: database
  reference: https://w3id.org/metpo/releases/2026-06-12/metpo.owl
  locator: METPO:1000624, definition, related synonym and direct superclass
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The direct parent is halophily preference. The definition states that elevated
    salt is neither required nor preferred for growth. It supplies no numerical cutoff.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: inventory
  kind: record_content
  reference: research/non_halophilic-growth-sources-2026-12-28.json
  locator: References, earlier graph and calculations
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The inventory records the decision on each previous edge, the original
    units and the converted concentrations. It distinguishes the earlier references
    checked as abstracts from those that remain unresolved.
  snapshot_sha256: 4a2c56baf5f7ab9a332a497e47f59c6c88f168850ea477aff58e817a2635f43a
- evidence_id: display
  kind: record_content
  reference: pages/traits/environment/non_halophilic.html
  locator: Embedded graphs, hierarchy and discussions
  accessed_at: '2026-12-28T04:09:15Z'
  support: supports
  summary: The page links to the direct parent and shows the three examples, two comparisons
    and two open questions.
  snapshot_sha256: a1ba6e4082ae5c9bff0ffd1dfbf58d3a07fe3b0919100695e08c4cee254a0a42
assessments:
- assessment_id: identity
  area: identity
  topic: Does the definition impose a fixed salt threshold?
  outcome: supported
  summary: The definition, direct parent and synonym agree with METPO. A numerical
    low optimum is a related measurement. BactoTraits uses an inclusive 1% boundary.
    The soil study uses a value below 2%. Neither convention replaces the qualitative
    definition.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - record
  - metpo
  - cutoffs
  - units
- assessment_id: examples
  area: grounding
  topic: Which strain assignments can be checked?
  outcome: supported
  summary: The two type strain designations agree with the taxonomy records. The Escherichia
    coli example identifies BW25113 in the note and uses a species identifier. The
    updated name for QX-1 appears in the contrast only.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - names
  - type
  - fresh
  - soil
  - counts
  - contrast
- assessment_id: growth
  area: graph
  topic: Do the edges distinguish requirement from preference?
  outcome: supported
  summary: In growth_without_a_preference_for_elevated_salinity, edges 2 to 7 separate
    the interval and optimum. The upper endpoint for SY-6 is fifty times its optimum.
    Edge 11 concerns failure of QX-1 to grow without NaCl. Growth at zero alone does
    not determine the concentration at which growth peaks.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - fresh
  - soil
  - contrast
  - record
  - previous
- assessment_id: readout
  area: evidence
  topic: What did the viable counts measure?
  outcome: concern
  summary: Edges 8 and 9 in the growth graph rank viable counts at a single time.
    Zero refers to the supplement. The data leave both the total concentration and
    the maximum growth rate unresolved.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - counts
  - record
- assessment_id: units
  area: scope
  topic: Can the soil isolates provide additional numerical examples?
  outcome: concern
  summary: Five grams per litre equals half a gram per 100 mL. The Results describe
    an upper endpoint ten times as large. The text reports different times for the
    three isolates. The figure cited in the Discussion has the temperature caption.
    No isolate from this comparison was promoted.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - units
  - cutoffs
  - inventory
- assessment_id: protection
  area: graph
  topic: What do the two osmotic responses establish?
  outcome: concern
  summary: Edges 5 and 6 of non_halophilic_salt_stress_response relate ectoine to
    the halophile. Edges 7 to 10 address uptake of peptides, release of proline and
    protection. Those processes can help cells withstand stress. They do not establish
    the cause of a low optimum in the three examples. Both graphs retain observational
    scope.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - proline
  - ectoine
  - fungi
  - kyto
  - record
- assessment_id: retirement
  area: evidence
  topic: Does the genome citation support a Bacillus example?
  outcome: concern
  summary: The recorded title identifies a genome paper. Its phenotype evidence was
    not verified. The osmoprotection paper supports peptide use but does not close
    this gap. The earlier Bacillus example was removed and the archive retains the
    reason.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - genome
  - proline
  - inventory
- assessment_id: review
  area: provenance
  topic: How were the source claims checked?
  outcome: supported
  summary: A separate parser located the thirty excerpts in twelve archived passages.
    The inventory lists the ten prior edges and decisions on all five earlier record
    and example citations. The generated page and both embedded graphs agree with
    the record.
  target_ids:
  - METPO:1000624
  evidence_ids:
  - background
  - inventory
  - display
findings:
- finding_id: scope
  issue_key: non-halophilic-growth-optima-and-protection
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The cause of the low optima remains open
  description: Two type strain descriptions supply optima. The viable count comparison
    ranks four media. The osmotic protection studies concern different organisms and
    cannot establish what sets the optima in the two type strains.
  target_ids:
  - METPO:1000624
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#non-halophilic-measurement-scope
  - discussions#non-halophilic-protection-and-preference
  evidence_ids:
  - record
  - metpo
  - fresh
  - soil
  - counts
  - proline
  - ectoine
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/non_halophilic.yaml
    role: authoritative trait record
actions:
- action_id: check-direct-evidence-of-preference
  description: Check strain-specific evidence linking a physiological process to a
    low salt optimum. Resolve the concentration scale in the soil study before considering
    its isolates as additional examples.
  finding_ids:
  - scope
  target_ids:
  - METPO:1000624
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/non_halophilic.yaml
    role: authoritative trait record
  acceptance_checks:
  - Separate measured total salt from the amount added.
  - Distinguish an optimum from an upper endpoint and from a final viable count.
  - Require direct evidence for the proposed cause in the organism whose optimum is
    reported.
links:
- research/non_halophilic-growth-sources-2026-12-28.json
- research/non_halophilic-growth-research-2026-12-28.md
- history/records/non_halophilic/2026-12-28T040244Z-codex-4dfb4f.yaml
- data/traits/environment/halophilic.yaml
- research/halophilic-salt-sources-2026-12-28.json
- research/traits/environment/non_halophilic-deep-research-falcon.md
- reviews/structured/20261228T034606Z-extreme-halophily-and-solute-measurements/review.yaml
- research/halophilic-salt-research-2026-12-28.md
- research/nacl_optimum_low-causal-sources-2026-12-19.json
limitations:
- Two type strain abstracts give the optima, without complete growth curves or measurement
  errors.
- The numerical cutoffs vary across sources. The conflicting soil study units remain
  unresolved.
- The E. coli readout ranks viable counts in one comparison. No independent review
  of the original images or raw data.
- The salt preference of B. subtilis and the earlier citations PMID 11583854, JB.00778-11
  and mmbr.00181-23 need primary verification.
- The osmotic protection studies do not establish the basis of non-halophily in the
  three examples.
- The author checked the work against local records. Earlier sources outside the inventory
  remain unverified in this review. The product checker skipped 122 entries. The two
  optional priority failures also occur on the parent revision.
tags:
- microbiology
- halophily
- salinity
- osmotic-balance
```
