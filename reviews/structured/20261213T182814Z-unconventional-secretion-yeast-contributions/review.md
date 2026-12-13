# Unconventional secretion: bounded yeast Snf7 and Rcy1 contributions

- Review: 20261213T182814Z-unconventional-secretion-yeast-contributions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T17:06:57Z
- Finished UTC: 2026-12-13T18:28:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess molecular Snf7 assembly separately from protein contributions to CUPS morphology and Acb1 export, retaining unresolved links and cargo itinerary.

## Scope And Provenance

Whole record, all eight graph nodes and seven edges, two protein examples, one qualified laboratory canonical example, definition, evidence, discussions, history and affected products.

Selection: One whole microbial eukaryotic secretion record; no edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b800b40c9ad8b8c2787351be352c2a67545bf522.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000648 | data/traits/physiology/unconventional_protein_secretion.yaml | maintained | unconventional protein secretion |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000648 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000648 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000648 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000648 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock remain intact; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000648 | Twenty native objects, actual library receipts and fourteen short excerpts verified. Earlier failed acquisition and candidate assessments remain preserved. |
| candidate-science | passed | True | traitmech:000648 | Closed schema, directed graph, predicate semantics, evidence snippets, grounding, anchors and corpus compatibility passed. V1 coverage and V2 quotation findings were corrected in the retained V3 candidate. |
| focused-uniprot | passed | True | traitmech:000648 | Both reviewed S288c references passed the live audit with explicit construct and assay-taxon limits. |

## Scientific And Domain Assessments

### Distinct soluble export and membrane-cargo delivery

identity: supported. Targets: traitmech:000648.

The definition covers yeast soluble-cargo export and Aspergillus Golgi-bypass membrane delivery. Golgi bypass after ER entry is not ER bypass, and signal-peptide absence alone does not establish secretion. Identifier, definition source, hierarchy and PROPOSED status remain unchanged. The yeast representative graph does not exhaust the broad phenotype.

### Snf7 binding and polymer assembly; edges 0–1

graph: supported. Targets: traitmech:000648.

Snf7 enables homotypic inter-protomer binding, which supports filament assembly in the recombinant system. Core crystallography, activated R52E liposome experiments, interface mutants and complementary charge rescue are distinguished from native CUPS. GO:0042802 and GO:0051258 preserve molecular-function/process identity. L121D sorting is directly tested in 2015 but its polymerization assignment cites the unacquired 2009 study. L121P and L121D are not interchangeable. No edge asserts direct polymerization-to-export mediation.

### Snf7 effects on late CUPS maintenance and Acb1 export; edges 2–3

graph: supported. Targets: traitmech:000648.

Native 2016 Figures 3 and 7 distinguish early formation from late morphology; static tomograms do not establish a complete temporal itinerary. Figure 6 WT rescue versus L121D supports a protein contribution to export with n=3, but does not test L121D morphology or show matched mutant abundance/folding and a formal pairwise p value. Figure 2 snf7 p=0.055 is retained without calling it conventionally significant. RO:0004032 leaves direct versus upstream action unresolved. Tags, imaging exclusions and photobleaching limits remain explicit.

### Rcy1 effects on formation and release; edges 4–5

graph: supported. Targets: traitmech:000648.

Native 2025 Figures 2 and 3 show morphology and three cargo-release endpoints after RCY1 loss. Residual release and culture-versus-cell sampling remain explicit. Larger-blot source data do not supply all biological replicates. Combined v-SNARE disruption and Drs2 WT/D560N morphology are separate experiments; Drs2 export was not tested because of lysis. Contacts do not prove fusion or cargo transfer. Figure 7 panel/legend conflicts remain unresolved. No edge claims morphology mediates the export phenotype.

### Controlled extracellular recovery; edge 6 and canonical example

evidence: supported. Targets: traitmech:000648.

Mild cold cell-wall extraction with leakage controls supports full-length Acb1 beyond the plasma membrane, realizing one route within the phenotype. It is not direct recovery of intact cargo from culture medium or proof of the final crossing reaction. The species-level Saccharomyces example is explicitly WT BY4741 laboratory background with auxotrophies, not a natural isolate or every-strain claim. Species 4932 is independently active in native taxonomy. Figure 8 gold-size assignment conflicts between pixels/legend and Methods are retained.

### Taxon-agnostic identities with qualified references

grounding: supported. Targets: traitmech:000648.

Reviewed P39929 and P39531 are explicit S288c references in UP000002311, with native entry/sequence versions, lengths and genes; they are not exact resequenced assay constructs. IPR005024 and IPR009976 are broader families, so specific Snf7 and Rcy1 identities remain reviewed label only. No narrower-family absence, SCF activity, endosome-to-plasma-membrane route or experimental structure is inferred. Protein-reference taxon 559292 is kept distinct from the species phenotype exemplar.

### Source-aware validation and remaining evidence limits

provenance: supported. Targets: traitmech:000648.

Twenty native objects represent five primary publications, ten selected visual/source-data objects and five database objects. All five main texts and ten selected visual objects were inspected, with explicit supplementary and statistical limits. Fourteen short excerpt occurrences, actual pending/shared receipts, failed acquisition attempts and earlier candidate corrections are retained. Guarded writer, per-record and repository history, maintained regeneration, focused protein audit and exact-source QC passed. The CUPS papers share investigators; Aspergillus evidence is a different route, not independent CUPS replication. This is an author self-review of a representative mechanism.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1083/jcb.202312120; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/fullTextXML | supports | Complete native scientific abstract, Introduction, Results, Discussion and Methods read, including embedded figure and movie legends. Original pixels, movies, separate supplements and raw data not inspected. |
| source-2 | doi:10.7554/elife.16299; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/fullTextXML | supports | Complete primary scientific abstract, Introduction, Results, Discussion and Methods read, including embedded figure and movie legends. Original pixels, movies, raw data and appended peer-review material not assessed. |
| source-3 | doi:10.1083/jcb.201407119; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4274258/fullTextXML | supports | Complete native scientific abstract, Introduction, Results/discussion and Methods read with embedded main-figure legends and supplementary descriptions. Original pixels, strain Table S1, separate supplements and raw data not inspected. |
| source-4 | doi:10.3389/fcell.2022.852028; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9021693/fullTextXML | supports | Complete native abstract, Introduction, Results, Discussion and Methods read, including embedded main-figure legends; separate supplements, original figure pixels and raw data not inspected. |
| source-5 | doi:10.7554/elife.12548; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4720517/fullTextXML | supports | Complete main scientific abstract, Introduction, all Results, Discussion and Methods, including embedded figure/supplement legends and Table 1. No original pixels, separate supplements, raw data, PDB coordinates or peer-review exchange inspected. |
| source-6 | source:europepmc:jcb_202312120_fig2.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles | supports | Complete selected native figure visually inspected with matching primary JATS context; no movies, other archive members or independent quantitative reanalysis claimed. |
| source-7 | source:europepmc:jcb_202312120_fig3.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles | supports | Complete selected native figure visually inspected with matching primary JATS context; no movies, other archive members or independent quantitative reanalysis claimed. |
| source-8 | source:europepmc:jcb_202312120_figs1.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles | supports | Complete selected native figure visually inspected with matching primary JATS context; no movies, other archive members or independent quantitative reanalysis claimed. |
| source-9 | source:europepmc:jcb_202312120_fig7.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles | supports | Complete selected native figure visually inspected with matching primary JATS context; no movies, other archive members or independent quantitative reanalysis claimed. |
| source-10 | source:europepmc:jcb_202312120_sourcedataf3.pdf; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles | supports | Complete one-page source-data PDF visually inspected after local Poppler rendering; not all original exposures or replicate measurements. |
| source-11 | source:europepmc:elife-16299-fig2.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles | supports | Complete selected native JPEG panels visually inspected with primary JATS legend and Methods context; original movies, unselected archive members and raw quantitative measurements not reanalyzed. |
| source-12 | source:europepmc:elife-16299-fig3.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles | supports | Complete selected native JPEG panels visually inspected with primary JATS legend and Methods context; original movies, unselected archive members and raw quantitative measurements not reanalyzed. |
| source-13 | source:europepmc:elife-16299-fig6.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles | supports | Complete selected native JPEG panels visually inspected with primary JATS legend and Methods context; original movies, unselected archive members and raw quantitative measurements not reanalyzed. |
| source-14 | source:europepmc:elife-16299-fig7.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles | supports | Complete selected native JPEG panels visually inspected with primary JATS legend and Methods context; original movies, unselected archive members and raw quantitative measurements not reanalyzed. |
| source-15 | source:europepmc:elife-16299-fig8.jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles | supports | Complete selected native JPEG panels visually inspected with primary JATS legend and Methods context; original movies, unselected archive members and raw quantitative measurements not reanalyzed. |
| source-16 | source:uniprot:P39929-json; https://rest.uniprot.org/uniprotkb/P39929.json | context_only | Native identity, gene/locus, taxon, proteome, versioned sequence, functional comments, selected GO/InterPro annotations and reference metadata inspected; linked structures and all cited experiments not independently reanalyzed. |
| source-17 | source:uniprot:P39531-json; https://rest.uniprot.org/uniprotkb/P39531.json | context_only | Native identity, gene/locus, taxon, proteome, versioned sequence, functional comments, selected GO/InterPro annotations and reference metadata inspected; linked structures and all cited experiments not independently reanalyzed. |
| source-18 | source:interpro:IPR005024-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005024/ | context_only | Complete native family metadata, description, membership examples, hierarchy and references inspected; linked primary publications and representative structures not independently analyzed through this object. |
| source-19 | source:interpro:IPR009976-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009976/ | context_only | Complete native family metadata, description, membership examples, hierarchy and references inspected; linked primary publications and representative structures not independently analyzed through this object. |
| source-20 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete native taxonomy JSON inspected: active species identity, parent, lineage, alternate names, strain-name list and statistics. Identity support only; no phenotype inferred from registry membership. |

## Limits And Additional Notes

- The eight-node/seven-edge graph separates molecular Snf7 assembly from Snf7/Rcy1 perturbation effects on CUPS morphology and Acb1 export. It does not assert that the assembly branch directly mediates export, that CUPS morphology mediates secretion, or that a complete linear cargo itinerary is established.
- The phenotype includes both yeast soluble-cargo export and Aspergillus membrane-cargo delivery. Golgi bypass after ER entry is different from ER bypass. Signal-peptide absence, gene presence, ATG dependence, morphology or protein recovery after lysis alone is insufficient. The existing definition, source, identifier, parent and PROPOSED status are preserved.
- The 2016 and 2025 studies use BY4741 laboratory derivatives, with the auxotrophic background explicit. Main secretion conditions use 25 C cultures and 2% potassium acetate starvation; early CUPS morphology and approximately 2.5-hour export are separate endpoints. The species-level NCBITaxon:4932 example cites the WT parent phenotype and is explicitly a laboratory example, not a natural isolate or a claim for every strain.
- Native UniProt taxonomy confirms active Saccharomyces cerevisiae species 4932 independently of the phenotype paper. Protein references P39929 and P39531 retain the distinct S288c taxon 559292 and proteome UP000002311; their versions are respectively entry 210/sequence 1 and entry 173/sequence 4. Exact taxon matching between the species exemplar and strain protein examples is neither asserted nor required by the maintained coverage audit.
- Snf7 P39929 is a 240-residue reference with leucine at residue 121 and a native citation to the 2015 primary structural study; Rcy1 P39531 is an 840-residue reference. Reference sequences are not the same as all tagged, mutant, truncated or heterologously expressed assay constructs. No experimental-structure declaration is added from a database cross-reference alone.
- IPR005024 includes distinct Snf7-like subunits and archaeal CdvB; IPR009976 includes Sec10, Rcy1 and Pof6. Neither is asserted as exact specific-protein identity. Both proteins therefore remain reviewed label only without an exhaustive family-absence claim. GO:0042802 identifies homotypic binding and GO:0051258 polymerization. GO:0032456 specifically describes endosome-to-plasma-membrane recycling and is not substituted for CUPS/TGN trafficking.
- RO:0004032 is used for positive protein effects on biological processes while leaving upstream versus direct participation unresolved. Locked RO and native Biolink definitions were inspected; it is not confused with the process-to-process RO:0002304 or with contributes_to used for a molecular-function component. Global mapping ownership and ontology lock are preserved.
- The 2015 Snf7 crystals concern residues 12–150 after tag removal. Full-length liposome/TEM/DEER experiments use activated R52E and additional substitutions; inter-protomer mutants and complementary charge rescue support assembly. Synthetic lipid membranes, MVB Mup1 sorting and CUPS secretion are different systems. The modeled superhelix and proposed corkscrew cargo-packing sequence are not directly observed secretion steps.
- The 2015 paper directly measures L121D Mup1 sorting but cites the 2009 study for its polymerization defect. The 2016 L121D Acb1-rescue comparison shows failure relative to wild-type rescue, n=3, without displayed mutant abundance/folding controls or a formal pairwise p value. It does not measure L121D CUPS morphology. Neither source establishes a selectively isolated polymerization-to-export mediation in these inspected experiments.
- The 2016 Figure 2 snf7 deletion mean is lower but its printed p value is 0.055; it is not characterized here as conventionally significant. Other ESCRT tests have their own statistics. Residual export, biological replicate counts and cell/tomogram counts remain distinct; quantitative values are not independently recalculated.
- Mild cold sorbitol-buffer cell-wall extraction with Cof1 and Bgl2 controls supports Acb1 outside the plasma membrane. It is not direct recovery of intact Acb1 from culture medium. Harsh extraction, 37 C exposure, DMSO and osmosensitive mutants can invalidate the assay. A roughly one-percent endpoint in one protocol is not a universal secretion yield.
- Snf7 loss preserves early Grh1 compartment formation but impairs later stability. Tagged Snf7 can be dominant negative; coexpression with untagged protein gives partial rescue, and highly expressing abnormal cells were excluded from some imaging analyses. Photobleaching prevented full same-cell tracking. Static CLEM/immunoEM categories are not a directly observed temporal sequence. Vps4 is not required for this secretion route.
- Native 2016 Figure 8 pixels and legend assign GFP to 15-nm gold and Acb1 to 10-nm gold; Methods wording reverses those assignments. This unresolved source discrepancy is retained without independent relabeling or particle recounting. Experiment-specific 2-hour versus 2.5-hour timing is not silently standardized.
- Rcy1 loss and the combined snc1 deletion/snc2-V39A,M42A perturbation reduce normalized Acb1, Sod1 and Trx2 recovery with leakage controls. Single v-SNARE deletions do not reproduce the same morphology defect. Drs2 depletion was not tested for export because of lysis. WT/D560N Drs2 morphology does not establish equal protein abundance, a directly measured catalytic rate or a secretion defect.
- The 2025 Figure 3 source-data PDF contains larger blots and boxed crops, not all independent biological-replicate raw data. The inspected 2025 Figure 7 A/B headers and Results identify Drs2 then Tlg2, but its legend reverses them and panel B has an inconsistent merged-row label. The native text also contains a directionally inconsistent absence-essential phrase; the data-based direction is retained. SNARE reporters at genomic loci use the Sed5 promoter. Contacts are not proof of direct fusion or cargo transfer.
- The 2014 study primarily measures CUPS formation and recovery, not complete Acb1 export. COPII/COPI effects during formation differ from COPI effects upon refeeding. Atg8/Atg9 absence from stable structures does not rule out transient recruitment. The independent strain table and original pixels were not acquired; later BY4741 identity is not retroactively assigned to all earlier experiments.
- The Aspergillus 2022 route uses engineered PmaA/PalI membrane cargoes, conditional repression and route-specific COPII dependencies. Residual or minority-cell effects limit broad independence claims. Native thiamine-dose descriptions conflict between 10–20 micromolar and 10 millimolar; no exact dose is propagated. Original figures, strain Table S1, separate supplements and raw data were not inspected.
- Twenty selected native objects comprise five publication JATS files, nine native figure images, one native source-data PDF and five database objects. Ten selected figure/source-data objects were inspected visually; the entire one-page PDF was rendered and viewed. Archive containers and local reading derivatives are not independent primary studies. Other 2025 and 2016 archive members, movies and raw measurements were not inspected.
- Full main scientific text was read for all five selected papers, including embedded legends; separate supplements and peer-review exchanges were not uniformly inspected. The 2014 license is CC-BY-NC-SA-3.0 with its original first-six-month wording preserved. Rights remain unknown for separately selected objects where no independent license was verified.
- Actual library receipts determine shared versus pending status. Failed catalog gets do not prove remote absence. Preserved acquisition failures include the older 2009 XML/server, publisher PDF and Elsevier authentication attempts; the 2025 publisher/PMC PDF attempts include HTML challenge responses that were not treated as PDFs. A 2016 archive retry and 2015/2022 XML retries preserve earlier attempts. NCBI taxonomy served a browser challenge and was not bypassed; an independent native UniProt registry supplied species identity.
- The first private draft had no cited canonical organism and its coverage check failed. The second draft adds a directly measured, qualified WT laboratory example after independent species verification, but its snippet audit flags a four-character quotation as unsupportive. The third draft replaces only that quotation with an explicit native Snf7 assembly statement; all earlier drafts, failed checks and source bundles are preserved. Metadata-only normalization retains original acquisition identifiers/titles/request parameters. No scientific source bytes were edited.
- CBORG Tavily, Valency and Context7 quota failures are preserved; web search, native public sources and the configured library CLI were used. No paid provider call, independent scientific sign-off, PR or merge is claimed. The whole-corpus goal remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T182814Z-unconventional-secretion-yeast-contributions
kind: record
repository: culturebotai/TraitMech
title: 'Unconventional secretion: bounded yeast Snf7 and Rcy1 contributions'
started_at: '2026-12-13T17:06:57Z'
finished_at: '2026-12-13T18:28:14Z'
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
summary: Assess molecular Snf7 assembly separately from protein contributions to CUPS
  morphology and Acb1 export, retaining unresolved links and cargo itinerary.
source:
  git_revision: b800b40c9ad8b8c2787351be352c2a67545bf522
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
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 2f4bb84e3625a60f408b9c23f4790dd79ebd6763be62e06080d2c0d3376668b0
    role: context
  - path: app/dashboard/priority.json
    sha256: 2015c00f8cf0c631d898b8956fc91220b497baa57cec59888a7f03e6a19010f8
    role: context
  - path: app/discussions/data.js
    sha256: f0f4e8dbea32708452fab1826a48307825a60d6910e353923f0055709fb2fcc9
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/physiology/unconventional_protein_secretion.yaml
    sha256: d40efd2189e8b8d8be747242438e374340c3f039617d5759ab273d3f203467c9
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
  - path: history/records/unconventional_protein_secretion/2026-12-13T180702Z-codex-adb5df.yaml
    sha256: 25a586fe17637816a6e8ade46b820d380b2cd6e2a49bd7748388db47a9e1f960
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4f213e93df1d8fd42892e2966bad5ac96e8429883f071c6f4ff433667ff44bca
    role: context
  - path: pages/category/physiology.html
    sha256: 0e774c4f2d2269aba78bcd6cb697e2b75990f907420d7ca036b2f045f9fae164
    role: context
  - path: pages/data/traits.json
    sha256: 9be8103037744d01d63a2b58768e65d0b17818dd640800010495fce4669f90cf
    role: context
  - path: pages/traits/physiology/unconventional_protein_secretion.html
    sha256: a2a220c5acdf88887111b64fb7185fcdaf7484c5b6e3d873f2323a81f0cce281
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 19e1428b0c45a128ef8240362619321b23b3258baa900a958234533c999d3168
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 080acc0dcb770c371857b91ad8a3a50497f8853359a7953b898678d9237c8401
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: f6fa087bf4601526185d523b0082f7df30745909ac5d34882e0080a5c7074d00
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1c2d745cf059c198a9c4bf80b7dfcc7b2fd82604e66818f3af750d77c7694c34
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 999136f77426778db6807c3913ce913b38090ddc0e59b962c236a34f2a1bbc98
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b9ed3df429de0661c953687c5d73b603d4a338f29aa797ad7b529be01a85071c
    role: context
  - path: research/unconventional_protein_secretion-causal-research-2026-12-13.md
    sha256: e3104d6ef70ffd724311583ffb10b77f741bf38b1a0eade335ae839f301bc439
    role: context
  - path: research/unconventional_protein_secretion-causal-sources-2026-12-13.json
    sha256: 6ecce6da5bab454c19b44434e6903fd9736a7db52aed4994ac3f0716e9cc8087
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
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000648
  path: data/traits/physiology/unconventional_protein_secretion.yaml
  label: unconventional protein secretion
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, all eight graph nodes and seven edges, two protein examples,
    one qualified laboratory canonical example, definition, evidence, discussions,
    history and affected products.
  selection: One whole microbial eukaryotic secretion record; no edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000648
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected representations and measurements
    reason: Original movies, unselected archive members, raw measurements, most separate
      supplements, 2014/2015/2022 figure pixels, coordinate files and peer-review
      exchanges were not inspected. Failed 2009 full-text acquisition is retained.
  - target: Complete cargo itinerary and universal machinery
    reason: No selective polymerization-to-export mediation, morphology-to-export
      mediation, direct CUPS–TGN fusion, universal Vps4 requirement or shared machinery
      across all secretion routes is established.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000648
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000648
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000648
  command: uv run --offline python .temp/causal-20261210/inspect_cups_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock remain intact; exactness changes are target-only.
  target_ids:
  - traitmech:000648
  command: uv run --offline python .temp/causal-20261210/verify_cups_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty native objects, actual library receipts and fourteen short excerpts
    verified. Earlier failed acquisition and candidate assessments remain preserved.
  target_ids:
  - traitmech:000648
  command: uv run --offline python .temp/causal-20261210/verify_cups_sources_v3.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, directed graph, predicate semantics, evidence snippets,
    grounding, anchors and corpus compatibility passed. V1 coverage and V2 quotation
    findings were corrected in the retained V3 candidate.
  target_ids:
  - traitmech:000648
  command: uv run --offline python .temp/causal-20261210/check_cups_candidate_v3.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both reviewed S288c references passed the live audit with explicit construct
    and assay-taxon limits.
  target_ids:
  - traitmech:000648
  command: uv run --offline python .temp/causal-20261210/run_cups_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1083/jcb.202312120
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/fullTextXML
  accessed_at: '2026-12-13T18:02:43.496247Z'
  support: supports
  summary: Complete native scientific abstract, Introduction, Results, Discussion
    and Methods read, including embedded figure and movie legends. Original pixels,
    movies, separate supplements and raw data not inspected.
  snapshot_sha256: f9067430275c5104d5902dc5e2bafc2f94954df5dee58308183c3c82fa264a65
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.7554/elife.16299
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/fullTextXML
  accessed_at: '2026-12-13T18:02:43.502121Z'
  support: supports
  summary: Complete primary scientific abstract, Introduction, Results, Discussion
    and Methods read, including embedded figure and movie legends. Original pixels,
    movies, raw data and appended peer-review material not assessed.
  snapshot_sha256: 858143a2154505365004a5f220c77840b96f94f1a986fc11f3b8341679f8b7ec
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1083/jcb.201407119
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4274258/fullTextXML
  accessed_at: '2026-12-13T18:02:43.506472Z'
  support: supports
  summary: Complete native scientific abstract, Introduction, Results/discussion and
    Methods read with embedded main-figure legends and supplementary descriptions.
    Original pixels, strain Table S1, separate supplements and raw data not inspected.
  snapshot_sha256: b5fe42c53a9fa27e449fcb28f8e0d9e8b32653f487bce0e289f47bd5c412747b
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.3389/fcell.2022.852028
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9021693/fullTextXML
  accessed_at: '2026-12-13T18:02:43.509816Z'
  support: supports
  summary: Complete native abstract, Introduction, Results, Discussion and Methods
    read, including embedded main-figure legends; separate supplements, original figure
    pixels and raw data not inspected.
  snapshot_sha256: 481d81c4e74c2ba76d75a8a83c4b105ed09ff68b9a45127579578c912fadc181
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.7554/elife.12548
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4720517/fullTextXML
  accessed_at: '2026-12-13T18:02:43.520986Z'
  support: supports
  summary: Complete main scientific abstract, Introduction, all Results, Discussion
    and Methods, including embedded figure/supplement legends and Table 1. No original
    pixels, separate supplements, raw data, PDB coordinates or peer-review exchange
    inspected.
  snapshot_sha256: 825d8a2f53f039b7ef284a72c0d3124b2f3129f8caba4448726db795cce15f1f
- evidence_id: source-6
  kind: primary_source
  reference: source:europepmc:jcb_202312120_fig2.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.526248Z'
  support: supports
  summary: Complete selected native figure visually inspected with matching primary
    JATS context; no movies, other archive members or independent quantitative reanalysis
    claimed.
  snapshot_sha256: 88f4e62a8f7cc8493d4cce65265675d3dc453bb7e5ea4156dab53217c67ac4ed
- evidence_id: source-7
  kind: primary_source
  reference: source:europepmc:jcb_202312120_fig3.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.527855Z'
  support: supports
  summary: Complete selected native figure visually inspected with matching primary
    JATS context; no movies, other archive members or independent quantitative reanalysis
    claimed.
  snapshot_sha256: 5a4b931010b6b5a8af01339f76061820d2bcc65028b4be1337a72e25acebc705
- evidence_id: source-8
  kind: primary_source
  reference: source:europepmc:jcb_202312120_figs1.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.529324Z'
  support: supports
  summary: Complete selected native figure visually inspected with matching primary
    JATS context; no movies, other archive members or independent quantitative reanalysis
    claimed.
  snapshot_sha256: f779098e4d0e847c963632268bbb5b07ba0cf5cd8c9444acbee1a76ee74b0cf5
- evidence_id: source-9
  kind: primary_source
  reference: source:europepmc:jcb_202312120_fig7.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.531120Z'
  support: supports
  summary: Complete selected native figure visually inspected with matching primary
    JATS context; no movies, other archive members or independent quantitative reanalysis
    claimed.
  snapshot_sha256: f4f0a6fa63afeee2f1568170f95dca153ea0ca1b34d161fd7a02c40ae4e822c4
- evidence_id: source-10
  kind: primary_source
  reference: source:europepmc:jcb_202312120_sourcedataf3.pdf
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11867701/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.534635Z'
  support: supports
  summary: Complete one-page source-data PDF visually inspected after local Poppler
    rendering; not all original exposures or replicate measurements.
  snapshot_sha256: b27234e35b493ca9424960ec5e4ff05e7b91ab0bfa5ca4514b453fb47b4dadf2
- evidence_id: source-11
  kind: primary_source
  reference: source:europepmc:elife-16299-fig2.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.536254Z'
  support: supports
  summary: Complete selected native JPEG panels visually inspected with primary JATS
    legend and Methods context; original movies, unselected archive members and raw
    quantitative measurements not reanalyzed.
  snapshot_sha256: a6833d068d953403c07f806b7bc73832310d078af7aef851b5c543838cf27fa0
- evidence_id: source-12
  kind: primary_source
  reference: source:europepmc:elife-16299-fig3.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.537664Z'
  support: supports
  summary: Complete selected native JPEG panels visually inspected with primary JATS
    legend and Methods context; original movies, unselected archive members and raw
    quantitative measurements not reanalyzed.
  snapshot_sha256: ebab998d9e821de3a9d5c3dac0e3910a06472533a624f4d36041df2557da2c16
- evidence_id: source-13
  kind: primary_source
  reference: source:europepmc:elife-16299-fig6.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.539510Z'
  support: supports
  summary: Complete selected native JPEG panels visually inspected with primary JATS
    legend and Methods context; original movies, unselected archive members and raw
    quantitative measurements not reanalyzed.
  snapshot_sha256: 8ba572bef2ff0a0e06b7f4b68982644068f92e5727292ae65010d5f88f511fab
- evidence_id: source-14
  kind: primary_source
  reference: source:europepmc:elife-16299-fig7.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.541627Z'
  support: supports
  summary: Complete selected native JPEG panels visually inspected with primary JATS
    legend and Methods context; original movies, unselected archive members and raw
    quantitative measurements not reanalyzed.
  snapshot_sha256: 565ed30c32677f2212ac3976ba143e66578ba93f6aeeda444843972078deea2c
- evidence_id: source-15
  kind: primary_source
  reference: source:europepmc:elife-16299-fig8.jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4868542/supplementaryFiles
  accessed_at: '2026-12-13T18:02:43.543923Z'
  support: supports
  summary: Complete selected native JPEG panels visually inspected with primary JATS
    legend and Methods context; original movies, unselected archive members and raw
    quantitative measurements not reanalyzed.
  snapshot_sha256: cfbb3e1987df0085fade32034eef71ca9c865693616f698339bf74c3d1a3a479
- evidence_id: source-16
  kind: database
  reference: source:uniprot:P39929-json
  locator: https://rest.uniprot.org/uniprotkb/P39929.json
  accessed_at: '2026-12-13T18:02:43.546289Z'
  support: context_only
  summary: Native identity, gene/locus, taxon, proteome, versioned sequence, functional
    comments, selected GO/InterPro annotations and reference metadata inspected; linked
    structures and all cited experiments not independently reanalyzed.
  snapshot_sha256: 242749cc3354d4ae674a57c3aa12622edbee434137ef363925aa7c95577f3695
- evidence_id: source-17
  kind: database
  reference: source:uniprot:P39531-json
  locator: https://rest.uniprot.org/uniprotkb/P39531.json
  accessed_at: '2026-12-13T18:02:43.547813Z'
  support: context_only
  summary: Native identity, gene/locus, taxon, proteome, versioned sequence, functional
    comments, selected GO/InterPro annotations and reference metadata inspected; linked
    structures and all cited experiments not independently reanalyzed.
  snapshot_sha256: e658e48765e31fe9b5cd30a51ab4d1a1803fe68d7c7145516e6c3172d6874b7a
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR005024-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005024/
  accessed_at: '2026-12-13T18:02:43.549233Z'
  support: context_only
  summary: Complete native family metadata, description, membership examples, hierarchy
    and references inspected; linked primary publications and representative structures
    not independently analyzed through this object.
  snapshot_sha256: 2b735852eaf06188ab56986e18dad3f4c13209ddf8e5bf28e73ba90f01aace03
- evidence_id: source-19
  kind: database
  reference: source:interpro:IPR009976-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009976/
  accessed_at: '2026-12-13T18:02:43.550553Z'
  support: context_only
  summary: Complete native family metadata, description, membership examples, hierarchy
    and references inspected; linked primary publications and representative structures
    not independently analyzed through this object.
  snapshot_sha256: 237d1bb2c1b8cd1fc26d3eb2bfc8f66502a294c657e8ac45752e26489d4de90e
- evidence_id: source-20
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-13T18:02:43.551932Z'
  support: context_only
  summary: 'Complete native taxonomy JSON inspected: active species identity, parent,
    lineage, alternate names, strain-name list and statistics. Identity support only;
    no phenotype inferred from registry membership.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: Distinct soluble export and membrane-cargo delivery
  outcome: supported
  summary: The definition covers yeast soluble-cargo export and Aspergillus Golgi-bypass
    membrane delivery. Golgi bypass after ER entry is not ER bypass, and signal-peptide
    absence alone does not establish secretion. Identifier, definition source, hierarchy
    and PROPOSED status remain unchanged. The yeast representative graph does not
    exhaust the broad phenotype.
  target_ids:
  - traitmech:000648
  evidence_ids:
  - source-2
  - source-3
  - source-4
- assessment_id: assembly
  area: graph
  topic: Snf7 binding and polymer assembly; edges 0–1
  outcome: supported
  summary: Snf7 enables homotypic inter-protomer binding, which supports filament
    assembly in the recombinant system. Core crystallography, activated R52E liposome
    experiments, interface mutants and complementary charge rescue are distinguished
    from native CUPS. GO:0042802 and GO:0051258 preserve molecular-function/process
    identity. L121D sorting is directly tested in 2015 but its polymerization assignment
    cites the unacquired 2009 study. L121P and L121D are not interchangeable. No edge
    asserts direct polymerization-to-export mediation.
  target_ids:
  - traitmech:000648
  evidence_ids:
  - source-5
  - source-16
- assessment_id: snf7-effects
  area: graph
  topic: Snf7 effects on late CUPS maintenance and Acb1 export; edges 2–3
  outcome: supported
  summary: Native 2016 Figures 3 and 7 distinguish early formation from late morphology;
    static tomograms do not establish a complete temporal itinerary. Figure 6 WT rescue
    versus L121D supports a protein contribution to export with n=3, but does not
    test L121D morphology or show matched mutant abundance/folding and a formal pairwise
    p value. Figure 2 snf7 p=0.055 is retained without calling it conventionally significant.
    RO:0004032 leaves direct versus upstream action unresolved. Tags, imaging exclusions
    and photobleaching limits remain explicit.
  target_ids:
  - traitmech:000648
  evidence_ids:
  - source-2
  - source-11
  - source-12
  - source-13
  - source-14
- assessment_id: rcy1-effects
  area: graph
  topic: Rcy1 effects on formation and release; edges 4–5
  outcome: supported
  summary: Native 2025 Figures 2 and 3 show morphology and three cargo-release endpoints
    after RCY1 loss. Residual release and culture-versus-cell sampling remain explicit.
    Larger-blot source data do not supply all biological replicates. Combined v-SNARE
    disruption and Drs2 WT/D560N morphology are separate experiments; Drs2 export
    was not tested because of lysis. Contacts do not prove fusion or cargo transfer.
    Figure 7 panel/legend conflicts remain unresolved. No edge claims morphology mediates
    the export phenotype.
  target_ids:
  - traitmech:000648
  evidence_ids:
  - source-1
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
- assessment_id: endpoint-and-example
  area: evidence
  topic: Controlled extracellular recovery; edge 6 and canonical example
  outcome: supported
  summary: Mild cold cell-wall extraction with leakage controls supports full-length
    Acb1 beyond the plasma membrane, realizing one route within the phenotype. It
    is not direct recovery of intact cargo from culture medium or proof of the final
    crossing reaction. The species-level Saccharomyces example is explicitly WT BY4741
    laboratory background with auxotrophies, not a natural isolate or every-strain
    claim. Species 4932 is independently active in native taxonomy. Figure 8 gold-size
    assignment conflicts between pixels/legend and Methods are retained.
  target_ids:
  - traitmech:000648
  evidence_ids:
  - source-2
  - source-11
  - source-15
  - source-20
- assessment_id: protein-grounding
  area: grounding
  topic: Taxon-agnostic identities with qualified references
  outcome: supported
  summary: Reviewed P39929 and P39531 are explicit S288c references in UP000002311,
    with native entry/sequence versions, lengths and genes; they are not exact resequenced
    assay constructs. IPR005024 and IPR009976 are broader families, so specific Snf7
    and Rcy1 identities remain reviewed label only. No narrower-family absence, SCF
    activity, endosome-to-plasma-membrane route or experimental structure is inferred.
    Protein-reference taxon 559292 is kept distinct from the species phenotype exemplar.
  target_ids:
  - traitmech:000648
  evidence_ids:
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
- assessment_id: provenance
  area: provenance
  topic: Source-aware validation and remaining evidence limits
  outcome: supported
  summary: Twenty native objects represent five primary publications, ten selected
    visual/source-data objects and five database objects. All five main texts and
    ten selected visual objects were inspected, with explicit supplementary and statistical
    limits. Fourteen short excerpt occurrences, actual pending/shared receipts, failed
    acquisition attempts and earlier candidate corrections are retained. Guarded writer,
    per-record and repository history, maintained regeneration, focused protein audit
    and exact-source QC passed. The CUPS papers share investigators; Aspergillus evidence
    is a different route, not independent CUPS replication. This is an author self-review
    of a representative mechanism.
  target_ids:
  - traitmech:000648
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
  - source-19
  - source-20
findings: []
actions: []
links:
- research/unconventional_protein_secretion-causal-sources-2026-12-13.json
- research/unconventional_protein_secretion-causal-research-2026-12-13.md
- history/records/unconventional_protein_secretion/2026-12-13T180702Z-codex-adb5df.yaml
limitations:
- The eight-node/seven-edge graph separates molecular Snf7 assembly from Snf7/Rcy1
  perturbation effects on CUPS morphology and Acb1 export. It does not assert that
  the assembly branch directly mediates export, that CUPS morphology mediates secretion,
  or that a complete linear cargo itinerary is established.
- The phenotype includes both yeast soluble-cargo export and Aspergillus membrane-cargo
  delivery. Golgi bypass after ER entry is different from ER bypass. Signal-peptide
  absence, gene presence, ATG dependence, morphology or protein recovery after lysis
  alone is insufficient. The existing definition, source, identifier, parent and PROPOSED
  status are preserved.
- The 2016 and 2025 studies use BY4741 laboratory derivatives, with the auxotrophic
  background explicit. Main secretion conditions use 25 C cultures and 2% potassium
  acetate starvation; early CUPS morphology and approximately 2.5-hour export are
  separate endpoints. The species-level NCBITaxon:4932 example cites the WT parent
  phenotype and is explicitly a laboratory example, not a natural isolate or a claim
  for every strain.
- Native UniProt taxonomy confirms active Saccharomyces cerevisiae species 4932 independently
  of the phenotype paper. Protein references P39929 and P39531 retain the distinct
  S288c taxon 559292 and proteome UP000002311; their versions are respectively entry
  210/sequence 1 and entry 173/sequence 4. Exact taxon matching between the species
  exemplar and strain protein examples is neither asserted nor required by the maintained
  coverage audit.
- Snf7 P39929 is a 240-residue reference with leucine at residue 121 and a native
  citation to the 2015 primary structural study; Rcy1 P39531 is an 840-residue reference.
  Reference sequences are not the same as all tagged, mutant, truncated or heterologously
  expressed assay constructs. No experimental-structure declaration is added from
  a database cross-reference alone.
- IPR005024 includes distinct Snf7-like subunits and archaeal CdvB; IPR009976 includes
  Sec10, Rcy1 and Pof6. Neither is asserted as exact specific-protein identity. Both
  proteins therefore remain reviewed label only without an exhaustive family-absence
  claim. GO:0042802 identifies homotypic binding and GO:0051258 polymerization. GO:0032456
  specifically describes endosome-to-plasma-membrane recycling and is not substituted
  for CUPS/TGN trafficking.
- RO:0004032 is used for positive protein effects on biological processes while leaving
  upstream versus direct participation unresolved. Locked RO and native Biolink definitions
  were inspected; it is not confused with the process-to-process RO:0002304 or with
  contributes_to used for a molecular-function component. Global mapping ownership
  and ontology lock are preserved.
- The 2015 Snf7 crystals concern residues 12–150 after tag removal. Full-length liposome/TEM/DEER
  experiments use activated R52E and additional substitutions; inter-protomer mutants
  and complementary charge rescue support assembly. Synthetic lipid membranes, MVB
  Mup1 sorting and CUPS secretion are different systems. The modeled superhelix and
  proposed corkscrew cargo-packing sequence are not directly observed secretion steps.
- The 2015 paper directly measures L121D Mup1 sorting but cites the 2009 study for
  its polymerization defect. The 2016 L121D Acb1-rescue comparison shows failure relative
  to wild-type rescue, n=3, without displayed mutant abundance/folding controls or
  a formal pairwise p value. It does not measure L121D CUPS morphology. Neither source
  establishes a selectively isolated polymerization-to-export mediation in these inspected
  experiments.
- The 2016 Figure 2 snf7 deletion mean is lower but its printed p value is 0.055;
  it is not characterized here as conventionally significant. Other ESCRT tests have
  their own statistics. Residual export, biological replicate counts and cell/tomogram
  counts remain distinct; quantitative values are not independently recalculated.
- Mild cold sorbitol-buffer cell-wall extraction with Cof1 and Bgl2 controls supports
  Acb1 outside the plasma membrane. It is not direct recovery of intact Acb1 from
  culture medium. Harsh extraction, 37 C exposure, DMSO and osmosensitive mutants
  can invalidate the assay. A roughly one-percent endpoint in one protocol is not
  a universal secretion yield.
- Snf7 loss preserves early Grh1 compartment formation but impairs later stability.
  Tagged Snf7 can be dominant negative; coexpression with untagged protein gives partial
  rescue, and highly expressing abnormal cells were excluded from some imaging analyses.
  Photobleaching prevented full same-cell tracking. Static CLEM/immunoEM categories
  are not a directly observed temporal sequence. Vps4 is not required for this secretion
  route.
- Native 2016 Figure 8 pixels and legend assign GFP to 15-nm gold and Acb1 to 10-nm
  gold; Methods wording reverses those assignments. This unresolved source discrepancy
  is retained without independent relabeling or particle recounting. Experiment-specific
  2-hour versus 2.5-hour timing is not silently standardized.
- Rcy1 loss and the combined snc1 deletion/snc2-V39A,M42A perturbation reduce normalized
  Acb1, Sod1 and Trx2 recovery with leakage controls. Single v-SNARE deletions do
  not reproduce the same morphology defect. Drs2 depletion was not tested for export
  because of lysis. WT/D560N Drs2 morphology does not establish equal protein abundance,
  a directly measured catalytic rate or a secretion defect.
- The 2025 Figure 3 source-data PDF contains larger blots and boxed crops, not all
  independent biological-replicate raw data. The inspected 2025 Figure 7 A/B headers
  and Results identify Drs2 then Tlg2, but its legend reverses them and panel B has
  an inconsistent merged-row label. The native text also contains a directionally
  inconsistent absence-essential phrase; the data-based direction is retained. SNARE
  reporters at genomic loci use the Sed5 promoter. Contacts are not proof of direct
  fusion or cargo transfer.
- The 2014 study primarily measures CUPS formation and recovery, not complete Acb1
  export. COPII/COPI effects during formation differ from COPI effects upon refeeding.
  Atg8/Atg9 absence from stable structures does not rule out transient recruitment.
  The independent strain table and original pixels were not acquired; later BY4741
  identity is not retroactively assigned to all earlier experiments.
- The Aspergillus 2022 route uses engineered PmaA/PalI membrane cargoes, conditional
  repression and route-specific COPII dependencies. Residual or minority-cell effects
  limit broad independence claims. Native thiamine-dose descriptions conflict between
  10–20 micromolar and 10 millimolar; no exact dose is propagated. Original figures,
  strain Table S1, separate supplements and raw data were not inspected.
- Twenty selected native objects comprise five publication JATS files, nine native
  figure images, one native source-data PDF and five database objects. Ten selected
  figure/source-data objects were inspected visually; the entire one-page PDF was
  rendered and viewed. Archive containers and local reading derivatives are not independent
  primary studies. Other 2025 and 2016 archive members, movies and raw measurements
  were not inspected.
- Full main scientific text was read for all five selected papers, including embedded
  legends; separate supplements and peer-review exchanges were not uniformly inspected.
  The 2014 license is CC-BY-NC-SA-3.0 with its original first-six-month wording preserved.
  Rights remain unknown for separately selected objects where no independent license
  was verified.
- Actual library receipts determine shared versus pending status. Failed catalog gets
  do not prove remote absence. Preserved acquisition failures include the older 2009
  XML/server, publisher PDF and Elsevier authentication attempts; the 2025 publisher/PMC
  PDF attempts include HTML challenge responses that were not treated as PDFs. A 2016
  archive retry and 2015/2022 XML retries preserve earlier attempts. NCBI taxonomy
  served a browser challenge and was not bypassed; an independent native UniProt registry
  supplied species identity.
- The first private draft had no cited canonical organism and its coverage check failed.
  The second draft adds a directly measured, qualified WT laboratory example after
  independent species verification, but its snippet audit flags a four-character quotation
  as unsupportive. The third draft replaces only that quotation with an explicit native
  Snf7 assembly statement; all earlier drafts, failed checks and source bundles are
  preserved. Metadata-only normalization retains original acquisition identifiers/titles/request
  parameters. No scientific source bytes were edited.
- CBORG Tavily, Valency and Context7 quota failures are preserved; web search, native
  public sources and the configured library CLI were used. No paid provider call,
  independent scientific sign-off, PR or merge is claimed. The whole-corpus goal remains
  open.
tags:
- microbiology
- unconventional-secretion
- yeast
- primary-evidence
```
