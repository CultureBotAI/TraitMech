# Representative Myxococcus collective predation contributions

- Review: 20261211T001608Z-myxococcus-collective-predation
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T23:27:30Z
- Finished UTC: 2026-12-11T00:16:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Primary perturbation, rescue, imaging and feeding controls support a bounded graph joining group movement, contact killing, prey lysis and prey-supported growth. Distinct strains and endpoints, updated KilP/Tip interpretation and unresolved uptake/toxin steps remain explicit.

## Scope And Provenance

All nine nodes, nine contribution edges, two exact DK1622 protein examples, one qualified reference taxon and revised mechanism discussion. Existing definition, hierarchy, record evidence and first scope discussion read and preserved.

Selection: Graphless microbiology record selected from the live curation queue after completing adjacent source assessments.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d518f1d23dd022a50315575352f5a8fc8da8ec82.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000701 | data/traits/ecology/collective_bacterial_predation.yaml | maintained | collective bacterial predation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| audit-graphs | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| audit-graph-protein-taxa | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| audit-predicate-domains | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| audit-snippets | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| audit-uniprot | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| ground-nodes | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| ground-predicates | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| audit-proposals | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| check-biolink-coverage | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| gen-pages | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| gen-priority-dashboard | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| gen-discussions-data | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| validate-history | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| validate-products | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| audit-writers | passed | True | traitmech:000701 | Maintained command passed for the applied record and affected derived outputs. |
| Full repository QC | passed | True | traitmech:000701 | Full QC passed on the exact committed source; structural success is distinct from this bounded scientific assessment. |
| Committed review inputs | passed | True | traitmech:000701 | Public input hashes match committed blobs; originals are checksum-linked in the source manifest. |
| Source excerpts and isolated graph checks | passed | True | traitmech:000701 | Fifteen excerpts match original text; the nine-node/nine-edge draft passes graph, predicate, snippet, mapping and mechanistic coverage checks. Both exact protein entries separately passed the live native audit. |
| Generated scientific payloads | passed | True | traitmech:000701 | Only this search entry changed and equals the record; rendered graph fields match. Other rendered-page changes are timestamps. |

## Scientific And Domain Assessments

### Edges2,3,6: A/S contributions and group organization

graph: supported. Targets: traitmech:000701.

DZ2 perturbation and imaging support directional movement and cohesion contributions. The A-defective strain is GltJ DNterm222, not delta-aglQ; reporter-specific pilA genotypes differ. Prey fluorescence loss supports efficient lysis, not assimilation. State bins are dynamic; neither a trail chemical nor group-only killing is asserted. WT-versus-mutant contrasts differ from the nonsignificant mutant-to-mutant comparison.

### Edges0,8: KilC contribution and solitary-killing boundary

graph: supported. Targets: traitmech:000701.

Exact DK1622 MXAN_3106 in-frame deletion, viable-prey CFU, contact imaging and complementation support KilC involvement. Rich-medium motility controls limit general-motion confounding. KilF/KilD insertion mutants are not treated as clean deletions. Independent solitary killing is explicit counterevidence to obligatory group attack; the killing process contributes within collective predation without sufficing for the whole trait.

### Edge1: SctN and the distinction between killing and lysis

graph: supported. Targets: traitmech:000701.

DK1622 SctN deletion, WT rescue and K172A nonrescue support the lysis contribution, not purified ATP turnover or identified toxin transport. Dead-but-unlysed prey are retained as a separate endpoint. Herrou 2025 supports KilP as major pilin and persistence of Kil assembly without T3SS*, correcting earlier interpretations. Tips1–3 and Tip4 have different T3SS* killing requirements. Structural predictions do not establish physical transport or exact experimental architecture.

### Edges4,5,7: complementary feeding evidence

graph: supported. Targets: traitmech:000701.

Seef growth/division versus kilACF shortening, Thiery pre-lysed-prey restoration and Mendes selective predator CFU support distinct links to prey-supported growth/activity. CF contains other nutrients, four-day radius is not biomass, and fixed-cell flow fractions are not viability. The observations concern distinct strains and conditions; no one experiment is presented as tracing the entire chain. Neither a named uptake transporter nor equal individual benefit is inferred.

### Two exact protein examples and one family identity

grounding: supported. Targets: traitmech:000701.

Native Q1D7R4/KilC and Q1D9L1/SctN resolve to exact study loci in DK1622 taxon246197 and reference proteome UP000002402; versions and membership passed live audit. IPR013380 is a SctN family, whereas broader KilC channel families do not identify the exact whole protein. IPR050810 machine-generated unchecked prose is not functional evidence. No DZ2 sequence equivalence or experimental-stock certification is asserted.

### Qualified qualitative reference taxon and open mechanism discussion

scope: supported. Targets: traitmech:000701.

Native taxonomy confirms active species34 and DK1622 child246197. The species example openly identifies laboratory DZ2 material and separates supporting feeding observations in other documented lineages. The former natural-material blanket deferral was too restrictive for this qualitative field; no unmodified natural-isolate provenance is invented. Morgan natural-isolate performance adds breadth but is not direct assimilation. Definition, hierarchy, initial record evidence and first discussion remain unchanged.

### Actual panel inspection and methodological inconsistencies

evidence: supported. Targets: traitmech:000701.

Seven scientific texts/Methods and selected actual main/supplementary panels were inspected as listed in the note. Seef timing, Thiery genotype/T6SS/medium inconsistencies and Herrou reporter/panel labels remain explicit. Herrou complementation depends on prey ratio and sometimes prey species. Failed strain-DOCX acquisition is not counted as inspection. Unviewed supplements, movies and raw datasets remain excluded; cell/event counts are not substituted for independent biological replicates.

### Preserved originals and durable publication receipts

provenance: supported. Targets: traitmech:000701.

All 54 selected originals have verified bytes, cached objects and actual import receipts. Pending publication is not shared. Three HTML imports omitted an explicit acquired-at flag; original completion timestamps are preserved independently in the manifest. The failed supplementary response and derivative renderings are not additional originals. Guarded event/history and maintained regeneration preserve the source-to-record chain without paid calls or author contact.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41467-023-41193-x; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10495355/fullTextXML | supports | Original scientific text and selected actual main/supplementary figures inspected to the extent recorded in the research note. |
| source-2 | doi:10.1128/AEM.02286-19; https://pmc.ncbi.nlm.nih.gov/articles/PMC6974655/ | supports | Original scientific text and selected actual main/supplementary figures inspected to the extent recorded in the research note. |
| source-3 | doi:10.1128/AEM.00414-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC2953020/ | context_only | Original scientific text and selected actual main/supplementary figures inspected to the extent recorded in the research note. |
| source-4 | doi:10.1007/s00248-012-0135-6; https://pmc.ncbi.nlm.nih.gov/articles/PMC3563865/ | supports | Original scientific text and selected actual main/supplementary figures inspected to the extent recorded in the research note. |
| source-5 | doi:10.7554/eLife.72409; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8460266/fullTextXML | supports | Original scientific text and selected actual main/supplementary figures inspected to the extent recorded in the research note. |
| source-6 | doi:10.1038/s41467-025-58967-0; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12075869/fullTextXML | supports | Original scientific text and selected actual main/supplementary figures inspected to the extent recorded in the research note. |
| source-7 | doi:10.1016/j.celrep.2022.111340; https://hss-opus.ub.ruhr-uni-bochum.de/opus4/files/10278/KaimerChristine.pdf | supports | Original scientific text and selected actual main/supplementary figures inspected to the extent recorded in the research note. |
| source-8 | source:collective:herrou-2025-Fig1; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig1_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-9 | source:collective:herrou-2025-Fig2; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig2_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-10 | source:collective:herrou-2025-Fig3; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig3_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-11 | source:collective:herrou-2025-Fig4; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig4_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-12 | source:collective:herrou-2025-Fig5; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig5_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-13 | source:collective:herrou-2025-Fig6; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig6_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-14 | source:collective:herrou-2025-Fig7; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig7_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-15 | source:collective:herrou-2025-supplement; https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_MOESM1_ESM.pdf | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-16 | source:collective:mendes-2013-F1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/dccd/3563865/556049198b44/nihms424477f1.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-17 | source:collective:mendes-2013-F2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/dccd/3563865/3f8987968d5a/nihms424477f2.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-18 | source:collective:mendes-2013-F3; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/dccd/3563865/f487729625bb/nihms424477f3.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-19 | source:collective:morgan-2010-f1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/4ce6761e79bc/zam9991014310001.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-20 | source:collective:morgan-2010-f2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/b4616ef6f56f/zam9991014310002.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-21 | source:collective:morgan-2010-f3; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/0b563a1c60f8/zam9991014310003.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-22 | source:collective:morgan-2010-f4; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/26efe28630a9/zam9991014310004.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-23 | source:collective:rombouts-2023-Fig1; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig1_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-24 | source:collective:rombouts-2023-Fig2; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig2_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-25 | source:collective:rombouts-2023-Fig3; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig3_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-26 | source:collective:rombouts-2023-Fig4; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig4_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-27 | source:collective:rombouts-2023-Fig5; https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig5_HTML.png | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-28 | source:collective:rombouts-2023-supplement; https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_MOESM1_ESM.pdf | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-29 | source:collective:seef-2021-fig1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/833e080527c5/elife-72409-fig1.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-30 | source:collective:seef-2021-fig2-figsupp2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/fdd319859931/elife-72409-fig2-figsupp2.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-31 | source:collective:seef-2021-fig2-figsupp6; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/9f131ece17df/elife-72409-fig2-figsupp6.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-32 | source:collective:seef-2021-fig2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/cc6b23683f3e/elife-72409-fig2.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-33 | source:collective:seef-2021-fig3-figsupp3; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/df93d8e89af0/elife-72409-fig3-figsupp3.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-34 | source:collective:seef-2021-fig3; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/8a75d0483f16/elife-72409-fig3.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-35 | source:collective:seef-2021-fig4-figsupp1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/a8b0f4fd4c1a/elife-72409-fig4-figsupp1.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-36 | source:collective:seef-2021-fig4-figsupp2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/989d138142d7/elife-72409-fig4-figsupp2.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-37 | source:collective:seef-2021-fig4; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/543d851a11f1/elife-72409-fig4.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-38 | source:collective:seef-2021-fig5-figsupp1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/6f4818687dca/elife-72409-fig5-figsupp1.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-39 | source:collective:seef-2021-fig5-figsupp2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/c8c656ee10d0/elife-72409-fig5-figsupp2.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-40 | source:collective:seef-2021-fig5; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/949cd2ae5fd4/elife-72409-fig5.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-41 | source:collective:seef-2021-fig6; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/5697dfea0713/elife-72409-fig6.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-42 | source:collective:zhang-2020-F1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/b45c47884f3d/AEM.02286-19-f0001.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-43 | source:collective:zhang-2020-F2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/8fd7ea03e372/AEM.02286-19-f0002.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-44 | source:collective:zhang-2020-F3; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/faf8d42935f4/AEM.02286-19-f0003.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-45 | source:collective:zhang-2020-F4; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/89d114a5aeaf/AEM.02286-19-f0004.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-46 | source:collective:zhang-2020-F5; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/54c7e6cd39ed/AEM.02286-19-f0005.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-47 | source:collective:zhang-2020-F6; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/36d408c38864/AEM.02286-19-f0006.jpg | supports | Original selected main figure or supplementary PDF; actual inspected pages and panels are bounded in the research note. |
| source-48 | source:uniprot:collective-dk1622-kil-sctn-json; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A246197%29+AND+%28gene_exact%3AMXAN_3106+OR+gene_exact%3AMXAN_3107+OR+gene_exact%3AMXAN_2442+OR+gene_exact%3AMXAN_5121%29&amp;format=json&amp;size=500 | context_only | Native protein, taxon, family or proteome identity metadata; annotation is not independent experimental proof of predation. |
| source-49 | source:uniprot:taxonomy-34-json; https://rest.uniprot.org/taxonomy/34 | context_only | Native protein, taxon, family or proteome identity metadata; annotation is not independent experimental proof of predation. |
| source-50 | source:uniprot:taxonomy-246197-json; https://rest.uniprot.org/taxonomy/246197 | context_only | Native protein, taxon, family or proteome identity metadata; annotation is not independent experimental proof of predation. |
| source-51 | source:uniprot:UP000002402-json; https://rest.uniprot.org/proteomes/UP000002402 | context_only | Native protein, taxon, family or proteome identity metadata; annotation is not independent experimental proof of predation. |
| source-52 | source:interpro:IPR013380-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013380/ | context_only | Native protein, taxon, family or proteome identity metadata; annotation is not independent experimental proof of predation. |
| source-53 | source:interpro:IPR001775-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001775/ | context_only | Native protein, taxon, family or proteome identity metadata; annotation is not independent experimental proof of predation. |
| source-54 | source:interpro:IPR050810-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050810/ | context_only | Native protein, taxon, family or proteome identity metadata; annotation is not independent experimental proof of predation. |

## Limits And Additional Notes

- Representative mechanism and author self-review, not independent sign-off, exhaustive trait literature or corpus-wide completion.
- Distinct DZ2, DK1622 and GJV2 experiments are combined with explicit conditions; no single-strain uninterrupted pathway or universal protein requirement is asserted.
- Toxin identity, direct nutrient flux, uptake machinery, physical contact recognition and individual nutrient-sharing benefits remain open.
- The 2025 study uses predicted structures and a partially functional reporter context; these are not an experimental-structure exception for the native proteins.
- The qualified canonical example is laboratory material, not an untouched natural isolate or a quantitative population reference. Mapping status remains PROPOSED.
- Original source publication remains pending where recorded; uninspected supplementary/raw material is not claimed reviewed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T001608Z-myxococcus-collective-predation
kind: record
repository: culturebotai/TraitMech
title: Representative Myxococcus collective predation contributions
started_at: '2026-12-10T23:27:30Z'
finished_at: '2026-12-11T00:16:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Primary perturbation, rescue, imaging and feeding controls support a bounded
  graph joining group movement, contact killing, prey lysis and prey-supported growth.
  Distinct strains and endpoints, updated KilP/Tip interpretation and unresolved uptake/toxin
  steps remain explicit.
source:
  git_revision: d518f1d23dd022a50315575352f5a8fc8da8ec82
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 5735b942f7da300ec5e67dc4ce3cd3e5bd197dadbdf11c6fecedc524d19e55e1
    role: context
  - path: app/dashboard/priority.json
    sha256: d9ff18fb994d114bac6ab40305bdbec7dde6ccac254f2bbad4009456b2958920
    role: context
  - path: app/discussions/data.js
    sha256: 61b8f942e0a297156998dec03eb5ef03dc82f9080c8039b7464d5d79784c2503
    role: context
  - path: data/traits/ecology/collective_bacterial_predation.yaml
    sha256: 6c8a33753d6fde6d13fb994fdba52342329e4936861a4f1b005eca86dbe0dcbc
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/collective_bacterial_predation/2026-12-11T000126Z-codex-5d76f1.yaml
    sha256: 5dd1b7090bb8cbaf07df477a390807e9d76174e89bcb241a1b151bbaafa92df3
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 0c0d067de51a662c8637e63f4172f22f52c3b0ad41036a1b372620a8c3d2697d
    role: context
  - path: pages/traits/ecology/collective_bacterial_predation.html
    sha256: ba73c3d8e614ce39833c20df16a5603ad340bef636442472ad3e0a62e661d0c1
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 87b4c34c533010c3565e09fcd84c6b091ab2e07430ae61b24b5e6c1a5cd5dac3
    role: context
  - path: research/collective-predation-causal-curation-2026-12-11.md
    sha256: 449869758ad5351c8edfcee792f574a8e6e59de3f5c7d3f8989e40871c49c333
    role: context
  - path: research/collective-predation-causal-sources-2026-12-11.json
    sha256: d3cc3b6aba0c1011aae95da98127e47e013ae01f6bdd79016a80ee1ae95d1d54
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000701
  path: data/traits/ecology/collective_bacterial_predation.yaml
  label: collective bacterial predation
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/ecology/collective_bacterial_predation.yaml
    role: authoritative trait record
scope:
  description: All nine nodes, nine contribution edges, two exact DK1622 protein examples,
    one qualified reference taxon and revised mechanism discussion. Existing definition,
    hierarchy, record evidence and first scope discussion read and preserved.
  selection: Graphless microbiology record selected from the live curation queue after
    completing adjacent source assessments.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000701
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other collective predators, uninspected supplements, raw movies and source
      datasets
    reason: Outside this representative mechanism assessment; no exhaustive literature
      or all-lineage completeness claim.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just audit-uniprot --merge-existing --accession Q1D7R4 --accession Q1D9L1
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed for the applied record and affected derived outputs.
  target_ids:
  - traitmech:000701
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the exact committed source; structural success is distinct
    from this bounded scientific assessment.
  target_ids:
  - traitmech:000701
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review inputs
  status: passed
  required: true
  summary: Public input hashes match committed blobs; originals are checksum-linked
    in the source manifest.
  target_ids:
  - traitmech:000701
  command: uv run python .temp/causal-20261210/inspect_collective_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source excerpts and isolated graph checks
  status: passed
  required: true
  summary: Fifteen excerpts match original text; the nine-node/nine-edge draft passes
    graph, predicate, snippet, mapping and mechanistic coverage checks. Both exact
    protein entries separately passed the live native audit.
  target_ids:
  - traitmech:000701
  command: uv run python .temp/causal-20261210/check_collective_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: Generated scientific payloads
  status: passed
  required: true
  summary: Only this search entry changed and equals the record; rendered graph fields
    match. Other rendered-page changes are timestamps.
  target_ids:
  - traitmech:000701
  command: uv run python .temp/causal-20261210/verify_collective_products.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41467-023-41193-x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10495355/fullTextXML
  accessed_at: '2026-12-10T23:29:30Z'
  support: supports
  summary: Original scientific text and selected actual main/supplementary figures
    inspected to the extent recorded in the research note.
  snapshot_sha256: ac570d08c042e991e2ea876c890a5bfebd57b9058f45dd30546d2f981751743b
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/AEM.02286-19
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6974655/
  accessed_at: '2026-12-10T23:31:29Z'
  support: supports
  summary: Original scientific text and selected actual main/supplementary figures
    inspected to the extent recorded in the research note.
  snapshot_sha256: 1006d8bf15c48bbe55cad07a9d9c3de3d2af20bc43562703e04b3c931b917b73
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/AEM.00414-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2953020/
  accessed_at: '2026-12-10T23:31:31Z'
  support: context_only
  summary: Original scientific text and selected actual main/supplementary figures
    inspected to the extent recorded in the research note.
  snapshot_sha256: 22d2083a4c2774e018a893b8922f8d84c91a276d02c09419371567912f231407
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1007/s00248-012-0135-6
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3563865/
  accessed_at: '2026-12-10T23:31:31Z'
  support: supports
  summary: Original scientific text and selected actual main/supplementary figures
    inspected to the extent recorded in the research note.
  snapshot_sha256: 8f78b2c0165c1c1ce3b6b89285cd519a9bb3eb63c1aabc680ef3370c6e4262f6
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.7554/eLife.72409
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8460266/fullTextXML
  accessed_at: '2026-12-10T23:39:35Z'
  support: supports
  summary: Original scientific text and selected actual main/supplementary figures
    inspected to the extent recorded in the research note.
  snapshot_sha256: 3092daf89e9034c804d04de89240e0a67fb8dee59a387992f112539b04c1afc5
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1038/s41467-025-58967-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12075869/fullTextXML
  accessed_at: '2026-12-10T23:44:53Z'
  support: supports
  summary: Original scientific text and selected actual main/supplementary figures
    inspected to the extent recorded in the research note.
  snapshot_sha256: f5f380246d6bc9d53f16d103731533f5ab0471d0cda380b0a12b0cf617ee2f1d
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1016/j.celrep.2022.111340
  locator: https://hss-opus.ub.ruhr-uni-bochum.de/opus4/files/10278/KaimerChristine.pdf
  accessed_at: '2026-12-10T23:47:32Z'
  support: supports
  summary: Original scientific text and selected actual main/supplementary figures
    inspected to the extent recorded in the research note.
  snapshot_sha256: 992025d869342fd4151a88d22dddef87c7b9666c00086a10797acafc25e3eaf8
- evidence_id: source-8
  kind: primary_source
  reference: source:collective:herrou-2025-Fig1
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig1_HTML.png
  accessed_at: '2026-12-10T23:48:48Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: ec714bda53e34dfcf6ba880aa7e0061078afbe1914eb6692373857b699c9e5d8
- evidence_id: source-9
  kind: primary_source
  reference: source:collective:herrou-2025-Fig2
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig2_HTML.png
  accessed_at: '2026-12-10T23:48:51Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 6e9b73805befa871507d59623fbe85b70194690370578d2528b182cfcaef1037
- evidence_id: source-10
  kind: primary_source
  reference: source:collective:herrou-2025-Fig3
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig3_HTML.png
  accessed_at: '2026-12-10T23:48:52Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 8b17826011da4c535c1e894054a40de7c91f716b2579dd7e0942daf1670a398b
- evidence_id: source-11
  kind: primary_source
  reference: source:collective:herrou-2025-Fig4
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig4_HTML.png
  accessed_at: '2026-12-10T23:48:52Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 5e3c56f30272b20b16a18294271c325eb3abf8f2554b33e9f291362fc15bbfbd
- evidence_id: source-12
  kind: primary_source
  reference: source:collective:herrou-2025-Fig5
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig5_HTML.png
  accessed_at: '2026-12-10T23:48:53Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 076321d924fc89ca18743a745203f0b2c7261424e57eb09013e46b08d06e0060
- evidence_id: source-13
  kind: primary_source
  reference: source:collective:herrou-2025-Fig6
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig6_HTML.png
  accessed_at: '2026-12-10T23:48:53Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 8157f13ea27af5402836d197d15cc871cdef4312a7d34354ec70c32f7a757ccc
- evidence_id: source-14
  kind: primary_source
  reference: source:collective:herrou-2025-Fig7
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_Fig7_HTML.png
  accessed_at: '2026-12-10T23:48:54Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: e015f795f6fb9b2d7162424af7e6f9a22119c5db194219508d7cb0306f86ef3f
- evidence_id: source-15
  kind: primary_source
  reference: source:collective:herrou-2025-supplement
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-58967-0/MediaObjects/41467_2025_58967_MOESM1_ESM.pdf
  accessed_at: '2026-12-10T23:49:14Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: a5c5441932bcf3ecacca127462aeb5d01e37621d6d1d143006150fe66bf753dc
- evidence_id: source-16
  kind: primary_source
  reference: source:collective:mendes-2013-F1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/dccd/3563865/556049198b44/nihms424477f1.jpg
  accessed_at: '2026-12-10T23:38:23Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 22c8ea89fafda53101dfe5f00bb27011185e09a994925a5e5691d3345763d89c
- evidence_id: source-17
  kind: primary_source
  reference: source:collective:mendes-2013-F2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/dccd/3563865/3f8987968d5a/nihms424477f2.jpg
  accessed_at: '2026-12-10T23:38:23Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 38264a6b90445232f1fda232195f4eba1561c02c20e79d647836a5860323a4d9
- evidence_id: source-18
  kind: primary_source
  reference: source:collective:mendes-2013-F3
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/dccd/3563865/f487729625bb/nihms424477f3.jpg
  accessed_at: '2026-12-10T23:38:24Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 1bbba9d984bb5be5d9ba52d386bc32f47f9d626dcfb406a08e2280178ee42cf8
- evidence_id: source-19
  kind: primary_source
  reference: source:collective:morgan-2010-f1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/4ce6761e79bc/zam9991014310001.jpg
  accessed_at: '2026-12-10T23:38:01Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 67212954fd96aeb4174533d756df167927f34117ae5b5fb48a08ac2b06d3f97c
- evidence_id: source-20
  kind: primary_source
  reference: source:collective:morgan-2010-f2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/b4616ef6f56f/zam9991014310002.jpg
  accessed_at: '2026-12-10T23:38:22Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: a395e3da0f53ca38a33f77e61539b3a2d4f2c7774eae840361fdeb530b603463
- evidence_id: source-21
  kind: primary_source
  reference: source:collective:morgan-2010-f3
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/0b563a1c60f8/zam9991014310003.jpg
  accessed_at: '2026-12-10T23:38:22Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 277d0bfc5587d58976596c6c2c4f34736b4ba6108f94c93960650049f2db15e6
- evidence_id: source-22
  kind: primary_source
  reference: source:collective:morgan-2010-f4
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e323/2953020/26efe28630a9/zam9991014310004.jpg
  accessed_at: '2026-12-10T23:38:23Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 52a2b32dec563363612cc64a39765c3e83eed0cca2514bc81fc720c469a86407
- evidence_id: source-23
  kind: primary_source
  reference: source:collective:rombouts-2023-Fig1
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig1_HTML.png
  accessed_at: '2026-12-10T23:39:05Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 8fbb2748182dc079a09fc0b5df67ea460c8e9b599770df39e1599d72dea10844
- evidence_id: source-24
  kind: primary_source
  reference: source:collective:rombouts-2023-Fig2
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig2_HTML.png
  accessed_at: '2026-12-10T23:39:06Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 8c4c516a9d8500dd1287e749397ed45ef2c784ebe040ea41620130dded71a6df
- evidence_id: source-25
  kind: primary_source
  reference: source:collective:rombouts-2023-Fig3
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig3_HTML.png
  accessed_at: '2026-12-10T23:39:07Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: f47be662070e811f93850c802a361d906021d8a1d4a9a1dc643a9bd0c75ea3b9
- evidence_id: source-26
  kind: primary_source
  reference: source:collective:rombouts-2023-Fig4
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig4_HTML.png
  accessed_at: '2026-12-10T23:39:08Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: d1d090c318059d06fa6986633fabdde8107b44b15ff391bda03102595859d548
- evidence_id: source-27
  kind: primary_source
  reference: source:collective:rombouts-2023-Fig5
  locator: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_Fig5_HTML.png
  accessed_at: '2026-12-10T23:39:09Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 8b7314f2dec43d53801416a29bf89b05efd68c662a06300ab2974733375d63b1
- evidence_id: source-28
  kind: primary_source
  reference: source:collective:rombouts-2023-supplement
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-41193-x/MediaObjects/41467_2023_41193_MOESM1_ESM.pdf
  accessed_at: '2026-12-10T23:41:54Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 6d0d7a3cd33289249ebd46d54578c2dcc8ff03fd296664686245d0397c3fc7a1
- evidence_id: source-29
  kind: primary_source
  reference: source:collective:seef-2021-fig1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/833e080527c5/elife-72409-fig1.jpg
  accessed_at: '2026-12-10T23:45:23Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 42369749a9699e9cf4eb536425ac50322c1498d99b114c1d78d7e2f14be5bb9d
- evidence_id: source-30
  kind: primary_source
  reference: source:collective:seef-2021-fig2-figsupp2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/fdd319859931/elife-72409-fig2-figsupp2.jpg
  accessed_at: '2026-12-10T23:45:26Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 91df67162e066f1b888ce12138f1d1d4c783ffa3f46713322733eb56aaff3cae
- evidence_id: source-31
  kind: primary_source
  reference: source:collective:seef-2021-fig2-figsupp6
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/9f131ece17df/elife-72409-fig2-figsupp6.jpg
  accessed_at: '2026-12-10T23:45:27Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: af1777c327fb34b535c25df5e6bf0bc5540fe3ebc4ead9f4bf8c7c68b6a4d0b7
- evidence_id: source-32
  kind: primary_source
  reference: source:collective:seef-2021-fig2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/cc6b23683f3e/elife-72409-fig2.jpg
  accessed_at: '2026-12-10T23:45:24Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: e6f98202e06286de0d65ae7fc8d0d5bacbaac2b73d387f5ce2101da51d5dfda3
- evidence_id: source-33
  kind: primary_source
  reference: source:collective:seef-2021-fig3-figsupp3
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/df93d8e89af0/elife-72409-fig3-figsupp3.jpg
  accessed_at: '2026-12-10T23:45:27Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 7e19d4b8d6faa54d9186d2b41128ae04735de7fe74a4bfa1009d1f5a67c783a4
- evidence_id: source-34
  kind: primary_source
  reference: source:collective:seef-2021-fig3
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/8a75d0483f16/elife-72409-fig3.jpg
  accessed_at: '2026-12-10T23:45:24Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: f8d1e29a24b7f5e4c755be12217f780479e9e807d14008e99b9f1afc3941aa89
- evidence_id: source-35
  kind: primary_source
  reference: source:collective:seef-2021-fig4-figsupp1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/a8b0f4fd4c1a/elife-72409-fig4-figsupp1.jpg
  accessed_at: '2026-12-10T23:45:27Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: b1956f093a5b23e57be0ddef49cdb91c0634cc6011a35fa883acae46c63095d0
- evidence_id: source-36
  kind: primary_source
  reference: source:collective:seef-2021-fig4-figsupp2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/989d138142d7/elife-72409-fig4-figsupp2.jpg
  accessed_at: '2026-12-10T23:45:28Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: b6a18aacb3d30ae9df5e18b562280158fee8422a8cf4e9380bce25bd8eda827a
- evidence_id: source-37
  kind: primary_source
  reference: source:collective:seef-2021-fig4
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/543d851a11f1/elife-72409-fig4.jpg
  accessed_at: '2026-12-10T23:45:25Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 408ff6680c9b52bd22cbf9277a38873c5cf9fc5cab31f1f417d151caff9e5746
- evidence_id: source-38
  kind: primary_source
  reference: source:collective:seef-2021-fig5-figsupp1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/6f4818687dca/elife-72409-fig5-figsupp1.jpg
  accessed_at: '2026-12-10T23:45:28Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 2ac85aa48a0ca1abff8a6ad7e77ea9aef847b09ef30afc63ba3d67852d0c4601
- evidence_id: source-39
  kind: primary_source
  reference: source:collective:seef-2021-fig5-figsupp2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/c8c656ee10d0/elife-72409-fig5-figsupp2.jpg
  accessed_at: '2026-12-10T23:45:29Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: bf398c6c723e92aa3fce4adf1e1846c2a0368be97607c826539a3d47cc5eec6c
- evidence_id: source-40
  kind: primary_source
  reference: source:collective:seef-2021-fig5
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/949cd2ae5fd4/elife-72409-fig5.jpg
  accessed_at: '2026-12-10T23:45:25Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: befcdd6f7d1890262479b2fb881e1589c25628e8d1d0609c820d48dc8e575779
- evidence_id: source-41
  kind: primary_source
  reference: source:collective:seef-2021-fig6
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/248d/8460266/5697dfea0713/elife-72409-fig6.jpg
  accessed_at: '2026-12-10T23:45:26Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 90e97c72388cddea1c745781f068d8ca7bf8f90ed7288d888f78caefbc2c4151
- evidence_id: source-42
  kind: primary_source
  reference: source:collective:zhang-2020-F1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/b45c47884f3d/AEM.02286-19-f0001.jpg
  accessed_at: '2026-12-10T23:38:24Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: c79b68d1a1c71d5e659454935faac413240d979652ef9ee5d7c2eeb5afbf5cb1
- evidence_id: source-43
  kind: primary_source
  reference: source:collective:zhang-2020-F2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/8fd7ea03e372/AEM.02286-19-f0002.jpg
  accessed_at: '2026-12-10T23:38:24Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: a040fbcd1951bc6fd45a1ab58afa5901e7ca73bf4ded1390ae958b030d111e86
- evidence_id: source-44
  kind: primary_source
  reference: source:collective:zhang-2020-F3
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/faf8d42935f4/AEM.02286-19-f0003.jpg
  accessed_at: '2026-12-10T23:38:25Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: a73684da19ea9eccd73c033dc4eff8e3f84ddf753d98bb3ec6ef972083209adf
- evidence_id: source-45
  kind: primary_source
  reference: source:collective:zhang-2020-F4
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/89d114a5aeaf/AEM.02286-19-f0004.jpg
  accessed_at: '2026-12-10T23:38:25Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 7af98acec51bc2b5e0e0654057e4049b9ba66351f752c511c9b0971985abe882
- evidence_id: source-46
  kind: primary_source
  reference: source:collective:zhang-2020-F5
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/54c7e6cd39ed/AEM.02286-19-f0005.jpg
  accessed_at: '2026-12-10T23:38:26Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 13cbf0b9b4dc89b599058ee57cb622d890fc55588fd0f1a1263672343f74e5f6
- evidence_id: source-47
  kind: primary_source
  reference: source:collective:zhang-2020-F6
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d51e/6974655/36d408c38864/AEM.02286-19-f0006.jpg
  accessed_at: '2026-12-10T23:38:26Z'
  support: supports
  summary: Original selected main figure or supplementary PDF; actual inspected pages
    and panels are bounded in the research note.
  snapshot_sha256: 2665eacdc7b285fca9994bf3fa115e0c0355aad32d6cbf1f93ac38658d8b8362
- evidence_id: source-48
  kind: database
  reference: source:uniprot:collective-dk1622-kil-sctn-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A246197%29+AND+%28gene_exact%3AMXAN_3106+OR+gene_exact%3AMXAN_3107+OR+gene_exact%3AMXAN_2442+OR+gene_exact%3AMXAN_5121%29&format=json&size=500
  accessed_at: '2026-12-10T23:56:35Z'
  support: context_only
  summary: Native protein, taxon, family or proteome identity metadata; annotation
    is not independent experimental proof of predation.
  snapshot_sha256: d380b729b244d8b1f6efcf3dd9cc010205b20f368292b36108895b98d1875ebb
- evidence_id: source-49
  kind: database
  reference: source:uniprot:taxonomy-34-json
  locator: https://rest.uniprot.org/taxonomy/34
  accessed_at: '2026-12-10T23:56:36Z'
  support: context_only
  summary: Native protein, taxon, family or proteome identity metadata; annotation
    is not independent experimental proof of predation.
  snapshot_sha256: 9b61d73dbbc4ed15110a2a236beeaa4f80ed8d1fb18f3fef053896f55cb3efb3
- evidence_id: source-50
  kind: database
  reference: source:uniprot:taxonomy-246197-json
  locator: https://rest.uniprot.org/taxonomy/246197
  accessed_at: '2026-12-10T23:56:36Z'
  support: context_only
  summary: Native protein, taxon, family or proteome identity metadata; annotation
    is not independent experimental proof of predation.
  snapshot_sha256: c9a5c812012877e245804677b79a461cf9fd5b79f0e103c0e85cd6b1654d4964
- evidence_id: source-51
  kind: database
  reference: source:uniprot:UP000002402-json
  locator: https://rest.uniprot.org/proteomes/UP000002402
  accessed_at: '2026-12-10T23:59:20Z'
  support: context_only
  summary: Native protein, taxon, family or proteome identity metadata; annotation
    is not independent experimental proof of predation.
  snapshot_sha256: 686a6ed8092d04c36ce84f4efce9cd06f082d9fb1090107bb2a1dc9f4ddbfb07
- evidence_id: source-52
  kind: database
  reference: source:interpro:IPR013380-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013380/
  accessed_at: '2026-12-10T23:59:25Z'
  support: context_only
  summary: Native protein, taxon, family or proteome identity metadata; annotation
    is not independent experimental proof of predation.
  snapshot_sha256: c87613cf16779117bccd8260d71b26c18d934efa1e6c99b9440e20424a023d27
- evidence_id: source-53
  kind: database
  reference: source:interpro:IPR001775-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001775/
  accessed_at: '2026-12-10T23:59:27Z'
  support: context_only
  summary: Native protein, taxon, family or proteome identity metadata; annotation
    is not independent experimental proof of predation.
  snapshot_sha256: 531677a59631a946b143326270625bd80334c11465b5a013de72311051a6949d
- evidence_id: source-54
  kind: database
  reference: source:interpro:IPR050810-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050810/
  accessed_at: '2026-12-10T23:59:28Z'
  support: context_only
  summary: Native protein, taxon, family or proteome identity metadata; annotation
    is not independent experimental proof of predation.
  snapshot_sha256: 3d8fa1a14c6e9b87c0ddfd6fa1d2605d567a7c94df054fc72f0986afb35833f6
assessments:
- assessment_id: collective-movement
  area: graph
  topic: 'Edges2,3,6: A/S contributions and group organization'
  outcome: supported
  summary: DZ2 perturbation and imaging support directional movement and cohesion
    contributions. The A-defective strain is GltJ DNterm222, not delta-aglQ; reporter-specific
    pilA genotypes differ. Prey fluorescence loss supports efficient lysis, not assimilation.
    State bins are dynamic; neither a trail chemical nor group-only killing is asserted.
    WT-versus-mutant contrasts differ from the nonsignificant mutant-to-mutant comparison.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-1
  - source-27
  - source-28
- assessment_id: contact-killing
  area: graph
  topic: 'Edges0,8: KilC contribution and solitary-killing boundary'
  outcome: supported
  summary: Exact DK1622 MXAN_3106 in-frame deletion, viable-prey CFU, contact imaging
    and complementation support KilC involvement. Rich-medium motility controls limit
    general-motion confounding. KilF/KilD insertion mutants are not treated as clean
    deletions. Independent solitary killing is explicit counterevidence to obligatory
    group attack; the killing process contributes within collective predation without
    sufficing for the whole trait.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-7
  - source-2
  - source-42
- assessment_id: lysis-and-updated-model
  area: graph
  topic: 'Edge1: SctN and the distinction between killing and lysis'
  outcome: supported
  summary: DK1622 SctN deletion, WT rescue and K172A nonrescue support the lysis contribution,
    not purified ATP turnover or identified toxin transport. Dead-but-unlysed prey
    are retained as a separate endpoint. Herrou 2025 supports KilP as major pilin
    and persistence of Kil assembly without T3SS*, correcting earlier interpretations.
    Tips1–3 and Tip4 have different T3SS* killing requirements. Structural predictions
    do not establish physical transport or exact experimental architecture.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-7
  - source-6
  - source-11
  - source-15
- assessment_id: feeding
  area: graph
  topic: 'Edges4,5,7: complementary feeding evidence'
  outcome: supported
  summary: Seef growth/division versus kilACF shortening, Thiery pre-lysed-prey restoration
    and Mendes selective predator CFU support distinct links to prey-supported growth/activity.
    CF contains other nutrients, four-day radius is not biomass, and fixed-cell flow
    fractions are not viability. The observations concern distinct strains and conditions;
    no one experiment is presented as tracing the entire chain. Neither a named uptake
    transporter nor equal individual benefit is inferred.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-5
  - source-7
  - source-4
  - source-40
- assessment_id: native-identities
  area: grounding
  topic: Two exact protein examples and one family identity
  outcome: supported
  summary: Native Q1D7R4/KilC and Q1D9L1/SctN resolve to exact study loci in DK1622
    taxon246197 and reference proteome UP000002402; versions and membership passed
    live audit. IPR013380 is a SctN family, whereas broader KilC channel families
    do not identify the exact whole protein. IPR050810 machine-generated unchecked
    prose is not functional evidence. No DZ2 sequence equivalence or experimental-stock
    certification is asserted.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-48
  - source-51
  - source-52
  - source-53
  - source-54
- assessment_id: canonical-scope
  area: scope
  topic: Qualified qualitative reference taxon and open mechanism discussion
  outcome: supported
  summary: Native taxonomy confirms active species34 and DK1622 child246197. The species
    example openly identifies laboratory DZ2 material and separates supporting feeding
    observations in other documented lineages. The former natural-material blanket
    deferral was too restrictive for this qualitative field; no unmodified natural-isolate
    provenance is invented. Morgan natural-isolate performance adds breadth but is
    not direct assimilation. Definition, hierarchy, initial record evidence and first
    discussion remain unchanged.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-1
  - source-5
  - source-7
  - source-4
  - source-3
  - source-49
  - source-50
- assessment_id: inspection-limits
  area: evidence
  topic: Actual panel inspection and methodological inconsistencies
  outcome: supported
  summary: Seven scientific texts/Methods and selected actual main/supplementary panels
    were inspected as listed in the note. Seef timing, Thiery genotype/T6SS/medium
    inconsistencies and Herrou reporter/panel labels remain explicit. Herrou complementation
    depends on prey ratio and sometimes prey species. Failed strain-DOCX acquisition
    is not counted as inspection. Unviewed supplements, movies and raw datasets remain
    excluded; cell/event counts are not substituted for independent biological replicates.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-5
  - source-7
  - source-6
  - source-15
  - source-33
- assessment_id: provenance
  area: provenance
  topic: Preserved originals and durable publication receipts
  outcome: supported
  summary: All 54 selected originals have verified bytes, cached objects and actual
    import receipts. Pending publication is not shared. Three HTML imports omitted
    an explicit acquired-at flag; original completion timestamps are preserved independently
    in the manifest. The failed supplementary response and derivative renderings are
    not additional originals. Guarded event/history and maintained regeneration preserve
    the source-to-record chain without paid calls or author contact.
  target_ids:
  - traitmech:000701
  evidence_ids:
  - source-1
  - source-7
  - source-6
findings: []
actions: []
links:
- research/collective-predation-causal-curation-2026-12-11.md
- research/collective-predation-causal-sources-2026-12-11.json
- history/records/collective_bacterial_predation/2026-12-11T000126Z-codex-5d76f1.yaml
limitations:
- Representative mechanism and author self-review, not independent sign-off, exhaustive
  trait literature or corpus-wide completion.
- Distinct DZ2, DK1622 and GJV2 experiments are combined with explicit conditions;
  no single-strain uninterrupted pathway or universal protein requirement is asserted.
- Toxin identity, direct nutrient flux, uptake machinery, physical contact recognition
  and individual nutrient-sharing benefits remain open.
- The 2025 study uses predicted structures and a partially functional reporter context;
  these are not an experimental-structure exception for the native proteins.
- The qualified canonical example is laboratory material, not an untouched natural
  isolate or a quantitative population reference. Mapping status remains PROPOSED.
- Original source publication remains pending where recorded; uninspected supplementary/raw
  material is not claimed reviewed.
tags:
- microbiology
- predation
- causal-graphs
```
