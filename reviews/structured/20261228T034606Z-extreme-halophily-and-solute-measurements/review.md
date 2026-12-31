# Extreme halophily, archaeal growth limits and bacterial solute measurements

- Review: 20261228T034606Z-extreme-halophily-and-solute-measurements
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T03:32:24Z
- Finished UTC: 2026-12-28T03:46:06Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The optima of CBA1114 and NRC-1 fit the METPO convention. The lower growth limits remain uncertain. The bacterial comparison supports accumulation of potassium and glycine betaine with different protein abundance profiles.

## Scope And Provenance

Check the parent, salt limits, strain assignments and evidence for ionic and organic solutes in both graphs.

Selection: The previous graph had disconnected components and six edges without excerpts. The selected studies distinguish growth from survival and protein abundance from ion transport.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5df4207561e5783fbeee2844f1f9117e90e54b7c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000628 | data/traits/environment/extremely_halophilic.yaml | maintained | extremely halophilic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000628 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000628 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000628 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000628 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000628 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000628 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000628 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000628 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000628 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | METPO:1000628 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000628 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000628 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000628 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000628 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000628 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000628 | The discussion index gained two open questions about strain-specific growth limits and the relative accumulation of potassium and glycine betaine. |
| validate history | passed | True | METPO:1000628 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000628 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000628 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000628 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000628 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000628 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000628 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000628 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000628 | All 994 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000628 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000628 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000628 | All 30 excerpts matched fourteen passages. The inventory gives the disposition of all eleven earlier edges, the record evidence and the original example. |
| rendered | passed | True | METPO:1000628 | The generated page shows nineteen nodes across two graphs, twenty-one edges and two examples. The check covered the HTML and embedded data. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000628 | All 994 examples resolved. The 88 existing label differences elsewhere are unchanged. Both example names agree with the archived taxonomy. |
| qc | passed | True | METPO:1000628 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000628 | All 159 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000628 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000628 | Only three rows changed. The revised record now has nineteen nodes and twenty-one edges and moved from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Halophilic has three direct children and halophily preference has six. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### Which criterion defines the class?

identity: supported. Targets: METPO:1000628.

The restored parent agrees with METPO. That ontology considers both a typical optimum and failure to grow below an approximate boundary. The alternative convention for archaea makes it important to keep the measured limits.

### How do the reported optima compare?

evidence: supported. Targets: METPO:1000628.

The optimum for CBA1114 was 20% NaCl. In NRC-1, multiplying 4.3 M by 58.44 g/mol gives 251.292 g/L or approximately 25.13% by weight per volume. Both are within the usual interval.

### Can the reported lower limit be assigned to NRC-1?

grounding: concern. Targets: METPO:1000628.

The strain-specific observation concerns the optimum. Martin et al. give a species range in their abstract without the strain designation. The organism names and identifiers match the taxonomy snapshot.

### Does low salt survival contradict a high salt requirement?

scope: supported. Targets: METPO:1000628.

The salt field experiment tested viability after dilution in other isolates. It leaves multiplication under those conditions open. The growth range of CBA1114 begins at 15%, without bracketing the exact failure point.

### What can be compared between the archaeal and bacterial studies?

graph: supported. Targets: METPO:1000628.

The reviewed archaeal example accumulates potassium chloride. The bacterial study reports intracellular potassium and glycine betaine in a medium indexed by total sodium. A potassium measurement does not determine chloride accumulation. The two sodium scales differ in the type description.

### How do intracellular concentrations change with external sodium?

graph: concern. Targets: METPO:1000628.

Potassium rose from 227.2 to 440.2 mM and glycine betaine from 52.7 to 893.1 mM. Betaine exceeded potassium at 3.1, 3.7 and 4.3 M external sodium. The growth section identifies 36 hours as optimal for harvest in the last group. The figure caption describes 28 hours for all groups. The exact timing of the comparison remains unclear.

### How far does the protein evidence extend?

graph: concern. Targets: METPO:1000628.

The largest relative TrkH abundance occurred at 3.1 M external sodium. Intracellular potassium peaked at 4.3 M. At that salinity the three NhaC ratios were 0.88, 3.22 and 1.13. The study calculates pI for sets of more abundant proteins. These observations leave transport rates and individual contributions to salt-dependent growth unresolved.

### How were the comparisons checked?

provenance: supported. Targets: METPO:1000628.

The source inventory identifies the archived XML and HTML passages for each excerpt and the prior claims that were rechecked. The author compared both rendered graphs with the record. The original provider report supplied leads.

## Findings

### scope: The lower growth limits and individual protein contributions remain open

minor / open / confirmed; issue key: extreme-halophily-growth-boundary-and-solute-evidence.

The reported optimum and range leave the exact salt threshold unresolved for both examples. The bacterial study quantifies two solutes and several proteins, with different timing statements for the highest salinity. It cannot establish which protein controls the observed concentrations.

## Recommended Actions And Acceptance Checks

### check-growth-limits-and-individual-contributions

Recheck primary measurements that bracket the lower growth limits and distinguish transporter activity from protein abundance. Resolve the timing of the solute measurements if independent documentation becomes available.

- Identify the strain and the salt concentration for both growth and failure to grow.
- Keep total sodium distinct from added NaCl and intracellular solute concentrations.
- Require a specific causal observation before assigning control to an individual transporter.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/extremely_halophilic.yaml; Definition, parent, examples and both graphs | supports | The record distinguishes an optimum from the interval of concentrations that permitted growth. The second graph compares inorganic and organic solute measurements. |
| previous | reviews/structured/20261228T032044Z-slight-halophily-growth-optima/review.yaml; Comparison of optimum and growth interval for slight halophily | supports | The related review documents why a growth optimum by itself leaves the minimum unresolved. Extreme halophily has a separate numerical definition. |
| background | research/traits/environment/extremely_halophilic-deep-research-falcon.md; Earlier report on adaptations to salinity | supports | The report supplied leads on mixed osmotic strategies and ion transport. Each organism and proposed explanation needs a separate check against primary evidence. |
| salina | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=27118259&amp;retmode=xml; PMID 27118259, original species description, indexed title and abstract | supports | Song et al. classify CBA1114 as extremely halophilic. Its interval was 15–30% NaCl by weight per volume with an optimum of 20%. It required magnesium. |
| strain | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=36557695&amp;retmode=xml; PMID 36557695, abstract, NRC-1 optimum and transcriptional comparison | supports | The authors report 4.3 M NaCl as optimal and compare it with 2.6 M. They report differential expression at 283 loci. |
| species | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=10721487&amp;retmode=xml; PMID 10721487, abstract, multiplication on complex media | supports | Martin et al. report growth at 2.5–5.2 M salt. The strain corresponding to that interval is unspecified in the abstract. |
| source | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=11790755&amp;retmode=xml; PMID 11790755, abstract, cytochrome from Haloferax volcanii | supports | The description of the source organism supports the published usage. The cytochrome study supplies no salinity limits in the abstract. |
| field | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17346353&amp;retmode=xml; PMID 17346353, abstract, Results, survival after dilution | supports | Two isolates related to Haladaptatus retained viable cells for nine days in dilute seawater salts. This is a survival measurement. |
| convention | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=21340748&amp;retmode=xml; PMID 21340748, review abstract, first sentence | supports | The authors use an optimum of at least 1.7 M sodium to define extreme halophily among archaea. The convention differs from METPO. |
| kcl | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29529204&amp;retmode=xml; PMID 29529204, review abstract, examples of salt adaptation | supports | The review identifies Halobacterium salinarum as an organism that accumulates KCl. Other organisms use organic solutes. |
| proteins | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18412960&amp;retmode=xml; PMID 18412960, review abstract, osmotic balance | supports | The review describes the need to maintain protein conformation and activity at high salt. It gives no threshold for CBA1114. |
| type | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17978210&amp;retmode=xml; PMID 17978210, type strain and growth measurements, abstract | supports | DSM 18059 had a reported optimum of 3.3–3.9 M total sodium with 1.7–2.3 M added NaCl. |
| solutes | https://pmc.ncbi.nlm.nih.gov/articles/PMC11107154/; PMC11107154, culture identity, growth results, Figure 8 caption and corresponding paragraphs | supports | Xing et al. report two increasing series of intracellular concentrations. The Figure 8 caption and the recommended harvest times in the growth section differ for the highest salinity. |
| transport | https://pmc.ncbi.nlm.nih.gov/articles/PMC11107154/; PMC11107154, Table 2, TrkH and NhaC rows and Figure 9 caption | supports | The abundance ratios for Nther_0255 were 1.81, 1.23 and 1.18 relative to the 2.5 M group. Three NhaC proteins had distinct profiles. The pI medians concern different sets of proteins. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&amp;retmode=xml; Archived NCBI taxonomy response, species 1547897 and 2242 | supports | Both species labels agree with the study names. The taxonomy response includes the strain designation CBA1114. |
| bacterium | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=334543,375929&amp;retmode=xml; Archived NCBI taxonomy response, species 375929 | supports | The species name in the two sodium studies is Natranaerobius thermophilus. The studies share DSM 18059. |
| mass | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5234/property/MolecularFormula,MolecularWeight/JSON; PubChem CID 5234, molecular formula and molecular weight | supports | The archived entry lists ClNa and 58.44. I used 58.44 grams per mole for the NaCl calculations. |
| metpo | https://w3id.org/metpo/releases/2026-06-12/metpo.owl; METPO:1000628, definition and immediate superclass | supports | The class has halophilic as its direct parent. It specifies a typical optimum of 15–30% NaCl or higher and an approximate lower growth limit of 12%. |
| inventory | research/extremely_halophilic-salt-sources-2026-12-28.json; References, earlier graph and calculations | supports | The inventory records the decision on each previous edge, the original units and the converted concentrations. It distinguishes the earlier references checked as abstracts from those that remain unresolved. |
| display | pages/traits/environment/extremely_halophilic.html; Embedded graphs, hierarchy and discussions | supports | The page links to the direct parent and shows the two examples, two comparisons and two open questions. |

## Limits And Additional Notes

- The classification is pinned to METPO. A species label or an optimum leaves the precise growth limit open.
- The growth assay and the low salt survival assay used different organisms and observations.
- The bacterial measurements use total sodium. The sampled salinities do not establish added NaCl concentrations. The article gives two different timing statements for the highest salinity.
- Protein abundance and calculated isoelectric points cannot establish transport rates, a unique molecular cause or a general protein requirement. The older references marked unchecked remain open.
- The author checked the work against local records. Earlier sources outside the inventory remain unverified in this review. The product checker skipped 122 entries. The two optional priority failures also occur on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T034606Z-extreme-halophily-and-solute-measurements
kind: record
repository: CultureBotAI/TraitMech
title: Extreme halophily, archaeal growth limits and bacterial solute measurements
started_at: '2026-12-28T03:32:24Z'
finished_at: '2026-12-28T03:46:06Z'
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
summary: The optima of CBA1114 and NRC-1 fit the METPO convention. The lower growth
  limits remain uncertain. The bacterial comparison supports accumulation of potassium
  and glycine betaine with different protein abundance profiles.
scope:
  description: Check the parent, salt limits, strain assignments and evidence for
    ionic and organic solutes in both graphs.
  selection: The previous graph had disconnected components and six edges without
    excerpts. The selected studies distinguish growth from survival and protein abundance
    from ion transport.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000628
  exclusions:
  - target: A molecular mechanism shared by all extreme halophiles
    reason: The studies concern different organisms and do not establish one pathway
      across the class.
source:
  git_revision: 5df4207561e5783fbeee2844f1f9117e90e54b7c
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
    sha256: 2ae39fa9bcff7dde09d6f86b84943ad1a89a200160db409c4527d9c7de35e7ed
    role: context
  - path: app/dashboard/priority.json
    sha256: 35a0b26ddf99fe7ea59d6c3ea74e9dbfab31587afddc7a4b6315a8879a956e69
    role: context
  - path: app/discussions/data.js
    sha256: 51fbd8f17b93fb9766520667b0b54a86847fe6c5b84b11acfb8015557e66b629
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
    sha256: 3be237c11f7c64d93256be9d9ecc239bbcf0b389d5cad0a6ff9fcc7a9756e5bc
    role: context
  - path: dashboard/index.html
    sha256: 29b4362d25f48bad31f49d922854086f8095b26cf6381da7dc2091d2b8bee083
    role: context
  - path: data/traits/environment/euryhaline.yaml
    sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
    role: context
  - path: data/traits/environment/extremely_halophilic.yaml
    sha256: c54d54c14733acd6966c29b5735544fc43c3e63e9999c83a058479a9cf843452
    role: target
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
  - path: data/traits/environment/nacl_range.yaml
    sha256: 91d05d0176baec1c5c9455fab5e88d521fed53cba51d9a8c4e8b50761b6d1344
    role: context
  - path: data/traits/environment/non_halophilic.yaml
    sha256: d992ae2092eb41b4cb59c1a1d71e975664ee17eb75defede412b020efdaf7168
    role: context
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
  - path: history/records/extremely_halophilic/2026-12-28T033829Z-codex-ad1f62.yaml
    sha256: e5ad8466da2a537a94cd21ea9062f64d045e4a86e7d78dd0d5e66141f907e769
    role: context
  - path: history/records/halophilic/2026-12-28T023724Z-codex-1b0d31.yaml
    sha256: aa748278e3d0b23ca1610bb0cb801b2d089d834ffcd3641dcbc7b6dd91bdd624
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
    sha256: 270e0cd864b426ff81217ff8f7f8aea24cfe36d45a294de9a271e9d9cd30cff8
    role: context
  - path: pages/category/ecology.html
    sha256: 0218d78c2b04caf59efe90d91f6d8c963de0be5447d474d7252fc271dbda63ae
    role: context
  - path: pages/category/environment.html
    sha256: 46f71575d92257500cfaf86506a563434bbd99397c9653bd252dc02b8d8f3a7e
    role: context
  - path: pages/category/genomics.html
    sha256: 89be40f898a1971234190553d5e1a84d64b17b869618477dbae068014865b3eb
    role: context
  - path: pages/category/metabolism.html
    sha256: b560096410f540855f04ca930f8df8bb80c1007a45bc3c80a95211a3316be429
    role: context
  - path: pages/category/morphology.html
    sha256: e0ac1feeb5e00cb230a2561b86d65b93df09eddcdb9362208d7d44c745cd8cf7
    role: context
  - path: pages/category/observation.html
    sha256: 8d7646dd542aa12064e07e990ac0067024bf1386b521eef90de836b74c5da4a7
    role: context
  - path: pages/category/other.html
    sha256: 9ab12be6f1f0c4263da98adc50eaa47fec1bfa7a930f9579bf75de083755b44b
    role: context
  - path: pages/category/physiology.html
    sha256: 8a12b3b84544e756240373e68a71b142bba5add182697f36796003d11ba628fe
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b071c0779c6583c40e9881c13b39d8b11187a181aa4a8cdadef07ca7cbe593fb
    role: context
  - path: pages/category/upper.html
    sha256: 64f84aff645d190f1da0a2651559d60b615435b6b67f0fa5315c61aec8296db6
    role: context
  - path: pages/data/traits.json
    sha256: d5979380f527c6df87e3f50bbec8639fba83853095f0a7ab8672a82ca555f2ab
    role: context
  - path: pages/graph.html
    sha256: a350a67c2082992bc32450ca928fa9b56696ab6444300bd2d976bd1f3bcc843c
    role: context
  - path: pages/index.html
    sha256: 97e73afa979a515147cbe2fa6946111b7f6024a995a5511bdc65ac91fa8b0233
    role: context
  - path: pages/map.html
    sha256: ba3b5a95c9bdabad300c54852294a592e43655acbddd30261be5e2d4a87267b2
    role: context
  - path: pages/sequence-map.html
    sha256: 4e6a6cb1de252a2fb16df37db902865d913eeea897f060452160e1b030545004
    role: context
  - path: pages/traits/environment/extremely_halophilic.html
    sha256: 6d722fab5a59fe7a420e256ba0c76317099836cc7baafad2acaf5f3d5bded73e
    role: context
  - path: pages/traits/environment/halophilic.html
    sha256: fb544d3ee940c2735922ab6849b8441000bac235d97c5c5b77996f75f19f78ea
    role: context
  - path: pages/traits/environment/halophily_preference.html
    sha256: 6f5e90c15de7c1082b8942e7276f19ae6e1170e118c6059ec6e1324a36986d3f
    role: context
  - path: pages/umap.html
    sha256: 4b6b9e664f8623f319e168c447370581db0f8ba2eba5a128cc4e21c6c5c52524
    role: context
  - path: proposals/metpo_traitmech_v7/metpo_proposal_classes_robot.tsv
    sha256: 99e779afa894363b32966bd15415417035d246970aab02931ce896f37c910a73
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 413ef675335b2dee1a6685546fd6f4237e2217c81a65bd43bd498f62b75fd4b0
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 104cf74d611bb0aea0e242cd49771eb076e062c0290f5e912e210a501d8baa23
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: cb8b839618d02cf85fea93da871ccd31b147ae8106f45965ca20475222f75ee4
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5fb5d59cfb2fcfdea29a23ffd4f0b1fb6441a5a0bdfebf273f7e996540dbdff1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f76be68f32c32dd7f1c102796bd89f76ab81f008a6a23512cff647fcd7e69fa0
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
  - path: research/nacl_range-causal-sources-2026-12-19.json
    sha256: d274660001e177e55e64cc58cdb28c85a9e271bbb17fd76ad1c445f4061e4fe0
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
  - path: research/traits/environment/extremely_halophilic-deep-research-falcon.md
    sha256: 945bd08b3b501de2b1b25e735ed16ed6f0dcab38b2e72c9b143a8b8ed648e709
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
  - path: reviews/structured/20261228T032044Z-slight-halophily-growth-optima/review.md
    sha256: 453d0bb4bdbcf8465ddbe589dd23a7b4d3dd23f166688aa7a93384e64006f1a1
    role: context
  - path: reviews/structured/20261228T032044Z-slight-halophily-growth-optima/review.yaml
    sha256: 67819d058c7d7732c72cfdbf80b9a4baa112061bbe6b583034709e390ffdea6b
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
  target_id: METPO:1000628
  path: data/traits/environment/extremely_halophilic.yaml
  label: extremely halophilic
  ownership_note: Check extreme halophily against measured growth, optima and survival.
    Verify salts, strain identities and the evidence for ion and protein claims.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - METPO:1000628
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about strain-specific growth
    limits and the relative accumulation of potassium and glycine betaine.
  target_ids:
  - METPO:1000628
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000628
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
  - METPO:1000628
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
  - METPO:1000628
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000628
  command: just validate data/traits/environment/extremely_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000628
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
  - METPO:1000628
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
  - METPO:1000628
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000628
  command: just validate-strict data/traits/environment/extremely_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 994 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000628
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
  - METPO:1000628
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
  - METPO:1000628
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 30 excerpts matched fourteen passages. The inventory gives the disposition
    of all eleven earlier edges, the record evidence and the original example.
  target_ids:
  - METPO:1000628
  command: Check the archived XML, article text and Table 2 and independently repeat
    the concentration comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page shows nineteen nodes across two graphs, twenty-one edges
    and two examples. The check covered the HTML and embedded data. It did not exercise
    browser interactions.
  target_ids:
  - METPO:1000628
  command: Compare the generated graphs and discussion text with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 994 examples resolved. The 88 existing label differences elsewhere
    are unchanged. Both example names agree with the archived taxonomy.
  target_ids:
  - METPO:1000628
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000628
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 159 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000628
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
  - METPO:1000628
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only three rows changed. The revised record now has nineteen nodes and
    twenty-one edges and moved from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Halophilic
    has three direct children and halophily preference has six. Both revisions yield
    the same 20 pH and salinity recommendations and both fail the same assertions.
  target_ids:
  - METPO:1000628
  command: Compare the priority data and repeat both failed assertions on the parent
    and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/extremely_halophilic.yaml
  locator: Definition, parent, examples and both graphs
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The record distinguishes an optimum from the interval of concentrations
    that permitted growth. The second graph compares inorganic and organic solute
    measurements.
  snapshot_sha256: c54d54c14733acd6966c29b5735544fc43c3e63e9999c83a058479a9cf843452
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261228T032044Z-slight-halophily-growth-optima/review.yaml
  locator: Comparison of optimum and growth interval for slight halophily
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The related review documents why a growth optimum by itself leaves the
    minimum unresolved. Extreme halophily has a separate numerical definition.
  snapshot_sha256: 67819d058c7d7732c72cfdbf80b9a4baa112061bbe6b583034709e390ffdea6b
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/extremely_halophilic-deep-research-falcon.md
  locator: Earlier report on adaptations to salinity
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The report supplied leads on mixed osmotic strategies and ion transport.
    Each organism and proposed explanation needs a separate check against primary
    evidence.
  snapshot_sha256: 945bd08b3b501de2b1b25e735ed16ed6f0dcab38b2e72c9b143a8b8ed648e709
- evidence_id: salina
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=27118259&retmode=xml
  locator: PMID 27118259, original species description, indexed title and abstract
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: Song et al. classify CBA1114 as extremely halophilic. Its interval was
    15–30% NaCl by weight per volume with an optimum of 20%. It required magnesium.
  snapshot_sha256: e27d4ae60fcaab5e4c7b30d599389edc904ed4e4e9c8b068d1320238b6543227
- evidence_id: strain
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36557695&retmode=xml
  locator: PMID 36557695, abstract, NRC-1 optimum and transcriptional comparison
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The authors report 4.3 M NaCl as optimal and compare it with 2.6 M. They
    report differential expression at 283 loci.
  snapshot_sha256: 3e98cc2e83569782cbd6864638d0d643b909cd3234f3fc31d03dd3eea46a501e
- evidence_id: species
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10721487&retmode=xml
  locator: PMID 10721487, abstract, multiplication on complex media
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: Martin et al. report growth at 2.5–5.2 M salt. The strain corresponding
    to that interval is unspecified in the abstract.
  snapshot_sha256: dc216eb08a5bb7b2d4910dd196e206c811a8463ca9f69c90a79b90ccc042cd9e
- evidence_id: source
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11790755&retmode=xml
  locator: PMID 11790755, abstract, cytochrome from Haloferax volcanii
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The description of the source organism supports the published usage. The
    cytochrome study supplies no salinity limits in the abstract.
  snapshot_sha256: 2c629499de8d5b0c0a74df9974a0bc463a56349e8a56cfe1d6d7b314844af0fd
- evidence_id: field
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17346353&retmode=xml
  locator: PMID 17346353, abstract, Results, survival after dilution
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: Two isolates related to Haladaptatus retained viable cells for nine days
    in dilute seawater salts. This is a survival measurement.
  snapshot_sha256: d7cde0ac4f75e91a42cfed263eed64e5aca3b3d9670bb6e3438daf07a8491838
- evidence_id: convention
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21340748&retmode=xml
  locator: PMID 21340748, review abstract, first sentence
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The authors use an optimum of at least 1.7 M sodium to define extreme halophily
    among archaea. The convention differs from METPO.
  snapshot_sha256: e6c706e49d3cdddea91bb7dc24b3209a33c58e527fbb03e5b72a167904dd974c
- evidence_id: kcl
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29529204&retmode=xml
  locator: PMID 29529204, review abstract, examples of salt adaptation
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The review identifies Halobacterium salinarum as an organism that accumulates
    KCl. Other organisms use organic solutes.
  snapshot_sha256: 134fb6c1adf489db9a2520d1af05c83af59fcabd84721fe4a9c7837b3496ff07
- evidence_id: proteins
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18412960&retmode=xml
  locator: PMID 18412960, review abstract, osmotic balance
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The review describes the need to maintain protein conformation and activity
    at high salt. It gives no threshold for CBA1114.
  snapshot_sha256: c272d829b778c734ca7753fe1480f2092abf50ecfaea41f7c69006bc9e6cde3b
- evidence_id: type
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17978210&retmode=xml
  locator: PMID 17978210, type strain and growth measurements, abstract
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: DSM 18059 had a reported optimum of 3.3–3.9 M total sodium with 1.7–2.3
    M added NaCl.
  snapshot_sha256: 8ea059f48a50ec582a2dbc6022cdaf3b5020967d4b445d80f2c9e0f64377eb7a
- evidence_id: solutes
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11107154/
  locator: PMC11107154, culture identity, growth results, Figure 8 caption and corresponding
    paragraphs
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: Xing et al. report two increasing series of intracellular concentrations.
    The Figure 8 caption and the recommended harvest times in the growth section differ
    for the highest salinity.
  snapshot_sha256: 6acedb886f77c1c4ac4f59fef2828dcd659785d000bdf86f30ec6686bf4ed1ab
- evidence_id: transport
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11107154/
  locator: PMC11107154, Table 2, TrkH and NhaC rows and Figure 9 caption
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The abundance ratios for Nther_0255 were 1.81, 1.23 and 1.18 relative to
    the 2.5 M group. Three NhaC proteins had distinct profiles. The pI medians concern
    different sets of proteins.
  snapshot_sha256: 6acedb886f77c1c4ac4f59fef2828dcd659785d000bdf86f30ec6686bf4ed1ab
- evidence_id: names
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&retmode=xml
  locator: Archived NCBI taxonomy response, species 1547897 and 2242
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: Both species labels agree with the study names. The taxonomy response includes
    the strain designation CBA1114.
  snapshot_sha256: 6a2db60773070bd888a9330ebf05b910fef8cfa99f064c90867745f91330c69b
- evidence_id: bacterium
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=334543,375929&retmode=xml
  locator: Archived NCBI taxonomy response, species 375929
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The species name in the two sodium studies is Natranaerobius thermophilus.
    The studies share DSM 18059.
  snapshot_sha256: b3bac392402fa191cd55b5a9c4bb4124ff9b00893d60e2c7467c7b2a1b9be70f
- evidence_id: mass
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5234/property/MolecularFormula,MolecularWeight/JSON
  locator: PubChem CID 5234, molecular formula and molecular weight
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The archived entry lists ClNa and 58.44. I used 58.44 grams per mole for
    the NaCl calculations.
  snapshot_sha256: 73963b44f55009ee799b3943da13d39eceb7d15bbfe77db99cbd542fb1198096
- evidence_id: metpo
  kind: database
  reference: https://w3id.org/metpo/releases/2026-06-12/metpo.owl
  locator: METPO:1000628, definition and immediate superclass
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The class has halophilic as its direct parent. It specifies a typical optimum
    of 15–30% NaCl or higher and an approximate lower growth limit of 12%.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: inventory
  kind: record_content
  reference: research/extremely_halophilic-salt-sources-2026-12-28.json
  locator: References, earlier graph and calculations
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The inventory records the decision on each previous edge, the original
    units and the converted concentrations. It distinguishes the earlier references
    checked as abstracts from those that remain unresolved.
  snapshot_sha256: cf063ed2c7affc5918d15885f55a07b24c8e175e28daff63959cd3b9e9058b3b
- evidence_id: display
  kind: record_content
  reference: pages/traits/environment/extremely_halophilic.html
  locator: Embedded graphs, hierarchy and discussions
  accessed_at: '2026-12-28T03:46:06Z'
  support: supports
  summary: The page links to the direct parent and shows the two examples, two comparisons
    and two open questions.
  snapshot_sha256: 6d722fab5a59fe7a420e256ba0c76317099836cc7baafad2acaf5f3d5bded73e
assessments:
- assessment_id: identity
  area: identity
  topic: Which criterion defines the class?
  outcome: supported
  summary: The restored parent agrees with METPO. That ontology considers both a typical
    optimum and failure to grow below an approximate boundary. The alternative convention
    for archaea makes it important to keep the measured limits.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - metpo
  - record
  - previous
  - convention
  - source
- assessment_id: units
  area: evidence
  topic: How do the reported optima compare?
  outcome: supported
  summary: The optimum for CBA1114 was 20% NaCl. In NRC-1, multiplying 4.3 M by 58.44
    g/mol gives 251.292 g/L or approximately 25.13% by weight per volume. Both are
    within the usual interval.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - salina
  - strain
  - metpo
  - mass
- assessment_id: examples
  area: grounding
  topic: Can the reported lower limit be assigned to NRC-1?
  outcome: concern
  summary: The strain-specific observation concerns the optimum. Martin et al. give
    a species range in their abstract without the strain designation. The organism
    names and identifiers match the taxonomy snapshot.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - names
  - species
  - salina
  - strain
- assessment_id: limits
  area: scope
  topic: Does low salt survival contradict a high salt requirement?
  outcome: supported
  summary: The salt field experiment tested viability after dilution in other isolates.
    It leaves multiplication under those conditions open. The growth range of CBA1114
    begins at 15%, without bracketing the exact failure point.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - field
  - salina
  - species
  - record
- assessment_id: ion
  area: graph
  topic: What can be compared between the archaeal and bacterial studies?
  outcome: supported
  summary: The reviewed archaeal example accumulates potassium chloride. The bacterial
    study reports intracellular potassium and glycine betaine in a medium indexed
    by total sodium. A potassium measurement does not determine chloride accumulation.
    The two sodium scales differ in the type description.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - kcl
  - solutes
  - type
  - bacterium
- assessment_id: pools
  area: graph
  topic: How do intracellular concentrations change with external sodium?
  outcome: concern
  summary: Potassium rose from 227.2 to 440.2 mM and glycine betaine from 52.7 to
    893.1 mM. Betaine exceeded potassium at 3.1, 3.7 and 4.3 M external sodium. The
    growth section identifies 36 hours as optimal for harvest in the last group. The
    figure caption describes 28 hours for all groups. The exact timing of the comparison
    remains unclear.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - solutes
  - inventory
- assessment_id: transfer
  area: graph
  topic: How far does the protein evidence extend?
  outcome: concern
  summary: The largest relative TrkH abundance occurred at 3.1 M external sodium.
    Intracellular potassium peaked at 4.3 M. At that salinity the three NhaC ratios
    were 0.88, 3.22 and 1.13. The study calculates pI for sets of more abundant proteins.
    These observations leave transport rates and individual contributions to salt-dependent
    growth unresolved.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - transport
  - solutes
  - proteins
  - inventory
- assessment_id: review
  area: provenance
  topic: How were the comparisons checked?
  outcome: supported
  summary: The source inventory identifies the archived XML and HTML passages for
    each excerpt and the prior claims that were rechecked. The author compared both
    rendered graphs with the record. The original provider report supplied leads.
  target_ids:
  - METPO:1000628
  evidence_ids:
  - background
  - inventory
  - display
findings:
- finding_id: scope
  issue_key: extreme-halophily-growth-boundary-and-solute-evidence
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lower growth limits and individual protein contributions remain open
  description: The reported optimum and range leave the exact salt threshold unresolved
    for both examples. The bacterial study quantifies two solutes and several proteins,
    with different timing statements for the highest salinity. It cannot establish
    which protein controls the observed concentrations.
  target_ids:
  - METPO:1000628
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#extreme-halophily-minimum
  - discussions#extreme-halophily-solutes
  evidence_ids:
  - record
  - metpo
  - salina
  - strain
  - species
  - solutes
  - transport
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/extremely_halophilic.yaml
    role: authoritative trait record
actions:
- action_id: check-growth-limits-and-individual-contributions
  description: Recheck primary measurements that bracket the lower growth limits and
    distinguish transporter activity from protein abundance. Resolve the timing of
    the solute measurements if independent documentation becomes available.
  finding_ids:
  - scope
  target_ids:
  - METPO:1000628
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/extremely_halophilic.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the strain and the salt concentration for both growth and failure to
    grow.
  - Keep total sodium distinct from added NaCl and intracellular solute concentrations.
  - Require a specific causal observation before assigning control to an individual
    transporter.
links:
- research/extremely_halophilic-salt-sources-2026-12-28.json
- research/extremely_halophilic-salt-research-2026-12-28.md
- history/records/extremely_halophilic/2026-12-28T033829Z-codex-ad1f62.yaml
- data/traits/environment/halophilic.yaml
- research/halophilic-salt-sources-2026-12-28.json
- research/traits/environment/extremely_halophilic-deep-research-falcon.md
- reviews/structured/20261228T032044Z-slight-halophily-growth-optima/review.yaml
- research/halophilic-salt-research-2026-12-28.md
- research/nacl_delta_high-causal-sources-2026-12-19.json
limitations:
- The classification is pinned to METPO. A species label or an optimum leaves the
  precise growth limit open.
- The growth assay and the low salt survival assay used different organisms and observations.
- The bacterial measurements use total sodium. The sampled salinities do not establish
  added NaCl concentrations. The article gives two different timing statements for
  the highest salinity.
- Protein abundance and calculated isoelectric points cannot establish transport rates,
  a unique molecular cause or a general protein requirement. The older references
  marked unchecked remain open.
- The author checked the work against local records. Earlier sources outside the inventory
  remain unverified in this review. The product checker skipped 122 entries. The two
  optional priority failures also occur on the parent revision.
tags:
- microbiology
- halophily
- salinity
- osmotic-balance
```
