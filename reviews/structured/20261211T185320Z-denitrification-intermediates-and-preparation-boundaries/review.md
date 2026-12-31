# Denitrification: explicit nitrogen intermediates and bounded assay evidence

- Review: 20261211T185320Z-denitrification-intermediates-and-preparation-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T17:46:54Z
- Finished UTC: 2026-12-11T18:53:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Distinct Paracoccus culture, purified cd1, membrane-vesicle and insertion-mutant experiments support a representative nitrate-to-N2 pathway. The graph separates proteins, activities and chemical intermediates while retaining strain, donor, regulation and energetic uncertainties.

## Scope And Provenance

One graph with 16 nodes, 19 edges, one bounded NosZ example, refreshed canonical evidence, three new primary record-evidence entries, an OPEN gap, both history layers and affected products.

Selection: One existing microbiology denitrification record selected after manganese oxidation. Three primary articles support the graph; two additional studies constrain rejected generalizations. Native protein, structure, ontology and selected figure evidence were assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4ea550430caa59c0f6486ad815e20fb5f63238d1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000104 | data/traits/metabolism/denitrification.yaml | maintained | denitrification |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000104 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000104 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000104 | Every declared public input matches its exact committed blob. |
| derived-products | passed | True | traitmech:000104 | Rendered graph scientific fields and search entry equal the maintained record; other changed pages are timestamp-only. |
| source-canary | passed | True | traitmech:000104 | All 23 excerpt occurrences match native originals case-sensitively after Unicode/whitespace normalization. No new graph, predicate, snippet or grounding findings; the inherited definition-context missing snippet remains. Each source contributes at most 25 quoted words. |
| protein-identity | passed | True | traitmech:000104 | Q51705 entry 136/sequence 1, mature reference equality and the two deposited 1FWX polymer differences were verified. Assay-stock authentication remains explicitly false. |
| focused-uniprot | passed | True | traitmech:000104 | The maintained live UniProt audit passed for the one Q51705 example with zero findings. |

## Scientific And Domain Assessments

### Edges 0–3 and 16: nitrate entry and canonical Pd1222 context

graph: supported. Targets: traitmech:000104.

Olaya-Abril Methods distinguish membrane Nar dye oxidation from periplasmic Nap and cytosolic Nas nitrite assays. Carr page 685 separately measures nitrite from NCIB8944 membrane nitrate turnover. Neither assay establishes isolated Nar-subunit sufficiency. Pd1222 growth produces N2; two growth-phase measurements do not exclude transient intermediates or establish exact nitrogen mass balance or ATP yield. Aerobic and anaerobic nitrate loading differs.

### Edges 4–7: purified cd1 nitrite reduction and NO intermediate

graph: supported. Targets: traitmech:000104.

Carr Figure 4 uses purified NCIB8944 cd1, c550, isoascorbate and TMPD under anoxia. Calibrated electrodes support NO formation from nitrite at or below 0.1 mM; higher concentrations show product inhibition and incomplete turnover. Figures 5–6 trapping and mixed-preparation controls support freely diffusible NO in this system. This does not exclude channeling in other lineages.

### Edges 8–11 and 18: vesicle chemistry and Nor insertion phenotypes

graph: supported. Targets: traitmech:000104.

Carr Figures 1–3 distinguish membrane NO-to-N2O conversion from purified cd1 chemistry. Calibrated electrode signals and acetylene-sensitive whole-cell consumption identify N2O within the printed 15% tolerance. Bergaust Pd82.21 norB and Pd81.21 norC insertion strains accumulate NO, supporting the machinery without isolated-subunit sufficiency, nonpolar necessity or total metabolic arrest. Whole-chain vesicle ATP formation does not demonstrate direct terminal-Nor proton pumping.

### Edges 12–15 and 17: terminal activity and nosZ insertion

graph: supported. Targets: traitmech:000104.

Bergaust supplied-N2O assays, gas measurements and Pd102.21 nosZ insertion support terminal N2O reduction and its impairment. DSM413 wild-type differs from Pd1222-derived mutant backgrounds; complementation and insertion polarity remain unresolved. Internally inconsistent initial added-N2O doses are not propagated. Whole-cell N2O consumption is distinct from purified NosZ kinetics, and the terminal component alone does not confer the complete pathway.

### NosZ protein example: Q51705 versus 1FWX and assay stocks

grounding: supported. Targets: traitmech:000104.

Reviewed PE1 Q51705 is a species-level reference, entry 136/sequence 1 with a 652-residue precursor and mature residues 58–652. Native citations distinguish NL1B8944, Pd1222 and structural stock 1657. The 1FWX reference matches the mature sequence, but deposited polymer differences occur at precursor positions 60 and 358 and are not labelled engineered mutations. The full structure paper and exact historical-stock authentication remain unassessed.

### Removed oxygen-repression and modularity-accumulation generalizations

graph: supported. Targets: traitmech:000104.

Albertsson assays purified P. pantotrophus G6 NiR, recombinant Paracoccus cNOR and native Pd1222 fractions in distinct contexts. Donor-dependent inhibition is not a universal regulatory edge. Sennett uses a pooled soil community with oxygen legacy and unequal nitrate loading; community annotations and inferred partnering do not establish universal oxygen repression or modularity causation. The removal narrows the claims rather than disproving possible context-specific mechanisms.

### Five nitrogen pools and separate protein/activity nodes

grounding: supported. Targets: traitmech:000104.

Native identities distinguish nitrate, nitrite, NO, N2O and N2. The nitrate-reductase complex is a protein assembly; GO molecular activities do not identify NirS or NosZ sequences. Physiological direction follows experimental evidence rather than ontology reaction orientation. Label-only Nor-associated machinery preserves unresolved exact complex identity. Each activity contributes to, rather than independently conferring, complete denitrification.

### Eighteen selected sources, exact excerpts, guarded history and rendered products

provenance: supported. Targets: traitmech:000104.

Ten new and eight reused objects have checked original/object/record hashes and current receipts; pending publication is not claimed as successful sharing. The figure ZIP is task-created packaging of unchanged native figures. Licensed originals stay private. The maintained writer, per-record and repository history, regeneration, exact product comparisons and source-commit QC passed. CBORG account limits and author self-review remain explicit.

### Auxiliary Q51705 metadata repair after the retained first audit failure

provenance: supported. Targets: traitmech:000104.

The first corpus UniProt check returned 1 for the sibling anaerobic-respiration example at entry version 135. Guarded refresh to native entry version 136 and the retrieval date, with a separate curation/history event, resolves that mismatch. The failed result is retained and the maintained check is rerun; no full parent graph review is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/mic.0.054148-0; https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/ | supports | Complete main scientific text, Tables1–3 and Figures1–2 including pixels assessed. DSM413 wild-type differs from Pd1222-derived insertion-mutant backgrounds; complementation and insertion polarity are unassessed. Headspace gases support complete reduction and module-deficiency phenotypes under the stated oxygen-depletion assay. Growth rates are inferred from gas flux. FnrP/Nnr activity phenotypes do not establish direct promoter binding. Initial added-N2O quantities conflict internally; no exact dose adopted. Supplements unassessed. |
| source-2 | doi:10.1038/s41598-019-53553-z; https://pmc.ncbi.nlm.nih.gov/articles/PMC6872814/ | context_only | Abstract, introduction, electrode-kinetic results through substrate inhibition, early localization prose, captions1–5 and complete Methods assessed. Purified NiR is P.pantotrophus G6; recombinant cNOR is P.denitrificans expressed in E.coli, and Pd1222 fractionation is separate. NO disappearance is measured, not directly N2O formation in the assessed assays. Donor-dependent inhibition is not generalized to physiological NirS–Nor regulation. Later fluorescence/dimerization results, Discussion, figure pixels and supplements unassessed. Context source only. |
| source-3 | doi:10.1038/s41467-024-51688-w; https://pmc.ncbi.nlm.nih.gov/articles/PMC11344836/ | context_only | Abstract, complete Methods, oxygen-legacy establishment Results, final-anoxic-incubation Results and Table1 assessed. One pooled agricultural soil; Ox receives one-tenth the nitrate during establishment. Gas-derived rates and community annotation are distinct readouts. Oxygen legacy is not an isolated universal regulatory intervention; community partnering is inferred. Remaining Results/Discussion, figure pixels, supplements and raw reads are unassessed. Context for removing unqualified oxygen/modularity edges. |
| source-4 | doi:10.3389/fmicb.2018.01137; https://pmc.ncbi.nlm.nih.gov/articles/PMC5987163/ | supports | Complete main scientific text and Tables1–2 assessed; Figure6 pixels assessed separately. Pd1222 grows at30C,pH7.2 with succinate. Anoxic cultures use30mM nitrate, aerobic10mM; comparisons do not isolate oxygen. Membrane Nar assay measures methyl-viologen oxidation, while Nap/Nas assays measure nitrite. Whole-cell N2O consumption is distinct from purified NosZ catalysis. Table1 gas/protein data use2 biological cultures and2 methodological samples each; activity assays use3 independent cultures. Proteomic abundance is not enzyme flux. Remaining pixels,supplements and raw MS unassessed. |
| source-5 | source:uniprot:Q51705-json; https://rest.uniprot.org/uniprotkb/Q51705.json | context_only | Reviewed PE1 NosZ reference,entry136/sequence1,taxon266,652aa precursor and mature58–652. Native citations distinguish stocks NL1B8944,Pd1222 and1657. PDB1FWX reference matches the current mature sequence; deposited polymer differs at precursor60G/A and358A/V. These differences are not labeled engineered mutations. Database identity is not stock authentication or direct assay evidence. |
| source-6 | source:ols:GO0050304-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304 | context_only | Native active nitrous-oxide reductase activity identity. The ontology writes a reversible reaction in the opposite orientation to denitrification; biological direction must come from experiments. This identifies a function, not NosZ protein sequence or taxon. |
| source-7 | source:ols:CHEBI17045-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17045 | context_only | Native active dinitrogen-oxide identity for the N2O intermediate; formula and ontology label checked. This chemical identity alone does not demonstrate reaction direction. |
| source-8 | source:pdb:1FWX-mmcif; https://files.rcsb.org/download/1FWX.cif | context_only | Native X-ray1.60A deposition; Q51705 mature reference matches, deposited polymer has two declared sequence differences. Native citation linkage to DOI10.1042/BJ20020782 checked despite apparent volume typo69 versus369. No full Haltia article, raw diffraction, independent refinement or cross-stock equivalence is claimed. |
| source-9 | source:traitmech:denitrification-main-assets-20261211; https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/ | supports | Task-created ZIP of unchanged native Bergaust Figures1–2 and Olaya-Abril Figure6, all visually assessed. Distinct gas scales, mutant phenotypes and Nar methyl-viologen versus Nap/Nas nitrite readouts retained. Not a publisher supplement or raw-data archive. |
| source-10 | doi:10.1111/j.1432-1033.1989.tb14601.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1989.tb14601.x | supports | Complete10-page main paper text and Tables1–2 assessed; PDF4–7/printed686–689 pixels cover Figures1–6. NCIB8944 is grown with succinate/nitrate. Purified periplasmic cd1 with c550 and artificial reductants produces NO; separate membrane vesicles reduce NO to N2O within the printed15% stoichiometric tolerance, established by calibrated electrodes and acetylene-sensitive whole-cell consumption. NO-trapping controls support a freely diffusible intermediate in this system. Membrane nitrate activity also measures nitrite colorimetrically. Table2 uses one vesicle preparation; no isolated Nor proton-pump claim or complete stock authentication. Figure7–9 pixels and raw traces unassessed. Licensed Wiley original remains private. |
| source-11 | source:ols4:CHEBI-17632-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused active native CHEBI:17632 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-12 | source:ols4:CHEBI-16301-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused active native CHEBI:16301 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-13 | source:ols:GO0009325-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0009325 | context_only | Reused active native GO:0009325 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-14 | source:ols4:CHEBI-16480-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480 | context_only | Reused active native CHEBI:16480 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-15 | source:ols4:CHEBI-17997-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997 | context_only | Reused active native CHEBI:17997 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-16 | source:ols4:GO-0050421-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0050421 | context_only | Reused active native GO:0050421 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-17 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Reused active native CHEBI:15379 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-18 | source:ols:GO0008940-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008940 | context_only | Native nitrate reductase molecular activity identity. Ontology reaction convention is not physiological direction; this function is distinct from the nitrate reductase complex. |

## Limits And Additional Notes

- Representative pathway sources use distinct stocks and preparations. Species identity, reference equality and substrate specificity do not establish complete historical-stock authentication.
- Nitrate membrane assays, purified cd1 chemistry, NO-reducing vesicles and whole-cell terminal-gas assays are distinct. No isolated-subunit sufficiency, universal donor or complete biochemical reconstitution is asserted.
- Insertion polarity and complementation remain unassessed. DSM413 wild-type differs in background from Pd1222-derived mutants; continued NO production is not complete metabolic arrest.
- Media nitrate loading differs across the aerobic/anaerobic and soil-legacy comparisons. Neither context supplies an unqualified universal oxygen or modularity causal edge.
- Whole-chain vesicle ATP coupling does not prove direct terminal-Nor proton pumping. Purified NosZ kinetics, alternative enzymes/lineages, detailed native regulation and full energetic pathways remain an OPEN gap.
- Full Haltia text, raw datasets, all supplements, unlisted figure pixels and the unassessed Albertsson/Sennett sections remain outside scope. Source-specific assessment boundaries are recorded.
- Ten new and eight reused source objects are checked against immutable local records and current receipts. Pending publication is not reported as successful Drive sharing. Licensed originals remain private.
- Definition,hierarchy,REVIEWED status and two inherited definition-context references remain unchanged without new full review; the old missing-snippet warning persists. Review independence is author self-review.
- The same source commit includes only a Q51705 metadata refresh in anaerobic_respiration.yaml after a retained live-audit failure. That parent graph is not a completed scientific-review target.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T185320Z-denitrification-intermediates-and-preparation-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Denitrification: explicit nitrogen intermediates and bounded assay evidence'
started_at: '2026-12-11T17:46:54Z'
finished_at: '2026-12-11T18:53:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Distinct Paracoccus culture, purified cd1, membrane-vesicle and insertion-mutant
  experiments support a representative nitrate-to-N2 pathway. The graph separates
  proteins, activities and chemical intermediates while retaining strain, donor, regulation
  and energetic uncertainties.
source:
  git_revision: 4ea550430caa59c0f6486ad815e20fb5f63238d1
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 183ede8e2fdcd37b5cd7ad1bc086d05850e58dfaf4c777abe6402a23954470d7
    role: context
  - path: app/dashboard/priority.json
    sha256: ff93bf990099a1967539969db646ce560685d78035080e17c13cedaa87da9012
    role: context
  - path: app/discussions/data.js
    sha256: 2ed10f4ce5ebf2e960740ba39d918d2f6557412006a8cd937f3304264557f714
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: f49aac37715b6e3b9b3c40fc2a4ce52ae4ac1a7050f72133f6ae1bf6d0102f42
    role: context
  - path: data/traits/metabolism/denitrification.yaml
    sha256: c1474bbacebb400b734b34a6fd3e9873880db1c225274342d23404d99e6ad82e
    role: target
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
    role: context
  - path: data/traits/metabolism/nitrate_respiration.yaml
    sha256: d76c13acc0fb8a7552ba544d15bed44c80e4ff84458a44f14ed0cece55d9ce33
    role: context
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/anaerobic_respiration/2026-12-11T182812Z-codex-fd92f9.yaml
    sha256: ec25c13d8f1fbd5a9a3827ecbecaf71aba69a5bac0549572c86a256f1111900b
    role: context
  - path: history/records/denitrification/2026-12-11T182140Z-codex-35553a.yaml
    sha256: 0fc96e7dbacb72c874cc0556f4a2c68a510c674bfe2a551d21ffa52bb2268ca4
    role: context
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 5f9478dc4303c5c2252f1d0fe5fb315cbe6ed98851682196a70daf3a2f72a394
    role: context
  - path: pages/traits/metabolism/anaerobic_respiration.html
    sha256: a99ecdaab3748cfb36ca9c10d0ebd2894d91aaa7c232e84637768c451bd36a42
    role: context
  - path: pages/traits/metabolism/denitrification.html
    sha256: 5728f9560f3e4393d894fca6712f64294e8622b506f7971a41c03994292995de
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 40b6138e775c32e42d612e05ff42febd03604370bff571b91767dcfef862f501
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 78bb82db78a389efa57e26731c6f0c5b4033cf6ef4a1815e272da0ff56bc6f87
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: cabf9092d3136502a1b00eb8518aeb6c1ec28c668b8f6a4995e989203a93d0c3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3c28c226395186ef3e25f03addb1b4c3b42533f22edcbcdf4c1242907deb382b
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 43881c0c911c5c172a3443e8b14c74369d996fe6b65b21e2220ce216229a23b2
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b610ace03459e71fb2fa299240d0f0f389739ceab37889ae2e766761d7c48251
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 981efb45996aad1af7e84465568382581b2f302d3a6c0504845a2258f119ea08
    role: context
  - path: research/denitrification-causal-research-2026-12-11.md
    sha256: 59850ea09b82314ffa27c55364670e08a6f1e9cd83383d161cb22a1906317b0c
    role: context
  - path: research/denitrification-causal-sources-2026-12-11.json
    sha256: 79b4b91160ce9f43f9ca0766b74f6e36e1c84f3504e3485eb49760b41e9c691a
    role: context
  - path: research/nitrate-narghi-causal-research-2026-12-11.md
    sha256: 3ac3f440342e57e498456635efe5184b25d131a1b75eeb6be0edf37bbbabd85e
    role: context
  - path: research/nitrate-narghi-causal-sources-2026-12-11.json
    sha256: cfb98acbe2e05a22ba1f7c15668aa3101870f64576e095f6ed7a4cac81a51402
    role: context
  - path: research/traits/metabolism/denitrification-deep-research-falcon.md
    sha256: d84320369a2ecbe0a972cfd28dc6cbfd3f7f7249af0c4aa7b5bc8cd3cdd0d2e9
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000104
  path: data/traits/metabolism/denitrification.yaml
  label: denitrification
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with 16 nodes, 19 edges, one bounded NosZ example, refreshed
    canonical evidence, three new primary record-evidence entries, an OPEN gap, both
    history layers and affected products.
  selection: One existing microbiology denitrification record selected after manganese
    oxidation. Three primary articles support the graph; two additional studies constrain
    rejected generalizations. Native protein, structure, ontology and selected figure
    evidence were assessed. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000104
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, REVIEWED status and two inherited definition-context
      references
    reason: Preserved without a new full evidence review; one unchanged missing-snippet
      warning remains.
  - target: Alternative denitrification lineages, native donors, complete energetic/regulatory
      pathways and stock authentication
    reason: Not established by the representative assays; retained as an OPEN discussion.
  - target: Full Haltia paper, raw datasets, supplements and unlisted figure pixels
    reason: Outside acquired and declared assessment scope.
  - target: Unassessed Albertsson and Sennett sections
    reason: The manifest explicitly identifies the assessed Methods and Results; broader
      full-text review is not claimed.
  - target: METPO:1000802 full anaerobic-respiration graph
    reason: Only shared Q51705 version/date metadata were refreshed and checked; the
      full graph remains queued.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just audit-uniprot --merge-existing --accession Q51705
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000104
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000104
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its exact committed blob.
  target_ids:
  - traitmech:000104
  command: uv run --offline python .temp/causal-20261210/inspect_denitrification_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph scientific fields and search entry equal the maintained
    record; other changed pages are timestamp-only.
  target_ids:
  - traitmech:000104
  command: uv run --offline python .temp/causal-20261210/verify_denitrification_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 23 excerpt occurrences match native originals case-sensitively after
    Unicode/whitespace normalization. No new graph, predicate, snippet or grounding
    findings; the inherited definition-context missing snippet remains. Each source
    contributes at most 25 quoted words.
  target_ids:
  - traitmech:000104
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_denitrification_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-identity
  name: protein-identity
  status: passed
  required: true
  summary: Q51705 entry 136/sequence 1, mature reference equality and the two deposited
    1FWX polymer differences were verified. Assay-stock authentication remains explicitly
    false.
  target_ids:
  - traitmech:000104
  command: uv run --offline --with biopython==1.88 python .temp/causal-20261210/verify_denitrification_protein_identity.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The maintained live UniProt audit passed for the one Q51705 example with
    zero findings.
  target_ids:
  - traitmech:000104
  command: uv run --offline python .temp/causal-20261210/run_denitrification_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/mic.0.054148-0
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  accessed_at: '2026-12-11T18:10:48.070417Z'
  support: supports
  summary: Complete main scientific text, Tables1–3 and Figures1–2 including pixels
    assessed. DSM413 wild-type differs from Pd1222-derived insertion-mutant backgrounds;
    complementation and insertion polarity are unassessed. Headspace gases support
    complete reduction and module-deficiency phenotypes under the stated oxygen-depletion
    assay. Growth rates are inferred from gas flux. FnrP/Nnr activity phenotypes do
    not establish direct promoter binding. Initial added-N2O quantities conflict internally;
    no exact dose adopted. Supplements unassessed.
  snapshot_sha256: f520cbe094f613b94356f05dabe328c8a9ce01b83be1f985cac616c9dc14d835
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41598-019-53553-z
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6872814/
  accessed_at: '2026-12-11T18:10:48.238603Z'
  support: context_only
  summary: Abstract, introduction, electrode-kinetic results through substrate inhibition,
    early localization prose, captions1–5 and complete Methods assessed. Purified
    NiR is P.pantotrophus G6; recombinant cNOR is P.denitrificans expressed in E.coli,
    and Pd1222 fractionation is separate. NO disappearance is measured, not directly
    N2O formation in the assessed assays. Donor-dependent inhibition is not generalized
    to physiological NirS–Nor regulation. Later fluorescence/dimerization results,
    Discussion, figure pixels and supplements unassessed. Context source only.
  snapshot_sha256: f281347349de0c081f070a6d0e08b0bf87985a4634cb4c83035f1d67b5109e54
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/s41467-024-51688-w
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11344836/
  accessed_at: '2026-12-11T18:10:48.404545Z'
  support: context_only
  summary: Abstract, complete Methods, oxygen-legacy establishment Results, final-anoxic-incubation
    Results and Table1 assessed. One pooled agricultural soil; Ox receives one-tenth
    the nitrate during establishment. Gas-derived rates and community annotation are
    distinct readouts. Oxygen legacy is not an isolated universal regulatory intervention;
    community partnering is inferred. Remaining Results/Discussion, figure pixels,
    supplements and raw reads are unassessed. Context for removing unqualified oxygen/modularity
    edges.
  snapshot_sha256: 93cba12385d61022c84c5dfba6509f59d7e74a78666634de04091bd9fe686ca4
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.3389/fmicb.2018.01137
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5987163/
  accessed_at: '2026-12-11T18:10:48.529948Z'
  support: supports
  summary: Complete main scientific text and Tables1–2 assessed; Figure6 pixels assessed
    separately. Pd1222 grows at30C,pH7.2 with succinate. Anoxic cultures use30mM nitrate,
    aerobic10mM; comparisons do not isolate oxygen. Membrane Nar assay measures methyl-viologen
    oxidation, while Nap/Nas assays measure nitrite. Whole-cell N2O consumption is
    distinct from purified NosZ catalysis. Table1 gas/protein data use2 biological
    cultures and2 methodological samples each; activity assays use3 independent cultures.
    Proteomic abundance is not enzyme flux. Remaining pixels,supplements and raw MS
    unassessed.
  snapshot_sha256: 1a40f16b08c67ec7d2418b1b2916564d1a9ee8834144eea9c4d89d21f14bf5df
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q51705-json
  locator: https://rest.uniprot.org/uniprotkb/Q51705.json
  accessed_at: '2026-12-11T18:10:48.530793Z'
  support: context_only
  summary: Reviewed PE1 NosZ reference,entry136/sequence1,taxon266,652aa precursor
    and mature58–652. Native citations distinguish stocks NL1B8944,Pd1222 and1657.
    PDB1FWX reference matches the current mature sequence; deposited polymer differs
    at precursor60G/A and358A/V. These differences are not labeled engineered mutations.
    Database identity is not stock authentication or direct assay evidence.
  snapshot_sha256: 7411bce6c7132e43fe726010ef1f51c13555a266ff4cb7a579a3d69bc9a9c5e9
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0050304-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304
  accessed_at: '2026-12-11T18:10:48.532046Z'
  support: context_only
  summary: Native active nitrous-oxide reductase activity identity. The ontology writes
    a reversible reaction in the opposite orientation to denitrification; biological
    direction must come from experiments. This identifies a function, not NosZ protein
    sequence or taxon.
  snapshot_sha256: 144db55536287c43385ef05c20b6dc336340ca525197db98a2add09d59b34740
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI17045-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17045
  accessed_at: '2026-12-11T18:10:48.533017Z'
  support: context_only
  summary: Native active dinitrogen-oxide identity for the N2O intermediate; formula
    and ontology label checked. This chemical identity alone does not demonstrate
    reaction direction.
  snapshot_sha256: 6f7e6433e4430c9ce12dc8f082cd8f41ebb2ec380b568c7c35bd7ebac8fafba6
- evidence_id: source-8
  kind: database
  reference: source:pdb:1FWX-mmcif
  locator: https://files.rcsb.org/download/1FWX.cif
  accessed_at: '2026-12-11T18:10:48.542814Z'
  support: context_only
  summary: Native X-ray1.60A deposition; Q51705 mature reference matches, deposited
    polymer has two declared sequence differences. Native citation linkage to DOI10.1042/BJ20020782
    checked despite apparent volume typo69 versus369. No full Haltia article, raw
    diffraction, independent refinement or cross-stock equivalence is claimed.
  snapshot_sha256: 9fa0c0fab40ea401a5c70a7335b20145a8b80da993c1201674ff21e19419970e
- evidence_id: source-9
  kind: primary_source
  reference: source:traitmech:denitrification-main-assets-20261211
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  accessed_at: '2026-12-11T18:10:48.544802Z'
  support: supports
  summary: Task-created ZIP of unchanged native Bergaust Figures1–2 and Olaya-Abril
    Figure6, all visually assessed. Distinct gas scales, mutant phenotypes and Nar
    methyl-viologen versus Nap/Nas nitrite readouts retained. Not a publisher supplement
    or raw-data archive.
  snapshot_sha256: 796df251580dca43b0280fcc5ef125e96e2736c73573487680d964338faa0fa5
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1989.tb14601.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1989.tb14601.x
  accessed_at: '2026-12-11T18:09:38.435686Z'
  support: supports
  summary: Complete10-page main paper text and Tables1–2 assessed; PDF4–7/printed686–689
    pixels cover Figures1–6. NCIB8944 is grown with succinate/nitrate. Purified periplasmic
    cd1 with c550 and artificial reductants produces NO; separate membrane vesicles
    reduce NO to N2O within the printed15% stoichiometric tolerance, established by
    calibrated electrodes and acetylene-sensitive whole-cell consumption. NO-trapping
    controls support a freely diffusible intermediate in this system. Membrane nitrate
    activity also measures nitrite colorimetrically. Table2 uses one vesicle preparation;
    no isolated Nor proton-pump claim or complete stock authentication. Figure7–9
    pixels and raw traces unassessed. Licensed Wiley original remains private.
  snapshot_sha256: b0d2d655da59833bfcf7b1127f2b98fa4fc635e47bc22de226340fdc8e658de7
- evidence_id: source-11
  kind: database
  reference: source:ols4:CHEBI-17632-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:25.995291Z'
  support: context_only
  summary: Reused active native CHEBI:17632 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: c95e89368f43bacc14a4b3d503bba7e0f0aa2d6a5cbbf12852f015a310bf7ca3
- evidence_id: source-12
  kind: database
  reference: source:ols4:CHEBI-16301-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:24.219056Z'
  support: context_only
  summary: Reused active native CHEBI:16301 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 3cc7ffe6a1ff81afc8976e6f306cf49f6cf9a01d5577242a6465d8f35bd9b320
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0009325-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0009325
  accessed_at: '2026-12-11T02:39:09Z'
  support: context_only
  summary: Reused active native GO:0009325 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 42e4fbde106b37b8a6e5176f8a3b415ee3d55cc1372a8ee4ab1efef435442d9d
- evidence_id: source-14
  kind: database
  reference: source:ols4:CHEBI-16480-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480
  accessed_at: '2026-12-11T04:14:05Z'
  support: context_only
  summary: Reused active native CHEBI:16480 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 66e5c16b3913b158c4491b614b440c49515ef0f18c46b3a8d51570ebe4628493
- evidence_id: source-15
  kind: database
  reference: source:ols4:CHEBI-17997-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997
  accessed_at: '2026-12-11T04:12:42Z'
  support: context_only
  summary: Reused active native CHEBI:17997 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 304f204398920b4b6bdc0a5acf2005e27101c2061d35dedb700321b69743ea6a
- evidence_id: source-16
  kind: database
  reference: source:ols4:GO-0050421-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0050421
  accessed_at: '2026-12-11T04:14:31Z'
  support: context_only
  summary: Reused active native GO:0050421 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 0d909cc695f215422be51c79147201b61de107e5f10ce64f5567711c92a657d8
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-11T13:02:13.205165Z'
  support: context_only
  summary: Reused active native CHEBI:15379 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-18
  kind: database
  reference: source:ols:GO0008940-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008940
  accessed_at: '2026-12-11T02:39:40Z'
  support: context_only
  summary: Native nitrate reductase molecular activity identity. Ontology reaction
    convention is not physiological direction; this function is distinct from the
    nitrate reductase complex.
  snapshot_sha256: 42df7d80bce26048f6e7fc5a4d09c0417e77a014dbf798ae02ec3e045432e139
assessments:
- assessment_id: nitrate-entry
  area: graph
  topic: 'Edges 0–3 and 16: nitrate entry and canonical Pd1222 context'
  outcome: supported
  summary: Olaya-Abril Methods distinguish membrane Nar dye oxidation from periplasmic
    Nap and cytosolic Nas nitrite assays. Carr page 685 separately measures nitrite
    from NCIB8944 membrane nitrate turnover. Neither assay establishes isolated Nar-subunit
    sufficiency. Pd1222 growth produces N2; two growth-phase measurements do not exclude
    transient intermediates or establish exact nitrogen mass balance or ATP yield.
    Aerobic and anaerobic nitrate loading differs.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-4
  - source-10
  - source-9
- assessment_id: nitrite-to-no
  area: graph
  topic: 'Edges 4–7: purified cd1 nitrite reduction and NO intermediate'
  outcome: supported
  summary: Carr Figure 4 uses purified NCIB8944 cd1, c550, isoascorbate and TMPD under
    anoxia. Calibrated electrodes support NO formation from nitrite at or below 0.1
    mM; higher concentrations show product inhibition and incomplete turnover. Figures
    5–6 trapping and mixed-preparation controls support freely diffusible NO in this
    system. This does not exclude channeling in other lineages.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-10
- assessment_id: no-to-n2o
  area: graph
  topic: 'Edges 8–11 and 18: vesicle chemistry and Nor insertion phenotypes'
  outcome: supported
  summary: Carr Figures 1–3 distinguish membrane NO-to-N2O conversion from purified
    cd1 chemistry. Calibrated electrode signals and acetylene-sensitive whole-cell
    consumption identify N2O within the printed 15% tolerance. Bergaust Pd82.21 norB
    and Pd81.21 norC insertion strains accumulate NO, supporting the machinery without
    isolated-subunit sufficiency, nonpolar necessity or total metabolic arrest. Whole-chain
    vesicle ATP formation does not demonstrate direct terminal-Nor proton pumping.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-10
  - source-1
  - source-9
- assessment_id: n2o-to-n2
  area: graph
  topic: 'Edges 12–15 and 17: terminal activity and nosZ insertion'
  outcome: supported
  summary: Bergaust supplied-N2O assays, gas measurements and Pd102.21 nosZ insertion
    support terminal N2O reduction and its impairment. DSM413 wild-type differs from
    Pd1222-derived mutant backgrounds; complementation and insertion polarity remain
    unresolved. Internally inconsistent initial added-N2O doses are not propagated.
    Whole-cell N2O consumption is distinct from purified NosZ kinetics, and the terminal
    component alone does not confer the complete pathway.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-1
  - source-4
  - source-9
- assessment_id: nosz-reference
  area: grounding
  topic: 'NosZ protein example: Q51705 versus 1FWX and assay stocks'
  outcome: supported
  summary: Reviewed PE1 Q51705 is a species-level reference, entry 136/sequence 1
    with a 652-residue precursor and mature residues 58–652. Native citations distinguish
    NL1B8944, Pd1222 and structural stock 1657. The 1FWX reference matches the mature
    sequence, but deposited polymer differences occur at precursor positions 60 and
    358 and are not labelled engineered mutations. The full structure paper and exact
    historical-stock authentication remain unassessed.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-5
  - source-8
  - source-1
- assessment_id: scope-boundaries
  area: graph
  topic: Removed oxygen-repression and modularity-accumulation generalizations
  outcome: supported
  summary: Albertsson assays purified P. pantotrophus G6 NiR, recombinant Paracoccus
    cNOR and native Pd1222 fractions in distinct contexts. Donor-dependent inhibition
    is not a universal regulatory edge. Sennett uses a pooled soil community with
    oxygen legacy and unequal nitrate loading; community annotations and inferred
    partnering do not establish universal oxygen repression or modularity causation.
    The removal narrows the claims rather than disproving possible context-specific
    mechanisms.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-2
  - source-3
  - source-4
- assessment_id: ontology-semantics
  area: grounding
  topic: Five nitrogen pools and separate protein/activity nodes
  outcome: supported
  summary: Native identities distinguish nitrate, nitrite, NO, N2O and N2. The nitrate-reductase
    complex is a protein assembly; GO molecular activities do not identify NirS or
    NosZ sequences. Physiological direction follows experimental evidence rather than
    ontology reaction orientation. Label-only Nor-associated machinery preserves unresolved
    exact complex identity. Each activity contributes to, rather than independently
    conferring, complete denitrification.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-6
  - source-7
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-5
- assessment_id: provenance-products
  area: provenance
  topic: Eighteen selected sources, exact excerpts, guarded history and rendered products
  outcome: supported
  summary: Ten new and eight reused objects have checked original/object/record hashes
    and current receipts; pending publication is not claimed as successful sharing.
    The figure ZIP is task-created packaging of unchanged native figures. Licensed
    originals stay private. The maintained writer, per-record and repository history,
    regeneration, exact product comparisons and source-commit QC passed. CBORG account
    limits and author self-review remain explicit.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-1
  - source-4
  - source-10
  - source-9
  - source-5
  - source-8
- assessment_id: shared-accession-repair
  area: provenance
  topic: Auxiliary Q51705 metadata repair after the retained first audit failure
  outcome: supported
  summary: The first corpus UniProt check returned 1 for the sibling anaerobic-respiration
    example at entry version 135. Guarded refresh to native entry version 136 and
    the retrieval date, with a separate curation/history event, resolves that mismatch.
    The failed result is retained and the maintained check is rerun; no full parent
    graph review is claimed.
  target_ids:
  - traitmech:000104
  evidence_ids:
  - source-5
findings: []
actions: []
links:
- research/denitrification-causal-research-2026-12-11.md
- research/denitrification-causal-sources-2026-12-11.json
- history/records/denitrification/2026-12-11T182140Z-codex-35553a.yaml
- history/records/anaerobic_respiration/2026-12-11T182812Z-codex-fd92f9.yaml
limitations:
- Representative pathway sources use distinct stocks and preparations. Species identity,
  reference equality and substrate specificity do not establish complete historical-stock
  authentication.
- Nitrate membrane assays, purified cd1 chemistry, NO-reducing vesicles and whole-cell
  terminal-gas assays are distinct. No isolated-subunit sufficiency, universal donor
  or complete biochemical reconstitution is asserted.
- Insertion polarity and complementation remain unassessed. DSM413 wild-type differs
  in background from Pd1222-derived mutants; continued NO production is not complete
  metabolic arrest.
- Media nitrate loading differs across the aerobic/anaerobic and soil-legacy comparisons.
  Neither context supplies an unqualified universal oxygen or modularity causal edge.
- Whole-chain vesicle ATP coupling does not prove direct terminal-Nor proton pumping.
  Purified NosZ kinetics, alternative enzymes/lineages, detailed native regulation
  and full energetic pathways remain an OPEN gap.
- Full Haltia text, raw datasets, all supplements, unlisted figure pixels and the
  unassessed Albertsson/Sennett sections remain outside scope. Source-specific assessment
  boundaries are recorded.
- Ten new and eight reused source objects are checked against immutable local records
  and current receipts. Pending publication is not reported as successful Drive sharing.
  Licensed originals remain private.
- Definition,hierarchy,REVIEWED status and two inherited definition-context references
  remain unchanged without new full review; the old missing-snippet warning persists.
  Review independence is author self-review.
- The same source commit includes only a Q51705 metadata refresh in anaerobic_respiration.yaml
  after a retained live-audit failure. That parent graph is not a completed scientific-review
  target.
tags:
- microbiology
- denitrification
- nitrogen-intermediates
- primary-evidence
```
