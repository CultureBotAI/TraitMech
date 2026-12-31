# Coccolith production: qualified Hv1 and intracellular pH contribution

- Review: 20261216T041504Z-coccolith-hv1-ph-calcification
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T16:08:15Z
- Finished UTC: 2026-12-16T04:15:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the integrated Hv1, proton-export and pH contribution while preserving assay-species distinctions, residual production and unresolved native isoform mechanisms.

## Scope And Provenance

Whole record, five nodes and four edges, one qualified protein reference, one historical laboratory phenotype example, both root excerpts, discussions, history and affected products.

Selection: The review covers the entire record, including all five nodes and four edges.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 88bf54696fb865f61ec983c84e20b269f008506f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000689 | data/traits/physiology/coccolith_production.yaml | maintained | coccolith production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000689 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000689 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000689 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000689 | The rendered graph and search entry agree. Unrelated protein uses, mappings and the ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000689 | All 18 source files and nine excerpts passed verification. Four files also had verified library receipts at this initial check. |
| candidate-science | passed | True | traitmech:000689 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000689 | The live A0A0D3IF35 audit passed. The EhHv1 reference and engineered constructs are distinct from the native C. braarudii experiments. |
| Bounded live abstract comparison | passed | True | traitmech:000689 | One excerpt matched the abstract. All nine excerpts match the native sources, including eight outside abstracts. |
| Library receipts at the source commit | passed | True | traitmech:000689 | The final comparison confirmed nine durable local imports awaiting publication on Drive. Nine additional files were still queued. The manifest records the state at that check. |

## Scientific And Domain Assessments

### Coccolith formation and distinct covering/secretion endpoints

identity: supported. Targets: traitmech:000689.

The unchanged definition concerns production of calcitic coccolith elements, including malformed ones. Both existing root excerpts were reverified in fresh native main text. Sviben calcium resupply supports new mineralized elements, while Walker distinguishes continued malformed production from covering integrity and post-cytokinetic separation. Generic carbonate precipitation, coccolith possession and complete coccosphere assembly are not substituted for the phenotype.

### Hv1 contribution to outward transport at nodes 0-1, edge 0

graph: supported. Targets: traitmech:000689.

CpHv1 and EhHv1 heterologous currents, GFP-only controls and proton-gradient-dependent reversal establish channel function. Native C. braarudii physiology supplies complementary outward-current evidence. Detailed pH/zinc characterization chiefly concerns EhHv1, and its histidine mutants are not native calcification rescue experiments. The graph explicitly integrates systems without assigning the entire native current to one genetically perturbed isoform or making family membership sufficient evidence.

### Outward transport contributes to pH regulation at nodes 1-2, edge 1

graph: supported. Targets: traitmech:000689.

Simultaneous native current and BCECF measurements show alkalinization after depolarization, with chloride-current comparison and calcium-dependent zinc responses. Calibration, ROI background and pipette buffering limit exact quantitative interpretation. The fluorescence readout does not measure coccolith-vesicle pH or identify the transfer route. The Figure 5C/narrative sample-count difference remains explicit. Pharmacological effects support a bounded contribution without establishing isoform specificity.

### pH contribution to calcification at nodes 2-3, edge 2

graph: supported. Targets: traitmech:000689.

The original time courses and supplemental pH traces distinguish acidification during low-pH exposure from initial ammonium alkalinization followed by washout acidification. Relative calcite birefringence accumulation falls after treatment and later slopes recover. This supports the stated contribution while retaining indirect treatment effects, small samples, residual production and lack of an exclusive mediation test. Calcification is not conflated with a secretion assay or a complete cellular proton budget.

### Calcification realizes coccolith production at nodes 3-4, edge 3

graph: supported. Targets: traitmech:000689.

Calcite deposition into new coccoliths realizes the defined production phenotype. Sviben calcium-resupply observations and the Taylor calcification controls support this endpoint without transferring the channel experiments to AWI1516. The separate calcium/phosphorus-rich body and inferred polyphosphate-release model do not establish a direct precursor-transfer intermediate. Taylor’s culture methods spell the strain PLY 182G. The later study uses PLY182g. The phenotype example refers to the historical assay, with no claim of fresh stock authentication.

### Generic family and qualified EhHv1 reference

grounding: supported. Targets: traitmech:000689.

IPR031846 identifies the generic Hv1 family. Gene 17255936 links the reported JGI locus 631975 to A0A0D3IF35, with four displayed sequence segments and H197/H203 matching the current 339-residue reference. Entry version 8/sequence version 1 and proteome UP000013827 support a qualified unreviewed example. Primary experiments supply function despite predicted registry existence metadata. The figure-numbering discrepancy is retained. Exact CpHv1 sequence E2IJ90 is excluded because its entry lacks the maintained proteome/structure route. Proton transport and intracellular pH terms are distinct from the reviewed descriptive coccolith-calcification process. Animal shell-calcification ancestry is not imported.

### 2022 morphology, pharmacology and sampling limits

evidence: supported. Targets: traitmech:000689.

Low-pH acclimation and 2-guanidinobenzimidazole provide additional native physiological and morphology evidence. Continued malformed production, calculated PIC/POC and proton budgets, nested samples, patch/culture differences and drying effects limit interpretation. Chloride-current and action-potential controls do not exclude all off-target effects. Retained sample, timing, zinc, pH and caption discrepancies do not support an exact universal threshold or separate Hv1/Hv2 roles. Channel translation and modification remain hypotheses.

### Original representations, scoped reading and guarded curation

provenance: supported. Targets: traitmech:000689.

The original sources support all nine excerpts. The review included the main and supplementary figures of both channel studies and the two 2011 DOC tables. The manifest records which pages and historical observations were checked. At the final check before the source commit, nine original files had verified local receipts with Drive publication pending. Nine others were queued. The guarded writer, both history layers, regenerated reports and full QC were checked.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.2118009119; https://doi.org/10.1073/pnas.2118009119 — Results and Methods for Figure 5 | supports | Two inhibitors reproduced the characteristic coccolith defects. The Results and figure report 35 µM zinc, while the Methods report 30 µM. These comparisons alone cannot identify which native channel isoform contributes. |
| source-2 | doi:10.1073/pnas.2118009119; https://doi.org/10.1073/pnas.2118009119 — Original Figures 1–5, pages 3–7 | supports | The current recordings and micrographs relate altered proton conductance to abnormal coccolith shape. The carbon and proton budgets depend on model assumptions. |
| source-3 | source:pmc:PMC9171652:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9171652/supplementaryFiles — Supplementary Figures S7–S10 and Table S4 | supports | SNARF images and ratio traces support the pH response. Sample counts for cells and individual coccoliths do not measure the number of independent cultures. |
| source-4 | doi:10.1371/journal.pbio.1001085; https://doi.org/10.1371/journal.pbio.1001085 — Results, Figure 5 and intracellular pH measurements | supports | In native cells, outward current and reversible alkalinization occurred together. A hyperpolarizing control evoked chloride current without comparable alkalinization. The measurements concern whole cells. |
| source-5 | doi:10.1038/ncomms11228; https://doi.org/10.1038/ncomms11228 — Results and Methods, calcium withdrawal and resupply | supports | AWI1516 cultures formed new coccoliths after calcium resupply. Imaging distinguishes a separate calcium-rich compartment and leaves direct precursor transfer unresolved. |
| source-6 | doi:10.1111/nph.15272; https://doi.org/10.1111/nph.15272 — Results and Figure 8, time-lapse observations | supports | Treated PLY182g cells continued to produce malformed coccoliths even when the external covering lost integrity. Production and normal assembly of that covering are separable outcomes. |
| source-7 | source:pmc:PMC3119654:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3119654/supplementaryFiles — Original Figure 6 and Figures S6–S7 | supports | The comparisons use the change in accumulated calcite birefringence as a proxy for calcification. An initial intracellular signal persists after decalcification. The assay does not separately quantify secretion. |
| source-8 | source:ncbi:nuccore:HM560965; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — HM560965.1, coding sequence and translation | context_only | The 325-residue ADM25825.1 translation agrees with the CpHv1 sequence in E2IJ90. This matches the submitted sequence without resolving the exact experimental construct. |
| source-9 | source:uniprot:query:HM560965; https://rest.uniprot.org/uniprotkb/search — UniProtKB search by nucleotide accession HM560965 | context_only | The single result identifies E2IJ90 as the CpHv1 reference. The functional evidence comes from the primary channel study. |
| source-10 | source:uniprot:E2IJ90; https://rest.uniprot.org/uniprotkb/E2IJ90.json — UniProtKB E2IJ90, entry 27, sequence 1 | context_only | This unreviewed entry matches the GenBank translation. It lacks both a proteome assignment and the qualifying experimental structure needed for a protein example. |
| source-11 | source:uniprot:taxonomy:221442; https://rest.uniprot.org/taxonomy/221442.json — UniProt taxonomy 221442, active name and synonyms | context_only | The former subspecies name used for PLY182G maps to Coccolithus braarudii. This supports a species assignment. The taxonomy record cannot authenticate the experimental stock. |
| source-12 | source:interpro:IPR031846; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR031846/ — InterPro IPR031846, entry type and membership | context_only | The voltage-gated proton channel family supplies a common identity for the channel node. The reference channel and native physiological system remain distinct. |
| source-13 | source:pmc:PMC3119654:cloud-listing:xml; https://pmc-oa-opendata.s3.amazonaws.com/ — Versioned package listing for PMC3119654 | context_only | The listing identifies the original PDF object and its size. It supplies retrieval provenance for the adjacent PDF record. |
| source-14 | doi:10.1371/journal.pbio.1001085; https://doi.org/10.1371/journal.pbio.1001085 — Original PDF, pages 1, 5, 6 and 12 | supports | The article identifies JGI locus 631975 and GenBank HM560965. Figure 3 and its caption provide the sequence context for comparing the two channels. |
| source-15 | source:uniprot:A0A0D3IF35; https://rest.uniprot.org/uniprotkb/A0A0D3IF35.json — UniProtKB A0A0D3IF35, entry 8, sequence 1 and Taylor Figure 3 | context_only | Four displayed sequence segments agree with this 339-residue unreviewed reference. Figure 3A and 3B label the RVQL segment at different positions. The reference does not identify every engineered construct. |
| source-16 | source:ncbi:gene:17255936:xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — NCBI Gene 17255936, HVCN1 and genome cross-references | context_only | The record connects EMIHUDRAFT_631975 to the JGI locus reported in the study, supporting identification of the EhHv1 reference. |
| source-17 | source:uniprot:taxonomy:280463; https://rest.uniprot.org/taxonomy/280463.json — UniProt taxonomy 280463, active strain and alternate names | context_only | The database assigns CCMP1516 to taxon 280463. An alternate strain name does not independently establish that two experimental cultures were identical. |
| source-18 | source:uniprot:UP000013827; https://rest.uniprot.org/proteomes/UP000013827.json — UniProt proteome UP000013827, assembly and organism | context_only | The reference proteome associates CCMP1516 with assembly GCA_000372725.1. Its role is to establish reference provenance. Native calcification measurements concern a different species. |

## Limits And Additional Notes

- The five-node graph is a representative coccolithophore mechanism. Hv1-family function comes from heterologous CpHv1/EhHv1 experiments and is integrated with native C. braarudii PLY182g current, pH and calcification measurements. The qualified Eh reference does not inherit the downstream C. braarudii experiments or a present-day calcifying CCMP1516 phenotype. Calcification, secretion, coccosphere integrity and post-cytokinetic separation are distinct endpoints. The graph has contributory edges and does not make the channel sufficient or universally essential.
- Taylor 2011 native outward-current reversal follows the proton gradient, with ionic-substitution controls. CpHv1 and EhHv1 have distinct heterologous kinetics. Detailed pH and zinc characterization chiefly concerns EhHv1. H197A/H203A mutants retain currents with reduced zinc inhibition in HEK293 cells. Native calcification rescue remains untested. Predicted helices, phylogeny and heterologous GFP localization do not provide native isoform-specific perturbation or native plasma-membrane localization imaging.
- Taylor simultaneous voltage-clamp/BCECF measurements support a contribution of proton efflux to intracellular alkalinization. Hyperpolarization produces chloride current without the same sustained alkalinization. Fluorescence calibration, lack of background subtraction in the reported ROI method, failed intact-cell nigericin calibration and possible pipette buffering limit quantitative interpretation. The calcium-free group is 28 in Figure 5C and 29 in the narrative. Whole-cell pH does not measure coccolith-vesicle pH or identify the vesicle-to-cytoplasm proton route.
- The Taylor calcification readout is relative accumulated calcite birefringence after decalcification and recovery, with residual internal-coccolith signal. Low external pH acidifies during exposure. Ammonium addition first alkalinizes and washout acidifies. Later normalized slopes recover while accumulated calcite remains lower. The source acknowledges indirect treatment effects, so pH contribution is supported without exclusive mediation, complete loss of production or an endogenous channel knockout/rescue. Small cell-level samples and separately performed experiments are not a combined mediation test.
- All seven Taylor main figures, seven supplemental figures and two original DOC tables were inspected. The unchanged DOCs were converted for reading, with their extracted text and single-page images checked. Tightly spaced columns remain a rendering limitation. The original 14-page PDF was retained and rendered, with pages 1, 5, 6 and 12 visually read. Other original figures were read from their archive images. Table S1 proton loads are calculated from assumed cell geometry and buffering without consumption and removal. These values do not measure native flux. Table S2 has 1 mM HEK293 external MgCl2 versus 3 mM in Figure 4A. Figure 3A and 3B number the same Eh segment differently. No quantitative inference silently chooses among those discrepancies.
- The 2022 study uses PLY182g low-pH acclimation and pharmacology rather than an endogenous isoform knockout. PIC/POC and proton-burden estimates use geometric and allocation assumptions. Counts of imaged cells and coccoliths are nested within cultures. 50 C drying affects interpretation of collapsed SEM elements. Morphological defects persist while production continues. Calcium-free patch conditions and the standardized external patch pH differ from culture conditions. Selected retained chloride currents and action potentials do not exclude every off-target effect.
- All five Kottmeier main figures and the complete 24-page supplement, with ten figures and four tables, were inspected. Preserved source differences include main/Methods zinc concentrations, timing and pH labels, Figure 3D percentages and sample sizes, Figure 4 sample counts, the Figure S6 Hv1/Hv2 caption designation, a single remaining final-pH sample after loss, and the printed small-pulse units. No graph edge depends on selecting an exact value from those discrepancies. Short inhibitor dose series do not establish an IC50. Nonsignificant expression changes do not prove equivalence. Channel translation, modification and separate isoform roles remain hypotheses.
- Native Gene 17255936 and UniProt A0A0D3IF35 identify HVCN1/EMIHUDRAFT_631975, the exact JGI locus reported by Taylor. The 339-residue reference, entry version 8 and sequence version 1, matches the four original Figure 3B segments and the H197/H203 positions. This is not a full synthetic-plasmid or assay-stock genome comparison. The unreviewed entry reports predicted protein existence. Primary experiments establish function. Proteome UP000013827 and assembly GCA_000372725.1 satisfy the checked reference route without authenticating every historical strain. The native Emiliania taxon label is retained as reference metadata.
- CpHv1 GenBank ADM25825.1 and unreviewed E2IJ90 encode the same 325-residue sequence, but E2IJ90 lacks a proteome and the qualifying experimental-structure route for a maintained example. It is excluded despite its primary-source sequence link. LK1 EST discovery, PLY182g cDNA confirmation and the codon-optimized HEK293 constructs remain distinct. InterPro IPR031846 is the generic Hv1 family. Broad ion-channel domains, animal physiological annotations and AlphaFold are not substituted for experimental algal function.
- Native taxonomy reconciles the source-used C. pelagicus subspecies designation with active C. braarudii taxon 221442. The canonical example is a qualified historical PLY182g laboratory assay. It does not establish fresh collection authentication or a versioned strain genome. The old CCMP1516 loss-of-calcification catalog observation remains historical and was not freshly rechecked. A descriptive coccolith-calcification process avoids GO shell calcification with its animal-anatomical and tissue-development parents. The bounded candidate review does not assert global term absence.
- Both old root excerpts were reverified in fresh native XML, with complete main text, Methods and figure captions read. Original Sviben Figures 1/3 and Walker Figures 5/8 were inspected in the earlier October review. This assessment relies on that inspection. Their separate supplements and movies were not inspected here. Sviben calcium resupply supports new coccolith formation, but the calcium/phosphorus-rich compartment, proposed polyphosphate release and spatial contacts do not establish direct precursor flux. Walker malformed-element production remains separate from covering integrity, silicon dependence and growth, with retained temperature, HEDP and silicon-threshold discrepancies.
- Eighteen native captures cover four primary publications and supporting registry/package objects. Nine exact excerpts comprise two reverified old occurrences and seven new occurrences, within each source quotation budget. Failed generic library gets do not establish absence. A pending receipt means the local import was verified. Registration unverified means the selected file was queued but a durable import is not claimed. The Taylor cloud response had a generic binary Content-Type. The verified representation is application/pdf while its original HTTP metadata is preserved. Abstract outcomes are separate from full-text proofs. Historical CBORG budget failures are not a fresh availability test, and bounded notice searches are not exhaustive clearance. No paid provider, independent agent or human sign-off is implied.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T041504Z-coccolith-hv1-ph-calcification
kind: record
repository: culturebotai/TraitMech
title: 'Coccolith production: qualified Hv1 and intracellular pH contribution'
started_at: '2026-12-15T16:08:15Z'
finished_at: '2026-12-16T04:15:04Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent prepared the changes and assessed them against
    the original evidence. Independent scientific review remains open.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess the integrated Hv1, proton-export and pH contribution while preserving
  assay-species distinctions, residual production and unresolved native isoform mechanisms.
source:
  git_revision: 88bf54696fb865f61ec983c84e20b269f008506f
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 9fa0e3030b5e485be2096f6fec2bf6a44a4cf7ca50bf3885d72fccb99ce1444e
    role: context
  - path: app/dashboard/priority.json
    sha256: b56ddfbba258c27a1ecda77e528bc03cf1bef305847f9edaf3bd5f287a46268f
    role: context
  - path: app/discussions/data.js
    sha256: 09779b278d234b61469d3f7f2cdc7b005022db306fa172758aba935788f4db6d
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/biomineralization.yaml
    sha256: 63389ce52b522f73f9924008306bc51a9280f912bfde285db7955fd348d3d017
    role: context
  - path: data/traits/physiology/coccolith_production.yaml
    sha256: e1c0d3ebbd463de9f16df4319b925b5fe86a19c5093e6f6572626b2a2b247a58
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/coccolith_production/2026-10-10T063341Z-codex-352eeb.yaml
    sha256: 88b0076561d270d9d2cfab482b903f10336dcc62421a2b2556d64929d9ea4e61
    role: context
  - path: history/records/coccolith_production/2026-10-10T080730Z-codex-144a31.yaml
    sha256: 83f38517c4ac757cc0e0ef413baaf6292819a1dca70d7be04b9393089117f7b1
    role: context
  - path: history/records/coccolith_production/2026-12-16T032741Z-codex-645f7f.yaml
    sha256: 48e8d0ad6c40b532d8b5c20f9b2de5a2b0e3531c24dfa1eebaca2ad4a71e86a0
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f655bfdfeb8f3490d4852603ee59fe62e74bb2531871e02fce38fb6efa3a1238
    role: context
  - path: pages/category/physiology.html
    sha256: ba0e9f7a670c9dc8a69af1016d0b08ebe9e289ce275208764ace2254faafd7f0
    role: context
  - path: pages/data/traits.json
    sha256: f887202335ed868f2fbac1684eaa508a3b910632f7643e1dea335bded4c54a2a
    role: context
  - path: pages/traits/physiology/coccolith_production.html
    sha256: eb3980f5c30a53514e1e64b1a2479754c63bd464db9c5fd0d6fd3f0fea5200bc
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 27930404602677ec00419efb31846c853ab56fb1a56cb2a258710e679c181521
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3d7472e46ca2818d87dfc7966fddafa6d89a87aef72315fe659f7863241fb844
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ced3cc6d83c0d8ab18179951b24df456f2b33b83304bb61fd0a316e0e3e799e5
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3faca271591c2aa83f2157c1992890cf777c14dcde6b2cc2f2de04405cf10201
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 842220cefbc70004fd569a31025ea3e0676bc3c8049077371808432029f37b87
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c05986c57203f9f937a7b611d51ddcbd28ef8ec09e968a632f41ee8febd5998c
    role: context
  - path: research/coccolith_production-causal-research-2026-12-15.md
    sha256: f0720d3ba993ebc588e7ecf084e0a7f884b69de86e5825b13c1ac8caea54378a
    role: context
  - path: research/coccolith_production-causal-sources-2026-12-15.json
    sha256: 60a7ea7b998940505c9c506d7f48d7b91d4a855b5c908f84d217468bafaf4aaf
    role: context
  - path: reviews/structured/20261010T071627Z-coccolith-production/review.yaml
    sha256: 05692ff090c4d26e6ee9ab7ae4bee262face3e0b7200586ca629ebe1fb428376
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000689
  path: data/traits/physiology/coccolith_production.yaml
  label: coccolith production
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes and four edges, one qualified protein reference,
    one historical laboratory phenotype example, both root excerpts, discussions,
    history and affected products.
  selection: The review covers the entire record, including all five nodes and four
    edges.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000689
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Sviben and Walker original pixels were not freshly reread, and their separate
      supplements/movies were not inspected in this pass. Earlier image observations
      remain historical. No independent raw-data, genome or full synthetic-plasmid
      reanalysis is claimed.
  - target: Unestablished molecular mechanisms
    reason: No native isoform-specific knockout/rescue, exclusive pH mediation, defined
      vesicle-to-cytoplasm proton pathway, universal Hv1 dependence or molecular channel-regulation
      mechanism is asserted.
  - target: Independent review and exhaustive surveillance
    reason: This author review includes bounded searches for corrections. The searches
      do not establish comprehensive coverage of notices.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000689
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000689
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000689
  command: uv run --offline python .temp/causal-20261210/inspect_coccolith_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graph and search entry agree. Unrelated protein uses, mappings
    and the ontology lock are preserved.
  target_ids:
  - traitmech:000689
  command: uv run --offline python .temp/causal-20261210/verify_coccolith_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: All 18 source files and nine excerpts passed verification. Four files also
    had verified library receipts at this initial check.
  target_ids:
  - traitmech:000689
  command: uv run --offline python .temp/causal-20261210/verify_coccolith_snapshot_v3.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000689
  command: uv run --offline python .temp/causal-20261210/check_coccolith_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live A0A0D3IF35 audit passed. The EhHv1 reference and engineered constructs
    are distinct from the native C. braarudii experiments.
  target_ids:
  - traitmech:000689
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/coccolith-canary --out .temp/causal-20261210/coccolith-canary-uniprot.tsv
    --accession A0A0D3IF35
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Bounded live abstract comparison
  status: passed
  required: true
  summary: One excerpt matched the abstract. All nine excerpts match the native sources,
    including eight outside abstracts.
  target_ids:
  - traitmech:000689
  command: just verify-snippets --record .temp/causal-20261210/coccolith-record-draft.yaml
    --out .temp/causal-20261210/coccolith-live-snippets.tsv
  exit_code: 0
  expected_exit_code: 0
- check_id: receipt-update
  name: Library receipts at the source commit
  status: passed
  required: true
  summary: The final comparison confirmed nine durable local imports awaiting publication
    on Drive. Nine additional files were still queued. The manifest records the state
    at that check.
  target_ids:
  - traitmech:000689
  command: uv run --offline python .temp/causal-20261210/refresh_coccolith_receipts_v5.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.2118009119
  locator: https://doi.org/10.1073/pnas.2118009119 — Results and Methods for Figure
    5
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: Two inhibitors reproduced the characteristic coccolith defects. The Results
    and figure report 35 µM zinc, while the Methods report 30 µM. These comparisons
    alone cannot identify which native channel isoform contributes.
  snapshot_sha256: 400cdfe62243b6779bc77c6f81120839bcef8fd54eebcb8acef05ea8346a862c
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.2118009119
  locator: https://doi.org/10.1073/pnas.2118009119 — Original Figures 1–5, pages 3–7
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: The current recordings and micrographs relate altered proton conductance
    to abnormal coccolith shape. The carbon and proton budgets depend on model assumptions.
  snapshot_sha256: 3a95bb6ffa72f5cbea4f957a915012f7cd597c01000b100677d868515a9c8a78
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC9171652:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9171652/supplementaryFiles
    — Supplementary Figures S7–S10 and Table S4
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: SNARF images and ratio traces support the pH response. Sample counts for
    cells and individual coccoliths do not measure the number of independent cultures.
  snapshot_sha256: 225cad45de93b5a0357db13e139660647be08374a11ae626411e65c10ce0c661
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001085
  locator: https://doi.org/10.1371/journal.pbio.1001085 — Results, Figure 5 and intracellular
    pH measurements
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: In native cells, outward current and reversible alkalinization occurred
    together. A hyperpolarizing control evoked chloride current without comparable
    alkalinization. The measurements concern whole cells.
  snapshot_sha256: f2ceaff7b00f465193e4751de5c8aac446e3499ffaa19d4c84fb57191d7978da
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1038/ncomms11228
  locator: https://doi.org/10.1038/ncomms11228 — Results and Methods, calcium withdrawal
    and resupply
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: AWI1516 cultures formed new coccoliths after calcium resupply. Imaging
    distinguishes a separate calcium-rich compartment and leaves direct precursor
    transfer unresolved.
  snapshot_sha256: 86aa41e328b3fc24b62eeb1a4ded969885426fb6adc2a794f7a809b95b58ccce
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1111/nph.15272
  locator: https://doi.org/10.1111/nph.15272 — Results and Figure 8, time-lapse observations
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: Treated PLY182g cells continued to produce malformed coccoliths even when
    the external covering lost integrity. Production and normal assembly of that covering
    are separable outcomes.
  snapshot_sha256: 6f1b617b4d70bc107eb23e08ea546ae9689e964499b5ceaa5ca475a3f6305503
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC3119654:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3119654/supplementaryFiles
    — Original Figure 6 and Figures S6–S7
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: The comparisons use the change in accumulated calcite birefringence as
    a proxy for calcification. An initial intracellular signal persists after decalcification.
    The assay does not separately quantify secretion.
  snapshot_sha256: 1f43ed47b0be15b4e0fa3aa402581daab96d1c462bb047eb4ab6e16d9868e8ec
- evidence_id: source-8
  kind: database
  reference: source:ncbi:nuccore:HM560965
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — HM560965.1,
    coding sequence and translation
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The 325-residue ADM25825.1 translation agrees with the CpHv1 sequence in
    E2IJ90. This matches the submitted sequence without resolving the exact experimental
    construct.
  snapshot_sha256: ce1e05020d1e271eedafe0ba3cba78040e355f6c349149a19071580340a79923
- evidence_id: source-9
  kind: database
  reference: source:uniprot:query:HM560965
  locator: https://rest.uniprot.org/uniprotkb/search — UniProtKB search by nucleotide
    accession HM560965
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The single result identifies E2IJ90 as the CpHv1 reference. The functional
    evidence comes from the primary channel study.
  snapshot_sha256: 961b296a4bf71af219e74e624f0f53c0a12aa8e7dc27a06489537808196faf34
- evidence_id: source-10
  kind: database
  reference: source:uniprot:E2IJ90
  locator: https://rest.uniprot.org/uniprotkb/E2IJ90.json — UniProtKB E2IJ90, entry
    27, sequence 1
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: This unreviewed entry matches the GenBank translation. It lacks both a
    proteome assignment and the qualifying experimental structure needed for a protein
    example.
  snapshot_sha256: dde6bf0e48bee8720deddad0bce01525b7c151fe9f9194af7b9aa702a8ed4740
- evidence_id: source-11
  kind: database
  reference: source:uniprot:taxonomy:221442
  locator: https://rest.uniprot.org/taxonomy/221442.json — UniProt taxonomy 221442,
    active name and synonyms
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The former subspecies name used for PLY182G maps to Coccolithus braarudii.
    This supports a species assignment. The taxonomy record cannot authenticate the
    experimental stock.
  snapshot_sha256: 2a8d1000964d04c940fc7e7872a8afca96183e2b4edd7fd13233280b24ee9d55
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR031846
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR031846/ — InterPro
    IPR031846, entry type and membership
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The voltage-gated proton channel family supplies a common identity for
    the channel node. The reference channel and native physiological system remain
    distinct.
  snapshot_sha256: 4416c5a32782d1d9538bfc2c14b58c152106ce3d70b7b3aba16e8729094cf074
- evidence_id: source-13
  kind: database
  reference: source:pmc:PMC3119654:cloud-listing:xml
  locator: https://pmc-oa-opendata.s3.amazonaws.com/ — Versioned package listing for
    PMC3119654
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The listing identifies the original PDF object and its size. It supplies
    retrieval provenance for the adjacent PDF record.
  snapshot_sha256: e421b6158b1c47706432bc0aaaf31f20c1475827761b8a3087e762296ebd0df0
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001085
  locator: https://doi.org/10.1371/journal.pbio.1001085 — Original PDF, pages 1, 5,
    6 and 12
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: supports
  summary: The article identifies JGI locus 631975 and GenBank HM560965. Figure 3
    and its caption provide the sequence context for comparing the two channels.
  snapshot_sha256: aabf259aa3480a7bae1984c7b971b4d92780d87a2817964ee97b9da6b18978d2
- evidence_id: source-15
  kind: database
  reference: source:uniprot:A0A0D3IF35
  locator: https://rest.uniprot.org/uniprotkb/A0A0D3IF35.json — UniProtKB A0A0D3IF35,
    entry 8, sequence 1 and Taylor Figure 3
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: Four displayed sequence segments agree with this 339-residue unreviewed
    reference. Figure 3A and 3B label the RVQL segment at different positions. The
    reference does not identify every engineered construct.
  snapshot_sha256: 464398778d3f2397b4a81046a6220fa64cf28d19ee6351b114157708e5cb3207
- evidence_id: source-16
  kind: database
  reference: source:ncbi:gene:17255936:xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — NCBI Gene 17255936,
    HVCN1 and genome cross-references
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The record connects EMIHUDRAFT_631975 to the JGI locus reported in the
    study, supporting identification of the EhHv1 reference.
  snapshot_sha256: 29a12fb4cee744d10f4c1e657ba93b4d20b21dbef03d65c3e96bcc01f1b631c3
- evidence_id: source-17
  kind: database
  reference: source:uniprot:taxonomy:280463
  locator: https://rest.uniprot.org/taxonomy/280463.json — UniProt taxonomy 280463,
    active strain and alternate names
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The database assigns CCMP1516 to taxon 280463. An alternate strain name
    does not independently establish that two experimental cultures were identical.
  snapshot_sha256: 78e34351a8e8104f60336c83e093527b519c9d06873179bc6de7ec025d22533a
- evidence_id: source-18
  kind: database
  reference: source:uniprot:UP000013827
  locator: https://rest.uniprot.org/proteomes/UP000013827.json — UniProt proteome
    UP000013827, assembly and organism
  accessed_at: '2026-12-16T03:27:57.431941Z'
  support: context_only
  summary: The reference proteome associates CCMP1516 with assembly GCA_000372725.1.
    Its role is to establish reference provenance. Native calcification measurements
    concern a different species.
  snapshot_sha256: dac83e2fc8d054eb5380ddd934cca8982dfc533ae128de4c6c17f90858bd0ddb
assessments:
- assessment_id: identity
  area: identity
  topic: Coccolith formation and distinct covering/secretion endpoints
  outcome: supported
  summary: The unchanged definition concerns production of calcitic coccolith elements,
    including malformed ones. Both existing root excerpts were reverified in fresh
    native main text. Sviben calcium resupply supports new mineralized elements, while
    Walker distinguishes continued malformed production from covering integrity and
    post-cytokinetic separation. Generic carbonate precipitation, coccolith possession
    and complete coccosphere assembly are not substituted for the phenotype.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-5
  - source-6
- assessment_id: channel-contribution
  area: graph
  topic: Hv1 contribution to outward transport at nodes 0-1, edge 0
  outcome: supported
  summary: CpHv1 and EhHv1 heterologous currents, GFP-only controls and proton-gradient-dependent
    reversal establish channel function. Native C. braarudii physiology supplies complementary
    outward-current evidence. Detailed pH/zinc characterization chiefly concerns EhHv1,
    and its histidine mutants are not native calcification rescue experiments. The
    graph explicitly integrates systems without assigning the entire native current
    to one genetically perturbed isoform or making family membership sufficient evidence.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-4
  - source-7
  - source-14
- assessment_id: native-ph
  area: graph
  topic: Outward transport contributes to pH regulation at nodes 1-2, edge 1
  outcome: supported
  summary: Simultaneous native current and BCECF measurements show alkalinization
    after depolarization, with chloride-current comparison and calcium-dependent zinc
    responses. Calibration, ROI background and pipette buffering limit exact quantitative
    interpretation. The fluorescence readout does not measure coccolith-vesicle pH
    or identify the transfer route. The Figure 5C/narrative sample-count difference
    remains explicit. Pharmacological effects support a bounded contribution without
    establishing isoform specificity.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-4
  - source-7
  - source-14
  - source-1
- assessment_id: ph-calcification
  area: graph
  topic: pH contribution to calcification at nodes 2-3, edge 2
  outcome: supported
  summary: The original time courses and supplemental pH traces distinguish acidification
    during low-pH exposure from initial ammonium alkalinization followed by washout
    acidification. Relative calcite birefringence accumulation falls after treatment
    and later slopes recover. This supports the stated contribution while retaining
    indirect treatment effects, small samples, residual production and lack of an
    exclusive mediation test. Calcification is not conflated with a secretion assay
    or a complete cellular proton budget.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-4
  - source-7
  - source-14
- assessment_id: phenotype-realization
  area: graph
  topic: Calcification realizes coccolith production at nodes 3-4, edge 3
  outcome: supported
  summary: Calcite deposition into new coccoliths realizes the defined production
    phenotype. Sviben calcium-resupply observations and the Taylor calcification controls
    support this endpoint without transferring the channel experiments to AWI1516.
    The separate calcium/phosphorus-rich body and inferred polyphosphate-release model
    do not establish a direct precursor-transfer intermediate. Taylor’s culture methods
    spell the strain PLY 182G. The later study uses PLY182g. The phenotype example
    refers to the historical assay, with no claim of fresh stock authentication.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-5
  - source-4
  - source-7
  - source-11
- assessment_id: reference-grounding
  area: grounding
  topic: Generic family and qualified EhHv1 reference
  outcome: supported
  summary: IPR031846 identifies the generic Hv1 family. Gene 17255936 links the reported
    JGI locus 631975 to A0A0D3IF35, with four displayed sequence segments and H197/H203
    matching the current 339-residue reference. Entry version 8/sequence version 1
    and proteome UP000013827 support a qualified unreviewed example. Primary experiments
    supply function despite predicted registry existence metadata. The figure-numbering
    discrepancy is retained. Exact CpHv1 sequence E2IJ90 is excluded because its entry
    lacks the maintained proteome/structure route. Proton transport and intracellular
    pH terms are distinct from the reviewed descriptive coccolith-calcification process.
    Animal shell-calcification ancestry is not imported.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-12
  - source-15
  - source-16
  - source-17
  - source-18
  - source-7
- assessment_id: acclimation-and-assays
  area: evidence
  topic: 2022 morphology, pharmacology and sampling limits
  outcome: supported
  summary: Low-pH acclimation and 2-guanidinobenzimidazole provide additional native
    physiological and morphology evidence. Continued malformed production, calculated
    PIC/POC and proton budgets, nested samples, patch/culture differences and drying
    effects limit interpretation. Chloride-current and action-potential controls do
    not exclude all off-target effects. Retained sample, timing, zinc, pH and caption
    discrepancies do not support an exact universal threshold or separate Hv1/Hv2
    roles. Channel translation and modification remain hypotheses.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Original representations, scoped reading and guarded curation
  outcome: supported
  summary: The original sources support all nine excerpts. The review included the
    main and supplementary figures of both channel studies and the two 2011 DOC tables.
    The manifest records which pages and historical observations were checked. At
    the final check before the source commit, nine original files had verified local
    receipts with Drive publication pending. Nine others were queued. The guarded
    writer, both history layers, regenerated reports and full QC were checked.
  target_ids:
  - traitmech:000689
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
findings: []
actions: []
links:
- research/coccolith_production-causal-sources-2026-12-15.json
- research/coccolith_production-causal-research-2026-12-15.md
- history/records/coccolith_production/2026-12-16T032741Z-codex-645f7f.yaml
limitations:
- The five-node graph is a representative coccolithophore mechanism. Hv1-family function
  comes from heterologous CpHv1/EhHv1 experiments and is integrated with native C.
  braarudii PLY182g current, pH and calcification measurements. The qualified Eh reference
  does not inherit the downstream C. braarudii experiments or a present-day calcifying
  CCMP1516 phenotype. Calcification, secretion, coccosphere integrity and post-cytokinetic
  separation are distinct endpoints. The graph has contributory edges and does not
  make the channel sufficient or universally essential.
- Taylor 2011 native outward-current reversal follows the proton gradient, with ionic-substitution
  controls. CpHv1 and EhHv1 have distinct heterologous kinetics. Detailed pH and zinc
  characterization chiefly concerns EhHv1. H197A/H203A mutants retain currents with
  reduced zinc inhibition in HEK293 cells. Native calcification rescue remains untested.
  Predicted helices, phylogeny and heterologous GFP localization do not provide native
  isoform-specific perturbation or native plasma-membrane localization imaging.
- Taylor simultaneous voltage-clamp/BCECF measurements support a contribution of proton
  efflux to intracellular alkalinization. Hyperpolarization produces chloride current
  without the same sustained alkalinization. Fluorescence calibration, lack of background
  subtraction in the reported ROI method, failed intact-cell nigericin calibration
  and possible pipette buffering limit quantitative interpretation. The calcium-free
  group is 28 in Figure 5C and 29 in the narrative. Whole-cell pH does not measure
  coccolith-vesicle pH or identify the vesicle-to-cytoplasm proton route.
- The Taylor calcification readout is relative accumulated calcite birefringence after
  decalcification and recovery, with residual internal-coccolith signal. Low external
  pH acidifies during exposure. Ammonium addition first alkalinizes and washout acidifies.
  Later normalized slopes recover while accumulated calcite remains lower. The source
  acknowledges indirect treatment effects, so pH contribution is supported without
  exclusive mediation, complete loss of production or an endogenous channel knockout/rescue.
  Small cell-level samples and separately performed experiments are not a combined
  mediation test.
- All seven Taylor main figures, seven supplemental figures and two original DOC tables
  were inspected. The unchanged DOCs were converted for reading, with their extracted
  text and single-page images checked. Tightly spaced columns remain a rendering limitation.
  The original 14-page PDF was retained and rendered, with pages 1, 5, 6 and 12 visually
  read. Other original figures were read from their archive images. Table S1 proton
  loads are calculated from assumed cell geometry and buffering without consumption
  and removal. These values do not measure native flux. Table S2 has 1 mM HEK293 external
  MgCl2 versus 3 mM in Figure 4A. Figure 3A and 3B number the same Eh segment differently.
  No quantitative inference silently chooses among those discrepancies.
- The 2022 study uses PLY182g low-pH acclimation and pharmacology rather than an endogenous
  isoform knockout. PIC/POC and proton-burden estimates use geometric and allocation
  assumptions. Counts of imaged cells and coccoliths are nested within cultures. 50
  C drying affects interpretation of collapsed SEM elements. Morphological defects
  persist while production continues. Calcium-free patch conditions and the standardized
  external patch pH differ from culture conditions. Selected retained chloride currents
  and action potentials do not exclude every off-target effect.
- All five Kottmeier main figures and the complete 24-page supplement, with ten figures
  and four tables, were inspected. Preserved source differences include main/Methods
  zinc concentrations, timing and pH labels, Figure 3D percentages and sample sizes,
  Figure 4 sample counts, the Figure S6 Hv1/Hv2 caption designation, a single remaining
  final-pH sample after loss, and the printed small-pulse units. No graph edge depends
  on selecting an exact value from those discrepancies. Short inhibitor dose series
  do not establish an IC50. Nonsignificant expression changes do not prove equivalence.
  Channel translation, modification and separate isoform roles remain hypotheses.
- Native Gene 17255936 and UniProt A0A0D3IF35 identify HVCN1/EMIHUDRAFT_631975, the
  exact JGI locus reported by Taylor. The 339-residue reference, entry version 8 and
  sequence version 1, matches the four original Figure 3B segments and the H197/H203
  positions. This is not a full synthetic-plasmid or assay-stock genome comparison.
  The unreviewed entry reports predicted protein existence. Primary experiments establish
  function. Proteome UP000013827 and assembly GCA_000372725.1 satisfy the checked
  reference route without authenticating every historical strain. The native Emiliania
  taxon label is retained as reference metadata.
- CpHv1 GenBank ADM25825.1 and unreviewed E2IJ90 encode the same 325-residue sequence,
  but E2IJ90 lacks a proteome and the qualifying experimental-structure route for
  a maintained example. It is excluded despite its primary-source sequence link. LK1
  EST discovery, PLY182g cDNA confirmation and the codon-optimized HEK293 constructs
  remain distinct. InterPro IPR031846 is the generic Hv1 family. Broad ion-channel
  domains, animal physiological annotations and AlphaFold are not substituted for
  experimental algal function.
- Native taxonomy reconciles the source-used C. pelagicus subspecies designation with
  active C. braarudii taxon 221442. The canonical example is a qualified historical
  PLY182g laboratory assay. It does not establish fresh collection authentication
  or a versioned strain genome. The old CCMP1516 loss-of-calcification catalog observation
  remains historical and was not freshly rechecked. A descriptive coccolith-calcification
  process avoids GO shell calcification with its animal-anatomical and tissue-development
  parents. The bounded candidate review does not assert global term absence.
- Both old root excerpts were reverified in fresh native XML, with complete main text,
  Methods and figure captions read. Original Sviben Figures 1/3 and Walker Figures
  5/8 were inspected in the earlier October review. This assessment relies on that
  inspection. Their separate supplements and movies were not inspected here. Sviben
  calcium resupply supports new coccolith formation, but the calcium/phosphorus-rich
  compartment, proposed polyphosphate release and spatial contacts do not establish
  direct precursor flux. Walker malformed-element production remains separate from
  covering integrity, silicon dependence and growth, with retained temperature, HEDP
  and silicon-threshold discrepancies.
- Eighteen native captures cover four primary publications and supporting registry/package
  objects. Nine exact excerpts comprise two reverified old occurrences and seven new
  occurrences, within each source quotation budget. Failed generic library gets do
  not establish absence. A pending receipt means the local import was verified. Registration
  unverified means the selected file was queued but a durable import is not claimed.
  The Taylor cloud response had a generic binary Content-Type. The verified representation
  is application/pdf while its original HTTP metadata is preserved. Abstract outcomes
  are separate from full-text proofs. Historical CBORG budget failures are not a fresh
  availability test, and bounded notice searches are not exhaustive clearance. No
  paid provider, independent agent or human sign-off is implied.
tags:
- microbiology
- coccolithophore
- biomineralization
- primary-evidence
```
