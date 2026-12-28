# Growth in salt, chloride uptake and survival after dilution

- Review: 20261228T024404Z-microbial-salt-requirement-and-chloride-uptake
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T02:33:23Z
- Finished UTC: 2026-12-28T02:44:04Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two organisms share the same upper growth limit but differ fiftyfold in their reported lower limits. The anion comparison distinguishes chloride uptake from bromide substitution. The transport protein and the duration of a salt requirement for survival remain open.

## Scope And Provenance

Check the evidence for salt requirements, the response to dilution, the example organisms and the two observational graphs.

Selection: The prior record described Halomonas elongata as a moderate halophile. The archived growth ranges allow a check of the high minimum implied by the definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cfd71de8f41271dfa3aa035f65afc2e26fdf7ca2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000620 | data/traits/environment/halophilic.yaml | maintained | halophilic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000620 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000620 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000620 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000620 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000620 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000620 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000620 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000620 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000620 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | METPO:1000620 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000620 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000620 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000620 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000620 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000620 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000620 | The discussion index gained two open questions about the time scale of survival and chloride transport. |
| validate history | passed | True | METPO:1000620 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000620 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000620 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000620 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000620 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000620 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000620 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000620 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000620 | All 991 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000620 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000620 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000620 | All 25 excerpts matched ten passages. The source inventory covers all twelve previous edges, one earlier evidence excerpt and two earlier examples. |
| rendered | passed | True | METPO:1000620 | The generated page shows seventeen nodes across two graphs, nineteen edges and four examples. The check covered the HTML and embedded data. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000620 | All 991 examples resolved. The 88 existing label differences elsewhere are unchanged. The four species names agree with the archived taxonomy. |
| qc | passed | True | METPO:1000620 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000620 | All 140 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000620 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000620 | Only the halophilic entry changed, moving from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### Does a high upper growth limit identify a high requirement?

identity: supported. Targets: METPO:1000620.

The two ranges have an upper bound in common and a fiftyfold difference in their lower bounds. A moderate halophile in the broader literature can grow at low salt on some media. The revised record retains the comparison without treating Halomonas elongata as a decisive example of a high minimum.

### Which observations distinguish a requirement from an optimum?

evidence: supported. Targets: METPO:1000620.

The observation without NaCl for QX-1 is direct. The tested positive range leaves the exact onset uncertain. The NRC-1 optimum is a separate strain observation. A concentration that gives slow growth of Wallemia falls below the optimum and still supports growth.

### How does the current species name relate to the source?

grounding: supported. Targets: METPO:1000620.

The archived synonym connects the current species label to the QX-1 study. The taxon refers to the species. The note limits the observation to the named strain. The fungus has a separate species reference.

### What does anion substitution show?

graph: supported. Targets: METPO:1000620.

Bromide could replace chloride in the growth comparison and iodide could not. That finding qualifies the general description of chloride dependence. The growth comparison does not establish how bromide entered the cells.

### Does the change in intracellular chloride identify a transporter?

graph: supported. Targets: METPO:1000620.

The ratio of external to internal concentrations fell from at least ten to about two. The authors describe energy dependence. The two protein masses are insufficient for assigning the activity to a particular sequence.

### Do osmolyte observations explain a lower limit?

graph: supported. Targets: METPO:1000620.

The salt and organic solute observations supply evidence for osmotic adjustment. The glycerol comparison includes changes in both directions. These observations do not establish a common cause of a high minimum.

### What duration of survival does the definition require?

scope: concern. Targets: METPO:1000620.

The dilution experiment measures viability in mixed salts. A positive result after nine days does not imply sustained multiplication. The examples describe growth more directly than survival, and the definition leaves the duration open.

### How were the earlier graph claims evaluated?

provenance: supported. Targets: METPO:1000620.

The archived abstracts replace the research summary as the source of the quoted passages. The inventory marks the earlier references that were rechecked. An omitted claim about a named protein can remain a research lead without being supported by these observations.

## Findings

### duration: The duration of salt dependence for survival remains uncertain

minor / open / confirmed; issue key: halophilic-growth-survival-duration.

The indexed evidence does not pair the growth limits of the four examples with a viability series in the same strains. The chloride comparison leaves the transport protein unidentified.

## Recommended Actions And Acceptance Checks

### check-paired-observations

Review strain-specific growth and viability data together, while checking the evidence for the identity of the chloride transporter separately.

- Keep the medium, mixed salts, growth endpoint and survival interval explicit in any comparison.
- Verify the strain before assigning the NRC-1 optimum to an interval from another report.
- Require a direct protein and function link before assigning chloride uptake to either candidate.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/halophilic.yaml; Definition, examples, two graphs and discussions | supports | The record distinguishes a salt requirement, an optimum, an osmotic response and survival during dilution. |
| previous | reviews/structured/20261220T164344Z-growth-with-and-without-salt/review.yaml; Salt preference and the growth optimum | supports | The earlier review of the parent phenotype distinguishes salt tolerance from a requirement and from the concentration at which growth is greatest. |
| background | research/traits/environment/halophilic-deep-research-falcon.md; Earlier synthesis on osmotic responses | supports | The report discusses organic solutes and intracellular salt. Direct links between specific proteins and a lower growth limit require their own evidence. |
| range | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=10721487&amp;retmode=xml; PMID 10721487, abstract, background to irradiation experiments | supports | The authors report salt intervals on complex media of 0.05–5.2 M for Halomonas elongata and 2.5–5.2 M for Halobacterium salinarum. The irradiation study itself used a smaller set of conditions. |
| optimum | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=36557695&amp;retmode=xml; PMID 36557695, first sentence and transcript comparison | supports | The optimum is 4.3 M NaCl for NRC-1. The two concentrations in the expression comparison cannot establish a lower limit. |
| negative | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=33860341&amp;retmode=xml; PMID 33860341, abstract, strain description | supports | QX-1 grew at 3–25% NaCl by weight per volume and failed to grow without NaCl. Its optimum was 7%. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&amp;retmode=xml; NCBI taxonomy records 2729617, 2242, 1570 and 2746 | supports | Halomonas maris appears as a synonym under Vreelandella maris. Halomonas elongata is distinct from Halobacterium salinarum. The taxonomy record for Halobacillus halophilus identifies the species. |
| fungus | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24162565&amp;retmode=xml; PMID 24162565, abstract, salinity series and organic solutes | supports | Wallemia ichthyophaga grew more slowly at 10% NaCl than at its optimum of 15–20%. The amount of glycerol rose with salinity and fell after a drop in external osmolarity. |
| fungal-name | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=575322,1182451,718002,1520782,245174,75750&amp;retmode=xml; NCBI taxonomy record 245174 | supports | The fungal name and species rank agree with the organism example. |
| survival | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17346353&amp;retmode=xml; PMID 17346353, abstract, Results | supports | The authors distinguish immediate lysis from viability after one to two days and after nine days in a dilute salt mixture. The longest observation concerns two isolates related to Haladaptatus. |
| transport | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=9758804&amp;retmode=xml; PMID 9758804, abstract, substitution and uptake results | supports | Growth varied with the anion present. The external to internal chloride ratio fell as growth increased. The study describes two possible components of the uptake system. |
| organic | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20849449&amp;retmode=xml; PMID 20849449, abstract, DSM 2581 | supports | Halomonas elongata synthesizes and accumulates ectoine at high salinity. This establishes a response to salt. It does not identify a minimum for growth. |
| general | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18412960&amp;retmode=xml; PMID 18412960, indexed review abstract, Halobacterium and osmotic balance | supports | The review describes a salt requirement for growth and structural stability in Halobacterium and many relatives. It distinguishes KCl accumulation from synthesis or uptake of organic solutes. |
| balance | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29529204&amp;retmode=xml; PMID 29529204, indexed review abstract, model organisms | supports | Halobacterium salinarum accumulates KCl. The review contrasts this with organic solutes in Halomonas and Wallemia. |
| context | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18442383&amp;retmode=xml; PMID 18442383, indexed review abstract, chloride dependence | supports | The review identifies the moderate halophile Halobacillus halophilus as an example of chloride dependence. The earlier primary abstract specifies the substitution result. |
| inventory | research/halophilic-salt-sources-2026-12-28.json; Prior claims and source locations | supports | The inventory records the disposition of all twelve earlier edges. Prior claims about transporter identity lack support in the passages checked here. |
| display | pages/traits/environment/halophilic.html; Embedded graphs, citations and organism examples | supports | The page renders separate comparisons for growth and survival, and for chloride uptake and growth. It carries both open questions. |

## Limits And Additional Notes

- The checked literature passages are archived abstracts. No new full article, figure or raw data review was performed.
- A lower limit for multiplication is distinct from a viability threshold. The studies do not pair both measurements in the same stock.
- The anion study leaves both transport candidates unresolved. Energy dependence cannot identify a particular protein.
- A response to high salinity does not establish the cause of a high salt requirement. Both graphs describe comparisons.
- The author checked the work against local records. Earlier sources outside the inventory remain unverified in this review. The product checker skipped 122 entries. The two optional priority failures also occur on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T024404Z-microbial-salt-requirement-and-chloride-uptake
kind: record
repository: CultureBotAI/TraitMech
title: Growth in salt, chloride uptake and survival after dilution
started_at: '2026-12-28T02:33:23Z'
finished_at: '2026-12-28T02:44:04Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked source passages, species names, measurements
    and the rendered record against the local source commit.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two organisms share the same upper growth limit but differ fiftyfold in their
  reported lower limits. The anion comparison distinguishes chloride uptake from bromide
  substitution. The transport protein and the duration of a salt requirement for survival
  remain open.
scope:
  description: Check the evidence for salt requirements, the response to dilution,
    the example organisms and the two observational graphs.
  selection: The prior record described Halomonas elongata as a moderate halophile.
    The archived growth ranges allow a check of the high minimum implied by the definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000620
  exclusions:
  - target: Molecular assignment and strain-specific viability thresholds
    reason: The checked abstracts do not assign either candidate protein or establish
      paired thresholds for survival and growth.
source:
  git_revision: cfd71de8f41271dfa3aa035f65afc2e26fdf7ca2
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
    sha256: 9848091a069652b967a4e8364c171e92829cfe343e28cb3610812fde819d5905
    role: context
  - path: app/discussions/data.js
    sha256: 5eed6e33348ef978072bdc72ef0733df189415772b89e6377efd5c3f01644f8a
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
    sha256: 7df6b433275c45b6b5b01ab6bc5330f0e39d092516baab1522cfb4f1a1410794
    role: context
  - path: dashboard/index.html
    sha256: a319fe111d597c5e4bcb0e22eaa7f8886ae26223499c1aa79d584a99ffb9b3d5
    role: context
  - path: data/traits/environment/euryhaline.yaml
    sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
    role: context
  - path: data/traits/environment/extremely_halophilic.yaml
    sha256: 15bf8267ffc4b393d3db1a13fa0738240dc94f5f017cce8322783f297f35d0f0
    role: context
  - path: data/traits/environment/halophilic.yaml
    sha256: 349a76a9304f2af9ab5e3d640d5835ea998d285d0005c57c26cbc7ea7ef81d8b
    role: target
  - path: data/traits/environment/halophily_preference.yaml
    sha256: 3c478a6fc62a966b490ddb3ab315f1a70c64fd1e38cba2dd1e2d215c1c461f9e
    role: context
  - path: data/traits/environment/halotolerant.yaml
    sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
    role: context
  - path: data/traits/environment/moderately_halophilic.yaml
    sha256: d9573c420c8313649a367d48e1c45d391199f5cf2f3e65bae3c607dc2c40f31b
    role: context
  - path: data/traits/environment/nacl_delta_high.yaml
    sha256: 530c6c9c382ea8d074721fdfd739274c791daa92fa59617dd03abd1b0f13b031
    role: context
  - path: data/traits/environment/non_halophilic.yaml
    sha256: d992ae2092eb41b4cb59c1a1d71e975664ee17eb75defede412b020efdaf7168
    role: context
  - path: data/traits/environment/slightly_halophilic.yaml
    sha256: 439a1c6cc793eb4a66f9ce16ebd843e808d7dad7f763db81937f4fa65340edba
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
  - path: history/records/halophilic/2026-12-28T023724Z-codex-1b0d31.yaml
    sha256: aa748278e3d0b23ca1610bb0cb801b2d089d834ffcd3641dcbc7b6dd91bdd624
    role: context
  - path: history/records/halophily_preference/2026-10-03T171054Z-codex-1254fc.yaml
    sha256: 8b01c741bb95648a612f57850ed761e43fb60ea7596069261f91cf775bba8bb0
    role: context
  - path: history/records/halophily_preference/2026-10-03T173242Z-codex-7657e5.yaml
    sha256: 7e602d5044768b311bf04605738f8b3deae56c9d77557f488fe6c7efec08dc9b
    role: context
  - path: history/records/halophily_preference/2026-12-20T155042Z-codex-978e1a.yaml
    sha256: e3b18853d500d9ddbcb76820386652d03d2de36cb347c06254ef5c407fb4feda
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
    sha256: d9cd0756be13207263a0cf68483dd214081ac51dba34847c9c5fe5c090a4bd1f
    role: context
  - path: pages/category/ecology.html
    sha256: 19d58db252a739bab8128d0ad320196cd8fcba9a4e4b320c4b8df53de38c213e
    role: context
  - path: pages/category/environment.html
    sha256: a91bfe3b8eb6a966a43e649f83b1bb7cbc1257b69343daa62236b280e023462b
    role: context
  - path: pages/category/genomics.html
    sha256: 2ddeb06bcf5f085525620525acea1a374c782a90a807c37de89d52127cdc6472
    role: context
  - path: pages/category/metabolism.html
    sha256: 2488627950b6a8d80157ac6e05f56df807ecb4f21231825eb2c5a9c9a5559709
    role: context
  - path: pages/category/morphology.html
    sha256: 975dd57febc2b26076f68c274f486ab9fb7dbd4b6624a85ad9a6d924712a3fcc
    role: context
  - path: pages/category/observation.html
    sha256: 03867bc440e84aafbae146f563b2ca4d5c080f27c11193adcafab166bc6f2604
    role: context
  - path: pages/category/other.html
    sha256: 5fada33215599e8ba4ca701556d9ab3a41868e0ff810ef5aa4cf53a81c043224
    role: context
  - path: pages/category/physiology.html
    sha256: 44c3d870cd46b60f49e7965014c3ede1a2c2efef16aa7189e08b26a58708ce46
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a98d218c1ed06561e32a58d4ccbda909ab3d8de1582ab6a6f8256849ed98b9b9
    role: context
  - path: pages/category/upper.html
    sha256: ea00a9b9282104dd7b37c8471710beb2e4a0169480ba71f611b62493e71ac001
    role: context
  - path: pages/data/traits.json
    sha256: 6db25461c1ced2524ebb28b2bd9aba82ea09d34c10ad1d4ad68bbf9172093cb5
    role: context
  - path: pages/graph.html
    sha256: cfe0e9f30ee8bf811264f8ba9211c46bf94892c464f84e173497438e93188977
    role: context
  - path: pages/index.html
    sha256: 7ef65dd8c3ff8487cdd4ae7a7dd5d14cff7edc4ef78b37be4ccbe25f387762bf
    role: context
  - path: pages/map.html
    sha256: 4a476aec48567ba9d55af5e20af50b7bb533d195476af2f05465da242a5769d3
    role: context
  - path: pages/sequence-map.html
    sha256: cc31b7cec2ab7d14a135f041b4b75b19894e74d70eb17f4d4cf36914bed0bfb4
    role: context
  - path: pages/traits/environment/halophilic.html
    sha256: d45eb34782c271fe2990330e0eee3a882ed89581217ef7aa7d8d3de18fc3b26c
    role: context
  - path: pages/traits/environment/halophily_preference.html
    sha256: 0c6e298a3a5656deb09bb8df133ff8cc1a62ee75c4ff24b2049d7fd26d5cc7b6
    role: context
  - path: pages/umap.html
    sha256: d6f78bef6238746cd924ca48cb287c40b79a560f83fcaeb9c4ae502f435bcdae
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3fcef6425043eaabce10385d268d2fdc3175ccfd05b39f3b979a19ec3d3ba4cc
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d624ad3581805827eb59da00f2b3fade2caa298ca5b6c8ab8d9b9cbf80c27be5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 634a656ff0582764b840f7c093afa032a939acfe41e62cc4e9038a119a336193
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e3959999106c5e6bf348c5044645142f8c67d2706aa1539d7a773ddf176f9f7a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b421a4aefefb3d4c2779f75102c591164b5c075603746bb533e6284e6bbef821
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 43c89d196b75c2ed4b9f17c8e4d7cc90e5896edffb1462f6b02909e380205939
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
  - path: research/nacl_delta_high-causal-research-2026-12-19.md
    sha256: 67c5c92f20cdbdab77f5971b721ded2448111394f3cda2b874178e03172fdf26
    role: context
  - path: research/nacl_delta_high-causal-sources-2026-12-19.json
    sha256: f21cd7e1e461d22dbd5681696514950447506cc31255be2dd8610af5033bf9a7
    role: context
  - path: research/traits/environment/halophilic-deep-research-falcon.md
    sha256: bcd3590c5e26cf1212dea033bd39329176df9aac5cdeadebac10d8bb3a3d8495
    role: context
  - path: research/xerophilic-water-research-2026-12-28.md
    sha256: bd3fdc3f0b1ceaf756e8e175702d68256018404fe6e65dac2947ef7457f1e223
    role: context
  - path: research/xerophilic-water-sources-2026-12-28.json
    sha256: fd516a6492df13aa88198bf193c3c1de6fd93c0ac50d62b396a34e19b17a056a
    role: context
  - path: reviews/structured/20261220T164344Z-growth-with-and-without-salt/review.md
    sha256: 864ac4ddee2fbdf17ead0d5c86bd08b36971e359b41ca5966ebafc4f9c5de133
    role: context
  - path: reviews/structured/20261220T164344Z-growth-with-and-without-salt/review.yaml
    sha256: a6ce557f95b1dcbd1882a9cddfadf0ca8a501ae796f8270b00b5776ae86391b4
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
  target_id: METPO:1000620
  path: data/traits/environment/halophilic.yaml
  label: halophilic
  ownership_note: Check the need for salt during microbial growth, the effects of
    substituting anions and the limits of survival after dilution. Distinguish an
    optimum from a requirement.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - METPO:1000620
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about the time scale of
    survival and chloride transport.
  target_ids:
  - METPO:1000620
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000620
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
  - METPO:1000620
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
  - METPO:1000620
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000620
  command: just validate data/traits/environment/halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000620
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
  - METPO:1000620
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
  - METPO:1000620
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000620
  command: just validate-strict data/traits/environment/halophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 991 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000620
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
  - METPO:1000620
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
  - METPO:1000620
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 25 excerpts matched ten passages. The source inventory covers all twelve
    previous edges, one earlier evidence excerpt and two earlier examples.
  target_ids:
  - METPO:1000620
  command: Reparse the ten indexed abstracts and compare the measured endpoints
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page shows seventeen nodes across two graphs, nineteen edges
    and four examples. The check covered the HTML and embedded data. It did not exercise
    browser interactions.
  target_ids:
  - METPO:1000620
  command: Compare the generated graphs and discussion text with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 991 examples resolved. The 88 existing label differences elsewhere
    are unchanged. The four species names agree with the archived taxonomy.
  target_ids:
  - METPO:1000620
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000620
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 140 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000620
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
  - METPO:1000620
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the halophilic entry changed, moving from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP.
    Both revisions yield the same 20 pH and salinity recommendations and both fail
    the same assertions.
  target_ids:
  - METPO:1000620
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/halophilic.yaml
  locator: Definition, examples, two graphs and discussions
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The record distinguishes a salt requirement, an optimum, an osmotic response
    and survival during dilution.
  snapshot_sha256: 349a76a9304f2af9ab5e3d640d5835ea998d285d0005c57c26cbc7ea7ef81d8b
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261220T164344Z-growth-with-and-without-salt/review.yaml
  locator: Salt preference and the growth optimum
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The earlier review of the parent phenotype distinguishes salt tolerance
    from a requirement and from the concentration at which growth is greatest.
  snapshot_sha256: a6ce557f95b1dcbd1882a9cddfadf0ca8a501ae796f8270b00b5776ae86391b4
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/halophilic-deep-research-falcon.md
  locator: Earlier synthesis on osmotic responses
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The report discusses organic solutes and intracellular salt. Direct links
    between specific proteins and a lower growth limit require their own evidence.
  snapshot_sha256: bcd3590c5e26cf1212dea033bd39329176df9aac5cdeadebac10d8bb3a3d8495
- evidence_id: range
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10721487&retmode=xml
  locator: PMID 10721487, abstract, background to irradiation experiments
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The authors report salt intervals on complex media of 0.05–5.2 M for Halomonas
    elongata and 2.5–5.2 M for Halobacterium salinarum. The irradiation study itself
    used a smaller set of conditions.
  snapshot_sha256: dc216eb08a5bb7b2d4910dd196e206c811a8463ca9f69c90a79b90ccc042cd9e
- evidence_id: optimum
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36557695&retmode=xml
  locator: PMID 36557695, first sentence and transcript comparison
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The optimum is 4.3 M NaCl for NRC-1. The two concentrations in the expression
    comparison cannot establish a lower limit.
  snapshot_sha256: 3e98cc2e83569782cbd6864638d0d643b909cd3234f3fc31d03dd3eea46a501e
- evidence_id: negative
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33860341&retmode=xml
  locator: PMID 33860341, abstract, strain description
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: QX-1 grew at 3–25% NaCl by weight per volume and failed to grow without
    NaCl. Its optimum was 7%.
  snapshot_sha256: e42d3c9928e322bc9a6fef1e6b1a6bea077eb050949e409fa60488957c14f817
- evidence_id: names
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=2242,2746,2729617,1547897,1570,463192,200904,562,1423,1834036,2257,1053,130048&retmode=xml
  locator: NCBI taxonomy records 2729617, 2242, 1570 and 2746
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: Halomonas maris appears as a synonym under Vreelandella maris. Halomonas
    elongata is distinct from Halobacterium salinarum. The taxonomy record for Halobacillus
    halophilus identifies the species.
  snapshot_sha256: 6a2db60773070bd888a9330ebf05b910fef8cfa99f064c90867745f91330c69b
- evidence_id: fungus
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24162565&retmode=xml
  locator: PMID 24162565, abstract, salinity series and organic solutes
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: Wallemia ichthyophaga grew more slowly at 10% NaCl than at its optimum
    of 15–20%. The amount of glycerol rose with salinity and fell after a drop in
    external osmolarity.
  snapshot_sha256: 27fe9c185fa694f995265dd047de00670b4ef0784616edb1eadd32fae879cc46
- evidence_id: fungal-name
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=575322,1182451,718002,1520782,245174,75750&retmode=xml
  locator: NCBI taxonomy record 245174
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The fungal name and species rank agree with the organism example.
  snapshot_sha256: ff3802019e0e2390daddaaa74529c14298b68ee52c2178b820d6ad74fa3b9051
- evidence_id: survival
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17346353&retmode=xml
  locator: PMID 17346353, abstract, Results
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The authors distinguish immediate lysis from viability after one to two
    days and after nine days in a dilute salt mixture. The longest observation concerns
    two isolates related to Haladaptatus.
  snapshot_sha256: d7cde0ac4f75e91a42cfed263eed64e5aca3b3d9670bb6e3438daf07a8491838
- evidence_id: transport
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9758804&retmode=xml
  locator: PMID 9758804, abstract, substitution and uptake results
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: Growth varied with the anion present. The external to internal chloride
    ratio fell as growth increased. The study describes two possible components of
    the uptake system.
  snapshot_sha256: c3be432bfc5b681361ab3a3628088532ed6e24b202410efddeb19b01e421b999
- evidence_id: organic
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20849449&retmode=xml
  locator: PMID 20849449, abstract, DSM 2581
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: Halomonas elongata synthesizes and accumulates ectoine at high salinity.
    This establishes a response to salt. It does not identify a minimum for growth.
  snapshot_sha256: 2a7b5c4fe560d7f81ae67f919295c7c281840f869fd10cfab9aaf31a3980d214
- evidence_id: general
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18412960&retmode=xml
  locator: PMID 18412960, indexed review abstract, Halobacterium and osmotic balance
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The review describes a salt requirement for growth and structural stability
    in Halobacterium and many relatives. It distinguishes KCl accumulation from synthesis
    or uptake of organic solutes.
  snapshot_sha256: c272d829b778c734ca7753fe1480f2092abf50ecfaea41f7c69006bc9e6cde3b
- evidence_id: balance
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29529204&retmode=xml
  locator: PMID 29529204, indexed review abstract, model organisms
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: Halobacterium salinarum accumulates KCl. The review contrasts this with
    organic solutes in Halomonas and Wallemia.
  snapshot_sha256: 134fb6c1adf489db9a2520d1af05c83af59fcabd84721fe4a9c7837b3496ff07
- evidence_id: context
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18442383&retmode=xml
  locator: PMID 18442383, indexed review abstract, chloride dependence
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The review identifies the moderate halophile Halobacillus halophilus as
    an example of chloride dependence. The earlier primary abstract specifies the
    substitution result.
  snapshot_sha256: 47595cda083a331b9cbabed3c27263fb1f3bd9beeb4b342790e508043c179910
- evidence_id: inventory
  kind: record_content
  reference: research/halophilic-salt-sources-2026-12-28.json
  locator: Prior claims and source locations
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The inventory records the disposition of all twelve earlier edges. Prior
    claims about transporter identity lack support in the passages checked here.
  snapshot_sha256: 5e8b421deac4030135a4896b06919ef52f8f0798542b52ce0511fd046ef2c8fd
- evidence_id: display
  kind: record_content
  reference: pages/traits/environment/halophilic.html
  locator: Embedded graphs, citations and organism examples
  accessed_at: '2026-12-28T02:44:04Z'
  support: supports
  summary: The page renders separate comparisons for growth and survival, and for
    chloride uptake and growth. It carries both open questions.
  snapshot_sha256: d45eb34782c271fe2990330e0eee3a882ed89581217ef7aa7d8d3de18fc3b26c
assessments:
- assessment_id: identity
  area: identity
  topic: Does a high upper growth limit identify a high requirement?
  outcome: supported
  summary: The two ranges have an upper bound in common and a fiftyfold difference
    in their lower bounds. A moderate halophile in the broader literature can grow
    at low salt on some media. The revised record retains the comparison without treating
    Halomonas elongata as a decisive example of a high minimum.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - record
  - range
  - general
  - organic
  - previous
- assessment_id: threshold
  area: evidence
  topic: Which observations distinguish a requirement from an optimum?
  outcome: supported
  summary: The observation without NaCl for QX-1 is direct. The tested positive range
    leaves the exact onset uncertain. The NRC-1 optimum is a separate strain observation.
    A concentration that gives slow growth of Wallemia falls below the optimum and
    still supports growth.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - negative
  - optimum
  - range
  - fungus
- assessment_id: names
  area: grounding
  topic: How does the current species name relate to the source?
  outcome: supported
  summary: The archived synonym connects the current species label to the QX-1 study.
    The taxon refers to the species. The note limits the observation to the named
    strain. The fungus has a separate species reference.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - names
  - negative
  - fungal-name
  - fungus
- assessment_id: anions
  area: graph
  topic: What does anion substitution show?
  outcome: supported
  summary: Bromide could replace chloride in the growth comparison and iodide could
    not. That finding qualifies the general description of chloride dependence. The
    growth comparison does not establish how bromide entered the cells.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - context
  - transport
  - record
- assessment_id: uptake
  area: graph
  topic: Does the change in intracellular chloride identify a transporter?
  outcome: supported
  summary: The ratio of external to internal concentrations fell from at least ten
    to about two. The authors describe energy dependence. The two protein masses are
    insufficient for assigning the activity to a particular sequence.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - record
  - transport
  - inventory
- assessment_id: response
  area: graph
  topic: Do osmolyte observations explain a lower limit?
  outcome: supported
  summary: The salt and organic solute observations supply evidence for osmotic adjustment.
    The glycerol comparison includes changes in both directions. These observations
    do not establish a common cause of a high minimum.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - general
  - balance
  - organic
  - fungus
- assessment_id: survival
  area: scope
  topic: What duration of survival does the definition require?
  outcome: concern
  summary: The dilution experiment measures viability in mixed salts. A positive result
    after nine days does not imply sustained multiplication. The examples describe
    growth more directly than survival, and the definition leaves the duration open.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - record
  - general
  - survival
  - range
- assessment_id: review
  area: provenance
  topic: How were the earlier graph claims evaluated?
  outcome: supported
  summary: The archived abstracts replace the research summary as the source of the
    quoted passages. The inventory marks the earlier references that were rechecked.
    An omitted claim about a named protein can remain a research lead without being
    supported by these observations.
  target_ids:
  - METPO:1000620
  evidence_ids:
  - background
  - inventory
  - display
findings:
- finding_id: duration
  issue_key: halophilic-growth-survival-duration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The duration of salt dependence for survival remains uncertain
  description: The indexed evidence does not pair the growth limits of the four examples
    with a viability series in the same strains. The chloride comparison leaves the
    transport protein unidentified.
  target_ids:
  - METPO:1000620
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#halophilic-salt-and-survival
  evidence_ids:
  - record
  - range
  - survival
  - transport
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/halophilic.yaml
    role: authoritative trait record
actions:
- action_id: check-paired-observations
  description: Review strain-specific growth and viability data together, while checking
    the evidence for the identity of the chloride transporter separately.
  finding_ids:
  - duration
  target_ids:
  - METPO:1000620
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/environment/halophilic.yaml
    role: authoritative trait record
  acceptance_checks:
  - Keep the medium, mixed salts, growth endpoint and survival interval explicit in
    any comparison.
  - Verify the strain before assigning the NRC-1 optimum to an interval from another
    report.
  - Require a direct protein and function link before assigning chloride uptake to
    either candidate.
links:
- research/halophilic-salt-sources-2026-12-28.json
- research/halophilic-salt-research-2026-12-28.md
- history/records/halophilic/2026-12-28T023724Z-codex-1b0d31.yaml
- data/traits/environment/halophily_preference.yaml
- research/halophily_preference-causal-sources-2026-12-20.json
- research/traits/environment/halophilic-deep-research-falcon.md
- reviews/structured/20261220T164344Z-growth-with-and-without-salt/review.yaml
- research/halophily_preference-causal-research-2026-12-20.md
- research/nacl_delta_high-causal-sources-2026-12-19.json
limitations:
- The checked literature passages are archived abstracts. No new full article, figure
  or raw data review was performed.
- A lower limit for multiplication is distinct from a viability threshold. The studies
  do not pair both measurements in the same stock.
- The anion study leaves both transport candidates unresolved. Energy dependence cannot
  identify a particular protein.
- A response to high salinity does not establish the cause of a high salt requirement.
  Both graphs describe comparisons.
- The author checked the work against local records. Earlier sources outside the inventory
  remain unverified in this review. The product checker skipped 122 entries. The two
  optional priority failures also occur on the parent revision.
tags:
- microbiology
- halophily
- chloride
- osmotic-balance
```
