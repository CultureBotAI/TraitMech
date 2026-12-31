# Facultative growth and the contribution of acetate metabolism in E. coli MG1655

- Review: 20261228T002958Z-facultative-growth-and-acetate-metabolism
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T00:17:55Z
- Finished UTC: 2026-12-28T00:29:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

E. coli MG1655 and all three derivatives grew with and without oxygen. Loss of either acetate-pathway enzyme had a larger effect on the growth rate without oxygen. The growth phenotype persists in the absence of both enzymes. Residual acetate and cellular ATP leave the size of the energetic contribution unresolved.

## Scope And Provenance

Review the definition, the two examples and graphs, both enzyme references, all earlier edges and the two discussion questions.

Selection: The earlier graph described regulatory switching. Paired primary data allow a direct comparison of the phenotype and the effects of impaired acetate metabolism.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6691dff933b06d98d1f451ba96d4b62f0b38b659.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000605 | data/traits/environment/facultatively_anaerobic.yaml | maintained | facultatively anaerobic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000605 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000605 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000605 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000605 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000605 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000605 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000605 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000605 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000605 | The UniProt audit reported no findings for 649 uses. |
| ground nodes | passed | True | METPO:1000605 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000605 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000605 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000605 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000605 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000605 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000605 | The discussion index gained two open questions linked to the two graphs. |
| validate history | passed | True | METPO:1000605 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000605 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000605 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000605 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000605 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000605 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000605 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000605 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000605 | All 984 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000605 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000605 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000605 | Both parses located all 22 excerpts in nine passages across five articles. Checked all four rows against Tables 1 to 3, the two enzyme entries and the disposition of all eight prior edges. |
| rendered | passed | True | METPO:1000605 | The generated page contains the thirteen nodes, eleven edges, two cited taxa and two protein examples. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000605 | All 984 examples resolved. The 88 earlier label differences elsewhere are unchanged. The enzyme entries use K-12, the parent taxon of MG1655. The coverage report correctly counts zero exact matches. |
| qc | passed | True | METPO:1000605 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000605 | All 150 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000605 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000605 | Only the node and edge counts changed for facultatively anaerobic. Its action remains CURATE_ROOT. Both versions produce the same rendered dashboard and the same 20 pH and salinity recommendations. The same two assertions fail in both versions. |

## Scientific And Domain Assessments

### Which observations are needed for this record?

identity: supported. Targets: METPO:1000605.

Both growth observations must concern the same organism. The two growth tables meet that criterion. The cited classification also asks whether oxygen can serve in respiration. Growth in air alone leaves this distinction open.

### Is a metabolic switch a universal requirement?

graph: supported. Targets: METPO:1000605.

The contextual graph describes three available processes in E. coli. The anaerobic routes are alternatives. The graph connects them to a joint growth observation and avoids making either route essential to every facultative organism.

### Does the changed species name refer to the measured culture?

grounding: supported. Targets: METPO:1000605.

The earlier abstract links JW/VK-KG4 with DSM 14988. The later species study supplies the synonymy. A species-level label accommodates the change without moving the growth measurements to AB04.

### Do the same strains grow under both oxygen conditions?

quantity: supported. Targets: METPO:1000605.

Every rate is positive. Relative to MG1655 the anaerobic reductions were 60.5%, 37.2% and 34.9%. The corresponding aerobic reductions were 16.0%, 9.3% and 9.3%. These are comparisons of point estimates. They leave statistical interaction untested.

### How do the two enzyme activities connect?

graph: supported. Targets: METPO:1000605.

Pta supplies acetyl phosphate. AckA consumes it in a reaction producing ATP and acetate. Reversing the written direction of the reversible kinase equation gives the reported acetate-producing direction. ATP is a product of this reaction. The growth evidence concerns the whole pathway.

### Does a larger residual acetate yield imply faster growth?

quantity: supported. Targets: METPO:1000605.

The AckA comparison gives the slowest anaerobic growth despite the highest residual acetate yield among the derivatives. The association cannot be reduced to how much acetate the cells release.

### How much of the rate change follows from loss of ATP synthesis?

quantity: supported. Targets: METPO:1000605.

The text reports lower ATP concentrations for the AckA and double-loss strains than for MG1655. The concentration of ATP combines production and consumption. The measurements cannot isolate the effect of acetyl phosphate or assign a fraction of the growth effect to ATP production.

### Which taxon should the enzyme examples carry?

grounding: supported. Targets: METPO:1000605.

The native reviewed entries identify K-12. The primary growth data resolve MG1655. Keeping both identifiers preserves the parent relationship and explains the absence of exact taxon matches. The older review independently distinguishes archived references from historical assay stocks.

### Why are the two enzyme nodes grounded differently?

grounding: supported. Targets: METPO:1000605.

The Pta node covers the bacterial family. The specific AckA node is narrower than the available acetate and propionate kinase family. The separate activity nodes have exact GO identifiers.

### What remains of the earlier regulatory explanation?

provenance: supported. Targets: METPO:1000605.

The review supports FNR and ArcB–ArcA regulation in E. coli. It does not establish each previous edge in the paired comparison. Four edges lacked excerpts. The inventory preserves the earlier references and the discussion retains the mechanistic question.

### Can readers distinguish observation from interpretation?

evidence: supported. Targets: METPO:1000605.

The page identifies the measured rates and places uncertainty about oxygen respiration and energy conservation in the two linked questions. The growth tables and the separate doubling times support the same broad phenotype.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/facultatively_anaerobic.yaml; Definition, two examples, context and mechanism graphs, two discussion questions | supports | The definition requires growth under both oxygen conditions. The mechanism describes the effects of acetate metabolism on growth rate in one strain background. |
| previous | reviews/structured/20261213T190852Z-aerobic-overflow-conditional-acetate/review.yaml; Pta, AckA, enzyme references and assays in the aerobic overflow record | supports | The related review distinguishes the shared enzymatic steps from the circumstances of aerobic overflow. It flags the scope of the protein family, native entry dates and historical clone identities. |
| background | research/traits/environment/facultatively_anaerobic-deep-research-falcon.md; Prior synthesis on oxygen regulation | supports | The earlier analysis describes FNR, ArcB–ArcA and acceptor-dependent regulation in E. coli and cautions against universalizing its regulatory architecture. |
| terms | https://pmc-oa-opendata.s3.amazonaws.com/PMC4743139.1/PMC4743139.1.xml; Introduction, second body paragraph | supports | The authors distinguish growth in air from the capacity to use oxygen for respiration. They include the latter in their definition of facultative anaerobes. |
| times | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16142505&amp;retmode=xml; Indexed abstract, growth comparison and strain synonyms | supports | The investigators report doubling times of 34 minutes with oxygen and 40 minutes without oxygen for glucose in JW/VK-KG4. They identify lactate as the major anaerobic fermentation product. They give DSM 14988 as an alternate designation for the same isolate. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=36087143&amp;retmode=xml; Indexed abstract, genome comparisons and conclusion | supports | The later study assigns Anoxybacillus kamchatkensis DSM 14988 to A. ayderensis. The two type strains in the study remain distinct cultures. |
| alternatives | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7747938&amp;retmode=xml; PMID 7747938, indexed review abstract | supports | The review places aerobic respiration, respiration with other acceptors and fermentation in the context of oxygen availability in E. coli. It describes FNR and ArcB–ArcA as regulatory systems. |
| study | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML; Abstract, Introduction and Table 1 | supports | MG1655 is the parent of KBM1081, KBM1082 and KBM1084. The derivatives lack AckA, Pta and both activities respectively. The acetate-forming pathway couples acetyl phosphate formation and use to ATP production. |
| rates | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML; Tables 2 and 3, first four rows, growth rate and biomass yield columns | supports | The anaerobic growth rates per hour were 0.43, 0.17, 0.27 and 0.28 in parent, AckA, Pta and double-loss order. The aerobic rates were 0.75, 0.63, 0.68 and 0.68. The parent also had higher biomass yield than the derivatives without oxygen. The yields were similar with oxygen. |
| acetate | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML; Table 2, acetate yields and the accompanying Results | supports | The strain lacking AckA produced 0.25 mol acetate per mol glucose. The strains lacking Pta alone and both enzymes produced 0.02 and 0.03 respectively. The strain with more residual acetate grew more slowly. |
| pool | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML; Results, ATP concentrations and reported complementation | supports | The reported ATP concentrations were 5.2, 2.8 and 4.2 micromoles per gram dry cell weight for MG1655, KBM1081 and KBM1084. The authors report restoration of growth and acetate production. The Results refer to supplementary data for that comparison. |
| taxonomy | https://rest.uniprot.org/taxonomy/511145.json; Taxon 511145 and parent field | supports | The active taxon for MG1655 has the direct parent Escherichia coli (strain K12), taxon 83333. |
| transferase | https://rest.uniprot.org/uniprotkb/P0A9M8.json; P0A9M8, entry 151 and sequence 2 | supports | The reviewed 714-residue K-12 protein has locus names b2297 and JW2294. It forms acetyl phosphate from acetyl-CoA and phosphate in the direction considered here. |
| kinase | https://rest.uniprot.org/uniprotkb/P0A6A3.json; P0A6A3, entry 145 and sequence 1 | supports | The reviewed 400-residue K-12 protein has locus names b2296 and JW2293. Its reversible reaction is written in the direction of ATP consumption in the database. |
| family | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR016475/; IPR016475, name and entry type | supports | The family refers to bacterial phosphate acetyltransferases. |
| broader | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/; IPR004372, name and entry type | supports | This family covers acetate and propionate kinases. The specific AckA node retains a reviewed label. |
| ptaterm | https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959; GO:0008959, term label and definition | supports | The term represents phosphate acetyltransferase activity. |
| ackterm | https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776; GO:0008776, term label and definition | supports | The term represents the reversible acetate kinase reaction. |
| processes | GO; GO:0009060, GO:0009061, GO:0006113 and GO:0008283 | supports | The local ontology distinguishes aerobic respiration, anaerobic respiration, fermentation and proliferation of a population. |
| chemistry | ChEBI; CHEBI:22191 and CHEBI:30616 | supports | The identifiers name reference forms of acetyl phosphate and ATP. The study does not resolve intracellular speciation. |
| relations | RO; RO:0002326, RO:0002327 and RO:0002234 | supports | The controlled predicates separate contributions to growth from activity assignments and reaction products. |
| trace | research/facultatively_anaerobic-acetate-sources-2026-12-28.json; Prior claims, source objects, paragraph digests and paired growth data | supports | The inventory gives the disposition of each earlier edge, the two citations and the two examples. It preserves the table values and distinguishes established observations from the unresolved roles of individual regulators. |
| render | pages/traits/environment/facultatively_anaerobic.html; Graph data, evidence, examples and discussions | supports | The rendered evidence retains both oxygen conditions, the taxonomic qualifiers and the unresolved explanations for the rate differences. |

## Limits And Additional Notes

- This is a self-review. The paired E. coli observations and classification were checked in two archived articles. The regulatory review, JW/VK-KG4 description and taxonomic revision were available as indexed abstracts.
- The reported recovery relies on the Results text. Supplementary Table 2 was not inspected independently. The comparison leaves the effect of acetyl phosphate unresolved.
- The protein entries identify the parent taxon. The available evidence does not establish exact sequences for individual cultures. Some displaced citations could not be independently verified.
- The offline product check skipped 122 entries without adapters. Two optional priority assertions also failed on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T002958Z-facultative-growth-and-acetate-metabolism
kind: record
repository: CultureBotAI/TraitMech
title: Facultative growth and the contribution of acetate metabolism in E. coli MG1655
started_at: '2026-12-28T00:17:55Z'
finished_at: '2026-12-28T00:29:58Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the archived papers and abstracts, compared
    the growth tables across conditions, verified enzyme and taxon identifiers and
    checked the committed record and rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: E. coli MG1655 and all three derivatives grew with and without oxygen. Loss
  of either acetate-pathway enzyme had a larger effect on the growth rate without
  oxygen. The growth phenotype persists in the absence of both enzymes. Residual acetate
  and cellular ATP leave the size of the energetic contribution unresolved.
scope:
  description: Review the definition, the two examples and graphs, both enzyme references,
    all earlier edges and the two discussion questions.
  selection: The earlier graph described regulatory switching. Paired primary data
    allow a direct comparison of the phenotype and the effects of impaired acetate
    metabolism.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000605
source:
  git_revision: 6691dff933b06d98d1f451ba96d4b62f0b38b659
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
    sha256: cbc88491c4c2284e9549158a41777120fe5ab464c9a3b90b6af8112ac117aea7
    role: context
  - path: app/dashboard/priority.json
    sha256: 4ff427ff3f1796e5900465c692fc093fe38cf697b2117c3b9cb48f0d5795d57c
    role: context
  - path: app/discussions/data.js
    sha256: fe99ce9a6ddb7f4f54852c68be2b27e31f70206f617c156b6d89df0dc115cdf9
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
    sha256: 27f69e4ca4e0a198bb64793de4051bb63cbc7b4fff61716dee1fa654c7c571b5
    role: context
  - path: data/traits/environment/aerobic.yaml
    sha256: 5dc5609f2fe58c2bc0b7a95a38a5593fa48dfb71a16b92c683311d79d0005768
    role: context
  - path: data/traits/environment/aerotolerant.yaml
    sha256: 4ae40096583868e5ab9b31f8aec3a81a09938faf24391f57a6a34b32b2efb3a8
    role: context
  - path: data/traits/environment/anaerobic.yaml
    sha256: 8162b61d5a28127006ccacdc34c59328eb9e621a101024a9c0b89f577992630e
    role: context
  - path: data/traits/environment/facultative_oxygen_preference.yaml
    sha256: 146151a10541d48d38410435c282cd022bbafa9630e1f004771c6b85c18c3e6f
    role: context
  - path: data/traits/environment/facultatively_aerobic.yaml
    sha256: 8cbdf86a001a282796f1a651e19f5408020bb44104409b1b69920cd7f87ac2cb
    role: context
  - path: data/traits/environment/facultatively_anaerobic.yaml
    sha256: 0b7a45e6d152fd3776cf5738d35a754a68831375dd76c4345d3b64c132382c02
    role: target
  - path: data/traits/environment/obligately_anaerobic.yaml
    sha256: 1b12125f8ec6d84631f89b837dd2568e670cdeca8997b3afabca31c122130a60
    role: context
  - path: data/traits/environment/oxygen_preference.yaml
    sha256: 16829173ea947f2fef083f673c51519aad962d6812fcd54826ea86f055c5a40b
    role: context
  - path: data/traits/environment/strictly_anaerobic.yaml
    sha256: f7872f0e68be32ac4e6ccb62c33212750018544dfe7ab67446f1e1b1b2893bd0
    role: context
  - path: data/traits/metabolism/aerobic_respiration.yaml
    sha256: 84d448d338b597862d7cd0ec77e3c68bc3ceca8874e6fdd284920adac75e8fbc
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: 3c97929df4d9214ae89022e50bd7e7b3f8058c9bbce9994fa3ee42277e1e9dbb
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 5ae59f70f8f7a71806db0bac3a07c9773cef674b2677a1736545ee5321b91e0c
    role: context
  - path: data/traits/metabolism/mixed_acid_fermentation.yaml
    sha256: db01d31f9f5817aba8ad15ab533dd24be93d42c46cfc9c1852c2a40a5e8f5fb8
    role: context
  - path: data/traits/metabolism/substrate_level_phosphorylation.yaml
    sha256: 3ba64e465c5a79b319f75ae81eefd9116c9da48ce705da3fa364f3bf9310cd27
    role: context
  - path: data/traits/physiology/aerobic_overflow_metabolism.yaml
    sha256: 4d03622745e26e7c15cb1d00f3382201bdc582e6ba2f152f670c420a539a4d54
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
  - path: history/records/aerobic_overflow_metabolism/2026-10-12T010648Z-codex-c4f5f8.yaml
    sha256: f5990f9c9dd1941ed18aa88f596cda7c6402bae50ca62a6422613033d5e6d20d
    role: context
  - path: history/records/aerobic_overflow_metabolism/2026-10-12T010851Z-codex-43a225.yaml
    sha256: 62d2f1d415d52ef7da5bfddf72da186e92f0a3590921c1d32c75d2e67363a633
    role: context
  - path: history/records/aerobic_overflow_metabolism/2026-10-12T015455Z-codex-b0453d.yaml
    sha256: a520e9fd8d7568598ba887841659f21ad5948742d4e00acd7b52390ed324ee68
    role: context
  - path: history/records/aerobic_overflow_metabolism/2026-12-13T184557Z-codex-db6109.yaml
    sha256: 676e7b7f44685e6ec9fead4d4011783bbc0e7e209eb8b4c64f5d7bdcfefff5c6
    role: context
  - path: history/records/facultatively_anaerobic/2026-12-28T002313Z-codex-3a2e8c.yaml
    sha256: d942db8bf3d2c8843954a901d82e097260eb8d498f93b76e9caf0e043a671ef6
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
    sha256: 3b858a13640a989cd7b6e59da8de67475af2fdcc2221cbf47f7fd57a4c8958e6
    role: context
  - path: pages/category/ecology.html
    sha256: 6b7d5014c90bec6818c75abc56461fbf66ee2bff8be1221b424e21bf3ff35e92
    role: context
  - path: pages/category/environment.html
    sha256: 397461495d7bf07fc6903833db4771dc4adde3db5125584b4c7d0f9e72fe5d30
    role: context
  - path: pages/category/genomics.html
    sha256: 0afaa0a476578dc14d24bd6d2182ad94ed4266618ab14685798869eefbd160b9
    role: context
  - path: pages/category/metabolism.html
    sha256: 7335ea54c2699569769d850c7b217f154278c8a5eaeb86078fbf14e03d0f7b98
    role: context
  - path: pages/category/morphology.html
    sha256: 149c0dc92c6557fec21e8016c78298f28282ec1870d72e0d271695541c8e9aeb
    role: context
  - path: pages/category/observation.html
    sha256: 415dfcf6f032a228ba6d68c954b71236e1f22842946de426c59e34f6b7b79487
    role: context
  - path: pages/category/other.html
    sha256: 74f9881eb99f5c12bea2d46b368ba1a247aa6fda8a090c8fc24953f2327b8a82
    role: context
  - path: pages/category/physiology.html
    sha256: 2d0520ca94852aabf1f37a8afa2a78831a433f4cdc76468ff1b28be5eed6e339
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 82cdce75c56e93f33d81415604075f17a06bc98f3e654d5be4943def851f1fde
    role: context
  - path: pages/category/upper.html
    sha256: 462c564c36c8918ab44602abe392bc42366a9cc2d98ba3ad40b6ca6119e18115
    role: context
  - path: pages/data/traits.json
    sha256: 38a5e514fe34d2175f4fe21dfb66df3e908be286dfef6f42fe4f930f74779473
    role: context
  - path: pages/graph.html
    sha256: d5cde8c7f1dd2ec3628a701b1bb22f1ef4a5f5a0fac02cd1f0a06678351335b9
    role: context
  - path: pages/index.html
    sha256: d071b922deebc45465d07c21b44b930bab156617715807645b0cb561d0a1d457
    role: context
  - path: pages/map.html
    sha256: aa16e4b98a5028db904f8c3a3142664be0bf5692ab70afe060bf30a214679b44
    role: context
  - path: pages/sequence-map.html
    sha256: 20bf5970dc96145bfc198950575da74c7529abb274f33a45d8034213995b11ed
    role: context
  - path: pages/traits/environment/facultatively_anaerobic.html
    sha256: 8859717c232f2e3d88501f0c0fd694961a00cecedf5aee7e58c065f73a1d9cb6
    role: context
  - path: pages/traits/physiology/aerobic_overflow_metabolism.html
    sha256: 6cccfb8ef956a5787af0011e81fca39ec82cd62934e1eb223a4f3400f897df73
    role: context
  - path: pages/umap.html
    sha256: 49926d97a9f92fe5e1f3f995ec61fbcb2f049d31ae18c407d6b527b631f0c62a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3efc5ac79b2799405c3a4e86b5f4ab56f6851424803ed223ab0fc7125a907709
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d86f0e1369413e1ce6e0df4f20907d9f980a7e33a9efb55ff5cd55b416a09eff
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a730cb6e24bafecbde94ed77744072bde75503d2532d3751ff9a5c57be500e1d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: f0e06a75905e4abe0a85b5458e4369b8c2d0adef1798b3fafca753fb35bf1d5d
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4f6597071765c5aeb6080a62b20a83a07675a45c537792c7f2b7ee85acfde0a9
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d39cb5d33704c3b9519dbddcd0759c0015ed50420459bb6b2d6872ec5366825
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
    sha256: 255cd81ce6e6f3e91c3365b7a38740f7ecc984d75b15949188a28c7d62717877
    role: context
  - path: research/aerobic_overflow_metabolism-causal-research-2026-12-13.md
    sha256: 0f807db1b77f9d42bd0313f69e6a1763f388f861452c2f28f6e9f63fabfd283c
    role: context
  - path: research/aerobic_overflow_metabolism-causal-sources-2026-12-13.json
    sha256: 19dd976de22cb5b1a4e3e3389b378684117d5eb08665e0bafdb6b976183d2b00
    role: context
  - path: research/anaerobic-respiratory-growth-research-2026-12-28.md
    sha256: 1cac2627fbe4c612795e514af256547cefb1004ad62a10ac513debcb1f64e35f
    role: context
  - path: research/anaerobic-respiratory-growth-sources-2026-12-28.json
    sha256: d2f846b78da00d5b6877ed2d68879d38699df4ee203daa4c79d4aba613464e57
    role: context
  - path: research/chemoheterotrophic-causal-research-2026-12-17.md
    sha256: 4a0a263b75efaf19f337f2740e0119cc7927c0554a7d8fd2ee91b3a904b8d754
    role: context
  - path: research/chemoheterotrophic-causal-sources-2026-12-17.json
    sha256: cb46cfc8fede45270c027ce876f061ea54c59bd36f201b4cbbf96c401ca339b5
    role: context
  - path: research/facultatively_anaerobic-acetate-research-2026-12-28.md
    sha256: 5a51eccd1f0046604d8d29bb56c79042e8c4bf7f9e1d4a099f10ed2b0c842649
    role: context
  - path: research/facultatively_anaerobic-acetate-sources-2026-12-28.json
    sha256: a9992d902cd15fd9bd327bde76ee5a5e55e022e34f4aba017aa487d078dc9e6a
    role: context
  - path: research/mixedacid-causal-research-2026-12-11.md
    sha256: c45f6efe9554842c4b3028371aae55eb7a221e15a355897c6d752a22493d9c8f
    role: context
  - path: research/mixedacid-causal-sources-2026-12-11.json
    sha256: aa79f5a2e2c7aeaf2411b566bcee6bacc97b002610409687ef9cd117b064bee6
    role: context
  - path: research/slp-causal-research-2026-12-12.md
    sha256: 15e3b8414b300e1c54073c052cc9ecea2abf24d88b2f87c59b6454a153e7912d
    role: context
  - path: research/slp-causal-sources-2026-12-12.json
    sha256: 945d56cdccd795e4d4adbba5f5eae9571578ca16cb8fd75c6d90c042eafe0df1
    role: context
  - path: research/traits/environment/facultatively_anaerobic-deep-research-falcon.md
    sha256: f0ceb3198305897de66642929899d6094669befa07f4565e6f1d5833ef7d7eee
    role: context
  - path: reviews/structured/20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries/review.md
    sha256: 005efc4734618cdde949279a6d2cfde661027a91401244f4d3fb9b3077a590b0
    role: context
  - path: reviews/structured/20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries/review.yaml
    sha256: 00368fdfb54d5465bfa9e8e9e033623443e5cce6362180bbb9243822bee0c897
    role: context
  - path: reviews/structured/20261212T043822Z-slp-transfer-and-strain-boundaries/review.md
    sha256: ac66a3c8b94c16755276e39e0d4963a96b49c7ce5a37afca5f487504a66cc8ea
    role: context
  - path: reviews/structured/20261212T043822Z-slp-transfer-and-strain-boundaries/review.yaml
    sha256: 3aa0bb0bf4cf3a88e228699fce683864d38fe7e745e36278d994e159730b51ee
    role: context
  - path: reviews/structured/20261213T190852Z-aerobic-overflow-conditional-acetate/review.md
    sha256: 836dddf306be2b8a70052a204f98c20ef0c144617510b6c13215d597503f4ae8
    role: context
  - path: reviews/structured/20261213T190852Z-aerobic-overflow-conditional-acetate/review.yaml
    sha256: b63b494361a737259e83e59ff1db7a43af2e0d7987a7fbbc4f6cf36a5b9a93f1
    role: context
  - path: reviews/structured/20261228T001401Z-anaerobic-growth-and-respiration-in-mr1/review.md
    sha256: 3cae1f7cc4543e5894053f8a2ec4671125b97ae4c135de904c9b07029d30b0b7
    role: context
  - path: reviews/structured/20261228T001401Z-anaerobic-growth-and-respiration-in-mr1/review.yaml
    sha256: e329271898b3f5266ebe00993f2c6179e4baefeb98b867d7533d87665f22e4dd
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
  target_id: METPO:1000605
  path: data/traits/environment/facultatively_anaerobic.yaml
  label: facultatively anaerobic
  ownership_note: Review growth under both oxygen conditions in the same organism.
    Check the limits of the evidence for the acetate pathway and identify separate
    energy sources without treating a specific route as a requirement.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 649 uses.
  target_ids:
  - METPO:1000605
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions linked to the two graphs.
  target_ids:
  - METPO:1000605
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000605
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
  - METPO:1000605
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
  - METPO:1000605
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000605
  command: just validate data/traits/environment/facultatively_anaerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000605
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
  - METPO:1000605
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
  - METPO:1000605
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000605
  command: just validate-strict data/traits/environment/facultatively_anaerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 984 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000605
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
  - METPO:1000605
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
  - METPO:1000605
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both parses located all 22 excerpts in nine passages across five articles.
    Checked all four rows against Tables 1 to 3, the two enzyme entries and the disposition
    of all eight prior edges.
  target_ids:
  - METPO:1000605
  command: Check exact excerpts and tables with two XML parsers and compare protein
    records
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains the thirteen nodes, eleven edges, two cited
    taxa and two protein examples. The check covered the HTML, embedded graph data
    and evidence text. It did not exercise browser interactions.
  target_ids:
  - METPO:1000605
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 984 examples resolved. The 88 earlier label differences elsewhere are
    unchanged. The enzyme entries use K-12, the parent taxon of MG1655. The coverage
    report correctly counts zero exact matches.
  target_ids:
  - METPO:1000605
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000605
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 150 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000605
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
  - METPO:1000605
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the node and edge counts changed for facultatively anaerobic. Its
    action remains CURATE_ROOT. Both versions produce the same rendered dashboard
    and the same 20 pH and salinity recommendations. The same two assertions fail
    in both versions.
  target_ids:
  - METPO:1000605
  command: Compare both priority dashboards and rerun the two failed assertions with
    both versions of the corpus
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/facultatively_anaerobic.yaml
  locator: Definition, two examples, context and mechanism graphs, two discussion
    questions
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The definition requires growth under both oxygen conditions. The mechanism
    describes the effects of acetate metabolism on growth rate in one strain background.
  snapshot_sha256: 0b7a45e6d152fd3776cf5738d35a754a68831375dd76c4345d3b64c132382c02
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261213T190852Z-aerobic-overflow-conditional-acetate/review.yaml
  locator: Pta, AckA, enzyme references and assays in the aerobic overflow record
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The related review distinguishes the shared enzymatic steps from the circumstances
    of aerobic overflow. It flags the scope of the protein family, native entry dates
    and historical clone identities.
  snapshot_sha256: b63b494361a737259e83e59ff1db7a43af2e0d7987a7fbbc4f6cf36a5b9a93f1
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/facultatively_anaerobic-deep-research-falcon.md
  locator: Prior synthesis on oxygen regulation
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The earlier analysis describes FNR, ArcB–ArcA and acceptor-dependent regulation
    in E. coli and cautions against universalizing its regulatory architecture.
  snapshot_sha256: f0ceb3198305897de66642929899d6094669befa07f4565e6f1d5833ef7d7eee
- evidence_id: terms
  kind: database
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4743139.1/PMC4743139.1.xml
  locator: Introduction, second body paragraph
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The authors distinguish growth in air from the capacity to use oxygen for
    respiration. They include the latter in their definition of facultative anaerobes.
  snapshot_sha256: e709017599469074eb49aee0d45af0ee5f84a114a9f24a5d901977d2d420e2b0
- evidence_id: times
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16142505&retmode=xml
  locator: Indexed abstract, growth comparison and strain synonyms
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The investigators report doubling times of 34 minutes with oxygen and 40
    minutes without oxygen for glucose in JW/VK-KG4. They identify lactate as the
    major anaerobic fermentation product. They give DSM 14988 as an alternate designation
    for the same isolate.
  snapshot_sha256: a815e832d24401523c563f3c9aa8e706e82ba01e53865098e088800588caa5bd
- evidence_id: names
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36087143&retmode=xml
  locator: Indexed abstract, genome comparisons and conclusion
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The later study assigns Anoxybacillus kamchatkensis DSM 14988 to A. ayderensis.
    The two type strains in the study remain distinct cultures.
  snapshot_sha256: e158db7d35e8293e04de37b912b510a1145ef9f1777046299a2fe04832c126d8
- evidence_id: alternatives
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7747938&retmode=xml
  locator: PMID 7747938, indexed review abstract
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The review places aerobic respiration, respiration with other acceptors
    and fermentation in the context of oxygen availability in E. coli. It describes
    FNR and ArcB–ArcA as regulatory systems.
  snapshot_sha256: 1a9e824a9f5ea4e7cce26c3a31913bfee023671b44f0fd18d1dd1dd67e2a03a9
- evidence_id: study
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  locator: Abstract, Introduction and Table 1
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: MG1655 is the parent of KBM1081, KBM1082 and KBM1084. The derivatives lack
    AckA, Pta and both activities respectively. The acetate-forming pathway couples
    acetyl phosphate formation and use to ATP production.
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: rates
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  locator: Tables 2 and 3, first four rows, growth rate and biomass yield columns
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The anaerobic growth rates per hour were 0.43, 0.17, 0.27 and 0.28 in parent,
    AckA, Pta and double-loss order. The aerobic rates were 0.75, 0.63, 0.68 and 0.68.
    The parent also had higher biomass yield than the derivatives without oxygen.
    The yields were similar with oxygen.
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: acetate
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  locator: Table 2, acetate yields and the accompanying Results
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The strain lacking AckA produced 0.25 mol acetate per mol glucose. The
    strains lacking Pta alone and both enzymes produced 0.02 and 0.03 respectively.
    The strain with more residual acetate grew more slowly.
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: pool
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  locator: Results, ATP concentrations and reported complementation
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The reported ATP concentrations were 5.2, 2.8 and 4.2 micromoles per gram
    dry cell weight for MG1655, KBM1081 and KBM1084. The authors report restoration
    of growth and acetate production. The Results refer to supplementary data for
    that comparison.
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: taxonomy
  kind: database
  reference: https://rest.uniprot.org/taxonomy/511145.json
  locator: Taxon 511145 and parent field
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The active taxon for MG1655 has the direct parent Escherichia coli (strain
    K12), taxon 83333.
  snapshot_sha256: 8c7240ff98ba3f1a09ede2ff2d6f6f3e61d4b7de276f8126112586f92685c931
- evidence_id: transferase
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P0A9M8.json
  locator: P0A9M8, entry 151 and sequence 2
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The reviewed 714-residue K-12 protein has locus names b2297 and JW2294.
    It forms acetyl phosphate from acetyl-CoA and phosphate in the direction considered
    here.
  snapshot_sha256: 37b3a5f9d7092664ac7d59cc342142ea4046983174a332fcb651906c657b0966
- evidence_id: kinase
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P0A6A3.json
  locator: P0A6A3, entry 145 and sequence 1
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The reviewed 400-residue K-12 protein has locus names b2296 and JW2293.
    Its reversible reaction is written in the direction of ATP consumption in the
    database.
  snapshot_sha256: e8c283701de652cc42c4d4c9ece638ccab84b6566ac36086b2469b024531efe5
- evidence_id: family
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR016475/
  locator: IPR016475, name and entry type
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The family refers to bacterial phosphate acetyltransferases.
  snapshot_sha256: 3f9bf4897c378d80dd0e1ec7cba68f01551e580710693d5661f6ab70d80e54a7
- evidence_id: broader
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/
  locator: IPR004372, name and entry type
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: This family covers acetate and propionate kinases. The specific AckA node
    retains a reviewed label.
  snapshot_sha256: 07aac36a8dde34a0bd2fbad3c469917d09071c023886eba99387bef162441591
- evidence_id: ptaterm
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959
  locator: GO:0008959, term label and definition
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The term represents phosphate acetyltransferase activity.
  snapshot_sha256: f6f78148fa62d0f2bebcacef4584c378ca63b53d13046bea6bd63cc7908d4a12
- evidence_id: ackterm
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776
  locator: GO:0008776, term label and definition
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The term represents the reversible acetate kinase reaction.
  snapshot_sha256: 5b76d72ed893ecbf97a79f2f4ba3f01381fab380d81827bfc34582e423af2e79
- evidence_id: processes
  kind: database
  reference: GO
  locator: GO:0009060, GO:0009061, GO:0006113 and GO:0008283
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The local ontology distinguishes aerobic respiration, anaerobic respiration,
    fermentation and proliferation of a population.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: chemistry
  kind: database
  reference: ChEBI
  locator: CHEBI:22191 and CHEBI:30616
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The identifiers name reference forms of acetyl phosphate and ATP. The study
    does not resolve intracellular speciation.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002326, RO:0002327 and RO:0002234
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The controlled predicates separate contributions to growth from activity
    assignments and reaction products.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: trace
  kind: record_content
  reference: research/facultatively_anaerobic-acetate-sources-2026-12-28.json
  locator: Prior claims, source objects, paragraph digests and paired growth data
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The inventory gives the disposition of each earlier edge, the two citations
    and the two examples. It preserves the table values and distinguishes established
    observations from the unresolved roles of individual regulators.
  snapshot_sha256: a9992d902cd15fd9bd327bde76ee5a5e55e022e34f4aba017aa487d078dc9e6a
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/facultatively_anaerobic.html
  locator: Graph data, evidence, examples and discussions
  accessed_at: '2026-12-28T00:29:58Z'
  support: supports
  summary: The rendered evidence retains both oxygen conditions, the taxonomic qualifiers
    and the unresolved explanations for the rate differences.
  snapshot_sha256: 8859717c232f2e3d88501f0c0fd694961a00cecedf5aee7e58c065f73a1d9cb6
assessments:
- assessment_id: identity
  area: identity
  topic: Which observations are needed for this record?
  outcome: supported
  summary: Both growth observations must concern the same organism. The two growth
    tables meet that criterion. The cited classification also asks whether oxygen
    can serve in respiration. Growth in air alone leaves this distinction open.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - record
  - terms
  - study
  - rates
- assessment_id: scope
  area: graph
  topic: Is a metabolic switch a universal requirement?
  outcome: supported
  summary: The contextual graph describes three available processes in E. coli. The
    anaerobic routes are alternatives. The graph connects them to a joint growth observation
    and avoids making either route essential to every facultative organism.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - record
  - alternatives
  - processes
- assessment_id: isolate
  area: grounding
  topic: Does the changed species name refer to the measured culture?
  outcome: supported
  summary: The earlier abstract links JW/VK-KG4 with DSM 14988. The later species
    study supplies the synonymy. A species-level label accommodates the change without
    moving the growth measurements to AB04.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - times
  - names
- assessment_id: growth
  area: quantity
  topic: Do the same strains grow under both oxygen conditions?
  outcome: supported
  summary: Every rate is positive. Relative to MG1655 the anaerobic reductions were
    60.5%, 37.2% and 34.9%. The corresponding aerobic reductions were 16.0%, 9.3%
    and 9.3%. These are comparisons of point estimates. They leave statistical interaction
    untested.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - study
  - rates
  - trace
- assessment_id: biochemistry
  area: graph
  topic: How do the two enzyme activities connect?
  outcome: supported
  summary: Pta supplies acetyl phosphate. AckA consumes it in a reaction producing
    ATP and acetate. Reversing the written direction of the reversible kinase equation
    gives the reported acetate-producing direction. ATP is a product of this reaction.
    The growth evidence concerns the whole pathway.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - study
  - transferase
  - kinase
  - ptaterm
  - ackterm
  - chemistry
  - relations
- assessment_id: specificity
  area: quantity
  topic: Does a larger residual acetate yield imply faster growth?
  outcome: supported
  summary: The AckA comparison gives the slowest anaerobic growth despite the highest
    residual acetate yield among the derivatives. The association cannot be reduced
    to how much acetate the cells release.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - acetate
  - rates
- assessment_id: energy
  area: quantity
  topic: How much of the rate change follows from loss of ATP synthesis?
  outcome: supported
  summary: The text reports lower ATP concentrations for the AckA and double-loss
    strains than for MG1655. The concentration of ATP combines production and consumption.
    The measurements cannot isolate the effect of acetyl phosphate or assign a fraction
    of the growth effect to ATP production.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - pool
  - rates
  - acetate
- assessment_id: reference
  area: grounding
  topic: Which taxon should the enzyme examples carry?
  outcome: supported
  summary: The native reviewed entries identify K-12. The primary growth data resolve
    MG1655. Keeping both identifiers preserves the parent relationship and explains
    the absence of exact taxon matches. The older review independently distinguishes
    archived references from historical assay stocks.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - taxonomy
  - transferase
  - kinase
  - previous
- assessment_id: labels
  area: grounding
  topic: Why are the two enzyme nodes grounded differently?
  outcome: supported
  summary: The Pta node covers the bacterial family. The specific AckA node is narrower
    than the available acetate and propionate kinase family. The separate activity
    nodes have exact GO identifiers.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - family
  - broader
  - ptaterm
  - ackterm
- assessment_id: former
  area: provenance
  topic: What remains of the earlier regulatory explanation?
  outcome: supported
  summary: The review supports FNR and ArcB–ArcA regulation in E. coli. It does not
    establish each previous edge in the paired comparison. Four edges lacked excerpts.
    The inventory preserves the earlier references and the discussion retains the
    mechanistic question.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - background
  - alternatives
  - trace
- assessment_id: evidence
  area: evidence
  topic: Can readers distinguish observation from interpretation?
  outcome: supported
  summary: The page identifies the measured rates and places uncertainty about oxygen
    respiration and energy conservation in the two linked questions. The growth tables
    and the separate doubling times support the same broad phenotype.
  target_ids:
  - METPO:1000605
  evidence_ids:
  - render
  - rates
  - times
  - record
findings: []
actions: []
links:
- research/facultatively_anaerobic-acetate-sources-2026-12-28.json
- research/facultatively_anaerobic-acetate-research-2026-12-28.md
- history/records/facultatively_anaerobic/2026-12-28T002313Z-codex-3a2e8c.yaml
- data/traits/physiology/aerobic_overflow_metabolism.yaml
- research/aerobic_overflow_metabolism-causal-sources-2026-12-13.json
- research/traits/environment/facultatively_anaerobic-deep-research-falcon.md
- reviews/structured/20261213T190852Z-aerobic-overflow-conditional-acetate/review.yaml
- research/aerobic_overflow_metabolism-causal-research-2026-12-13.md
limitations:
- This is a self-review. The paired E. coli observations and classification were checked
  in two archived articles. The regulatory review, JW/VK-KG4 description and taxonomic
  revision were available as indexed abstracts.
- The reported recovery relies on the Results text. Supplementary Table 2 was not
  inspected independently. The comparison leaves the effect of acetyl phosphate unresolved.
- The protein entries identify the parent taxon. The available evidence does not establish
  exact sequences for individual cultures. Some displaced citations could not be independently
  verified.
- The offline product check skipped 122 entries without adapters. Two optional priority
  assertions also failed on the parent revision.
tags:
- microbiology
- facultative-growth
- acetate-metabolism
```
