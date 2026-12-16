# FLS2 transport and kinase activity in Chlamydomonas flagellar resorption

- Review: 20261216T074459Z-eukaryotic-flagellar-resorption-fls2
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T19:27:58Z
- Finished UTC: 2026-12-16T07:44:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The evidence links FLS2 delivery and kinase activity to shortening of pre-existing flagella. The native substrate and the extent to which IFT70 acts through FLS2 remain unresolved.

## Scope And Provenance

Whole record, five nodes and five edges, two qualified protein references, one laboratory phenotype example, all three root excerpts, discussions, history and affected products.

Selection: The assessment covers the entire record and every node and edge.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 74f9ab461ac6b3595b0c9e097c012814e52bdbf7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000733 | data/traits/physiology/eukaryotic_flagellar_resorption.yaml | maintained | eukaryotic flagellar resorption |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000733 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000733 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000733 | The committed files for this record and the shared product checks match the reviewed revision. |
| derived-products | passed | True | traitmech:000733 | Search entries and rendered graphs match the two records. Other protein uses, mapping ownership and ontology versions are preserved. |
| source-integrity | passed | True | traitmech:000733 | Verified the hashes of 13 original files and 10 excerpt occurrences for this record. The source manifest distinguishes verified receipts from queued items. |
| candidate-science | passed | True | traitmech:000733 | The paired check covered both drafts and the corpus. Schema, predicate, graph, quotation, grounding and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000733 | The accession audit passed for the qualified FLS2 and IFT70 references. |
| Optional live abstract comparison | failed | False | traitmech:000733 | The 1985 DOI returned HTTP 503. This actual failed command is retained. Native exact-source verification remains independent. |
| Optional live abstract comparison-v2 | failed | False | traitmech:000733 | The 2010 DOI lookup timed out. This actual failed command is retained. Native exact-source verification remains independent. |
| Cross-attempt successful reference coverage | passed | False | traitmech:000733 | Across the two incomplete runs, successful responses covered all four references and ten excerpt occurrences. Two passages matched an abstract. Eight were outside the returned abstract text. Each original command failed. |

## Scientific And Domain Assessments

### Shortening by disassembly and retained scope boundaries

identity: supported. Targets: traitmech:000733.

The unchanged phenotype concerns shortening of previously assembled organelles through axonemal disassembly. The 1985 exact excerpt is reverified in native archived OCR after current bodyless XML was excluded. Parker 2003 selected mutant acid responses and Parker 2010 remnants distinguish resorption from shedding, static shortness and complete disappearance. Current native checks do not repeat earlier original-image assessments. The retained Parker lower bound is at least three independent cultures.

### FLS2 kinase contribution

graph: supported. Targets: traitmech:000733.

Genomic FLS2-HA rescues induced shortening. K33R has little measured MBP kinase activity and fails to rescue despite ciliary localization. Residual signal is not declared zero, MBP is not a native substrate, and failed RT-PCR does not prove a protein null. Phos-tag shifts and earlier CrKinesin13 migration changes do not establish a direct substrate. FLS1 amiRNA in fls2 is about 80 percent depletion rather than a double knockout. Differing reported fls1 kinetics remain unresolved.

### FLS2 cargo and IFT70 association

graph: supported. Targets: traitmech:000733.

FLS2 is represented as transported cargo, not the motor. Complementary ciliary fractions, conditional-IFT experiments, coexpressed-lysate pull-down and two-hybrid associations support IFT70-associated delivery. Fixed localization is not trajectory or flux measurement. The binding preparation is not a purified two-component system. IFT70 TPR1–3 deletions also impair IFT52/IFT88 association, preventing a clean cargo-only necessity claim. The IFT70 contribution is explicitly inferred.

### Inferred transport contribution and phenotype realization

graph: supported. Targets: traitmech:000733.

The large FLS2 C-terminal deletion retains MBP kinase activity but loses ciliary delivery and rescue. This supports an inferred transport-to-disassembly relation while leaving other C-terminal functions possible. CT2/CT3 overlap and Figure 6 panel cross-labels remain explicit. The three expression isolates are not three established shortening replicates. Axonemal disassembly realizes the phenotype without requiring complete disappearance, a universal base condition or all-protein recycling.

### Original numerical supplement and qualified laboratory example

evidence: supported. Targets: traitmech:000733.

All 19 main-PDF pages, seven figures and 575 populated cells across five S1 sheets were inspected. Read-only OOXML extraction supplies summary means/SD and division percentages, not raw observations or culture identifiers. No rendering or recalculation is claimed. Figure 1 n=50 cilia differs from Methods at least 50 cells, and biological replication remains unresolved. Figure 7 FL rescue versus supplement WT labels, an untimed zero pair and offset time columns are retained. The canonical example uses the separate wild-type 21gr/CC-1690 NaPPi experiment, not every stock or stimulus.

### Qualified FLS2/IFT70 references and process identities

grounding: supported. Targets: traitmech:000733.

Unreviewed A0A2K3DWZ0 is the 1106-residue FLS2 locus reference, identical to named A0A0M4M5H7. The latter lacks a qualifying proteome/PDB link and is excluded. Lys33 and both displayed alignment fragments agree. Unreviewed A8ITN7 is the 647-residue IFT70 reference. Both qualify through the CC-503 reference proteome, which does not authenticate experimental 21gr stocks. FLS2 remains label-only because kinase domain/family annotations do not resolve its exact whole identity. IPR039941 is a whole IFT70-related family. Its unchecked functional prose is not causal proof. Locked GO terms identify intraciliary transport and cilium disassembly separately.

### Native Piao text without a new kinase-substrate branch

evidence: supported. Targets: traitmech:000733.

The native 2009 main HTML supports selected CrKinesin13 RNAi, shortening and IFT-association context. RNAi cells retain shortening and differ in starting length. Regeneration replication is not transferred to shortening. Localization and IFT139 co-immunoprecipitation do not establish purified depolymerization, direct binding or FLS2 phosphorylation. Main-PDF and SI downloads were challenge responses and remain excluded. These bounds leave no added direct kinesin branch.

### Native proofs, two failed optional checks and guarded delivery

provenance: supported. Targets: traitmech:000733.

The review checked 13 original files and 10 passages for this record. The frozen library inventory lists 12 queued files awaiting registration verification, 1 local imports awaiting publication. Both records share three sources. Their separate histories, individual evidence checks and shared regeneration and QC results are tied to the same source revision. Both optional abstract runs failed on individual lookups. Together the successful responses cover every reference. Verification in the original sources is independent of those responses.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pgen.1008561; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7077844/fullTextXML | supports | Chlamydomonas reinhardtii 21gr mt+ CC-1690 is the source background for fls2 and fls1; 6145c mt- CC-1691 supplies the mating cross. The AphVIII insertion interrupts the final exon of Cre03.g169500, whose reported protein is 1106 residues. RT-PCR with CBLP control did not detect FLS2 transcript, but endogenous antibodies failed. Protein-null status is not directly measured. An endogenous-promoter genomic FLS2-3xHA construct rescues slow shortening after 20 mM NaPPi. Similar steady-state lengths do not establish absence of every assembly defect. Zygote shortening and synchronized light/dark cell-cycle shortening are separate from NaPPi induction. Mutant and rescued comparisons support physiological-context involvement. A roughly three-hour shift of the cell-division peak does not establish that resorption alone mediates every cell-cycle effect. Gametes were induced for 20 hours in nitrogen-free medium. The mating-type progeny and 21gr parental stocks are not identified as CC-503 reference material. FLS2-HA immunoprecipitates phosphorylate myelin basic protein using ATP-gamma-S, while K33R has little activity and fails to rescue shortening. This is a measured activity perturbation, not merely a predicted kinase-dead annotation. Phosphatase-sensitive Phos-tag migration and reduced MBP activity after 180 minutes support changing phosphorylation and activity. Temporal correlation does not alone establish the specific activating site or causal effect of dephosphorylation. MBP is an assay substrate. Native targets are not established. Ciliary CrKinesin13 migrates more slowly earlier in fls2 and K33R than in the control. The phospho interpretation relies on previous work, and the direct targets of FLS1 and FLS2 remain unidentified. Do not add direct FLS2 phosphorylation of kinesin-13 or assume that its altered phosphorylation fully mediates shortening. CALK, IFT121/IFT46, and reciprocal FLS1/FLS2 observations concern selected blots, not universal absence of regulatory interaction. The FLS1 amiRNA combination has about 80 percent depletion, not a double null. Its stronger shortening defect despite similar kinesin migration keeps other pathways open. The paper explicitly reports a constant slow fls1 shortening rate differing from earlier biphasic behavior, with cause unknown. Fixed-cell staining and isolated fractions show increased ciliary FLS2-HA after induction, including zygotes, with axonemal association. Similar levels at 10 and 120 minutes and altered phosphorylation are consistent with continued trafficking but do not directly measure transport flux. K33R retains ciliary localization. Tagged rescue and kinase assays support separate transport and catalytic contributions. No movement track or physiological substrate is measured. Conditional fla10-1 at 32 versus 22 degrees C for one hour reduces IFT and prevents the usual FLS2 increase after ten minutes of NaPPi. The perturbation has broader temperature/IFT effects. FLS2 interacts with IFT70 in the tested IFT-A/B two-hybrid panel. Smaller C-terminal pieces give weaker growth, which is not a binding constant. GST-FLS2 residues 290-1106 and His-IFT70 were coexpressed in BL21 and captured from lysates, not tested as a purified two-component system. Ciliary coimmunoprecipitation provides native association evidence. IFT70 N-terminal 290 residues and TPR1-3 support the interface assignment. Figure 6 F/G caption cross-labels require original-image inspection. IFT70 deletions of TPR1, 2 or 3 also impair binding to IFT52/IFT88 in bacterial-lysate experiments and were not used as a clean native cargo-only perturbation. Three FLS2 C-terminal-deletion transformants 11, 109 and 191 are reported. The deletion retains MBP kinase activity but loses induced ciliary localization, changes kinesin migration and fails to rescue shortening. These comparisons support a C-terminal/transport contribution but do not exclude additional functions of that large deleted region or prove transport is its sole function. Figure 1 specifies n=50 cilia whereas Methods state at least 50 cells. These are measured units, not demonstrated independent biological replicates. Lengths are shown as mean and SD. The named test is unpaired two-tailed t. The numerical XLSX must be read before assigning replication or matching exact series. Blot reproducibility and sampling exclusions are not inferred from a representative panel. The native article identifies DOI, PMID and PMC consistently and states CC BY 4.0. It contains seven figure captions and one unique numerical XLSX plus two peer-review attachments, duplicated in generated supporting-material blocks. No related-article element is present in this capture and is-retracted is no. These fields are not comprehensive notice clearance. Human-neural-disease discussion, generic IFT biology and citations to kinesin mechanisms are context, not directly tested microbial resorption edges. Every original main-PDF page was rendered at 120 dpi and visually inspected. DOI, author list and paper identity agree with native JATS. Page 1 states Creative Commons Attribution and the JATS supplies version 4.0. Main figures are read from their original PDF placement, not regenerated from the numerical workbook. The two peer-review attachments and separate JPEG copies remain unacquired/unread. The original control, mutant and rescue curves support slower induced shortening in fls2. The displayed domain extends from residue 4 to 289 of a 1106-residue protein. FLS2 alignment fragments at 44-52 and 161-167 are EGEIAMREV and YTTYVVT. These short segments do not alone authenticate the complete experimental sequence. The insertion diagram gives a 4992-nt gene and the 3353/3354 genomic region, which must not be silently converted to a protein residue. RT-PCR and tagged-rescue blots do not demonstrate absence of endogenous mutant protein. Zygotic shortening, cell-cycle shortening and division-frequency curves are separate readouts. The MBP thiophosphate assay includes WT negative-control lysate, tagged wild-type FLS2 at 0/180 minutes and K33R at 0/180 minutes. Anti-HA bands document recovery. Residual K33R/background signal is not declared absolute zero. FLS2 phosphatase-sensitive migration, temporal dephosphorylation and reduced MBP activity do not identify a native substrate or prove one phosphorylation site controls shortening. The kinase knockdown combination is labelled fls1-kd/fls2 in the original figure and is not a double knockout. Kinase and kinesin blots are qualitative selected-panel observations. The time axis of panel I is hours, whereas the corresponding supplement supplies minutes. Apparent similarity of CALK and IFT blots cannot establish absence of every interaction. Original CrKinesin13 migration patterns do not identify direct FLS2 catalysis. Original staining includes WT background control and tagged FLS2 with/without NaPPi. Fractionation distinguishes whole cells, cell bodies, cilia, membrane/matrix and axonemes, with FMG1 and alpha-tubulin controls. Tagged FLS2 signal appears in cilia after induction and in zygotes. Fixed images and representative fractions do not measure individual-protein movement, transport flux or absolute molecule number. Panel F actually contains IFT70 segment variants, and panel G contains individual TPR deletions. The caption mistakenly refers to E/F for these two descriptions. Growth of the C-terminal FLS2 constructs is qualitative and is not an affinity measurement. The figure reports FLS2 CT2 at 479-790 and CT3 at 781-1106, retaining their overlap. IFT70 is shown as 647 residues with the 1-290 N-terminal region supporting the two-hybrid interaction. The pull-down and ciliary co-IP support interaction/association in their respective assay contexts. Three DeltaCT expression isolates are labelled 11, 109 and 191 in panel B. Later panels and the shortening curve do not identify which isolate supplied each result and do not constitute three demonstrated independent shortening replicates. DeltaCT retains MBP activity but fails to restore the full-length rescue shortening trajectory and induced ciliary localization. Panel F identifies the fast-shortening comparator as FL. The numerical workbook calls this comparator WT. Preserve the discrepancy. The IFT70 TPR deletions also affect IFT52/IFT88 association, so no clean native IFT70 cargo-only mutant is established. Read every populated cell and stored formula field in the unchanged original OOXML. Sheets Fig1, Fig2, Fig3, Fig4 and Fig7 contain 84, 218, 77, 121 and 75 populated cells respectively, no formulas and no external references. They supply plotted averages/SD and division percentages, not individual measurements, replicate labels or raw blots. No workbook layout was rendered because the required artifact runtime was unavailable. Cell addresses, types, styles and merged ranges are retained in the derivative. No authoring or recalculation occurred. Figure 1A mean lengths are 12.59 to 0.35 micrometers in WT and 13.07 to 3.51 in fls2 at 0 versus 3 hours. They are distinct from Figure 1B trajectory summaries and must not be pooled. In Fig2, the stored division percentages peak at 3.5 hours for WT, 6 hours for fls2 and 3 hours for rescue. The text says around three hours, not an exact common shift. Cell/cilium sample counts and independent experiments remain unresolved by this summary table. Fig3 includes an extra zero pair at F14:G14 without a corresponding time value. No new time point is assigned. Fig4 has a separate left-hand time column offset from the labelled B-column data table. The plotted 0-360 minute series is B4:B16. Its I2 label fls1/fls2 abbreviates the actual knockdown-in-mutant strain, so no double-null genotype is inferred. Fig7 labels its B/C series WT while the figure/caption identify FL rescue. This ambiguity prevents asserting that exact supplement series authenticates a wild-type stock. The complete untruncated listing contains 14 native objects. The selected PDF and XLSX match both listed lengths and MD5 ETags as well as separately recorded SHA-256 digests. The inventory is source metadata, not independent scientific evidence. The main PDF includes all seven figures, so separate image copies were not additionally downloaded. The initial canary was text-only. Its pending-original and pending-table statements are historical: the separately selected original PDF and S1 workbook were subsequently assessed. All19PDF pages/seven figures and575populated cells were read. Workbook rendering and the two peer-review attachments remain outside scope. Original caption/comparator and numerical-table discrepancies remain unresolved. |
| source-2 | source:pmc:PMC7077844:cloud-listing:xml; https://pmc-oa-opendata.s3.amazonaws.com/ | context_only | The complete untruncated listing contains 14 native objects. The selected PDF and XLSX match both listed lengths and MD5 ETags as well as separately recorded SHA-256 digests. The inventory is source metadata, not independent scientific evidence. The main PDF includes all seven figures, so separate image copies were not additionally downloaded. |
| source-3 | doi:10.1371/journal.pgen.1008561; https://pmc-oa-opendata.s3.amazonaws.com/PMC7077844.1/PMC7077844.1.pdf | supports | Every original main-PDF page was rendered at 120 dpi and visually inspected. DOI, author list and paper identity agree with native JATS. Page 1 states Creative Commons Attribution and the JATS supplies version 4.0. Main figures are read from their original PDF placement, not regenerated from the numerical workbook. The two peer-review attachments and separate JPEG copies remain unacquired/unread. The original control, mutant and rescue curves support slower induced shortening in fls2. The displayed domain extends from residue 4 to 289 of a 1106-residue protein. FLS2 alignment fragments at 44-52 and 161-167 are EGEIAMREV and YTTYVVT. These short segments do not alone authenticate the complete experimental sequence. The insertion diagram gives a 4992-nt gene and the 3353/3354 genomic region, which must not be silently converted to a protein residue. RT-PCR and tagged-rescue blots do not demonstrate absence of endogenous mutant protein. Zygotic shortening, cell-cycle shortening and division-frequency curves are separate readouts. The MBP thiophosphate assay includes WT negative-control lysate, tagged wild-type FLS2 at 0/180 minutes and K33R at 0/180 minutes. Anti-HA bands document recovery. Residual K33R/background signal is not declared absolute zero. FLS2 phosphatase-sensitive migration, temporal dephosphorylation and reduced MBP activity do not identify a native substrate or prove one phosphorylation site controls shortening. The kinase knockdown combination is labelled fls1-kd/fls2 in the original figure and is not a double knockout. Kinase and kinesin blots are qualitative selected-panel observations. The time axis of panel I is hours, whereas the corresponding supplement supplies minutes. Apparent similarity of CALK and IFT blots cannot establish absence of every interaction. Original CrKinesin13 migration patterns do not identify direct FLS2 catalysis. Original staining includes WT background control and tagged FLS2 with/without NaPPi. Fractionation distinguishes whole cells, cell bodies, cilia, membrane/matrix and axonemes, with FMG1 and alpha-tubulin controls. Tagged FLS2 signal appears in cilia after induction and in zygotes. Fixed images and representative fractions do not measure individual-protein movement, transport flux or absolute molecule number. Panel F actually contains IFT70 segment variants, and panel G contains individual TPR deletions. The caption mistakenly refers to E/F for these two descriptions. Growth of the C-terminal FLS2 constructs is qualitative and is not an affinity measurement. The figure reports FLS2 CT2 at 479-790 and CT3 at 781-1106, retaining their overlap. IFT70 is shown as 647 residues with the 1-290 N-terminal region supporting the two-hybrid interaction. The pull-down and ciliary co-IP support interaction/association in their respective assay contexts. Three DeltaCT expression isolates are labelled 11, 109 and 191 in panel B. Later panels and the shortening curve do not identify which isolate supplied each result and do not constitute three demonstrated independent shortening replicates. DeltaCT retains MBP activity but fails to restore the full-length rescue shortening trajectory and induced ciliary localization. Panel F identifies the fast-shortening comparator as FL. The numerical workbook calls this comparator WT. Preserve the discrepancy. The IFT70 TPR deletions also affect IFT52/IFT88 association, so no clean native IFT70 cargo-only mutant is established. |
| source-4 | source:pmc:PMC7077844:S1Table:xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC7077844.1/pgen.1008561.s001.xlsx | supports | Read every populated cell and stored formula field in the unchanged original OOXML. Sheets Fig1, Fig2, Fig3, Fig4 and Fig7 contain 84, 218, 77, 121 and 75 populated cells respectively, no formulas and no external references. They supply plotted averages/SD and division percentages, not individual measurements, replicate labels or raw blots. No workbook layout was rendered because the required artifact runtime was unavailable. Cell addresses, types, styles and merged ranges are retained in the derivative. No authoring or recalculation occurred. Figure 1A mean lengths are 12.59 to 0.35 micrometers in WT and 13.07 to 3.51 in fls2 at 0 versus 3 hours. They are distinct from Figure 1B trajectory summaries and must not be pooled. In Fig2, the stored division percentages peak at 3.5 hours for WT, 6 hours for fls2 and 3 hours for rescue. The text says around three hours, not an exact common shift. Cell/cilium sample counts and independent experiments remain unresolved by this summary table. Fig3 includes an extra zero pair at F14:G14 without a corresponding time value. No new time point is assigned. Fig4 has a separate left-hand time column offset from the labelled B-column data table. The plotted 0-360 minute series is B4:B16. Its I2 label fls1/fls2 abbreviates the actual knockdown-in-mutant strain, so no double-null genotype is inferred. Fig7 labels its B/C series WT while the figure/caption identify FL rescue. This ambiguity prevents asserting that exact supplement series authenticates a wild-type stock. |
| source-5 | source:uniprot:chlamydomonas-FLS2-IFT70:json; https://rest.uniprot.org/uniprotkb/search | context_only | A0A2K3DWZ0 is the current 1106-residue reference-proteome entry for CHLRE_03g169500v5 (entry 3, sequence 1), with complete sequence identical to named FLS2 A0A0M4M5H7 (entry 46, sequence 1). Lys33 and both original Figure 1 alignment fragments match. The reference entry is unreviewed and inferred from homology. Experimental function comes from the 2020 genetic, rescue and kinase assays. The complete sequence is not established as the exact experimental 21gr stock sequence. Named A0A0M4M5H7 has no Proteomes or PDB cross-reference in this captured entry and is excluded as the example under the project policy. Its AlphaFold link is not experimental support. A0A2K3DWZ0 has UP000006906 and the verified locus link. Both entries have broad kinase-domain/site annotations and a MAPK family label, while the experimental source describes CDK-like FLS2. Keep the mechanistic FLS2 node label-only. These annotations do not resolve an exact whole-protein family identity. This is a bounded authority assessment, not global absence. A8ITN7 is the unreviewed 647-residue CHLRE_07g342200v5 reference entry, version 105/sequence 1, linked to UP000006906. Native PDB cross-references include 4UZY (chain A, 1-647; 2.48 angstrom X-ray) and associated PMID25349261, also cited by the 2020 paper. The current proteome link qualifies the example independently of new structural reanalysis. The 2014 structural original has not been acquired or independently assessed here. No resorption phenotype is inferred from a PDB link. The authority identifies Tetratricopeptide repeat protein 30 as a family including IFT70A/B and related proteins. This whole-family identity can ground IFT70. The separate IPR064054 C-terminal domain cannot substitute for the whole protein. Suggested polyglutamylation and transport functions in unchecked descriptive metadata are not independent resorption experiments or additional causal edges. Taxon3055 is active species Chlamydomonas reinhardtii and explicitly associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3, names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate mating stocks. A canonical example must be qualified to the experimentally described stock, and protein examples must retain reference-versus-assay provenance. Two previously acquired native objects are reused, but their registration remains pending in the predecessor queue. GO:0042073 denotes intraciliary transport and GO:0061523 denotes cilium disassembly, with exact cilium resorption synonym. They support process-node identities only. Cargo-specific FLS2 transport and experimental shortening contexts must remain explicit. The ontology definition does not establish transport sufficiency, direct molecular targets, universal disassembly direction or an exact whole-trait METPO mapping. |
| source-6 | source:uniprot:chlamydomonas-FLS2-reference-locus:json; https://rest.uniprot.org/uniprotkb/search | context_only | A0A2K3DWZ0 is the current 1106-residue reference-proteome entry for CHLRE_03g169500v5 (entry 3, sequence 1), with complete sequence identical to named FLS2 A0A0M4M5H7 (entry 46, sequence 1). Lys33 and both original Figure 1 alignment fragments match. The reference entry is unreviewed and inferred from homology. Experimental function comes from the 2020 genetic, rescue and kinase assays. The complete sequence is not established as the exact experimental 21gr stock sequence. Named A0A0M4M5H7 has no Proteomes or PDB cross-reference in this captured entry and is excluded as the example under the project policy. Its AlphaFold link is not experimental support. A0A2K3DWZ0 has UP000006906 and the verified locus link. Both entries have broad kinase-domain/site annotations and a MAPK family label, while the experimental source describes CDK-like FLS2. Keep the mechanistic FLS2 node label-only. These annotations do not resolve an exact whole-protein family identity. This is a bounded authority assessment, not global absence. A8ITN7 is the unreviewed 647-residue CHLRE_07g342200v5 reference entry, version 105/sequence 1, linked to UP000006906. Native PDB cross-references include 4UZY (chain A, 1-647; 2.48 angstrom X-ray) and associated PMID25349261, also cited by the 2020 paper. The current proteome link qualifies the example independently of new structural reanalysis. The 2014 structural original has not been acquired or independently assessed here. No resorption phenotype is inferred from a PDB link. The authority identifies Tetratricopeptide repeat protein 30 as a family including IFT70A/B and related proteins. This whole-family identity can ground IFT70. The separate IPR064054 C-terminal domain cannot substitute for the whole protein. Suggested polyglutamylation and transport functions in unchecked descriptive metadata are not independent resorption experiments or additional causal edges. Taxon3055 is active species Chlamydomonas reinhardtii and explicitly associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3, names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate mating stocks. A canonical example must be qualified to the experimentally described stock, and protein examples must retain reference-versus-assay provenance. Two previously acquired native objects are reused, but their registration remains pending in the predecessor queue. GO:0042073 denotes intraciliary transport and GO:0061523 denotes cilium disassembly, with exact cilium resorption synonym. They support process-node identities only. Cargo-specific FLS2 transport and experimental shortening contexts must remain explicit. The ontology definition does not establish transport sufficiency, direct molecular targets, universal disassembly direction or an exact whole-trait METPO mapping. |
| source-7 | source:interpro:IPR039941:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039941/ | context_only | A0A2K3DWZ0 is the current 1106-residue reference-proteome entry for CHLRE_03g169500v5 (entry 3, sequence 1), with complete sequence identical to named FLS2 A0A0M4M5H7 (entry 46, sequence 1). Lys33 and both original Figure 1 alignment fragments match. The reference entry is unreviewed and inferred from homology. Experimental function comes from the 2020 genetic, rescue and kinase assays. The complete sequence is not established as the exact experimental 21gr stock sequence. Named A0A0M4M5H7 has no Proteomes or PDB cross-reference in this captured entry and is excluded as the example under the project policy. Its AlphaFold link is not experimental support. A0A2K3DWZ0 has UP000006906 and the verified locus link. Both entries have broad kinase-domain/site annotations and a MAPK family label, while the experimental source describes CDK-like FLS2. Keep the mechanistic FLS2 node label-only. These annotations do not resolve an exact whole-protein family identity. This is a bounded authority assessment, not global absence. A8ITN7 is the unreviewed 647-residue CHLRE_07g342200v5 reference entry, version 105/sequence 1, linked to UP000006906. Native PDB cross-references include 4UZY (chain A, 1-647; 2.48 angstrom X-ray) and associated PMID25349261, also cited by the 2020 paper. The current proteome link qualifies the example independently of new structural reanalysis. The 2014 structural original has not been acquired or independently assessed here. No resorption phenotype is inferred from a PDB link. The authority identifies Tetratricopeptide repeat protein 30 as a family including IFT70A/B and related proteins. This whole-family identity can ground IFT70. The separate IPR064054 C-terminal domain cannot substitute for the whole protein. Suggested polyglutamylation and transport functions in unchecked descriptive metadata are not independent resorption experiments or additional causal edges. Taxon3055 is active species Chlamydomonas reinhardtii and explicitly associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3, names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate mating stocks. A canonical example must be qualified to the experimentally described stock, and protein examples must retain reference-versus-assay provenance. Two previously acquired native objects are reused, but their registration remains pending in the predecessor queue. GO:0042073 denotes intraciliary transport and GO:0061523 denotes cilium disassembly, with exact cilium resorption synonym. They support process-node identities only. Cargo-specific FLS2 transport and experimental shortening contexts must remain explicit. The ontology definition does not establish transport sufficiency, direct molecular targets, universal disassembly direction or an exact whole-trait METPO mapping. |
| source-8 | doi:10.1083/jcb.100.2.457; https://doi.org/10.1083/jcb.100.2.457 | supports | The exact existing eight-word excerpt is present in the native OCR. The scientific body through Discussion was freshly read. Source-designated21gr cells were mechanically deflagellated, pulse-chase labelled during regeneration and then treated with15mM NaPPi at pH7.5 plus cycloheximide, with HEPES control. Residual short stubs after90minutes prevent a complete-disappearance claim. Alpha-tubulin modification and cell-body transfer are observations, not proof that deacetylation causes shortening or that all material is recycled. Figure1 two determinations and TableI two gels do not establish biological-replicate numbers. The historical six-page/three-figure/TableI visual assessment remains historical. No fresh original pixels were inspected in this refresh. The current1985 EuropePMC XML is metadata/reference material without the scientific body and is excluded from full-text proof. The archived native OCR supplies the exact quotation. The2010 EuropePMC request returnedHTTP500. The historically observed public native archive supplies the verified text. Failures remain preserved. Neither empty catalog lists nor generic get exit1 establish remote absence. Historical review findings are not independent replication, and no human sign-off, raw-data reanalysis or new graph approval is claimed. |
| source-9 | doi:10.1002/cm.20454; https://doi.org/10.1002/cm.20454 | supports | The exact existing twelve-word remnant excerpt was freshly reverified in the scientific abstract. Main Methods, Results, Discussion and Conclusions were read. Live pf6 CC1029 cells were selected for staying in focus and initial flagella longer than4micrometers: nine cells in three independent experiments, one flagellum/cell, with final20minutes used for rate estimation. Wild-type137c mt-minus CC124 electron microscopy is separate. More than300daughter-cell clusters, including earlier data, contribute paired-spot observations. This is not the resorption-rate sample. Remnants, basal release and proposed severase involvement do not establish a universal resorption route. Original PDF, figure pixels, video and supplementary legend remain uninspected in this refresh. The current1985 EuropePMC XML is metadata/reference material without the scientific body and is excluded from full-text proof. The archived native OCR supplies the exact quotation. The2010 EuropePMC request returnedHTTP500. The historically observed public native archive supplies the verified text. Failures remain preserved. Neither empty catalog lists nor generic get exit1 establish remote absence. Historical review findings are not independent replication, and no human sign-off, raw-data reanalysis or new graph approval is claimed. |
| source-10 | doi:10.1073/pnas.0808671106; https://pmc.ncbi.nlm.nih.gov/articles/PMC2660737/ | supports | The retrieved file is the native PMC HTML for Piao et al. 2009, DOI10.1073/pnas.0808671106, PMID19264963 and PMC2660737, not a PDF or challenge response. Its scientific main text was read through all main Methods and supporting-material links. Source acquisition through the legal ladder succeeded via OpenAlex pointing to PMC after Europe PMC returned HTTP500 and the public cloud prefix was empty. Empty prefix contents do not imply that full text is unavailable elsewhere. The paper identifies a 647-residue CrKinesin-13 with a 343-residue central motor domain through MPM2 immunoprecipitation, MALDI-TOF and sequence comparisons. Neckless family identity and phosphatase-sensitive migration are distinct from a direct purified microtubule-depolymerization assay. The main paper does not report such an activity assay. Phosphorylation during regeneration and lack of a requirement for acid-induced detachment must not be converted into a FLS2-to-kinesin substrate edge or a resorption-specific phosphorylation trigger. RNAi92 and RNAi93 were selected for consistent growth and more than90 percent flagellated cells. Clones99 and115 sometimes contained many undivided or aflagellate cells. Baseline lengths differ from wild type. Figure3B regeneration curves explicitly report three independent experiments for WT/RNAi92 and one for RNAi93. This replication statement does not apply to Figure3C shortening. For shortening, at least50 cells contribute one flagellum per time point, with SEM. The source reports 4.2 versus2 micrometers/hour WT versus depleted cells, which still shorten. No matched rescue or biological-replicate number for shortening is established by the inspected main text. CrKinesin-13 is predominantly cell-body/basal-region associated under standard conditions. Faint flagellar signal becomes visible after loading50 cell equivalents. NaPPi and zygotic shortening increase ciliary abundance. Fixed-cell staining and biochemical fractions show association and altered abundance, not single-molecule trajectories, transport flux or direct depolymerization at one axonemal site. CrKinesin-13 immunoprecipitates from shortening flagellar membrane/matrix contain IFT139. Preimmune IgG is the negative control. This supports association with IFT particles, not direct purified CrKinesin13-IFT139 binding. fla10-1 pretreatment at22 versus32 degreesC for one hour followed by20mM NaPPi for five minutes greatly reduces the usual kinesin increase at the restrictive temperature, with a small residual increase. Temperature and broad IFT effects remain. Transport is not absolutely zero and neither IFT70-specific cargo binding nor direct FLS2 regulation was tested here. Fixed1percent glutaraldehyde samples were measured using DIC and ImageJ, calibrated with a micrometer. Acid shock is pH4.5 for30 seconds followed by pH7.2 and is separate from20mM NaPPi shortening. Detailed strains, culture conditions, RNAi construction, antibodies and alignment information are partly delegated to earlier methods and SI. Original figures and SI must be inspected before adding a kinesin graph branch. Suggested CALK phosphorylation and precursor-pool mobilization remain hypotheses, and static short flagella alone do not prove disassembly. The observed main-PDF and SI links returned download-challenge HTML, not PDFs. Both responses were excluded. This native main HTML remains contextual. No kinesin graph branch, direct FLS2 substrate or original-figure/SI inspection is asserted. |
| source-11 | doi:10.1186/1471-2121-4-11; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC194436/fullTextXML | supports | The exact nine-word caption excerpt was freshly checked in the retained native original. Figure7 acid-shock comparisons measure the fraction with flagella longer than7micrometers, not a shortening rate. The source specifies at least70cells/time point and at least three independent cultures, with the same culture supplying matched calcium conditions. Trace calcium remains in HEPES and no chelator is added. B214WT, fa1/fa2/adf1 and separate temperature-sensitive fla strains remain distinct. Selected Figure7 and Methods passages were freshly read. Full-PDF/eight-figure visual reading was historical and is not claimed repeated. The native object is reused but its source-registration receipt remains pending in the predecessor queue. The current1985 EuropePMC XML is metadata/reference material without the scientific body and is excluded from full-text proof. The archived native OCR supplies the exact quotation. The2010 EuropePMC request returnedHTTP500. The historically observed public native archive supplies the verified text. Failures remain preserved. Neither empty catalog lists nor generic get exit1 establish remote absence. Historical review findings are not independent replication, and no human sign-off, raw-data reanalysis or new graph approval is claimed. |
| source-12 | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json | context_only | Taxon3055 is active species Chlamydomonas reinhardtii and explicitly associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3, names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate mating stocks. A canonical example must be qualified to the experimentally described stock, and protein examples must retain reference-versus-assay provenance. Two previously acquired native objects are reused, but their registration remains pending in the predecessor queue. |
| source-13 | source:uniprot:proteomes:UP000006906:json; https://rest.uniprot.org/proteomes/UP000006906.json | context_only | Taxon3055 is active species Chlamydomonas reinhardtii and explicitly associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3, names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate mating stocks. A canonical example must be qualified to the experimentally described stock, and protein examples must retain reference-versus-assay provenance. Two previously acquired native objects are reused, but their registration remains pending in the predecessor queue. |

## Limits And Additional Notes

- The graph is one representative Chlamydomonas route. FLS2 participates as transported cargo and contributes through kinase activity. It is not the transport motor. IFT70 contribution is inferred from complementary association, domain and conditional-IFT assays, not a clean native cargo-only perturbation or isolated-protein sufficiency. The process-to-disassembly edge is explicitly inferred from a large FLS2 C-terminal deletion that could affect additional functions.
- The native FLS2 substrate remains unknown. Earlier CrKinesin13 migration shifts, selected CALK/IFT blots and reciprocal kinase comparisons do not establish direct phosphorylation, complete mediation or absence of all interaction. FLS1 amiRNA in fls2 is about 80 percent depletion, not a double knockout. Stronger shortening defects leave additional functions open. The differing published fls1 kinetic patterns remain unresolved.
- Wild-type genomic FLS2-HA rescues induced shortening and K33R has little measured MBP kinase activity and fails to rescue. Residual signal is not declared zero. Failed RT-PCR does not demonstrate an endogenous protein null, and normal starting lengths do not prove absence of every assembly defect. MBP is an assay substrate. Phos-tag migration and temporal activity changes do not identify a native activating phosphorylation site.
- Fixed localization, fractions and ciliary enrichment are not single-molecule tracks or transport-flux measurements. fla10-1 temperature treatment affects IFT broadly. The pull-down uses coexpressed BL21 lysates rather than a purified two-component system. Two-hybrid growth is not a binding constant. IFT70 TPR1-3 deletion also impairs IFT52/IFT88 association. CT2/CT3 overlap is retained, and a truncated construct is not the complete reference protein.
- All 19 original FLS2 PDF pages and seven figures were viewed, and all 575 populated cells across five original S1 sheets were read as unchanged OOXML. No workbook rendering, recalculation, raw-data reanalysis or peer-review-attachment inspection is claimed. The workbook supplies summaries, not individual observations, culture identifiers or raw blots. Figure 1 n=50 cilia differs from Methods at least 50 cells. Independent-culture counts are unresolved. Figure 6 caption panel cross-labels, Figure 7 FL-versus-WT labels, three expression isolates without later isolate-specific assignments, an untimed zero pair and offset time columns remain explicit.
- A0A2K3DWZ0 is the qualified 1106-residue FLS2 locus reference, entry 3/sequence 1, with complete sequence identical to named A0A0M4M5H7. The latter lacks the required proteome/PDB link and is excluded as the example. A8ITN7 is the 647-residue IFT70 reference, entry 105/sequence 1. Both link verified UP000006906, CC-503, assembly GCA_000002595.3. Neither is an authenticated sequence for every 21gr/CC-1690 stock or construct. The canonical phenotype comes separately from the source wild-type 21gr NaPPi experiment. FLS2 remains label-only. IPR039941 is a whole IFT70-related family identity, while its unchecked functional description is not causal proof.
- The three existing definition/scope excerpts were freshly reverified in native OCR/JATS. Historical original-PDF/image checks were not repeated. The 1985 current EuropePMC representation lacks the scientific body, whereas the archived native OCR contains it. The 2010 direct XML request failed and the native archive succeeded. Short stubs, remnants, differing strain preparations and distinct measurement denominators prevent universal complete-disappearance, severing-site or recycling claims.
- The 2009 Piao main article was recovered through the maintained legal access ladder as native PMC HTML after a direct XML failure and empty cloud prefix. Its RNAi cells retain shortening, begin with different baseline lengths and lack a demonstrated rescue in the inspected main text. Replication stated for regeneration must not be transferred to shortening. Selected localization and IFT association are not purified depolymerization or direct FLS2 substrate evidence. Main-PDF and SI attempts returned download-challenge HTML and were excluded. This source remains context without an added kinesin branch.
- Thirteen selected native captures comprise ten new objects and three reuses. Exact native proofs cover all ten excerpt occurrences. Both full live abstract-check commands actually failed, first on the 1985 DOI with HTTP 503 and then on the 2010 DOI with a timeout. Across successful lookups in those separate attempts, all four cited references were reached at least once: two excerpts matched abstracts and eight did not. NOT_IN_ABSTRACT remains inconclusive for full-text quotations. The separate cross-attempt assessment does not convert either failed command into a pass or claim one successful full run. Required native-source, schema, graph, history, product and QC checks are not waived.
- Each entry gives the library status at the time of inspection. Reused objects retain original acquisition provenance and receive resorption-specific interpretation. Source reading, bodyless metadata, failed retrievals, inferred mechanisms and unknown identities are distinguished. A private original-link guard and a private locator-format guard failed before their dependent writes. Corrected versioned helpers preserve the failed attempts. No paid provider, independent agent, human scientific sign-off or exhaustive notice clearance is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T074459Z-eukaryotic-flagellar-resorption-fls2
kind: record
repository: culturebotai/TraitMech
title: FLS2 transport and kinase activity in Chlamydomonas flagellar resorption
started_at: '2026-12-15T19:27:58Z'
finished_at: '2026-12-16T07:44:59Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author conducted this assessment. Independent and human
    review remain outstanding.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The evidence links FLS2 delivery and kinase activity to shortening of pre-existing
  flagella. The native substrate and the extent to which IFT70 acts through FLS2 remain
  unresolved.
source:
  git_revision: 74f9ab461ac6b3595b0c9e097c012814e52bdbf7
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
    sha256: 14d6e91868383324281b0e2fdbdf5de243777a4a59a0e4097b8fc4c0e6c64ab9
    role: context
  - path: app/dashboard/priority.json
    sha256: ed8aaef6a744a567611c1ec8dbf8d603217e777c936d0d6a40eeb06b75e52419
    role: context
  - path: app/discussions/data.js
    sha256: 87a13387e1124c99878170ffd1874a232bf472bbe0b86e8fd3dd6abf94b220fe
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_autotomy.yaml
    sha256: 96dcc00dc0970cafe5a106167cfbb136d144469d5d0602265af9d6cb06d421f5
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
    sha256: e16e6a6d660b7d51ab966d9f4e76039d6dbf44e04715f240296e380142bd0158
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_resorption.yaml
    sha256: 65957644e830b10ed89319357145f7d113920bd2a61d642bc3e8f27927c6b8b2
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
  - path: history/records/eukaryotic_flagellar_autotomy/2026-10-15T080109Z-codex-566021.yaml
    sha256: 0424adcc0f610f47cad9a38d4c5fab405aff579128cdefcaaade57251c547fa5
    role: context
  - path: history/records/eukaryotic_flagellar_resorption/2026-10-15T160819Z-codex-d37ea9.yaml
    sha256: e2a6148a09bf6d1d58faca085cbc57460d7e2cd19c8ff8dcb30699b6441f0015
    role: context
  - path: history/records/eukaryotic_flagellar_resorption/2026-10-15T170635Z-codex-b0d688.yaml
    sha256: 43af184133cc8068e86cd4c1eb48260645c935af518609ef5738f6db4c909ce8
    role: context
  - path: history/records/eukaryotic_flagellar_resorption/2026-12-16T064342Z-codex-f23ac8.yaml
    sha256: bd14997b4bfd523a9a2d7e51814d7e3c55d3e43a989facbbd09377d013bf492f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 675a9ec9411f488ba7ed232139b740e3aeeeb7f69c9cad09b37b82ea9b726032
    role: context
  - path: pages/category/physiology.html
    sha256: f894ea1c58aba3fbd60c2615d972b4d8ea51cb7d3ed288edd610b07fbea424f9
    role: context
  - path: pages/data/traits.json
    sha256: 7194962f6830c31c320825eb9674d504cf734455434eba7f1b94ebfde94f49f3
    role: context
  - path: pages/traits/physiology/eukaryotic_flagellar_resorption.html
    sha256: 7306d3e4fdc2c7c6b0b6046222e6e9f074dbb3751154e19b53be7b929804912c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8f13011be953da94c4d70f3d0c48f1503eb6653fdf53ac3ddf4101659ad27ace
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 365cf012e57b9823056af24bf1f2f81c4d28c30b2cd1be2ae71ce3accc68cfbf
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0c7b1ec2509907c8dd1e31f84f92861907c1609f98b8f838d671564af856cd9a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d2e53a87f93639eca2ab4f55ae79381641d1cc3c8ba3032aa47a25b7abc51c74
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f3b80892318c1f3ffee6fcdbebadfaca9110edfd2ee8141da18725be961becfc
    role: context
  - path: research/eukaryotic_flagellar_resorption-causal-research-2026-12-15.md
    sha256: 72acf66834326c6fc194574ebaaf3017076efe540fa5861578ba7e51bd1d3762
    role: context
  - path: research/eukaryotic_flagellar_resorption-causal-sources-2026-12-15.json
    sha256: 297fbf4e099f631e16f9ea93350a6bdf61347bf26d3859753604e58a339af522
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_autotomy-source-verification.json
    sha256: fa3ac61aee0bf9afcb56ea34ed685eb0f5d79b5e90ddec82c36a9dc8b4cb22a5
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_resorption-source-verification.json
    sha256: 546ed21f2c6b3abed59883db4a357a64e31641d97c319cca08c11cf1fa1995bd
    role: context
  - path: reviews/structured/20261015T081900Z-flagellar-autotomy-receipt/review.yaml
    sha256: f769ea9e2620484a2015ff69723c768e13e9c3983d8ab0c15860fe0af40656c4
    role: context
  - path: reviews/structured/20261015T090714Z-eukaryotic-flagellar-autotomy/review.yaml
    sha256: 3f62397b82f204d0137b1d34083d4a3cb2982158471546336dccbee8e8d7c8bc
    role: context
  - path: reviews/structured/20261015T170517Z-eukaryotic-resorption-replication-finding/review.yaml
    sha256: 65a4177bcaf10417d1f503ff032233fcfb16a0f746d05593adf90bb21e231ccd
    role: context
  - path: reviews/structured/20261015T173248Z-eukaryotic-flagellar-resorption/review.yaml
    sha256: 1c19432e55a8e9cd72618a6e4d852642b5e72c443ad86a685f118ecbf2ff0f03
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_eukaryotic_flagellar_resorption_trait.py
    sha256: e38fe2b7d91dd7a4d7e2e190b51cb3317094a8c69b2534ed098fb8417b2ae4ba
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
- target_id: traitmech:000733
  path: data/traits/physiology/eukaryotic_flagellar_resorption.yaml
  label: eukaryotic flagellar resorption
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes and five edges, two qualified protein references,
    one laboratory phenotype example, all three root excerpts, discussions, history
    and affected products.
  selection: The assessment covers the entire record and every node and edge.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000733
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Root-source visual inspections remain historical. Piao main-PDF and SI
      attempts returned challenge HTML. Only native main text and captions were assessed.
      No FLS2 workbook rendering, raw-observation reanalysis or peer-review-attachment
      inspection is claimed.
  - target: Unestablished mechanistic scope
    reason: No native FLS2 substrate, direct CrKinesin13 phosphorylation, clean cargo-specific
      IFT70 necessity, exclusive transport mediation, universal stimulus or complete
      resorption is asserted.
  - target: Independent review and exhaustive surveillance
    reason: Author self-review. Failed CBORG probes supplied no scientific evidence.
      No human sign-off, independent agent assessment or exhaustive correction/retraction
      clearance is claimed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000733
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000733
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The committed files for this record and the shared product checks match
    the reviewed revision.
  target_ids:
  - traitmech:000733
  command: uv run --offline python .temp/causal-20261210/inspect_paired_final_v1.py
    flagella v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entries and rendered graphs match the two records. Other protein
    uses, mapping ownership and ontology versions are preserved.
  target_ids:
  - traitmech:000733
  command: uv run --offline python .temp/causal-20261210/verify_paired_products_v2.py
    flagella v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Verified the hashes of 13 original files and 10 excerpt occurrences for
    this record. The source manifest distinguishes verified receipts from queued items.
  target_ids:
  - traitmech:000733
  command: uv run --offline python .temp/causal-20261210/verify_flagellar_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: The paired check covered both drafts and the corpus. Schema, predicate,
    graph, quotation, grounding and discussion checks passed.
  target_ids:
  - traitmech:000733
  command: uv run --offline python .temp/causal-20261210/check_paired_mechanisms_v2.py
    flagella check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The accession audit passed for the qualified FLS2 and IFT70 references.
  target_ids:
  - traitmech:000733
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/eukresorp-canary --out .temp/causal-20261210/eukresorp-canary-uniprot.tsv
    --accession A0A2K3DWZ0,A8ITN7
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Optional live abstract comparison
  status: failed
  required: false
  summary: The 1985 DOI returned HTTP 503. This actual failed command is retained.
    Native exact-source verification remains independent.
  target_ids:
  - traitmech:000733
  command: just verify-snippets --record .temp/causal-20261210/eukresorp-record-draft.yaml
    --out .temp/causal-20261210/eukresorp-live-snippets.tsv --delay 3
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-snippets-v2
  name: Optional live abstract comparison-v2
  status: failed
  required: false
  summary: The 2010 DOI lookup timed out. This actual failed command is retained.
    Native exact-source verification remains independent.
  target_ids:
  - traitmech:000733
  command: just verify-snippets --record .temp/causal-20261210/eukresorp-record-draft.yaml
    --out .temp/causal-20261210/eukresorp-live-snippets-v2.tsv --delay 6
  exit_code: 2
  expected_exit_code: 0
- check_id: live-reference-coverage-assessment
  name: Cross-attempt successful reference coverage
  status: passed
  required: false
  summary: Across the two incomplete runs, successful responses covered all four references
    and ten excerpt occurrences. Two passages matched an abstract. Eight were outside
    the returned abstract text. Each original command failed.
  target_ids:
  - traitmech:000733
  command: uv run --offline python .temp/causal-20261210/assess_eukresorp_live_checks_v2.py
    assess --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1008561
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7077844/fullTextXML
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: 'Chlamydomonas reinhardtii 21gr mt+ CC-1690 is the source background for
    fls2 and fls1; 6145c mt- CC-1691 supplies the mating cross. The AphVIII insertion
    interrupts the final exon of Cre03.g169500, whose reported protein is 1106 residues.
    RT-PCR with CBLP control did not detect FLS2 transcript, but endogenous antibodies
    failed. Protein-null status is not directly measured. An endogenous-promoter genomic
    FLS2-3xHA construct rescues slow shortening after 20 mM NaPPi. Similar steady-state
    lengths do not establish absence of every assembly defect. Zygote shortening and
    synchronized light/dark cell-cycle shortening are separate from NaPPi induction.
    Mutant and rescued comparisons support physiological-context involvement. A roughly
    three-hour shift of the cell-division peak does not establish that resorption
    alone mediates every cell-cycle effect. Gametes were induced for 20 hours in nitrogen-free
    medium. The mating-type progeny and 21gr parental stocks are not identified as
    CC-503 reference material. FLS2-HA immunoprecipitates phosphorylate myelin basic
    protein using ATP-gamma-S, while K33R has little activity and fails to rescue
    shortening. This is a measured activity perturbation, not merely a predicted kinase-dead
    annotation. Phosphatase-sensitive Phos-tag migration and reduced MBP activity
    after 180 minutes support changing phosphorylation and activity. Temporal correlation
    does not alone establish the specific activating site or causal effect of dephosphorylation.
    MBP is an assay substrate. Native targets are not established. Ciliary CrKinesin13
    migrates more slowly earlier in fls2 and K33R than in the control. The phospho
    interpretation relies on previous work, and the direct targets of FLS1 and FLS2
    remain unidentified. Do not add direct FLS2 phosphorylation of kinesin-13 or assume
    that its altered phosphorylation fully mediates shortening. CALK, IFT121/IFT46,
    and reciprocal FLS1/FLS2 observations concern selected blots, not universal absence
    of regulatory interaction. The FLS1 amiRNA combination has about 80 percent depletion,
    not a double null. Its stronger shortening defect despite similar kinesin migration
    keeps other pathways open. The paper explicitly reports a constant slow fls1 shortening
    rate differing from earlier biphasic behavior, with cause unknown. Fixed-cell
    staining and isolated fractions show increased ciliary FLS2-HA after induction,
    including zygotes, with axonemal association. Similar levels at 10 and 120 minutes
    and altered phosphorylation are consistent with continued trafficking but do not
    directly measure transport flux. K33R retains ciliary localization. Tagged rescue
    and kinase assays support separate transport and catalytic contributions. No movement
    track or physiological substrate is measured. Conditional fla10-1 at 32 versus
    22 degrees C for one hour reduces IFT and prevents the usual FLS2 increase after
    ten minutes of NaPPi. The perturbation has broader temperature/IFT effects. FLS2
    interacts with IFT70 in the tested IFT-A/B two-hybrid panel. Smaller C-terminal
    pieces give weaker growth, which is not a binding constant. GST-FLS2 residues
    290-1106 and His-IFT70 were coexpressed in BL21 and captured from lysates, not
    tested as a purified two-component system. Ciliary coimmunoprecipitation provides
    native association evidence. IFT70 N-terminal 290 residues and TPR1-3 support
    the interface assignment. Figure 6 F/G caption cross-labels require original-image
    inspection. IFT70 deletions of TPR1, 2 or 3 also impair binding to IFT52/IFT88
    in bacterial-lysate experiments and were not used as a clean native cargo-only
    perturbation. Three FLS2 C-terminal-deletion transformants 11, 109 and 191 are
    reported. The deletion retains MBP kinase activity but loses induced ciliary localization,
    changes kinesin migration and fails to rescue shortening. These comparisons support
    a C-terminal/transport contribution but do not exclude additional functions of
    that large deleted region or prove transport is its sole function. Figure 1 specifies
    n=50 cilia whereas Methods state at least 50 cells. These are measured units,
    not demonstrated independent biological replicates. Lengths are shown as mean
    and SD. The named test is unpaired two-tailed t. The numerical XLSX must be read
    before assigning replication or matching exact series. Blot reproducibility and
    sampling exclusions are not inferred from a representative panel. The native article
    identifies DOI, PMID and PMC consistently and states CC BY 4.0. It contains seven
    figure captions and one unique numerical XLSX plus two peer-review attachments,
    duplicated in generated supporting-material blocks. No related-article element
    is present in this capture and is-retracted is no. These fields are not comprehensive
    notice clearance. Human-neural-disease discussion, generic IFT biology and citations
    to kinesin mechanisms are context, not directly tested microbial resorption edges.
    Every original main-PDF page was rendered at 120 dpi and visually inspected. DOI,
    author list and paper identity agree with native JATS. Page 1 states Creative
    Commons Attribution and the JATS supplies version 4.0. Main figures are read from
    their original PDF placement, not regenerated from the numerical workbook. The
    two peer-review attachments and separate JPEG copies remain unacquired/unread.
    The original control, mutant and rescue curves support slower induced shortening
    in fls2. The displayed domain extends from residue 4 to 289 of a 1106-residue
    protein. FLS2 alignment fragments at 44-52 and 161-167 are EGEIAMREV and YTTYVVT.
    These short segments do not alone authenticate the complete experimental sequence.
    The insertion diagram gives a 4992-nt gene and the 3353/3354 genomic region, which
    must not be silently converted to a protein residue. RT-PCR and tagged-rescue
    blots do not demonstrate absence of endogenous mutant protein. Zygotic shortening,
    cell-cycle shortening and division-frequency curves are separate readouts. The
    MBP thiophosphate assay includes WT negative-control lysate, tagged wild-type
    FLS2 at 0/180 minutes and K33R at 0/180 minutes. Anti-HA bands document recovery.
    Residual K33R/background signal is not declared absolute zero. FLS2 phosphatase-sensitive
    migration, temporal dephosphorylation and reduced MBP activity do not identify
    a native substrate or prove one phosphorylation site controls shortening. The
    kinase knockdown combination is labelled fls1-kd/fls2 in the original figure and
    is not a double knockout. Kinase and kinesin blots are qualitative selected-panel
    observations. The time axis of panel I is hours, whereas the corresponding supplement
    supplies minutes. Apparent similarity of CALK and IFT blots cannot establish absence
    of every interaction. Original CrKinesin13 migration patterns do not identify
    direct FLS2 catalysis. Original staining includes WT background control and tagged
    FLS2 with/without NaPPi. Fractionation distinguishes whole cells, cell bodies,
    cilia, membrane/matrix and axonemes, with FMG1 and alpha-tubulin controls. Tagged
    FLS2 signal appears in cilia after induction and in zygotes. Fixed images and
    representative fractions do not measure individual-protein movement, transport
    flux or absolute molecule number. Panel F actually contains IFT70 segment variants,
    and panel G contains individual TPR deletions. The caption mistakenly refers to
    E/F for these two descriptions. Growth of the C-terminal FLS2 constructs is qualitative
    and is not an affinity measurement. The figure reports FLS2 CT2 at 479-790 and
    CT3 at 781-1106, retaining their overlap. IFT70 is shown as 647 residues with
    the 1-290 N-terminal region supporting the two-hybrid interaction. The pull-down
    and ciliary co-IP support interaction/association in their respective assay contexts.
    Three DeltaCT expression isolates are labelled 11, 109 and 191 in panel B. Later
    panels and the shortening curve do not identify which isolate supplied each result
    and do not constitute three demonstrated independent shortening replicates. DeltaCT
    retains MBP activity but fails to restore the full-length rescue shortening trajectory
    and induced ciliary localization. Panel F identifies the fast-shortening comparator
    as FL. The numerical workbook calls this comparator WT. Preserve the discrepancy.
    The IFT70 TPR deletions also affect IFT52/IFT88 association, so no clean native
    IFT70 cargo-only mutant is established. Read every populated cell and stored formula
    field in the unchanged original OOXML. Sheets Fig1, Fig2, Fig3, Fig4 and Fig7
    contain 84, 218, 77, 121 and 75 populated cells respectively, no formulas and
    no external references. They supply plotted averages/SD and division percentages,
    not individual measurements, replicate labels or raw blots. No workbook layout
    was rendered because the required artifact runtime was unavailable. Cell addresses,
    types, styles and merged ranges are retained in the derivative. No authoring or
    recalculation occurred. Figure 1A mean lengths are 12.59 to 0.35 micrometers in
    WT and 13.07 to 3.51 in fls2 at 0 versus 3 hours. They are distinct from Figure
    1B trajectory summaries and must not be pooled. In Fig2, the stored division percentages
    peak at 3.5 hours for WT, 6 hours for fls2 and 3 hours for rescue. The text says
    around three hours, not an exact common shift. Cell/cilium sample counts and independent
    experiments remain unresolved by this summary table. Fig3 includes an extra zero
    pair at F14:G14 without a corresponding time value. No new time point is assigned.
    Fig4 has a separate left-hand time column offset from the labelled B-column data
    table. The plotted 0-360 minute series is B4:B16. Its I2 label fls1/fls2 abbreviates
    the actual knockdown-in-mutant strain, so no double-null genotype is inferred.
    Fig7 labels its B/C series WT while the figure/caption identify FL rescue. This
    ambiguity prevents asserting that exact supplement series authenticates a wild-type
    stock. The complete untruncated listing contains 14 native objects. The selected
    PDF and XLSX match both listed lengths and MD5 ETags as well as separately recorded
    SHA-256 digests. The inventory is source metadata, not independent scientific
    evidence. The main PDF includes all seven figures, so separate image copies were
    not additionally downloaded. The initial canary was text-only. Its pending-original
    and pending-table statements are historical: the separately selected original
    PDF and S1 workbook were subsequently assessed. All19PDF pages/seven figures and575populated
    cells were read. Workbook rendering and the two peer-review attachments remain
    outside scope. Original caption/comparator and numerical-table discrepancies remain
    unresolved.'
  snapshot_sha256: ee54770c81ee01f41682ae54d628befb5f2e74d73941d3794af56c086571788b
- evidence_id: source-2
  kind: database
  reference: source:pmc:PMC7077844:cloud-listing:xml
  locator: https://pmc-oa-opendata.s3.amazonaws.com/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: The complete untruncated listing contains 14 native objects. The selected
    PDF and XLSX match both listed lengths and MD5 ETags as well as separately recorded
    SHA-256 digests. The inventory is source metadata, not independent scientific
    evidence. The main PDF includes all seven figures, so separate image copies were
    not additionally downloaded.
  snapshot_sha256: 3471e5ee20e83d67da0d59034201cbd4d2817072a479f85418b48bd4487a2559
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1008561
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7077844.1/PMC7077844.1.pdf
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: Every original main-PDF page was rendered at 120 dpi and visually inspected.
    DOI, author list and paper identity agree with native JATS. Page 1 states Creative
    Commons Attribution and the JATS supplies version 4.0. Main figures are read from
    their original PDF placement, not regenerated from the numerical workbook. The
    two peer-review attachments and separate JPEG copies remain unacquired/unread.
    The original control, mutant and rescue curves support slower induced shortening
    in fls2. The displayed domain extends from residue 4 to 289 of a 1106-residue
    protein. FLS2 alignment fragments at 44-52 and 161-167 are EGEIAMREV and YTTYVVT.
    These short segments do not alone authenticate the complete experimental sequence.
    The insertion diagram gives a 4992-nt gene and the 3353/3354 genomic region, which
    must not be silently converted to a protein residue. RT-PCR and tagged-rescue
    blots do not demonstrate absence of endogenous mutant protein. Zygotic shortening,
    cell-cycle shortening and division-frequency curves are separate readouts. The
    MBP thiophosphate assay includes WT negative-control lysate, tagged wild-type
    FLS2 at 0/180 minutes and K33R at 0/180 minutes. Anti-HA bands document recovery.
    Residual K33R/background signal is not declared absolute zero. FLS2 phosphatase-sensitive
    migration, temporal dephosphorylation and reduced MBP activity do not identify
    a native substrate or prove one phosphorylation site controls shortening. The
    kinase knockdown combination is labelled fls1-kd/fls2 in the original figure and
    is not a double knockout. Kinase and kinesin blots are qualitative selected-panel
    observations. The time axis of panel I is hours, whereas the corresponding supplement
    supplies minutes. Apparent similarity of CALK and IFT blots cannot establish absence
    of every interaction. Original CrKinesin13 migration patterns do not identify
    direct FLS2 catalysis. Original staining includes WT background control and tagged
    FLS2 with/without NaPPi. Fractionation distinguishes whole cells, cell bodies,
    cilia, membrane/matrix and axonemes, with FMG1 and alpha-tubulin controls. Tagged
    FLS2 signal appears in cilia after induction and in zygotes. Fixed images and
    representative fractions do not measure individual-protein movement, transport
    flux or absolute molecule number. Panel F actually contains IFT70 segment variants,
    and panel G contains individual TPR deletions. The caption mistakenly refers to
    E/F for these two descriptions. Growth of the C-terminal FLS2 constructs is qualitative
    and is not an affinity measurement. The figure reports FLS2 CT2 at 479-790 and
    CT3 at 781-1106, retaining their overlap. IFT70 is shown as 647 residues with
    the 1-290 N-terminal region supporting the two-hybrid interaction. The pull-down
    and ciliary co-IP support interaction/association in their respective assay contexts.
    Three DeltaCT expression isolates are labelled 11, 109 and 191 in panel B. Later
    panels and the shortening curve do not identify which isolate supplied each result
    and do not constitute three demonstrated independent shortening replicates. DeltaCT
    retains MBP activity but fails to restore the full-length rescue shortening trajectory
    and induced ciliary localization. Panel F identifies the fast-shortening comparator
    as FL. The numerical workbook calls this comparator WT. Preserve the discrepancy.
    The IFT70 TPR deletions also affect IFT52/IFT88 association, so no clean native
    IFT70 cargo-only mutant is established.
  snapshot_sha256: dfaee206f2fb890fa708691f2577ef79a3acbce5dd8a52f25c2814e594c4a8b9
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC7077844:S1Table:xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7077844.1/pgen.1008561.s001.xlsx
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: Read every populated cell and stored formula field in the unchanged original
    OOXML. Sheets Fig1, Fig2, Fig3, Fig4 and Fig7 contain 84, 218, 77, 121 and 75
    populated cells respectively, no formulas and no external references. They supply
    plotted averages/SD and division percentages, not individual measurements, replicate
    labels or raw blots. No workbook layout was rendered because the required artifact
    runtime was unavailable. Cell addresses, types, styles and merged ranges are retained
    in the derivative. No authoring or recalculation occurred. Figure 1A mean lengths
    are 12.59 to 0.35 micrometers in WT and 13.07 to 3.51 in fls2 at 0 versus 3 hours.
    They are distinct from Figure 1B trajectory summaries and must not be pooled.
    In Fig2, the stored division percentages peak at 3.5 hours for WT, 6 hours for
    fls2 and 3 hours for rescue. The text says around three hours, not an exact common
    shift. Cell/cilium sample counts and independent experiments remain unresolved
    by this summary table. Fig3 includes an extra zero pair at F14:G14 without a corresponding
    time value. No new time point is assigned. Fig4 has a separate left-hand time
    column offset from the labelled B-column data table. The plotted 0-360 minute
    series is B4:B16. Its I2 label fls1/fls2 abbreviates the actual knockdown-in-mutant
    strain, so no double-null genotype is inferred. Fig7 labels its B/C series WT
    while the figure/caption identify FL rescue. This ambiguity prevents asserting
    that exact supplement series authenticates a wild-type stock.
  snapshot_sha256: 175a08ffd2e1911107dc1e04902dd64d52a969836f1452bf596ef4490da57e9f
- evidence_id: source-5
  kind: database
  reference: source:uniprot:chlamydomonas-FLS2-IFT70:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: A0A2K3DWZ0 is the current 1106-residue reference-proteome entry for CHLRE_03g169500v5
    (entry 3, sequence 1), with complete sequence identical to named FLS2 A0A0M4M5H7
    (entry 46, sequence 1). Lys33 and both original Figure 1 alignment fragments match.
    The reference entry is unreviewed and inferred from homology. Experimental function
    comes from the 2020 genetic, rescue and kinase assays. The complete sequence is
    not established as the exact experimental 21gr stock sequence. Named A0A0M4M5H7
    has no Proteomes or PDB cross-reference in this captured entry and is excluded
    as the example under the project policy. Its AlphaFold link is not experimental
    support. A0A2K3DWZ0 has UP000006906 and the verified locus link. Both entries
    have broad kinase-domain/site annotations and a MAPK family label, while the experimental
    source describes CDK-like FLS2. Keep the mechanistic FLS2 node label-only. These
    annotations do not resolve an exact whole-protein family identity. This is a bounded
    authority assessment, not global absence. A8ITN7 is the unreviewed 647-residue
    CHLRE_07g342200v5 reference entry, version 105/sequence 1, linked to UP000006906.
    Native PDB cross-references include 4UZY (chain A, 1-647; 2.48 angstrom X-ray)
    and associated PMID25349261, also cited by the 2020 paper. The current proteome
    link qualifies the example independently of new structural reanalysis. The 2014
    structural original has not been acquired or independently assessed here. No resorption
    phenotype is inferred from a PDB link. The authority identifies Tetratricopeptide
    repeat protein 30 as a family including IFT70A/B and related proteins. This whole-family
    identity can ground IFT70. The separate IPR064054 C-terminal domain cannot substitute
    for the whole protein. Suggested polyglutamylation and transport functions in
    unchecked descriptive metadata are not independent resorption experiments or additional
    causal edges. Taxon3055 is active species Chlamydomonas reinhardtii and explicitly
    associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3,
    names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate
    mating stocks. A canonical example must be qualified to the experimentally described
    stock, and protein examples must retain reference-versus-assay provenance. Two
    previously acquired native objects are reused, but their registration remains
    pending in the predecessor queue. GO:0042073 denotes intraciliary transport and
    GO:0061523 denotes cilium disassembly, with exact cilium resorption synonym. They
    support process-node identities only. Cargo-specific FLS2 transport and experimental
    shortening contexts must remain explicit. The ontology definition does not establish
    transport sufficiency, direct molecular targets, universal disassembly direction
    or an exact whole-trait METPO mapping.
  snapshot_sha256: a71eb0296489df9777e122e99b84006ab70646ff468204c1bc8dd8a2bab44e81
- evidence_id: source-6
  kind: database
  reference: source:uniprot:chlamydomonas-FLS2-reference-locus:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: A0A2K3DWZ0 is the current 1106-residue reference-proteome entry for CHLRE_03g169500v5
    (entry 3, sequence 1), with complete sequence identical to named FLS2 A0A0M4M5H7
    (entry 46, sequence 1). Lys33 and both original Figure 1 alignment fragments match.
    The reference entry is unreviewed and inferred from homology. Experimental function
    comes from the 2020 genetic, rescue and kinase assays. The complete sequence is
    not established as the exact experimental 21gr stock sequence. Named A0A0M4M5H7
    has no Proteomes or PDB cross-reference in this captured entry and is excluded
    as the example under the project policy. Its AlphaFold link is not experimental
    support. A0A2K3DWZ0 has UP000006906 and the verified locus link. Both entries
    have broad kinase-domain/site annotations and a MAPK family label, while the experimental
    source describes CDK-like FLS2. Keep the mechanistic FLS2 node label-only. These
    annotations do not resolve an exact whole-protein family identity. This is a bounded
    authority assessment, not global absence. A8ITN7 is the unreviewed 647-residue
    CHLRE_07g342200v5 reference entry, version 105/sequence 1, linked to UP000006906.
    Native PDB cross-references include 4UZY (chain A, 1-647; 2.48 angstrom X-ray)
    and associated PMID25349261, also cited by the 2020 paper. The current proteome
    link qualifies the example independently of new structural reanalysis. The 2014
    structural original has not been acquired or independently assessed here. No resorption
    phenotype is inferred from a PDB link. The authority identifies Tetratricopeptide
    repeat protein 30 as a family including IFT70A/B and related proteins. This whole-family
    identity can ground IFT70. The separate IPR064054 C-terminal domain cannot substitute
    for the whole protein. Suggested polyglutamylation and transport functions in
    unchecked descriptive metadata are not independent resorption experiments or additional
    causal edges. Taxon3055 is active species Chlamydomonas reinhardtii and explicitly
    associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3,
    names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate
    mating stocks. A canonical example must be qualified to the experimentally described
    stock, and protein examples must retain reference-versus-assay provenance. Two
    previously acquired native objects are reused, but their registration remains
    pending in the predecessor queue. GO:0042073 denotes intraciliary transport and
    GO:0061523 denotes cilium disassembly, with exact cilium resorption synonym. They
    support process-node identities only. Cargo-specific FLS2 transport and experimental
    shortening contexts must remain explicit. The ontology definition does not establish
    transport sufficiency, direct molecular targets, universal disassembly direction
    or an exact whole-trait METPO mapping.
  snapshot_sha256: d32395965f47ad94ec0cdf65d7b402fb1482bfb563b7b60a58a224ce9f5c9d73
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR039941:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039941/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: A0A2K3DWZ0 is the current 1106-residue reference-proteome entry for CHLRE_03g169500v5
    (entry 3, sequence 1), with complete sequence identical to named FLS2 A0A0M4M5H7
    (entry 46, sequence 1). Lys33 and both original Figure 1 alignment fragments match.
    The reference entry is unreviewed and inferred from homology. Experimental function
    comes from the 2020 genetic, rescue and kinase assays. The complete sequence is
    not established as the exact experimental 21gr stock sequence. Named A0A0M4M5H7
    has no Proteomes or PDB cross-reference in this captured entry and is excluded
    as the example under the project policy. Its AlphaFold link is not experimental
    support. A0A2K3DWZ0 has UP000006906 and the verified locus link. Both entries
    have broad kinase-domain/site annotations and a MAPK family label, while the experimental
    source describes CDK-like FLS2. Keep the mechanistic FLS2 node label-only. These
    annotations do not resolve an exact whole-protein family identity. This is a bounded
    authority assessment, not global absence. A8ITN7 is the unreviewed 647-residue
    CHLRE_07g342200v5 reference entry, version 105/sequence 1, linked to UP000006906.
    Native PDB cross-references include 4UZY (chain A, 1-647; 2.48 angstrom X-ray)
    and associated PMID25349261, also cited by the 2020 paper. The current proteome
    link qualifies the example independently of new structural reanalysis. The 2014
    structural original has not been acquired or independently assessed here. No resorption
    phenotype is inferred from a PDB link. The authority identifies Tetratricopeptide
    repeat protein 30 as a family including IFT70A/B and related proteins. This whole-family
    identity can ground IFT70. The separate IPR064054 C-terminal domain cannot substitute
    for the whole protein. Suggested polyglutamylation and transport functions in
    unchecked descriptive metadata are not independent resorption experiments or additional
    causal edges. Taxon3055 is active species Chlamydomonas reinhardtii and explicitly
    associates 21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3,
    names CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate
    mating stocks. A canonical example must be qualified to the experimentally described
    stock, and protein examples must retain reference-versus-assay provenance. Two
    previously acquired native objects are reused, but their registration remains
    pending in the predecessor queue. GO:0042073 denotes intraciliary transport and
    GO:0061523 denotes cilium disassembly, with exact cilium resorption synonym. They
    support process-node identities only. Cargo-specific FLS2 transport and experimental
    shortening contexts must remain explicit. The ontology definition does not establish
    transport sufficiency, direct molecular targets, universal disassembly direction
    or an exact whole-trait METPO mapping.
  snapshot_sha256: 1e084882accbf604a310d2bcc5c245b7554eb8437fcfe98ca945d642a8eddb24
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1083/jcb.100.2.457
  locator: https://doi.org/10.1083/jcb.100.2.457
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The exact existing eight-word excerpt is present in the native OCR. The
    scientific body through Discussion was freshly read. Source-designated21gr cells
    were mechanically deflagellated, pulse-chase labelled during regeneration and
    then treated with15mM NaPPi at pH7.5 plus cycloheximide, with HEPES control. Residual
    short stubs after90minutes prevent a complete-disappearance claim. Alpha-tubulin
    modification and cell-body transfer are observations, not proof that deacetylation
    causes shortening or that all material is recycled. Figure1 two determinations
    and TableI two gels do not establish biological-replicate numbers. The historical
    six-page/three-figure/TableI visual assessment remains historical. No fresh original
    pixels were inspected in this refresh. The current1985 EuropePMC XML is metadata/reference
    material without the scientific body and is excluded from full-text proof. The
    archived native OCR supplies the exact quotation. The2010 EuropePMC request returnedHTTP500.
    The historically observed public native archive supplies the verified text. Failures
    remain preserved. Neither empty catalog lists nor generic get exit1 establish
    remote absence. Historical review findings are not independent replication, and
    no human sign-off, raw-data reanalysis or new graph approval is claimed.
  snapshot_sha256: a33d99bbd9187566e8245fe149fc469f71618cc2a2505653969fba570496057c
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1002/cm.20454
  locator: https://doi.org/10.1002/cm.20454
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: 'The exact existing twelve-word remnant excerpt was freshly reverified
    in the scientific abstract. Main Methods, Results, Discussion and Conclusions
    were read. Live pf6 CC1029 cells were selected for staying in focus and initial
    flagella longer than4micrometers: nine cells in three independent experiments,
    one flagellum/cell, with final20minutes used for rate estimation. Wild-type137c
    mt-minus CC124 electron microscopy is separate. More than300daughter-cell clusters,
    including earlier data, contribute paired-spot observations. This is not the resorption-rate
    sample. Remnants, basal release and proposed severase involvement do not establish
    a universal resorption route. Original PDF, figure pixels, video and supplementary
    legend remain uninspected in this refresh. The current1985 EuropePMC XML is metadata/reference
    material without the scientific body and is excluded from full-text proof. The
    archived native OCR supplies the exact quotation. The2010 EuropePMC request returnedHTTP500.
    The historically observed public native archive supplies the verified text. Failures
    remain preserved. Neither empty catalog lists nor generic get exit1 establish
    remote absence. Historical review findings are not independent replication, and
    no human sign-off, raw-data reanalysis or new graph approval is claimed.'
  snapshot_sha256: c0449b68e840512edbd47c494de31683d472f02f25a46aee9a86321d00d04a77
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1073/pnas.0808671106
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2660737/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The retrieved file is the native PMC HTML for Piao et al. 2009, DOI10.1073/pnas.0808671106,
    PMID19264963 and PMC2660737, not a PDF or challenge response. Its scientific main
    text was read through all main Methods and supporting-material links. Source acquisition
    through the legal ladder succeeded via OpenAlex pointing to PMC after Europe PMC
    returned HTTP500 and the public cloud prefix was empty. Empty prefix contents
    do not imply that full text is unavailable elsewhere. The paper identifies a 647-residue
    CrKinesin-13 with a 343-residue central motor domain through MPM2 immunoprecipitation,
    MALDI-TOF and sequence comparisons. Neckless family identity and phosphatase-sensitive
    migration are distinct from a direct purified microtubule-depolymerization assay.
    The main paper does not report such an activity assay. Phosphorylation during
    regeneration and lack of a requirement for acid-induced detachment must not be
    converted into a FLS2-to-kinesin substrate edge or a resorption-specific phosphorylation
    trigger. RNAi92 and RNAi93 were selected for consistent growth and more than90
    percent flagellated cells. Clones99 and115 sometimes contained many undivided
    or aflagellate cells. Baseline lengths differ from wild type. Figure3B regeneration
    curves explicitly report three independent experiments for WT/RNAi92 and one for
    RNAi93. This replication statement does not apply to Figure3C shortening. For
    shortening, at least50 cells contribute one flagellum per time point, with SEM.
    The source reports 4.2 versus2 micrometers/hour WT versus depleted cells, which
    still shorten. No matched rescue or biological-replicate number for shortening
    is established by the inspected main text. CrKinesin-13 is predominantly cell-body/basal-region
    associated under standard conditions. Faint flagellar signal becomes visible after
    loading50 cell equivalents. NaPPi and zygotic shortening increase ciliary abundance.
    Fixed-cell staining and biochemical fractions show association and altered abundance,
    not single-molecule trajectories, transport flux or direct depolymerization at
    one axonemal site. CrKinesin-13 immunoprecipitates from shortening flagellar membrane/matrix
    contain IFT139. Preimmune IgG is the negative control. This supports association
    with IFT particles, not direct purified CrKinesin13-IFT139 binding. fla10-1 pretreatment
    at22 versus32 degreesC for one hour followed by20mM NaPPi for five minutes greatly
    reduces the usual kinesin increase at the restrictive temperature, with a small
    residual increase. Temperature and broad IFT effects remain. Transport is not
    absolutely zero and neither IFT70-specific cargo binding nor direct FLS2 regulation
    was tested here. Fixed1percent glutaraldehyde samples were measured using DIC
    and ImageJ, calibrated with a micrometer. Acid shock is pH4.5 for30 seconds followed
    by pH7.2 and is separate from20mM NaPPi shortening. Detailed strains, culture
    conditions, RNAi construction, antibodies and alignment information are partly
    delegated to earlier methods and SI. Original figures and SI must be inspected
    before adding a kinesin graph branch. Suggested CALK phosphorylation and precursor-pool
    mobilization remain hypotheses, and static short flagella alone do not prove disassembly.
    The observed main-PDF and SI links returned download-challenge HTML, not PDFs.
    Both responses were excluded. This native main HTML remains contextual. No kinesin
    graph branch, direct FLS2 substrate or original-figure/SI inspection is asserted.
  snapshot_sha256: ecb4f37532d66c2d8f87b70e86eb0055dce9bcf9bc09661dde9d2238f643f3d1
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1186/1471-2121-4-11
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC194436/fullTextXML
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The exact nine-word caption excerpt was freshly checked in the retained
    native original. Figure7 acid-shock comparisons measure the fraction with flagella
    longer than7micrometers, not a shortening rate. The source specifies at least70cells/time
    point and at least three independent cultures, with the same culture supplying
    matched calcium conditions. Trace calcium remains in HEPES and no chelator is
    added. B214WT, fa1/fa2/adf1 and separate temperature-sensitive fla strains remain
    distinct. Selected Figure7 and Methods passages were freshly read. Full-PDF/eight-figure
    visual reading was historical and is not claimed repeated. The native object is
    reused but its source-registration receipt remains pending in the predecessor
    queue. The current1985 EuropePMC XML is metadata/reference material without the
    scientific body and is excluded from full-text proof. The archived native OCR
    supplies the exact quotation. The2010 EuropePMC request returnedHTTP500. The historically
    observed public native archive supplies the verified text. Failures remain preserved.
    Neither empty catalog lists nor generic get exit1 establish remote absence. Historical
    review findings are not independent replication, and no human sign-off, raw-data
    reanalysis or new graph approval is claimed.
  snapshot_sha256: 0b91015e94682c644e8164bebc8961ce0651fa339179aedfaccb09ebe4fa5566
- evidence_id: source-12
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: Taxon3055 is active species Chlamydomonas reinhardtii and explicitly associates
    21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3, names
    CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate mating
    stocks. A canonical example must be qualified to the experimentally described
    stock, and protein examples must retain reference-versus-assay provenance. Two
    previously acquired native objects are reused, but their registration remains
    pending in the predecessor queue.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: source-13
  kind: database
  reference: source:uniprot:proteomes:UP000006906:json
  locator: https://rest.uniprot.org/proteomes/UP000006906.json
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: Taxon3055 is active species Chlamydomonas reinhardtii and explicitly associates
    21gr with CC-1690. Reference proteome UP000006906, assembly GCA_000002595.3, names
    CC-503. The original 2020 experiments use 21gr mt+ CC-1690 and separate mating
    stocks. A canonical example must be qualified to the experimentally described
    stock, and protein examples must retain reference-versus-assay provenance. Two
    previously acquired native objects are reused, but their registration remains
    pending in the predecessor queue.
  snapshot_sha256: c5eb149f2f9b5b842793f0138b88cd8869ce35b25baf53bebef26b205f3af40f
assessments:
- assessment_id: identity
  area: identity
  topic: Shortening by disassembly and retained scope boundaries
  outcome: supported
  summary: The unchanged phenotype concerns shortening of previously assembled organelles
    through axonemal disassembly. The 1985 exact excerpt is reverified in native archived
    OCR after current bodyless XML was excluded. Parker 2003 selected mutant acid
    responses and Parker 2010 remnants distinguish resorption from shedding, static
    shortness and complete disappearance. Current native checks do not repeat earlier
    original-image assessments. The retained Parker lower bound is at least three
    independent cultures.
  target_ids:
  - traitmech:000733
  evidence_ids:
  - source-8
  - source-11
  - source-9
- assessment_id: fls2-kinase
  area: graph
  topic: FLS2 kinase contribution
  outcome: supported
  summary: Genomic FLS2-HA rescues induced shortening. K33R has little measured MBP
    kinase activity and fails to rescue despite ciliary localization. Residual signal
    is not declared zero, MBP is not a native substrate, and failed RT-PCR does not
    prove a protein null. Phos-tag shifts and earlier CrKinesin13 migration changes
    do not establish a direct substrate. FLS1 amiRNA in fls2 is about 80 percent depletion
    rather than a double knockout. Differing reported fls1 kinetics remain unresolved.
  target_ids:
  - traitmech:000733
  evidence_ids:
  - source-1
  - source-3
  - source-4
- assessment_id: cargo-transport
  area: graph
  topic: FLS2 cargo and IFT70 association
  outcome: supported
  summary: FLS2 is represented as transported cargo, not the motor. Complementary
    ciliary fractions, conditional-IFT experiments, coexpressed-lysate pull-down and
    two-hybrid associations support IFT70-associated delivery. Fixed localization
    is not trajectory or flux measurement. The binding preparation is not a purified
    two-component system. IFT70 TPR1–3 deletions also impair IFT52/IFT88 association,
    preventing a clean cargo-only necessity claim. The IFT70 contribution is explicitly
    inferred.
  target_ids:
  - traitmech:000733
  evidence_ids:
  - source-1
  - source-3
  - source-4
- assessment_id: transport-mediation
  area: graph
  topic: Inferred transport contribution and phenotype realization
  outcome: supported
  summary: The large FLS2 C-terminal deletion retains MBP kinase activity but loses
    ciliary delivery and rescue. This supports an inferred transport-to-disassembly
    relation while leaving other C-terminal functions possible. CT2/CT3 overlap and
    Figure 6 panel cross-labels remain explicit. The three expression isolates are
    not three established shortening replicates. Axonemal disassembly realizes the
    phenotype without requiring complete disappearance, a universal base condition
    or all-protein recycling.
  target_ids:
  - traitmech:000733
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-8
  - source-9
- assessment_id: sampling-and-example
  area: evidence
  topic: Original numerical supplement and qualified laboratory example
  outcome: supported
  summary: All 19 main-PDF pages, seven figures and 575 populated cells across five
    S1 sheets were inspected. Read-only OOXML extraction supplies summary means/SD
    and division percentages, not raw observations or culture identifiers. No rendering
    or recalculation is claimed. Figure 1 n=50 cilia differs from Methods at least
    50 cells, and biological replication remains unresolved. Figure 7 FL rescue versus
    supplement WT labels, an untimed zero pair and offset time columns are retained.
    The canonical example uses the separate wild-type 21gr/CC-1690 NaPPi experiment,
    not every stock or stimulus.
  target_ids:
  - traitmech:000733
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-12
- assessment_id: reference-grounding
  area: grounding
  topic: Qualified FLS2/IFT70 references and process identities
  outcome: supported
  summary: Unreviewed A0A2K3DWZ0 is the 1106-residue FLS2 locus reference, identical
    to named A0A0M4M5H7. The latter lacks a qualifying proteome/PDB link and is excluded.
    Lys33 and both displayed alignment fragments agree. Unreviewed A8ITN7 is the 647-residue
    IFT70 reference. Both qualify through the CC-503 reference proteome, which does
    not authenticate experimental 21gr stocks. FLS2 remains label-only because kinase
    domain/family annotations do not resolve its exact whole identity. IPR039941 is
    a whole IFT70-related family. Its unchecked functional prose is not causal proof.
    Locked GO terms identify intraciliary transport and cilium disassembly separately.
  target_ids:
  - traitmech:000733
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-12
  - source-13
  - source-3
- assessment_id: kinesin-context
  area: evidence
  topic: Native Piao text without a new kinase-substrate branch
  outcome: supported
  summary: The native 2009 main HTML supports selected CrKinesin13 RNAi, shortening
    and IFT-association context. RNAi cells retain shortening and differ in starting
    length. Regeneration replication is not transferred to shortening. Localization
    and IFT139 co-immunoprecipitation do not establish purified depolymerization,
    direct binding or FLS2 phosphorylation. Main-PDF and SI downloads were challenge
    responses and remain excluded. These bounds leave no added direct kinesin branch.
  target_ids:
  - traitmech:000733
  evidence_ids:
  - source-10
  - source-1
- assessment_id: provenance
  area: provenance
  topic: Native proofs, two failed optional checks and guarded delivery
  outcome: supported
  summary: The review checked 13 original files and 10 passages for this record. The
    frozen library inventory lists 12 queued files awaiting registration verification,
    1 local imports awaiting publication. Both records share three sources. Their
    separate histories, individual evidence checks and shared regeneration and QC
    results are tied to the same source revision. Both optional abstract runs failed
    on individual lookups. Together the successful responses cover every reference.
    Verification in the original sources is independent of those responses.
  target_ids:
  - traitmech:000733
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
findings: []
actions: []
links:
- research/eukaryotic_flagellar_resorption-causal-sources-2026-12-15.json
- research/eukaryotic_flagellar_resorption-causal-research-2026-12-15.md
- history/records/eukaryotic_flagellar_resorption/2026-12-16T064342Z-codex-f23ac8.yaml
limitations:
- The graph is one representative Chlamydomonas route. FLS2 participates as transported
  cargo and contributes through kinase activity. It is not the transport motor. IFT70
  contribution is inferred from complementary association, domain and conditional-IFT
  assays, not a clean native cargo-only perturbation or isolated-protein sufficiency.
  The process-to-disassembly edge is explicitly inferred from a large FLS2 C-terminal
  deletion that could affect additional functions.
- The native FLS2 substrate remains unknown. Earlier CrKinesin13 migration shifts,
  selected CALK/IFT blots and reciprocal kinase comparisons do not establish direct
  phosphorylation, complete mediation or absence of all interaction. FLS1 amiRNA in
  fls2 is about 80 percent depletion, not a double knockout. Stronger shortening defects
  leave additional functions open. The differing published fls1 kinetic patterns remain
  unresolved.
- Wild-type genomic FLS2-HA rescues induced shortening and K33R has little measured
  MBP kinase activity and fails to rescue. Residual signal is not declared zero. Failed
  RT-PCR does not demonstrate an endogenous protein null, and normal starting lengths
  do not prove absence of every assembly defect. MBP is an assay substrate. Phos-tag
  migration and temporal activity changes do not identify a native activating phosphorylation
  site.
- Fixed localization, fractions and ciliary enrichment are not single-molecule tracks
  or transport-flux measurements. fla10-1 temperature treatment affects IFT broadly.
  The pull-down uses coexpressed BL21 lysates rather than a purified two-component
  system. Two-hybrid growth is not a binding constant. IFT70 TPR1-3 deletion also
  impairs IFT52/IFT88 association. CT2/CT3 overlap is retained, and a truncated construct
  is not the complete reference protein.
- All 19 original FLS2 PDF pages and seven figures were viewed, and all 575 populated
  cells across five original S1 sheets were read as unchanged OOXML. No workbook rendering,
  recalculation, raw-data reanalysis or peer-review-attachment inspection is claimed.
  The workbook supplies summaries, not individual observations, culture identifiers
  or raw blots. Figure 1 n=50 cilia differs from Methods at least 50 cells. Independent-culture
  counts are unresolved. Figure 6 caption panel cross-labels, Figure 7 FL-versus-WT
  labels, three expression isolates without later isolate-specific assignments, an
  untimed zero pair and offset time columns remain explicit.
- A0A2K3DWZ0 is the qualified 1106-residue FLS2 locus reference, entry 3/sequence
  1, with complete sequence identical to named A0A0M4M5H7. The latter lacks the required
  proteome/PDB link and is excluded as the example. A8ITN7 is the 647-residue IFT70
  reference, entry 105/sequence 1. Both link verified UP000006906, CC-503, assembly
  GCA_000002595.3. Neither is an authenticated sequence for every 21gr/CC-1690 stock
  or construct. The canonical phenotype comes separately from the source wild-type
  21gr NaPPi experiment. FLS2 remains label-only. IPR039941 is a whole IFT70-related
  family identity, while its unchecked functional description is not causal proof.
- The three existing definition/scope excerpts were freshly reverified in native OCR/JATS.
  Historical original-PDF/image checks were not repeated. The 1985 current EuropePMC
  representation lacks the scientific body, whereas the archived native OCR contains
  it. The 2010 direct XML request failed and the native archive succeeded. Short stubs,
  remnants, differing strain preparations and distinct measurement denominators prevent
  universal complete-disappearance, severing-site or recycling claims.
- The 2009 Piao main article was recovered through the maintained legal access ladder
  as native PMC HTML after a direct XML failure and empty cloud prefix. Its RNAi cells
  retain shortening, begin with different baseline lengths and lack a demonstrated
  rescue in the inspected main text. Replication stated for regeneration must not
  be transferred to shortening. Selected localization and IFT association are not
  purified depolymerization or direct FLS2 substrate evidence. Main-PDF and SI attempts
  returned download-challenge HTML and were excluded. This source remains context
  without an added kinesin branch.
- 'Thirteen selected native captures comprise ten new objects and three reuses. Exact
  native proofs cover all ten excerpt occurrences. Both full live abstract-check commands
  actually failed, first on the 1985 DOI with HTTP 503 and then on the 2010 DOI with
  a timeout. Across successful lookups in those separate attempts, all four cited
  references were reached at least once: two excerpts matched abstracts and eight
  did not. NOT_IN_ABSTRACT remains inconclusive for full-text quotations. The separate
  cross-attempt assessment does not convert either failed command into a pass or claim
  one successful full run. Required native-source, schema, graph, history, product
  and QC checks are not waived.'
- Each entry gives the library status at the time of inspection. Reused objects retain
  original acquisition provenance and receive resorption-specific interpretation.
  Source reading, bodyless metadata, failed retrievals, inferred mechanisms and unknown
  identities are distinguished. A private original-link guard and a private locator-format
  guard failed before their dependent writes. Corrected versioned helpers preserve
  the failed attempts. No paid provider, independent agent, human scientific sign-off
  or exhaustive notice clearance is claimed.
tags:
- microbiology
- flagellar-resorption
- Chlamydomonas
- primary-evidence
```
