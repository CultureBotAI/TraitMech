# Slight halophily, tolerance and the salt concentration for best growth

- Review: 20261228T032044Z-slight-halophily-growth-optima
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T03:10:05Z
- Finished UTC: 2026-12-28T03:20:44Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The optima of GTA13 and JSM 070026 fall within the METPO interval. The optimum of O15-7 overlaps part of it. Two examples grew without added NaCl. In a separate comparison the higher NaCl optimum coincided with lower ectoine production, leaving the cause unresolved.

## Scope And Provenance

Check the parent relationship, growth intervals, salt identities and separate respiratory comparison in the two graphs.

Selection: The previous graph relied on general explanations of osmotic adjustment and contained five edges without excerpts. The growth comparisons directly address which salt concentration was optimal.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f8cc6d6014767308099a5df5daebb3ef40967c1f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000625 | data/traits/environment/slightly_halophilic.yaml | maintained | slightly halophilic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000625 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000625 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000625 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000625 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000625 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000625 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000625 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000625 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000625 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | METPO:1000625 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000625 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000625 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000625 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000625 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000625 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000625 | The discussion index gained two open questions about overlapping growth optima and the comparison of electron acceptors. |
| validate history | passed | True | METPO:1000625 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000625 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000625 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000625 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000625 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000625 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000625 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000625 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000625 | All 993 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000625 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000625 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000625 | All 28 excerpts matched eight passages. The source inventory covers nine previous edges, the earlier evidence entry and the previous example. It records which earlier citations could be checked. |
| rendered | passed | True | METPO:1000625 | The generated page shows nineteen nodes across two graphs, twenty-one edges and three examples. The check covered the HTML and embedded data. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000625 | All 993 examples resolved. The 88 existing label differences elsewhere are unchanged. All three example names agree with the archived taxonomy. |
| qc | passed | True | METPO:1000625 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000625 | All 149 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000625 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000625 | Only three rows changed. The revised record now has nineteen nodes and twenty-one edges and moved from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Halophilic has two direct children and halophily preference has seven. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### Which property defines the interval?

identity: concern. Targets: METPO:1000625.

The METPO definition concerns the optimum for growth. The prior direct parent was the broader preference class. The updated parent matches the ontology. Growth at zero added NaCl in the bacterial examples leaves a question about applying the salt requirement of the parent.

### Which reported optima lie within the numerical limits?

evidence: supported. Targets: METPO:1000625.

Each percentage point by weight per volume equals 10 grams per litre. Dividing by 58.44 gives approximately 0.342–0.684 M for JSM 070026 and 0.128–0.513 M for O15-7. The latter extends below 0.3 M. The measured interval for GTA13 lies inside the band without conversion.

### Which observations belong to each species?

grounding: supported. Targets: METPO:1000625.

The taxonomy names match the three species descriptions. The strain notes identify the experimental isolates. The reported description of O15-7 supports a qualified example because its optimum overlaps the interval only in part.

### Why are both terms used for O15-7?

scope: supported. Targets: METPO:1000625.

The optimum falls near the low end of the reported range. Growth at zero added NaCl and at high concentrations supports tolerance. That observation leaves sodium from other components unresolved.

### Can a NaCl optimum establish an ion requirement?

graph: supported. Targets: METPO:1000625.

The GTA13 paper specifically reports a need for sodium and magnesium. The other isolates supply no equivalent measurements in the checked abstracts. The potassium chloride series and the separate anion substitution study show why salt identity matters. A concentration for growth cannot identify a transporter.

### How do the two respiratory conditions compare?

graph: concern. Targets: METPO:1000625.

The aerobic and denitrifying NaCl optima correspond to about 0.342 and 0.513 M. The reported 500 mM maximum concerns ectoine in the cytoplasm. Lower ectoine production with nitrate coincided with a higher external salt optimum. The study leaves the causal relationship unresolved.

### How far does the ectoine evidence extend?

graph: supported. Targets: METPO:1000625.

The study of Halomonas elongata documents synthesis of ectoine. The comparison in Halomonas campisalis describes variation in solute production. The original gene cluster and transporter assignments remain unverified for the three examples.

### How were the previous graph and the new comparisons checked?

provenance: supported. Targets: METPO:1000625.

The research report supplied leads. The inventory pairs each excerpt with a location in an archived abstract and explains the previous claims. Both rendered graphs retain their observational scope.

## Findings

### scope: The numerical boundary and the cause of the shift in optimum remain open

minor / open / confirmed; issue key: slight-halophily-optimum-scope.

The authors apply the label to an isolate whose optimal range extends below the METPO interval. Two organisms grow at zero added NaCl. The separate comparison of electron acceptors cannot establish that a change in ectoine production shifted the optimum.

## Recommended Actions And Acceptance Checks

### check-optimum-boundary

Review how the parent requirement applies to overlapping growth optima. Check any additional primary evidence for a link between the measured optimum and ectoine production.

- Keep the reported units and distinguish zero added NaCl from the absence of sodium.
- Preserve the qualification on O15-7 unless a clearer interpretation of the boundary is supported.
- Require a direct link between a molecular process and the measured optimum before attributing the shift to that process.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/slightly_halophilic.yaml; Definition, parent, examples and both graphs | supports | The record distinguishes an optimum from the interval of concentrations that permitted growth. The second graph compares optima and intracellular solute measurements. |
| previous | reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml; Growth limits in the parent phenotype | supports | The parent review describes the distinction between a high minimum and tolerance of high salt. The numerical definition of the child refers to optimal growth. |
| background | research/traits/environment/slightly_halophilic-deep-research-falcon.md; Earlier report on adaptations to salinity | supports | The report supplied leads on ectoine and ion transport. Each organism and proposed explanation needs a separate check against primary evidence. |
| gta | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24670897&amp;retmode=xml; PMID 24670897, abstract, description and growth of GTA13 | supports | The authors call the archaeon slightly halophilic. They report a NaCl optimum of 0.35–0.40 M within a growth interval of 0.2–1.3 M. Sodium and magnesium were required. |
| alga | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=12501437&amp;retmode=xml; PMID 12501437, abstract, growth of O15-7 | supports | The same bacterium is described as slightly halophilic and extremely halotolerant. It grew at 0–22% NaCl by weight per volume and grew best at 0.75–3.0%. |
| soil | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20461464&amp;retmode=xml; PMID 20461464, abstract, JSM 070026 and comparison of salts | supports | The isolate grew at 0–20% NaCl with an optimum of 2–4%. The corresponding potassium chloride values were 0–28% and 2–5%. The source reports mass per volume. |
| ions | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=9758804&amp;retmode=xml; PMID 9758804, abstract, anion substitution and chloride uptake | supports | In Halobacillus halophilus bromide could replace chloride for growth. Measurements of chloride uptake address a separate question. |
| paired | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17651393&amp;retmode=xml; PMID 17651393, abstract, paired salinity optima and compatible solutes | supports | Halomonas campisalis grew best at 20 g NaCl per litre aerobically and 30 g per litre during denitrification. The authors observed less ectoine production with nitrate than with oxygen. They also report effects of salinity and growth rate on the solute profile. |
| diversity | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18412960&amp;retmode=xml; PMID 18412960, indexed review abstract, differences among relatives | supports | Organisms in the same taxonomic group can differ in salt requirement and tolerance. The abstract does not give the two excerpts used in the previous graph. |
| organic | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29529204&amp;retmode=xml; PMID 29529204, indexed review abstract, osmotic balance | supports | The review discusses the synthesis and accumulation of organic solutes. It gives no direct assignment of a transporter to the three example isolates. |
| synthesis | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20849449&amp;retmode=xml; PMID 20849449, abstract, Halomonas elongata DSM 2581 | supports | The study describes ectoine synthesis and accumulation in this organism. It supplies a comparison for the intracellular solute in Halomonas campisalis. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=54252,200904,1431282,2746,2729617,1547897,2242&amp;retmode=xml; Archived NCBI taxonomy records for 1431282 and 200904 | supports | The species names Methanohalophilus levihalophilus and Paraliobacillus ryukyuensis agree with the strain descriptions. |
| namecheck | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=200904,3447298&amp;retmode=xml; Archived NCBI taxonomy record 200904 | supports | A second response from the same database confirms the spelling of Paraliobacillus ryukyuensis. |
| yaniella | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=504483,88058,269144,587739,190387,2725557&amp;retmode=xml; Archived NCBI taxonomy record 587739 | supports | The scientific name Yaniella soli agrees with the name in the publication. The example note identifies the strain. |
| mass | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5234/property/MolecularFormula,MolecularWeight/JSON; PubChem CID 5234, molecular formula and molecular weight | supports | The archived entry lists ClNa and 58.44. I used 58.44 grams per mole for the NaCl calculations. |
| metpo | https://w3id.org/metpo/releases/2026-06-12/metpo.owl; METPO:1000625, definition and immediate superclass | supports | The class has halophilic as its direct parent. Its NaCl interval of 0.3–0.8 M refers to optimal growth. |
| inventory | research/slightly_halophilic-growth-sources-2026-12-28.json; References, earlier graph and calculations | supports | The inventory records the decision on each previous edge, the original units and the converted concentrations. It distinguishes the earlier references checked as abstracts from those that remain unresolved. |
| display | pages/traits/environment/slightly_halophilic.html; Embedded graphs, hierarchy and discussions | supports | The page links to the direct parent and shows the three examples, two comparisons and two open questions. |

## Limits And Additional Notes

- The scientific sources were checked as indexed titles and abstracts. No new data were retrieved. References flagged as unchecked remain unresolved.
- Zero added NaCl does not rule out sodium from other ingredients. The article abstracts leave the exact lower limits under other conditions open.
- The definition in METPO uses the optimum, while its parent refers to a salt requirement. The bacterial examples grow at zero added NaCl.
- The two reported optima for Halomonas campisalis support a comparison. Their relationship to ectoine production remains mechanistically unresolved.
- The author checked the work against local records. Earlier sources outside the inventory remain unverified in this review. The product checker skipped 122 entries. The two optional priority failures also occur on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T032044Z-slight-halophily-growth-optima
kind: record
repository: CultureBotAI/TraitMech
title: Slight halophily, tolerance and the salt concentration for best growth
started_at: '2026-12-28T03:10:05Z'
finished_at: '2026-12-28T03:20:44Z'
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
summary: The optima of GTA13 and JSM 070026 fall within the METPO interval. The optimum
  of O15-7 overlaps part of it. Two examples grew without added NaCl. In a separate
  comparison the higher NaCl optimum coincided with lower ectoine production, leaving
  the cause unresolved.
scope:
  description: Check the parent relationship, growth intervals, salt identities and
    separate respiratory comparison in the two graphs.
  selection: The previous graph relied on general explanations of osmotic adjustment
    and contained five edges without excerpts. The growth comparisons directly address
    which salt concentration was optimal.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000625
  exclusions:
  - target: Molecular explanation of the shift in optimum
    reason: The paired measurements do not isolate the effect of ectoine on the NaCl
      optimum.
source:
  git_revision: f8cc6d6014767308099a5df5daebb3ef40967c1f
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
    sha256: c34dd02032413a32bea9a3e1a1c1ab2af3f234edf6d3b46bef3d5a593a6ce091
    role: context
  - path: app/dashboard/priority.json
    sha256: 0b4f94216403b73532caad20a9156be8e609343b6e19e9c2f9ee74922950ee88
    role: context
  - path: app/discussions/data.js
    sha256: e15470104e5ba065362e5d6939fbe337207e69cd4259dcad48f401130d2e229f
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
    sha256: c1adff33d776258dbd1580e9a411973432daedd8d55cbd9e502b2d2fdc9e49e5
    role: context
  - path: dashboard/index.html
    sha256: d333da1f4d3c7f97262a5a0d9d88c162943b0d588ace605577d13124a71595ff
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
  - path: data/traits/environment/slightly_halophilic.yaml
    sha256: fc707facd01680a564715a9343aa73611fa79f201cb42bab571602c4fd61ae02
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
  - path: history/records/slightly_halophilic/2026-12-28T031417Z-codex-857c95.yaml
    sha256: 74bdd34b62cd94b12ecd004ed97867b91db950d2c98598156b7ee3b4861f496b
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
    sha256: f3cd58e101b715ff9736b480350216dd4f308b291b98dfc316b40f4c00d24834
    role: context
  - path: pages/category/ecology.html
    sha256: 9d5b9c3f377cfddccb4016f1515adf839b3d1b055204c234f3ceb9c2f0fd8c42
    role: context
  - path: pages/category/environment.html
    sha256: 63037f9dceb3852c914d8306b7515feb786d0b886ac1c820f6d435bf6ff6bc40
    role: context
  - path: pages/category/genomics.html
    sha256: c547a0b26dcd5d14133eed19fcfa5b125a403ea29636638f6a943c4a34271771
    role: context
  - path: pages/category/metabolism.html
    sha256: 6003ed74f1bd9d83e0182ce772d77ef3e831c80376968c6fefd428044232b454
    role: context
  - path: pages/category/morphology.html
    sha256: a14b017088dd624a32d6a5d7fa25e82eafca05350197867c9d47b34ad29b674c
    role: context
  - path: pages/category/observation.html
    sha256: b5bf7456551ba15429e2c0ca731f9ef3fc5613e44998d0b9762bdb2c45643724
    role: context
  - path: pages/category/other.html
    sha256: 48409fe836beba52701ec15b3ac7339a96f4fcab2a47a44fdc7367a6c668cca1
    role: context
  - path: pages/category/physiology.html
    sha256: a442fda0f827ba1a0e9895cd1810918b7495f7870a0ab5d2d220c25448074100
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 593eda4fd7001aabfd48620b0a6331fd11d4042e41781a5aee2dab8587618693
    role: context
  - path: pages/category/upper.html
    sha256: 9ac3468f40c4b734bd689debb0bb2ce623250fed1664caf4053d750852e7e661
    role: context
  - path: pages/data/traits.json
    sha256: 6bb9644a9a69dbc1b983e36a0997f8788398bcf3a5313f610ca0768edd2ca3b8
    role: context
  - path: pages/graph.html
    sha256: 824e252c2c0a674767d23197f682898f842a17f469e9fa0854f4d8430ce612ab
    role: context
  - path: pages/index.html
    sha256: 45af9c92a02b373f9c3936aecdf994e036b7630337ab815c7515db1e21024ce4
    role: context
  - path: pages/map.html
    sha256: 2ee7b0a0d77f0ea1e0b766e44f571b904f480008a416a946b92145ebb96e9d03
    role: context
  - path: pages/sequence-map.html
    sha256: 85882fe54a6f2f3f51e92d8b6b7319801cc0cab7c9c7fd581962ad2b182a2f21
    role: context
  - path: pages/traits/environment/halophilic.html
    sha256: 408892fad931cc83dfd320f123044af0a440c4a446232d07dfbea75b7a5d05ca
    role: context
  - path: pages/traits/environment/halophily_preference.html
    sha256: 3b35bc3a15a69322d07a00f7c5bfb84783f2fb82e0be315f008ce6f2ed2f3145
    role: context
  - path: pages/traits/environment/slightly_halophilic.html
    sha256: 5884c52f02d87bddceee85416c71773f8be012552f3183bd2b3be42389812fe9
    role: context
  - path: pages/umap.html
    sha256: 275c35dee2ea687a39399bec61711f89aa29ca0c751ab13a9399650f31ef1ed6
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 09ee63cdb801e9b73f92f7cf6f0f434ef109b0e1104db7c75d20592d12f58cc4
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: bff25f22613a53d4372dc92bd3601678f83fed82f538a1a08677a4ce9a0bd050
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e45f4946e66b00d0f49e5c422d873973ac064fb4fe1167b1073dc07d097bb527
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6ff9816b159c67a3f9d75c1b69d4064770ade1b7cff875dca6fca8d2c237419d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 69e6bf91ca5f0e7a65809ae61b0062d564b5d7f95ed1608996355a4986935a89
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
  - path: research/slightly_halophilic-growth-research-2026-12-28.md
    sha256: ed902b14fd3dfec918c881803d60d47338dbb11eff92ba5d3fe02a73f93437d4
    role: context
  - path: research/slightly_halophilic-growth-sources-2026-12-28.json
    sha256: cb43489beb493a66ec19c88272ddca512a7e345a3f30c82255cf4288dd1ffcfb
    role: context
  - path: research/temperature_delta-causal-sources-2026-12-19.json
    sha256: 107b9a553711eca998f25507d4711b0e0ae54a5239c2164914c4c73a56262164
    role: context
  - path: research/traits/environment/slightly_halophilic-deep-research-falcon.md
    sha256: 469aebe312af23337b2388eb1b9cee1fdca31d87abf0a111edc7e01adf3664a6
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
  target_id: METPO:1000625
  path: data/traits/environment/slightly_halophilic.yaml
  label: slightly halophilic
  ownership_note: Check the salinity for maximum growth, the distinction between the
    optimum and salt dependence, the METPO hierarchy and the evidence for each graph
    claim.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - METPO:1000625
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about overlapping growth
    optima and the comparison of electron acceptors.
  target_ids:
  - METPO:1000625
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000625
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
  - METPO:1000625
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
  - METPO:1000625
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000625
  command: just validate data/traits/environment/slightly_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000625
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
  - METPO:1000625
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
  - METPO:1000625
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000625
  command: just validate-strict data/traits/environment/slightly_halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 993 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000625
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
  - METPO:1000625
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
  - METPO:1000625
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 28 excerpts matched eight passages. The source inventory covers nine
    previous edges, the earlier evidence entry and the previous example. It records
    which earlier citations could be checked.
  target_ids:
  - METPO:1000625
  command: Compare the reported measurements and check excerpts in archived abstracts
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
  - METPO:1000625
  command: Compare the generated graphs and discussion text with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 993 examples resolved. The 88 existing label differences elsewhere
    are unchanged. All three example names agree with the archived taxonomy.
  target_ids:
  - METPO:1000625
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000625
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 149 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000625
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
  - METPO:1000625
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only three rows changed. The revised record now has nineteen nodes and
    twenty-one edges and moved from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Halophilic
    has two direct children and halophily preference has seven. Both revisions yield
    the same 20 pH and salinity recommendations and both fail the same assertions.
  target_ids:
  - METPO:1000625
  command: Compare the priority data and repeat both failed assertions on the parent
    and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/slightly_halophilic.yaml
  locator: Definition, parent, examples and both graphs
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The record distinguishes an optimum from the interval of concentrations
    that permitted growth. The second graph compares optima and intracellular solute
    measurements.
  snapshot_sha256: fc707facd01680a564715a9343aa73611fa79f201cb42bab571602c4fd61ae02
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml
  locator: Growth limits in the parent phenotype
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The parent review describes the distinction between a high minimum and
    tolerance of high salt. The numerical definition of the child refers to optimal
    growth.
  snapshot_sha256: 9d62346454e0d11f3809ed1ed02df88077e3acbaeadffaa4572095d6198ab3f6
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/slightly_halophilic-deep-research-falcon.md
  locator: Earlier report on adaptations to salinity
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The report supplied leads on ectoine and ion transport. Each organism and
    proposed explanation needs a separate check against primary evidence.
  snapshot_sha256: 469aebe312af23337b2388eb1b9cee1fdca31d87abf0a111edc7e01adf3664a6
- evidence_id: gta
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24670897&retmode=xml
  locator: PMID 24670897, abstract, description and growth of GTA13
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The authors call the archaeon slightly halophilic. They report a NaCl optimum
    of 0.35–0.40 M within a growth interval of 0.2–1.3 M. Sodium and magnesium were
    required.
  snapshot_sha256: 465e3a13f8c06810c6b9437b84806b171cc2df15d23ca4c2f5129e68b0670542
- evidence_id: alga
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12501437&retmode=xml
  locator: PMID 12501437, abstract, growth of O15-7
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The same bacterium is described as slightly halophilic and extremely halotolerant.
    It grew at 0–22% NaCl by weight per volume and grew best at 0.75–3.0%.
  snapshot_sha256: 097d5510fc445a7e2e62712156e86cfad0b97c39a5626f3b1cc9c8e4813d60f2
- evidence_id: soil
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20461464&retmode=xml
  locator: PMID 20461464, abstract, JSM 070026 and comparison of salts
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The isolate grew at 0–20% NaCl with an optimum of 2–4%. The corresponding
    potassium chloride values were 0–28% and 2–5%. The source reports mass per volume.
  snapshot_sha256: ce2ae0f5a5dbc39ced2996036a134f051bff56951987f912ccf2a5b2f3fd8432
- evidence_id: ions
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9758804&retmode=xml
  locator: PMID 9758804, abstract, anion substitution and chloride uptake
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: In Halobacillus halophilus bromide could replace chloride for growth. Measurements
    of chloride uptake address a separate question.
  snapshot_sha256: c3be432bfc5b681361ab3a3628088532ed6e24b202410efddeb19b01e421b999
- evidence_id: paired
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17651393&retmode=xml
  locator: PMID 17651393, abstract, paired salinity optima and compatible solutes
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: Halomonas campisalis grew best at 20 g NaCl per litre aerobically and 30
    g per litre during denitrification. The authors observed less ectoine production
    with nitrate than with oxygen. They also report effects of salinity and growth
    rate on the solute profile.
  snapshot_sha256: 02b868254bbab6bff847072089f8b0d87c52710dd5b81754b1c366f25fb1424d
- evidence_id: diversity
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18412960&retmode=xml
  locator: PMID 18412960, indexed review abstract, differences among relatives
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: Organisms in the same taxonomic group can differ in salt requirement and
    tolerance. The abstract does not give the two excerpts used in the previous graph.
  snapshot_sha256: c272d829b778c734ca7753fe1480f2092abf50ecfaea41f7c69006bc9e6cde3b
- evidence_id: organic
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29529204&retmode=xml
  locator: PMID 29529204, indexed review abstract, osmotic balance
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The review discusses the synthesis and accumulation of organic solutes.
    It gives no direct assignment of a transporter to the three example isolates.
  snapshot_sha256: 134fb6c1adf489db9a2520d1af05c83af59fcabd84721fe4a9c7837b3496ff07
- evidence_id: synthesis
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20849449&retmode=xml
  locator: PMID 20849449, abstract, Halomonas elongata DSM 2581
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The study describes ectoine synthesis and accumulation in this organism.
    It supplies a comparison for the intracellular solute in Halomonas campisalis.
  snapshot_sha256: 2a7b5c4fe560d7f81ae67f919295c7c281840f869fd10cfab9aaf31a3980d214
- evidence_id: names
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=54252,200904,1431282,2746,2729617,1547897,2242&retmode=xml
  locator: Archived NCBI taxonomy records for 1431282 and 200904
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The species names Methanohalophilus levihalophilus and Paraliobacillus
    ryukyuensis agree with the strain descriptions.
  snapshot_sha256: e48fc29575ef1e22596996ee34eb0b51504d13256596564f657dd010538258b9
- evidence_id: namecheck
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=200904,3447298&retmode=xml
  locator: Archived NCBI taxonomy record 200904
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: A second response from the same database confirms the spelling of Paraliobacillus
    ryukyuensis.
  snapshot_sha256: 26268a7970abb764c6e5d1a67033250cb40e4f03da15b550db6afe9a194ceb1c
- evidence_id: yaniella
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=504483,88058,269144,587739,190387,2725557&retmode=xml
  locator: Archived NCBI taxonomy record 587739
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The scientific name Yaniella soli agrees with the name in the publication.
    The example note identifies the strain.
  snapshot_sha256: d62c20f756db3e22115c11b0c139e62a0e200ac1cb7f549b9e2a62b8dbbe4971
- evidence_id: mass
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5234/property/MolecularFormula,MolecularWeight/JSON
  locator: PubChem CID 5234, molecular formula and molecular weight
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The archived entry lists ClNa and 58.44. I used 58.44 grams per mole for
    the NaCl calculations.
  snapshot_sha256: 73963b44f55009ee799b3943da13d39eceb7d15bbfe77db99cbd542fb1198096
- evidence_id: metpo
  kind: database
  reference: https://w3id.org/metpo/releases/2026-06-12/metpo.owl
  locator: METPO:1000625, definition and immediate superclass
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The class has halophilic as its direct parent. Its NaCl interval of 0.3–0.8
    M refers to optimal growth.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: inventory
  kind: record_content
  reference: research/slightly_halophilic-growth-sources-2026-12-28.json
  locator: References, earlier graph and calculations
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The inventory records the decision on each previous edge, the original
    units and the converted concentrations. It distinguishes the earlier references
    checked as abstracts from those that remain unresolved.
  snapshot_sha256: cb43489beb493a66ec19c88272ddca512a7e345a3f30c82255cf4288dd1ffcfb
- evidence_id: display
  kind: record_content
  reference: pages/traits/environment/slightly_halophilic.html
  locator: Embedded graphs, hierarchy and discussions
  accessed_at: '2026-12-28T03:20:44Z'
  support: supports
  summary: The page links to the direct parent and shows the three examples, two comparisons
    and two open questions.
  snapshot_sha256: 5884c52f02d87bddceee85416c71773f8be012552f3183bd2b3be42389812fe9
assessments:
- assessment_id: identity
  area: identity
  topic: Which property defines the interval?
  outcome: concern
  summary: The METPO definition concerns the optimum for growth. The prior direct
    parent was the broader preference class. The updated parent matches the ontology.
    Growth at zero added NaCl in the bacterial examples leaves a question about applying
    the salt requirement of the parent.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - metpo
  - record
  - previous
  - soil
  - alga
- assessment_id: units
  area: evidence
  topic: Which reported optima lie within the numerical limits?
  outcome: supported
  summary: Each percentage point by weight per volume equals 10 grams per litre. Dividing
    by 58.44 gives approximately 0.342–0.684 M for JSM 070026 and 0.128–0.513 M for
    O15-7. The latter extends below 0.3 M. The measured interval for GTA13 lies inside
    the band without conversion.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - gta
  - soil
  - alga
  - mass
  - metpo
- assessment_id: examples
  area: grounding
  topic: Which observations belong to each species?
  outcome: supported
  summary: The taxonomy names match the three species descriptions. The strain notes
    identify the experimental isolates. The reported description of O15-7 supports
    a qualified example because its optimum overlaps the interval only in part.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - names
  - namecheck
  - yaniella
  - gta
  - alga
  - soil
- assessment_id: tolerance
  area: scope
  topic: Why are both terms used for O15-7?
  outcome: supported
  summary: The optimum falls near the low end of the reported range. Growth at zero
    added NaCl and at high concentrations supports tolerance. That observation leaves
    sodium from other components unresolved.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - alga
  - diversity
  - record
- assessment_id: ions
  area: graph
  topic: Can a NaCl optimum establish an ion requirement?
  outcome: supported
  summary: The GTA13 paper specifically reports a need for sodium and magnesium. The
    other isolates supply no equivalent measurements in the checked abstracts. The
    potassium chloride series and the separate anion substitution study show why salt
    identity matters. A concentration for growth cannot identify a transporter.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - gta
  - soil
  - ions
- assessment_id: respiration
  area: graph
  topic: How do the two respiratory conditions compare?
  outcome: concern
  summary: The aerobic and denitrifying NaCl optima correspond to about 0.342 and
    0.513 M. The reported 500 mM maximum concerns ectoine in the cytoplasm. Lower
    ectoine production with nitrate coincided with a higher external salt optimum.
    The study leaves the causal relationship unresolved.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - paired
  - mass
  - organic
- assessment_id: transfer
  area: graph
  topic: How far does the ectoine evidence extend?
  outcome: supported
  summary: The study of Halomonas elongata documents synthesis of ectoine. The comparison
    in Halomonas campisalis describes variation in solute production. The original
    gene cluster and transporter assignments remain unverified for the three examples.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - synthesis
  - organic
  - paired
  - inventory
- assessment_id: review
  area: provenance
  topic: How were the previous graph and the new comparisons checked?
  outcome: supported
  summary: The research report supplied leads. The inventory pairs each excerpt with
    a location in an archived abstract and explains the previous claims. Both rendered
    graphs retain their observational scope.
  target_ids:
  - METPO:1000625
  evidence_ids:
  - background
  - inventory
  - display
findings:
- finding_id: scope
  issue_key: slight-halophily-optimum-scope
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The numerical boundary and the cause of the shift in optimum remain open
  description: The authors apply the label to an isolate whose optimal range extends
    below the METPO interval. Two organisms grow at zero added NaCl. The separate
    comparison of electron acceptors cannot establish that a change in ectoine production
    shifted the optimum.
  target_ids:
  - METPO:1000625
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#slight-halophily-optimum-and-zero
  - discussions#slight-halophily-electron-acceptor
  evidence_ids:
  - record
  - metpo
  - alga
  - soil
  - paired
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/slightly_halophilic.yaml
    role: authoritative trait record
actions:
- action_id: check-optimum-boundary
  description: Review how the parent requirement applies to overlapping growth optima.
    Check any additional primary evidence for a link between the measured optimum
    and ectoine production.
  finding_ids:
  - scope
  target_ids:
  - METPO:1000625
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/slightly_halophilic.yaml
    role: authoritative trait record
  acceptance_checks:
  - Keep the reported units and distinguish zero added NaCl from the absence of sodium.
  - Preserve the qualification on O15-7 unless a clearer interpretation of the boundary
    is supported.
  - Require a direct link between a molecular process and the measured optimum before
    attributing the shift to that process.
links:
- research/slightly_halophilic-growth-sources-2026-12-28.json
- research/slightly_halophilic-growth-research-2026-12-28.md
- history/records/slightly_halophilic/2026-12-28T031417Z-codex-857c95.yaml
- data/traits/environment/halophilic.yaml
- research/halophilic-salt-sources-2026-12-28.json
- research/traits/environment/slightly_halophilic-deep-research-falcon.md
- reviews/structured/20261228T024404Z-microbial-salt-requirement-and-chloride-uptake/review.yaml
- research/halophilic-salt-research-2026-12-28.md
- research/nacl_delta_high-causal-sources-2026-12-19.json
limitations:
- The scientific sources were checked as indexed titles and abstracts. No new data
  were retrieved. References flagged as unchecked remain unresolved.
- Zero added NaCl does not rule out sodium from other ingredients. The article abstracts
  leave the exact lower limits under other conditions open.
- The definition in METPO uses the optimum, while its parent refers to a salt requirement.
  The bacterial examples grow at zero added NaCl.
- The two reported optima for Halomonas campisalis support a comparison. Their relationship
  to ectoine production remains mechanistically unresolved.
- The author checked the work against local records. Earlier sources outside the inventory
  remain unverified in this review. The product checker skipped 122 entries. The two
  optional priority failures also occur on the parent revision.
tags:
- microbiology
- halophily
- salinity
- ectoine
```
