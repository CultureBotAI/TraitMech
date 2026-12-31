# Ribophagy: conditional Rpl12 cargo-adaptor mechanism in budding yeast

- Review: 20261214T052754Z-ribophagy-rpl12-adaptor
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T04:11:41Z
- Finished UTC: 2026-12-14T05:27:54Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative Rpl12 cargo-adaptor branch while distinguishing direct association, graded reporter turnover, source-specific pathway terminology and unresolved receptor relationships.

## Scope And Provenance

Whole record and every four-node/three-edge graph element assessed, with one reviewed protein reference, one laboratory example, all seven fresh excerpt occurrences, discussions, history and generated products. Two legacy citations retain historical abstract-only scope.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 50c0ecb97c63ba4770705b5258873dbfd7490a11.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000641 | data/traits/physiology/ribophagy.yaml | maintained | ribophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000641 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000641 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000641 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000641 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000641 | Twelve native objects, actual publication receipts and seven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000641 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000641 | One reviewed S288c Rpl12a reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Selective macroautophagic ribosome turnover

identity: supported. Targets: traitmech:000641.

Fresh yeast evidence supports selective turnover of mature ribosomes/subunits. GO:0034517 names the macro process rather than an exact organismal phenotype. Historical 60S ubiquitin regulation and the Minami source-attributed Rsa1 terminology are retained without universal Ubp3 dependence or an untested epistasis bridge. The definition and its original citation remain unchanged.

### Rpl12 enables cargo-adaptor activity; edge 0

graph: supported. Targets: traitmech:000641.

Figure 1 and Extended Data Figure 1 combine distinct discovery, two-hybrid, coimmunoprecipitation and recombinant-partner assays. TF/SUMO and untagged Atg8 controls support direct association; Atg11 CC4 has recombinant-fragment evidence. P3/E21 perturbation impairs association while tested classical AIM substitutions do not. These results do not provide equilibrium affinity or intact native membrane reconstitution. The Figure 1e atg8 versus Table 5 BY4741 discrepancy limits exact-stock assignment and remains explicit.

### Adaptor activity contributes within turnover; edge 1

graph: supported. Targets: traitmech:000641.

WT and P3N/E21L plasmids rescue the growth defect of the tagged/depleted background but differ in machinery association and reporter processing under the tested starvation regime. Residual mutant signal and growth impairment even without IAA preclude an unconditional absence or native universal necessity claim. RO:0002418 captures contribution within the process without sufficiency. Microscopy atg15 stocks and processing assays remain distinct.

### Controlled reporter turnover supports the phenotype bridge; edge 2

graph: supported. Targets: traitmech:000641.

Ribosomal GFP reporters, native protein/rRNA loss, Atg1/Pep4/Rny1 controls and other-autophagy comparisons support bounded selective turnover. WT-normalized free/total GFP is not percent total cargo degraded; native proteins and rRNA use different times. pep4 APEX and atg15 fluorescence stabilize cargo and are not the normal processing strains. Polysome similarity is not proof of all translation functions being unchanged. These limits preclude complete ribosome mass balance or a universal route claim.

### A qualified YT25 BY4741 example

evidence: supported. Targets: traitmech:000641.

All 152 Table 5 strain entries were read. YT25 is BY4741 Rpl10-GFP::KanMX6, matching Figure 2h WT processing after 0.5 mM IAA for 2 h then 6 h SD-N, with routine culture at 30 C. The genotype is distinct from AID/rescue, atg15 microscopy and pep4 APEX stocks. Table 5 YT147-150 phosphomimetic labels conflict with main descriptions and are not repaired by assumption. Reporter phenotype does not establish natural prevalence or independent stock authentication.

### Rpl12 reference identity is separate from function and process

grounding: supported. Targets: traitmech:000641.

Native reviewed P0CX53 entry110/sequence1 supplies the 165-residue S288c RPL12A/YEL054C reference, taxon559292 and proteomeUP000002311; the focused live audit passes. P3/E21/S79/S101 match full-sequence numbering. Paralog cross-references and initiator methionine processing do not authenticate engineered stocks or shift numbering. IPR000911 is a broad ribosomal family rather than an exact eukaryotic receptor function identity, supporting a reviewed label-only choice without exhaustive absence claims. GO activity and process identities remain separate.

### Historical regulation and phosphorylation remain qualified

evidence: supported. Targets: traitmech:000641.

The complete 2014 primary text, all main/supplemental pages and strain/plasmid tables support conditional Ltn1/Ubp3 regulation, partial K74/K75 rescue and corrected per-protein normalization. Minami complete main text and Methods support partial Rsa1 dependence with Hit1/lysate binding limits; its original images/supplement remain unseen. No Rpl12-Rsa1 epistasis is established. Chen Atg1 is affinity-isolated from yeast, 2A retains recombinant CC4 binding, and 2D enhancement occurs under starvation. Official HTML corroborates S174 versus main S101 wording. Source construct/kinase-antibody and strain discrepancies are retained instead of converted into extra edges.

### Native sources and exact-source validation

provenance: supported. Targets: traitmech:000641.

Twelve native objects represent three primary studies and five registry responses, with two unchanged cached objects reused. Seven fresh excerpt occurrences verify in the separately frozen reading-order extraction after the layout view interleaved a neighboring column; Chen PDF-derived excerpts retain native hash, visual scope and unresolved production-version limits. Two legacy citations remain historical. Actual publication counts are {'pending': 11, 'shared': 1}; pending is not shared. Guarded writing, both histories, maintained regeneration, target-scoped products and full exact-source QC pass. Original rights, access, rendering and stage-specific inspection limits remain explicit. This is author self-review with PROPOSED status retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1083/jcb.201308139; https://pmc-oa-opendata.s3.amazonaws.com/PMC3998797.1/PMC3998797.1.xml?md5=79a8529508daf6d508589cb4e2387fd0 | supports | Native identity/license, scientific abstract and separate precis, complete Introduction, all four Results/discussion subsections, all five main-figure captions, complete Methods, both tables, acknowledgments and conflict statement read. Original figure pixels, separate supplementary PDF, raw data and exact stock sequences remain uninspected. |
| source-2 | doi:10.1083/jcb.201308139; https://pmc-oa-opendata.s3.amazonaws.com/PMC3998797.1/PMC3998797.1.pdf?md5=213cd36cd817bd353bf7d933cdea58ba | supports | Complete nine-page original main PDF visually inspected, including all scientific main text, Figures 1-5, both tables, Methods and references. Native JATS text independently supplies the full reading view. Exact stock sequences and raw images remain uninspected. |
| source-3 | source:riboph-ossareh2014supp:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC3998797.1/supp_jcb.201308139_JCB_201308139_sm.pdf?md5=2e98be4121b87288e0164bdeb61ae05a | supports | Complete three-page original supplemental PDF visually inspected, including every panel and caption of Figures S1-S3. Original source remains unchanged. No raw-image quantification or stock authentication. |
| source-4 | doi:10.1016/j.jbc.2025.108554; https://pmc-oa-opendata.s3.amazonaws.com/PMC12152620.1/PMC12152620.1.xml?md5=e5d583146e19874dc4f70618ce3040a0 | supports | Complete native scientific main text, all seven main-figure captions, complete seventeen-subsection Methods and scientific back matter read. No original figure pixels, separate supplement, raw data or stock sequences inspected. |
| source-5 | doi:10.1038/s41556-024-01598-2; https://www.wzbio.com.cn/uploads/soft/20250606/1749197906.pdf | supports | Microbial main Results, their methods and Discussion assessed; all main yeast Figures 1-4, Extended Data Figures 1-5 and complete six-page reporting summary visually inspected in the retained 41-page public-hosted publisher-layout copy. Animal Results/figures are not comprehensively assessed; separate source data and strain workbook remain uninspected. |
| source-6 | source:riboph-chen2025tables:original; https://static-content.springer.com/esm/art%3A10.1038%2Fs41556-024-01598-2/MediaObjects/41556_2024_1598_MOESM2_ESM.xlsx | supports | Read-only original XLSX inspection: four visible sheet structures decoded; every nonempty cell in Supplementary_Table_5 read (154 nonempty rows, 152 strain entries). Proteomic Tables 1-3 were not scientifically reviewed; no formulas, recalculation, source edits or visual-layout review. |
| source-7 | source:riboph-chen2025html:publisher; https://www.nature.com/articles/s41556-024-01598-2.pdf | supports | Read official citation metadata, scientific abstract, all Extended Data Figure 1-5 captions, rights statement and supplemental-link descriptions. Main Results/Methods body was not available in this response; original pixels were inspected separately in the retained public-hosted PDF. |
| source-8 | source:uniprot:P0CX53-json; https://rest.uniprot.org/uniprotkb/P0CX53.json | context_only | Native identity, aliases, entry/sequence versions, complete sequence/checksum, comments, residue features, reference citation metadata and non-PDB cross-references read; selected structural cross-reference entries inspected. Linked studies, structures and exact experimental stock sequences were not independently acquired through this response. |
| source-9 | source:ols:GO0160247-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247 | context_only | Previously fully inspected native response reused unchanged; current catalog identity, native hash, local-object/record/receipt hashes, publication status and required semantic identity fields reverified for ribophagy. No new remote acquisition or independently authenticated stock claimed. |
| source-10 | source:ols:GO0034517-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0034517 | context_only | Complete native OLS term response read and compared with the retained locked GO term: active identity, label, definition, namespace, empty synonym list, definition citations and links. Hierarchy endpoints and cited studies were not independently fetched through this response. |
| source-11 | source:uniprot-taxonomy:4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Previously fully inspected native response reused unchanged; current catalog identity, native hash, local-object/record/receipt hashes, publication status and required semantic identity fields reverified for ribophagy. No new remote acquisition or independently authenticated stock claimed. |
| source-12 | source:interpro:IPR000911-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000911/ | context_only | Complete native family response read: identity, hierarchy, descriptions, member databases, GO annotations, literature metadata, overlaps and cross-reference summaries. Cited papers and protein/structure endpoints were not independently acquired through this response. |

## Limits And Additional Notes

- One representative budding-yeast Rpl12 branch is covered. Protein identity, cargo-adaptor activity, selective macroautophagic process and microbial phenotype are distinct. GO:0034517 does not replace the organismal trait as an exact synonym. Definition, definition source, hierarchy, identifier and PROPOSED status are unchanged. Two legacy citations, Kraft 2008 and Huang 2015, retain historical abstract-only scope without fresh reacquisition.
- The 2014 original scientific JATS, complete Methods, all nine main PDF pages, all three supplemental pages, 19 strain rows and four plasmid rows were inspected. Source canaries are stage-specific: later PDF/supplement inspections extend earlier text-only limits. Rpl3 and Mex67 are each normalized to their own initial abundance; the corrected text canary supersedes an earlier private normalization interpretation. LTN1 loss rescues the ubp3 delay, and K74/K75 substitution provides partial relief with residual modification. Denaturing capture supports covalent modification, not purified enzyme reconstitution. The unidentified receptor in the 2014 model is not automatically Rpl12. RING-mutant unequal loading, reused versus new experiments, marker spelling and Poppler Invalid Font Weight diagnostics remain retained.
- The 2025 Minami original JATS was read completely for scientific main text, seven main-figure captions and seventeen Methods subsections. Original figure pixels, supplementary DOCX, raw data and stock sequences remain uninspected. Rsa1-dependent turnover is partial: about 38 percent versus 11 percent Rpl25 reporter cleavage in WT versus rsa1 at 6 h. Equal culture-volume blots are not protein-standardized; two biochemical experiments differ from four qPCR replicates. Mature rRNA loss does not establish nuclear cargo or complete mass balance. Rsa1 is purified with Hit1, Atg8 comes from bacterial lysate, and Rpl8/Y144EDV assignments are modeled. CDC48 Tet-off is not complete deletion. Rny1 catalytic activity, RNA crowding and C-terminal anchoring have distinct evidence; sugar ligand, traffic and crowding mechanisms remain unresolved. Preserve construct, medium and excitation/emission wording discrepancies.
- The Chen 2025 primary paper was obtained as an intact 41-page public-hosted publisher-layout PDF from the observed wzbio.com.cn URL. The first page retains a placeholder online date and lacks final journal pagination, leaving exact production stage unresolved. The Nature PDF endpoint returned HTML, not PDF; its original bytes and actual text/html representation are separately registered. Official metadata establishes Nature Cell Biology 27, 477-492, online February 11 2025, and corroborates the Extended Data Figure 4 S79/S174 wording. Configured Springer access did not yield a full-text body endpoint. No open license, publisher-TDM delivery, authenticated browser access, paywall bypass or final-PDF byte identity is claimed.
- The Chen yeast Results, relevant yeast Methods and Discussion were read. All main yeast Figures 1-4, Extended Data Figures 1-5 and the full six-page reporting summary were visually inspected on PDF pages 3,4,6,7,23-28,36-41. Other figures and most animal Results were not comprehensively assessed. The original official XLSX has four visible sheets; every nonempty cell of Table 5 was read, totaling 154 nonempty rows including title/header and 152 strain entries. Proteomic Tables 1-3 were structurally decoded but not scientifically reanalysed. No formula recalculation, spreadsheet editing, visual-layout review, source-data reanalysis or exact stock sequence verification was performed. Earlier PDF canary limits are explicitly extended by the later workbook assessment.
- Rpl12 machinery association combines lysate discovery, two-hybrid, cell coimmunoprecipitation and recombinant capture. TF/SUMO and untagged Atg8 controls support direct association; Atg11 CC4 fragment capture is distinct from a full native complex or equilibrium affinity. P3/E21 perturbations impair association; tested canonical AIM substitutions do not. AID tagging/depletion affects growth even without IAA. WT and P3N/E21L rescue growth while differing in ribosomal turnover, with residual mutant processing. atg15-deleted fluorescence and pep4-deleted APEX stabilize cargo and differ from normal reporter cleavage. Free/(free plus fusion) GFP ratios are WT-normalized, not percent all ribosomes degraded. Native proteins use 12 h and rRNA 6 h. Polysome similarity does not prove every translation function unaffected; other-autophagy controls use distinct timing.
- Atg1 is affinity-isolated from yeast for kinase assays rather than a homogeneous recombinant two-partner preparation. S79/S101 substitutions and kinase-dead controls support regulated phosphorylation, but recombinant Atg11 CC4 still binds 2A. Enhanced 2D processing during starvation does not establish starvation-independent sufficiency. Preserve official/copy S174 versus S101, E21 amino-acid wording, reversed mutant labels, outer versus inner ribosome-surface wording, antithiophosphate catalog differences and purification-buffer wording. Table 5 YT2/3 BY4741 conflicts with Figure 1e atg8 deletion; YT75/YT91 duplicate a 2A genotype; YT147-150 phosphomimetic plasmid/reporter labels conflict with main descriptions. These are not silently corrected or promoted into additional causal edges.
- The qualified YT25 example is BY4741 Rpl10-GFP::KanMX6, matching the Figure 2h WT reporter configuration. The BY4741 background is MATa his3 deletion1 leu2 deletion0 met15 deletion0 ura3 deletion0. The reported schedule is 0.5 mM IAA for 2 h followed by 6 h nitrogen starvation, with routine culture at 30 C. It is distinct from AID/rescue and proteolysis-blocked stocks. The reporting summary dated November 30 2024 reports no exclusions or sample-size calculation, normality assumed, two or three independent experiments, and no blinding except MS. No natural prevalence or independent stock authentication is established.
- Native P0CX53 entry110/sequence1 is reviewed RPL12A/YEL054C from S288c, taxon559292 and proteomeUP000002311, with 165 residues and confirmed P3/E21/S79/S101. Full-sequence numbering is retained despite initiator methionine processing. Paralog cross-references do not authenticate experimental stocks. IPR000911 is the broad uL11 family, spanning bacterial/archaeal and eukaryotic proteins; its child/domain identities are not a eukaryotic ribophagy-receptor-specific identity. A reviewed label-only choice does not assert exhaustive absence of a narrower term. GO:0160247 and species taxonomy4932 are unchanged cached objects with fresh catalog/hash/receipt checks. Database annotation citing Chen is not independent replication.
- Twelve native objects comprise seven representations of three primary studies and five registry responses; two registry objects are reused. Seven fresh excerpt occurrences total four words from the 2014 study, four from Minami 2025 and eighteen from Chen 2025. Chen excerpts are verified in a separately frozen reading-order extraction after the layout view interleaved a neighboring column; the expected word tally was corrected from nineteen to eighteen without changing any excerpt. The derived text remains linked to the retained native PDF and its selected visual inspection. Repeated representations are not independent studies. Actual library receipts distinguish durable local import from successful Drive publication; pending is never called shared. Empty list and failed get do not prove remote absence. HTML artifact classification occurred after its earlier catalog-checked DOI/pdf acquisition and does not falsely claim a new retrieval.
- Bounded web discovery and retained CBORG Tavily/Valency/Context7 budget failures do not establish exhaustive literature or correction-notice clearance. The secondary 2026 editorial supplied a discovery lead, not independent experimental evidence. No paid research, author contact, independent scientific sign-off, PR or merge is claimed. Rpl12, Rsa1 and historical ubiquitin pathways have no newly established epistasis here; no universal receptor inventory, complete ribosome mass balance or whole-literature closure is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T052754Z-ribophagy-rpl12-adaptor
kind: record
repository: culturebotai/TraitMech
title: 'Ribophagy: conditional Rpl12 cargo-adaptor mechanism in budding yeast'
started_at: '2026-12-14T04:11:41Z'
finished_at: '2026-12-14T05:27:54Z'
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
summary: Assess a representative Rpl12 cargo-adaptor branch while distinguishing direct
  association, graded reporter turnover, source-specific pathway terminology and unresolved
  receptor relationships.
source:
  git_revision: 50c0ecb97c63ba4770705b5258873dbfd7490a11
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
    sha256: 09514ae31e431c13f9803d1bdf20347505c3f0b99d977f34a26e193509c36b1f
    role: context
  - path: app/dashboard/priority.json
    sha256: f5b725d8b2328c583d7a5a09df74a4d481b9d2bb848cba2b3adbc20615072f37
    role: context
  - path: app/discussions/data.js
    sha256: 997ba6df4cf49eef992e44ba8c315c3fe7fa9e1d76659c0d6e06d9a818f0da54
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/ribophagy.yaml
    sha256: 11d813173991f55256b5698c692da883de9d76146bc8ceeec2f7c23a77d66c73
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
  - path: history/records/ribophagy/2026-12-14T050646Z-codex-b84349.yaml
    sha256: bb5a0cc61765908f0d5f6911067426c6523e38cb49b1df307ba3a9802d9da955
    role: context
  - path: pages/browse.html
    sha256: c1489bcf2138d84bf3ba0010228a3b2ba49ef98b3d98ba68f82492975d9404ce
    role: context
  - path: pages/category/physiology.html
    sha256: e47e7159b30565281cf4e875eee22ab06d3a35acd575639b2dadb13c0cb9ab2e
    role: context
  - path: pages/data/traits.json
    sha256: 05c37ad98268804f8d277aad72b65ddc61afb1a53ae97b5cd11bfd1610b7b322
    role: context
  - path: pages/traits/physiology/ribophagy.html
    sha256: d9051f232b2afc6401972da0df036f25f1584fdbf17090354695aa172ebc44e0
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ccc97410cd743705d78891a7b53a9ce490c8c0fdde8a90a2d1f88b5f245ef32a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: bf67b02aeab931e4afad1dc647585e50fcd9392ca8db84204296d6ed2abf88a1
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 562a0aa05a686326dbf61a807881ca363b403af411013badf2397c6c38dfdd07
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f0885e383144e7e0201bb9d4daa922d2ad77593a6d7e5ba5c98cd2642ed7558b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 0a974acd1e6ecab27b0f3437eab15e0e234e59be35c374047023ba50e6df3917
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 09e6e92ce510b1b8cddbb91732bcb88904024315a65953e72d2cfd4660276215
    role: context
  - path: research/ribophagy-causal-research-2026-12-14.md
    sha256: 3be0190523b727cd68384dc3b135d1933c2bb9b669a287123aaa82b1a3099dbf
    role: context
  - path: research/ribophagy-causal-sources-2026-12-14.json
    sha256: 4609bb19a687edf6a207ac2c485ec97c0a3a36b46e3a02c8cab8c6d1fa2b7bf8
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
- target_id: traitmech:000641
  path: data/traits/physiology/ribophagy.yaml
  label: ribophagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and every four-node/three-edge graph element assessed,
    with one reviewed protein reference, one laboratory example, all seven fresh excerpt
    occurrences, discussions, history and generated products. Two legacy citations
    retain historical abstract-only scope.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000641
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Legacy source reacquisition
    reason: Kraft 2008 definition source and Huang 2015 bulk-autophagy boundary citation
      remain unchanged without fresh acquisition.
  - target: Uninspected primary material
    reason: Minami original figure pixels and supplement; Chen raw source data, proteomic
      Tables 1-3, exact stock sequences and most animal Results; exact final-publisher
      PDF production identity.
  - target: Unrepresented mechanisms
    reason: No additional Atg1 phosphorylation edge, Rpl12-Rsa1-Ubp3 epistasis, universal
      receptor inventory, whole-ribosome mass balance or natural prevalence.
  - target: Comprehensive surveillance
    reason: Bounded discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000641
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000641
  command: uv run --offline python .temp/causal-20261210/inspect_riboph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000641
  command: uv run --offline python .temp/causal-20261210/verify_riboph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twelve native objects, actual publication receipts and seven bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000641
  command: uv run --offline python .temp/causal-20261210/verify_riboph_sources_v3.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000641
  command: uv run --offline python .temp/causal-20261210/check_riboph_candidate_v3.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Rpl12a reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000641
  command: uv run --offline python .temp/causal-20261210/run_riboph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1083/jcb.201308139
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3998797.1/PMC3998797.1.xml?md5=79a8529508daf6d508589cb4e2387fd0
  accessed_at: '2026-12-14T04:56:02.101255Z'
  support: supports
  summary: Native identity/license, scientific abstract and separate precis, complete
    Introduction, all four Results/discussion subsections, all five main-figure captions,
    complete Methods, both tables, acknowledgments and conflict statement read. Original
    figure pixels, separate supplementary PDF, raw data and exact stock sequences
    remain uninspected.
  snapshot_sha256: a378450cc7ed7d0cdc6930fc5787db78f1898452a3dbf47c057bd76e5991eb48
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1083/jcb.201308139
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3998797.1/PMC3998797.1.pdf?md5=213cd36cd817bd353bf7d933cdea58ba
  accessed_at: '2026-12-14T04:56:02.117133Z'
  support: supports
  summary: Complete nine-page original main PDF visually inspected, including all
    scientific main text, Figures 1-5, both tables, Methods and references. Native
    JATS text independently supplies the full reading view. Exact stock sequences
    and raw images remain uninspected.
  snapshot_sha256: 13f3074b0d6a1ba820814e3ab782b6a454df58133528440a6c28272000719c05
- evidence_id: source-3
  kind: primary_source
  reference: source:riboph-ossareh2014supp:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3998797.1/supp_jcb.201308139_JCB_201308139_sm.pdf?md5=2e98be4121b87288e0164bdeb61ae05a
  accessed_at: '2026-12-14T04:56:02.124499Z'
  support: supports
  summary: Complete three-page original supplemental PDF visually inspected, including
    every panel and caption of Figures S1-S3. Original source remains unchanged. No
    raw-image quantification or stock authentication.
  snapshot_sha256: 988dc2e90ad84fce4e59c74e3eb1eaca64b1e4cd3517008dc47af7cc3fcd91cb
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1016/j.jbc.2025.108554
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12152620.1/PMC12152620.1.xml?md5=e5d583146e19874dc4f70618ce3040a0
  accessed_at: '2026-12-14T04:56:02.126214Z'
  support: supports
  summary: Complete native scientific main text, all seven main-figure captions, complete
    seventeen-subsection Methods and scientific back matter read. No original figure
    pixels, separate supplement, raw data or stock sequences inspected.
  snapshot_sha256: 846f84d66ea129c018be9ea5a5528cec0ef1b99f78e2347c88f324e986baff0b
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1038/s41556-024-01598-2
  locator: https://www.wzbio.com.cn/uploads/soft/20250606/1749197906.pdf
  accessed_at: '2026-12-14T04:56:02.168208Z'
  support: supports
  summary: Microbial main Results, their methods and Discussion assessed; all main
    yeast Figures 1-4, Extended Data Figures 1-5 and complete six-page reporting summary
    visually inspected in the retained 41-page public-hosted publisher-layout copy.
    Animal Results/figures are not comprehensively assessed; separate source data
    and strain workbook remain uninspected.
  snapshot_sha256: aed981ef9b663a1af14807954b7c4bafa1a1610113a6412c448e51bf968ce7bf
- evidence_id: source-6
  kind: primary_source
  reference: source:riboph-chen2025tables:original
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41556-024-01598-2/MediaObjects/41556_2024_1598_MOESM2_ESM.xlsx
  accessed_at: '2026-12-14T04:56:02.173544Z'
  support: supports
  summary: 'Read-only original XLSX inspection: four visible sheet structures decoded;
    every nonempty cell in Supplementary_Table_5 read (154 nonempty rows, 152 strain
    entries). Proteomic Tables 1-3 were not scientifically reviewed; no formulas,
    recalculation, source edits or visual-layout review.'
  snapshot_sha256: 0111fab10ba89f13a4e4f0055618ebb0fb8a940b972aae75d78174d1036fc935
- evidence_id: source-7
  kind: primary_source
  reference: source:riboph-chen2025html:publisher
  locator: https://www.nature.com/articles/s41556-024-01598-2.pdf
  accessed_at: '2026-12-14T04:56:02.177212Z'
  support: supports
  summary: Read official citation metadata, scientific abstract, all Extended Data
    Figure 1-5 captions, rights statement and supplemental-link descriptions. Main
    Results/Methods body was not available in this response; original pixels were
    inspected separately in the retained public-hosted PDF.
  snapshot_sha256: 85138537291d84a411d83accfb91e8ba35d96d8d2cc5f56034ee2f820808ae62
- evidence_id: source-8
  kind: database
  reference: source:uniprot:P0CX53-json
  locator: https://rest.uniprot.org/uniprotkb/P0CX53.json
  accessed_at: '2026-12-14T04:56:02.178507Z'
  support: context_only
  summary: Native identity, aliases, entry/sequence versions, complete sequence/checksum,
    comments, residue features, reference citation metadata and non-PDB cross-references
    read; selected structural cross-reference entries inspected. Linked studies, structures
    and exact experimental stock sequences were not independently acquired through
    this response.
  snapshot_sha256: e2327e588f85d5b67ceebb228e7dc9bf94d9f8407234539ebb289e557c76db9f
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0160247-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247
  accessed_at: '2026-12-14T04:56:02.179440Z'
  support: context_only
  summary: Previously fully inspected native response reused unchanged; current catalog
    identity, native hash, local-object/record/receipt hashes, publication status
    and required semantic identity fields reverified for ribophagy. No new remote
    acquisition or independently authenticated stock claimed.
  snapshot_sha256: e5c026d2b999a33ef46f1df9e41b5fc0608c0d1a4181bf20659ed493dd0c617c
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0034517-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0034517
  accessed_at: '2026-12-14T04:56:02.180286Z'
  support: context_only
  summary: 'Complete native OLS term response read and compared with the retained
    locked GO term: active identity, label, definition, namespace, empty synonym list,
    definition citations and links. Hierarchy endpoints and cited studies were not
    independently fetched through this response.'
  snapshot_sha256: 8fa248deb192e763900d8ba5747d824686205e8fc7d0af34d118983e0cdf5f8a
- evidence_id: source-11
  kind: database
  reference: source:uniprot-taxonomy:4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T04:56:02.181142Z'
  support: context_only
  summary: Previously fully inspected native response reused unchanged; current catalog
    identity, native hash, local-object/record/receipt hashes, publication status
    and required semantic identity fields reverified for ribophagy. No new remote
    acquisition or independently authenticated stock claimed.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR000911-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000911/
  accessed_at: '2026-12-14T04:56:02.182284Z'
  support: context_only
  summary: 'Complete native family response read: identity, hierarchy, descriptions,
    member databases, GO annotations, literature metadata, overlaps and cross-reference
    summaries. Cited papers and protein/structure endpoints were not independently
    acquired through this response.'
  snapshot_sha256: fa0a371d2998096bea8211d63aeeb0b0b929c5776ead86b96e1ca8601b449669
assessments:
- assessment_id: identity
  area: identity
  topic: Selective macroautophagic ribosome turnover
  outcome: supported
  summary: Fresh yeast evidence supports selective turnover of mature ribosomes/subunits.
    GO:0034517 names the macro process rather than an exact organismal phenotype.
    Historical 60S ubiquitin regulation and the Minami source-attributed Rsa1 terminology
    are retained without universal Ubp3 dependence or an untested epistasis bridge.
    The definition and its original citation remain unchanged.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - source-1
  - source-4
  - source-5
  - source-10
- assessment_id: adaptor
  area: graph
  topic: Rpl12 enables cargo-adaptor activity; edge 0
  outcome: supported
  summary: Figure 1 and Extended Data Figure 1 combine distinct discovery, two-hybrid,
    coimmunoprecipitation and recombinant-partner assays. TF/SUMO and untagged Atg8
    controls support direct association; Atg11 CC4 has recombinant-fragment evidence.
    P3/E21 perturbation impairs association while tested classical AIM substitutions
    do not. These results do not provide equilibrium affinity or intact native membrane
    reconstitution. The Figure 1e atg8 versus Table 5 BY4741 discrepancy limits exact-stock
    assignment and remains explicit.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - source-5
  - source-6
  - source-9
- assessment_id: process-contribution
  area: graph
  topic: Adaptor activity contributes within turnover; edge 1
  outcome: supported
  summary: WT and P3N/E21L plasmids rescue the growth defect of the tagged/depleted
    background but differ in machinery association and reporter processing under the
    tested starvation regime. Residual mutant signal and growth impairment even without
    IAA preclude an unconditional absence or native universal necessity claim. RO:0002418
    captures contribution within the process without sufficiency. Microscopy atg15
    stocks and processing assays remain distinct.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - source-5
  - source-6
- assessment_id: phenotype
  area: graph
  topic: Controlled reporter turnover supports the phenotype bridge; edge 2
  outcome: supported
  summary: Ribosomal GFP reporters, native protein/rRNA loss, Atg1/Pep4/Rny1 controls
    and other-autophagy comparisons support bounded selective turnover. WT-normalized
    free/total GFP is not percent total cargo degraded; native proteins and rRNA use
    different times. pep4 APEX and atg15 fluorescence stabilize cargo and are not
    the normal processing strains. Polysome similarity is not proof of all translation
    functions being unchanged. These limits preclude complete ribosome mass balance
    or a universal route claim.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - source-5
  - source-6
  - source-7
- assessment_id: laboratory-example
  area: evidence
  topic: A qualified YT25 BY4741 example
  outcome: supported
  summary: All 152 Table 5 strain entries were read. YT25 is BY4741 Rpl10-GFP::KanMX6,
    matching Figure 2h WT processing after 0.5 mM IAA for 2 h then 6 h SD-N, with
    routine culture at 30 C. The genotype is distinct from AID/rescue, atg15 microscopy
    and pep4 APEX stocks. Table 5 YT147-150 phosphomimetic labels conflict with main
    descriptions and are not repaired by assumption. Reporter phenotype does not establish
    natural prevalence or independent stock authentication.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - source-5
  - source-6
  - source-11
- assessment_id: grounding
  area: grounding
  topic: Rpl12 reference identity is separate from function and process
  outcome: supported
  summary: Native reviewed P0CX53 entry110/sequence1 supplies the 165-residue S288c
    RPL12A/YEL054C reference, taxon559292 and proteomeUP000002311; the focused live
    audit passes. P3/E21/S79/S101 match full-sequence numbering. Paralog cross-references
    and initiator methionine processing do not authenticate engineered stocks or shift
    numbering. IPR000911 is a broad ribosomal family rather than an exact eukaryotic
    receptor function identity, supporting a reviewed label-only choice without exhaustive
    absence claims. GO activity and process identities remain separate.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - source-8
  - source-12
  - source-9
  - source-10
- assessment_id: context
  area: evidence
  topic: Historical regulation and phosphorylation remain qualified
  outcome: supported
  summary: The complete 2014 primary text, all main/supplemental pages and strain/plasmid
    tables support conditional Ltn1/Ubp3 regulation, partial K74/K75 rescue and corrected
    per-protein normalization. Minami complete main text and Methods support partial
    Rsa1 dependence with Hit1/lysate binding limits; its original images/supplement
    remain unseen. No Rpl12-Rsa1 epistasis is established. Chen Atg1 is affinity-isolated
    from yeast, 2A retains recombinant CC4 binding, and 2D enhancement occurs under
    starvation. Official HTML corroborates S174 versus main S101 wording. Source construct/kinase-antibody
    and strain discrepancies are retained instead of converted into extra edges.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-7
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Native sources and exact-source validation
  outcome: supported
  summary: 'Twelve native objects represent three primary studies and five registry
    responses, with two unchanged cached objects reused. Seven fresh excerpt occurrences
    verify in the separately frozen reading-order extraction after the layout view
    interleaved a neighboring column; Chen PDF-derived excerpts retain native hash,
    visual scope and unresolved production-version limits. Two legacy citations remain
    historical. Actual publication counts are {''pending'': 11, ''shared'': 1}; pending
    is not shared. Guarded writing, both histories, maintained regeneration, target-scoped
    products and full exact-source QC pass. Original rights, access, rendering and
    stage-specific inspection limits remain explicit. This is author self-review with
    PROPOSED status retained.'
  target_ids:
  - traitmech:000641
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
findings: []
actions: []
links:
- research/ribophagy-causal-sources-2026-12-14.json
- research/ribophagy-causal-research-2026-12-14.md
- history/records/ribophagy/2026-12-14T050646Z-codex-b84349.yaml
limitations:
- One representative budding-yeast Rpl12 branch is covered. Protein identity, cargo-adaptor
  activity, selective macroautophagic process and microbial phenotype are distinct.
  GO:0034517 does not replace the organismal trait as an exact synonym. Definition,
  definition source, hierarchy, identifier and PROPOSED status are unchanged. Two
  legacy citations, Kraft 2008 and Huang 2015, retain historical abstract-only scope
  without fresh reacquisition.
- 'The 2014 original scientific JATS, complete Methods, all nine main PDF pages, all
  three supplemental pages, 19 strain rows and four plasmid rows were inspected. Source
  canaries are stage-specific: later PDF/supplement inspections extend earlier text-only
  limits. Rpl3 and Mex67 are each normalized to their own initial abundance; the corrected
  text canary supersedes an earlier private normalization interpretation. LTN1 loss
  rescues the ubp3 delay, and K74/K75 substitution provides partial relief with residual
  modification. Denaturing capture supports covalent modification, not purified enzyme
  reconstitution. The unidentified receptor in the 2014 model is not automatically
  Rpl12. RING-mutant unequal loading, reused versus new experiments, marker spelling
  and Poppler Invalid Font Weight diagnostics remain retained.'
- 'The 2025 Minami original JATS was read completely for scientific main text, seven
  main-figure captions and seventeen Methods subsections. Original figure pixels,
  supplementary DOCX, raw data and stock sequences remain uninspected. Rsa1-dependent
  turnover is partial: about 38 percent versus 11 percent Rpl25 reporter cleavage
  in WT versus rsa1 at 6 h. Equal culture-volume blots are not protein-standardized;
  two biochemical experiments differ from four qPCR replicates. Mature rRNA loss does
  not establish nuclear cargo or complete mass balance. Rsa1 is purified with Hit1,
  Atg8 comes from bacterial lysate, and Rpl8/Y144EDV assignments are modeled. CDC48
  Tet-off is not complete deletion. Rny1 catalytic activity, RNA crowding and C-terminal
  anchoring have distinct evidence; sugar ligand, traffic and crowding mechanisms
  remain unresolved. Preserve construct, medium and excitation/emission wording discrepancies.'
- The Chen 2025 primary paper was obtained as an intact 41-page public-hosted publisher-layout
  PDF from the observed wzbio.com.cn URL. The first page retains a placeholder online
  date and lacks final journal pagination, leaving exact production stage unresolved.
  The Nature PDF endpoint returned HTML, not PDF; its original bytes and actual text/html
  representation are separately registered. Official metadata establishes Nature Cell
  Biology 27, 477-492, online February 11 2025, and corroborates the Extended Data
  Figure 4 S79/S174 wording. Configured Springer access did not yield a full-text
  body endpoint. No open license, publisher-TDM delivery, authenticated browser access,
  paywall bypass or final-PDF byte identity is claimed.
- The Chen yeast Results, relevant yeast Methods and Discussion were read. All main
  yeast Figures 1-4, Extended Data Figures 1-5 and the full six-page reporting summary
  were visually inspected on PDF pages 3,4,6,7,23-28,36-41. Other figures and most
  animal Results were not comprehensively assessed. The original official XLSX has
  four visible sheets; every nonempty cell of Table 5 was read, totaling 154 nonempty
  rows including title/header and 152 strain entries. Proteomic Tables 1-3 were structurally
  decoded but not scientifically reanalysed. No formula recalculation, spreadsheet
  editing, visual-layout review, source-data reanalysis or exact stock sequence verification
  was performed. Earlier PDF canary limits are explicitly extended by the later workbook
  assessment.
- Rpl12 machinery association combines lysate discovery, two-hybrid, cell coimmunoprecipitation
  and recombinant capture. TF/SUMO and untagged Atg8 controls support direct association;
  Atg11 CC4 fragment capture is distinct from a full native complex or equilibrium
  affinity. P3/E21 perturbations impair association; tested canonical AIM substitutions
  do not. AID tagging/depletion affects growth even without IAA. WT and P3N/E21L rescue
  growth while differing in ribosomal turnover, with residual mutant processing. atg15-deleted
  fluorescence and pep4-deleted APEX stabilize cargo and differ from normal reporter
  cleavage. Free/(free plus fusion) GFP ratios are WT-normalized, not percent all
  ribosomes degraded. Native proteins use 12 h and rRNA 6 h. Polysome similarity does
  not prove every translation function unaffected; other-autophagy controls use distinct
  timing.
- Atg1 is affinity-isolated from yeast for kinase assays rather than a homogeneous
  recombinant two-partner preparation. S79/S101 substitutions and kinase-dead controls
  support regulated phosphorylation, but recombinant Atg11 CC4 still binds 2A. Enhanced
  2D processing during starvation does not establish starvation-independent sufficiency.
  Preserve official/copy S174 versus S101, E21 amino-acid wording, reversed mutant
  labels, outer versus inner ribosome-surface wording, antithiophosphate catalog differences
  and purification-buffer wording. Table 5 YT2/3 BY4741 conflicts with Figure 1e atg8
  deletion; YT75/YT91 duplicate a 2A genotype; YT147-150 phosphomimetic plasmid/reporter
  labels conflict with main descriptions. These are not silently corrected or promoted
  into additional causal edges.
- The qualified YT25 example is BY4741 Rpl10-GFP::KanMX6, matching the Figure 2h WT
  reporter configuration. The BY4741 background is MATa his3 deletion1 leu2 deletion0
  met15 deletion0 ura3 deletion0. The reported schedule is 0.5 mM IAA for 2 h followed
  by 6 h nitrogen starvation, with routine culture at 30 C. It is distinct from AID/rescue
  and proteolysis-blocked stocks. The reporting summary dated November 30 2024 reports
  no exclusions or sample-size calculation, normality assumed, two or three independent
  experiments, and no blinding except MS. No natural prevalence or independent stock
  authentication is established.
- Native P0CX53 entry110/sequence1 is reviewed RPL12A/YEL054C from S288c, taxon559292
  and proteomeUP000002311, with 165 residues and confirmed P3/E21/S79/S101. Full-sequence
  numbering is retained despite initiator methionine processing. Paralog cross-references
  do not authenticate experimental stocks. IPR000911 is the broad uL11 family, spanning
  bacterial/archaeal and eukaryotic proteins; its child/domain identities are not
  a eukaryotic ribophagy-receptor-specific identity. A reviewed label-only choice
  does not assert exhaustive absence of a narrower term. GO:0160247 and species taxonomy4932
  are unchanged cached objects with fresh catalog/hash/receipt checks. Database annotation
  citing Chen is not independent replication.
- Twelve native objects comprise seven representations of three primary studies and
  five registry responses; two registry objects are reused. Seven fresh excerpt occurrences
  total four words from the 2014 study, four from Minami 2025 and eighteen from Chen
  2025. Chen excerpts are verified in a separately frozen reading-order extraction
  after the layout view interleaved a neighboring column; the expected word tally
  was corrected from nineteen to eighteen without changing any excerpt. The derived
  text remains linked to the retained native PDF and its selected visual inspection.
  Repeated representations are not independent studies. Actual library receipts distinguish
  durable local import from successful Drive publication; pending is never called
  shared. Empty list and failed get do not prove remote absence. HTML artifact classification
  occurred after its earlier catalog-checked DOI/pdf acquisition and does not falsely
  claim a new retrieval.
- Bounded web discovery and retained CBORG Tavily/Valency/Context7 budget failures
  do not establish exhaustive literature or correction-notice clearance. The secondary
  2026 editorial supplied a discovery lead, not independent experimental evidence.
  No paid research, author contact, independent scientific sign-off, PR or merge is
  claimed. Rpl12, Rsa1 and historical ubiquitin pathways have no newly established
  epistasis here; no universal receptor inventory, complete ribosome mass balance
  or whole-literature closure is asserted.
tags:
- microbiology
- budding-yeast
- ribophagy
- Rpl12
- primary-evidence
```
