# Nucleophagy: conditional Atg39 cargo-adaptor mechanism

- Review: 20261214T060100Z-nucleophagy-atg39-adaptor
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T04:52:36Z
- Finished UTC: 2026-12-14T06:01:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess an Atg39 cargo-adaptor branch while separating targeting, recruitment, membrane deformation/release and nuclear reporter turnover.

## Scope And Provenance

Whole record and every four-node/three-edge graph element, one protein reference, one laboratory reporter example, all seven new excerpts, discussions, history and products assessed. Five legacy citations retain historical scope.

Selection: One whole microbial phenotype record; no graph sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 30ccf3aa49124868dd57b7f5c14e980145ea239d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000643 | data/traits/physiology/nucleophagy.yaml | maintained | nucleophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000643 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000643 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000643 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000643 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000643 | Ten native objects, actual publication receipts and seven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000643 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000643 | One reviewed S288c Atg39 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Nuclear-cargo phenotype and representative macro process

identity: supported. Targets: traitmech:000643.

The unchanged definition retains micro/macro routes and nuclear portions/whole nuclei with source-specific selectivity. GO0044804 names a biological process and has a macroautophagy parent in the locked ontology; the graph instantiates that macro branch without imposing it universally or adding an exact phenotype mapping. Nuclear-envelope overlap with ER-phagy does not collapse the traits.

### Atg39 enables cargo-adaptor function; edge 0

graph: supported. Targets: traitmech:000643.

Original Figures 1-4/S1-S3 support ONM association, perinuclear helices, graded machinery-dependent clustering and distinct basal puncta. Artificial liposomes bind a yeast-purified fragment; these experiments do not reconstitute full-length membrane bridging. Direct partner binding builds on cited prior work and registry context, while the current paper supplies functional perturbation evidence. The edge represents an integrated cellular adaptor function.

### Adaptor contribution to nuclear turnover; edge 1

graph: supported. Targets: traitmech:000643.

Expression-matched truncations and native-promoter rescue connect Atg39 function with Tal1 processing. ALPS replacement separates restored targeting from failed tubulation/turnover. RO0002418 represents contribution within the process without sufficiency or an isolated physical rate law. Overexpression and atg1/ypt7 microscopy remain distinct from ordinary reporter processing.

### Controlled nuclear turnover supports the phenotype; edge 2

graph: supported. Targets: traitmech:000643.

Nuclear and nucleolar reporter processing with Atg1/Atg39 controls supports conditional nuclear-cargo autophagy. Reporter ratios are not complete cargo balance; weak histone signal remains nonzero. Figure S2A retains some nvj1 effect alongside much stronger atg1/atg39 defects. No universal DNA exclusion, complete nucleus destruction or universal Atg39 requirement follows.

### A qualified YKM1535 BY4741 reporter

evidence: supported. Targets: traitmech:000643.

All 77 original strain entries and sixteen plasmid entries were read. Table S1 identifies YKM1535 as BY4741 TAL1-EGFP-kanMX6 for Figure S2A, assessed after six-hour rapamycin treatment with separate mutant controls. This differs from BJ3505 topology, CUP1 overexpression and blocked autophagy strains. HRR25/CUP1, S1 tag labels and Heh1 truncations retain source discrepancies without reconstructing an authenticated stock.

### Reviewed reference and taxon-agnostic receptor identity

grounding: supported. Targets: traitmech:000643.

Q06159 entry133/sequence1 is reviewed S288c ATG39/YLR312C, 398 residues, taxon559292 and proteomeUP000002311. The focused live protein audit passes. The complete response contains no InterPro/Pfam cross-reference; no exhaustive absence is claimed. A taxon-specific PRO accession and GO function/process terms do not supply a generic whole-protein identity. Residue, mutagenesis-partner and predicted TM-boundary discrepancies remain explicit, without asserting exact laboratory-stock sequence equivalence.

### Later release studies remain conditional context

evidence: supported. Targets: traitmech:000643.

Mannino full author-manuscript text and captions implicate Dnm1 in a subset of delivery; tagged-protein effects, residual flux, single embedded samples and static ultrastructure limit universal claims. Liu full original main text and captions show persistent receptor recruitment despite failed delivery in apq12 cells and conditional brl1/brr6 processing defects. Crosslinking/overexpression co-IP is direct-or-indirect association. Luminal collars, INM/ONM ordering, vesicle fusion and relationships to Scs2 remain unresolved. No speculative fission catalyst edge is added. Original follow-up pixels/supplements were not independently inspected.

### Native records, bounded evidence and exact-source checks

provenance: supported. Targets: traitmech:000643.

Ten native objects represent three primary studies and four registry responses, with two cached identities reverified. Seven new excerpts pass; five legacy citations remain unchanged. Actual publication counts are {'pending': 9, 'shared': 1}; pending is not shared. Native MD5/SHA256 provenance, staged inspection limits, corrected discovery identity and the NIH manuscript rights distinction are preserved. Guarded writing, both histories, maintained regeneration, exact-source full QC and target-scoped products pass. This is author self-review with PROPOSED status retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1083/jcb.202103178; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.xml?md5=92116b1a00584567f5edf44d5f0e0353 | supports | Complete native scientific main text, seven main and six supplemental figure captions, all ten Methods subsections and scientific acknowledgments/conflicts read. Original figure pixels, separate strain/plasmid tables, raw source data and stock sequences not inspected. |
| source-2 | doi:10.1083/jcb.202103178; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.pdf?md5=079394fd87bba5e49f8b2c114e1d708e | supports | Original 22-page PDF: 16 selected pages visually inspected (1, 3-11, 17-22), including all main Figures 1-7 and supplemental Figures S1-S6. Scientific text was read completely in the separate JATS representation. Original source-data files and stock sequences not inspected. |
| source-3 | source:nucph-mochida2022strains:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS1.docx?md5=f3342911b73c28a726b0998fc2160b30 | supports | All OOXML table rows and surrounding paragraphs decoded and read, without rendering or editing: 77 strain entries plus header. No exact stock or plasmid sequence authentication. |
| source-4 | source:nucph-mochida2022plasmids:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS2.docx?md5=2f6fbae9209f14114042e82f4689c85a | supports | All OOXML table rows and surrounding paragraphs decoded and read, without rendering or editing: 16 plasmid entries plus header. No exact stock or plasmid sequence authentication. |
| source-5 | doi:10.1038/s41556-025-01612-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC11908896.1/PMC11908896.1.xml?md5=8c996d5609bf55d653513961f8bda843 | supports | Complete native scientific abstract, Introduction, six Results sections, Discussion, all Methods subsections, five main and nine extended-data captions, Data/Code Availability read. Original figure pixels, supplemental strain/plasmid tables, source data and exact stock sequences were not acquired or inspected. NIH accepted author manuscript with text-mining/fair-use permissions; not an open-license publisher PDF. |
| source-6 | doi:10.1073/pnas.2620353123; https://pmc-oa-opendata.s3.amazonaws.com/PMC13643140.1/PMC13643140.1.xml?md5=9c5dbe9b97e9c52e195eb75dde7fe9e8 | supports | Complete original JATS scientific abstract, Significance, seven introductory paragraphs, six Results sections, Discussion, all eight Methods subsections, seven main figure captions/accessibility descriptions and data/conflict statements read. No original figure pixels, supplementary PDF, separate strain/plasmid tables, source blots or exact sequences inspected. Native CC BY 4.0 publisher article. |
| source-7 | source:uniprot:Q06159-json; https://rest.uniprot.org/uniprotkb/Q06159.json | context_only | Complete native response read: identity, entry/sequence versions, sequence/checksum, all comments, features, reference metadata and cross-references. Linked studies and exact experimental stocks were not independently authenticated through this response. |
| source-8 | source:ols:GO0160247-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247 | context_only | Previously fully inspected native response reused unchanged; current catalog identity, native hash, local-object/record/receipt hashes, publication status and required semantic identity fields reverified for nucleophagy. No new remote acquisition or independently authenticated stock claimed. |
| source-9 | source:ols:GO0044804-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044804 | context_only | Complete native OLS response and retained locked GO term read: active identity, nuclear-parts/whole-nucleus definition, namespace, synonym scopes, definition citations and links. No additional hierarchy endpoint or cited paper was fetched through this response. |
| source-10 | source:uniprot-taxonomy:4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Previously fully inspected native response reused unchanged; current catalog identity, native hash, local-object/record/receipt hashes, publication status and required semantic identity fields reverified for nucleophagy. No new remote acquisition or independently authenticated stock claimed. |

## Limits And Additional Notes

- One representative Atg39 branch is covered, not every nuclear-autophagy route. Protein identity, cargo-adaptor activity, biological process and phenotype remain distinct. GO:0044804 has a macroautophagy parent in the locked ontology, while the preserved TraitMech definition also includes micro routes and whole nuclei. Five legacy citations retain historical inspection scope without fresh acquisition; definition, definition source, hierarchy, identifier and PROPOSED status are unchanged.
- Mochida 2022: complete scientific JATS text, seven main and six supplemental captions, original Figures 1-7/S1-S6 on sixteen selected PDF pages 1, 3-11, 17-22, all 77 strain entries and all 16 plasmid entries were inspected. The 22-page PDF includes 15 main pages and supplemental material. Stage-specific canaries retain earlier limits and later extensions. Raw source data and exact sequences were not inspected. Proteinase protection/split-GFP topology, fragment liposome flotation, membrane targeting, machinery-dependent clustering, protrusions and Tal1 processing are different assays. Yeast-purified fragment association with artificial liposomes is not a full-length purified membrane bridge.
- APH truncations/substitutions alter localization, abundance and turnover. Copper matching addresses abundance, while ALPS replacement restores targeting but fails tubulation/processing. Overexpressed Atg39 in atg1 cells produces exaggerated tubules; native 4-hour puncta and 24-hour blocked EM are different from normal flux. Late residual GFP and low histone processing preclude universal zero-flux or DNA-exclusion claims. Preserve Figure 3A CUP1 versus HRR25, S1A GFP versus mCherry, main Heh1 1-480 versus supplemental 163-480 constructs and S4 axis wording. S5 frames displayed every 45 seconds derive from 15-second acquisition. A source model does not prove a complete event sequence or fission chemistry.
- The laboratory example is YKM1535, BY4741 TAL1-EGFP-kanMX6, original Table S1 and Figure S2A. Six-hour rapamycin processing is compared with distinct nvj1/atg1/atg39 controls. It differs from Atg39 overexpression, atg1/ypt7 blocks and BJ3505 topology constructs. Routine 30 C culture and 200-ng/ml rapamycin are source conditions, not natural prevalence or exact stock authentication.
- Mannino 2025: complete NIH author-manuscript scientific text/Methods and five main/nine extended captions were read. Original pixels, supplementary tables and raw data were not inspected. Native cloud metadata is TDM and not open access; native permissions allow text mining/fair use without a Creative Commons grant. Six-hour red-only/total-focus flux, four-hour CLEM, three-hour live tracking and 24-hour cleavage differ. Dnm1 loss stalls only a subset; tag effects require an untagged counterpart for robust association. Atg11 BiFC supports cellular proximity, not purified affinity. Thirty-two/29 tomograms are from one embedded sample per genotype, with possible out-of-volume connections. Copy-number thresholds, INMDV fusion, 80-percent turnover estimate, cortical escape and phagophore timing remain qualified models. Section-thickness, pPM36, Figure 3I and Extended Data 8 wording issues remain source issues.
- Liu 2026: complete original main text, seven main captions/accessibility descriptions and eight Methods subsections were read, without original pixels, supplement, raw blots or exact stocks. apq12 and conditional brl1/brr6 alleles impair reporter delivery with residual route/endpoint-dependent signals; GFP and Pho8 normalization differ. Endogenous Atg39-GFP differs from RTN1 triple-mCherry and CUP1/copper co-IP. DSP/overexpression strengthen association, with nonspecific bands disclosed. Nuclear-pore controls do not exclude all indirect effects and local lipid changes remain possible. Luminal collars, lipid mixing, ONM-only versus combined fission and relation to Dnm1 are unresolved, so no catalytic-release edge is added.
- Q06159 is a reviewed 398-residue S288c ATG39/YLR312C reference, entry 133/sequence 1, taxon 559292 and proteome UP000002311. Native W8/V11 and residues 52-59 match; nine replacement alanines for an eight-residue segment and partner wording discrepancies are not repaired. Predicted TM 148-164 and paper 145-164 boundaries differ. The inspected response has no InterPro/Pfam cross-reference; this bounded observation is not exhaustive absence. Taxon-specific PR:Q06159 is not a taxon-agnostic whole-protein identifier. Reviewed label-only protein identity remains separate from GO function/process and from BY4741 stocks. GO:0160247 and species 4932 are cached originals with fresh catalog/hash/receipt verification.
- Ten native objects represent three primary studies and four registry responses; two registry objects are reused. Seven new excerpt occurrences total 17 words from Mochida, 12 from Mannino and 14 from Liu. Multiple representations are one study. Actual receipts distinguish local durable import from Drive publication; pending is not shared. Empty catalog/get failure is not remote absence. Original files, MD5/SHA256 acquisition evidence and rights remain retained.
- The initial private discovery incorrectly conflated the Apq12 paper with previously acquired ER-phagy work; a separate correction preserves both records and identifies Liu 2026 DOI 10.1073/pnas.2620353123 versus Chen 2026 DOI 10.1126/sciadv.aee9856. Fission-yeast Ma 2026 DOI 10.1038/s41467-026-71237-x remains an abstract/metadata discovery lead, not a newly established mechanism in this graph. Bounded web discovery and retained CBORG budget failures do not establish exhaustive literature or notice clearance. No paid research, author contact, independent sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T060100Z-nucleophagy-atg39-adaptor
kind: record
repository: culturebotai/TraitMech
title: 'Nucleophagy: conditional Atg39 cargo-adaptor mechanism'
started_at: '2026-12-14T04:52:36Z'
finished_at: '2026-12-14T06:01:00Z'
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
summary: Assess an Atg39 cargo-adaptor branch while separating targeting, recruitment,
  membrane deformation/release and nuclear reporter turnover.
source:
  git_revision: 30ccf3aa49124868dd57b7f5c14e980145ea239d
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
    sha256: 2d8059061da7b6b6a53d3e6b9bfea301261240b5314c0b9f2418aa790086be15
    role: context
  - path: app/dashboard/priority.json
    sha256: cb1c138e2f93cc79f03fe73cb3322e32683825cf2d4227201c3c139b521a7b91
    role: context
  - path: app/discussions/data.js
    sha256: b88b46802b54f9425c40a897cf6b98637b8883124b3d1a5727ff91009909d00e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/nucleophagy.yaml
    sha256: 2171474a3a2bc5869d403be503321dfadbce4fb92a9cc5517f24f84f8ebdb809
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
  - path: history/records/nucleophagy/2026-12-14T053530Z-codex-45923d.yaml
    sha256: fc673618b86fddcc1ccb1350d85420d135bb9ffb983f2f7d26d516d12e2783a2
    role: context
  - path: pages/browse.html
    sha256: 42ef02f369973bedf8c2b25b4ea4145ed7bc0c500523751b75c213c4e41b05c7
    role: context
  - path: pages/category/physiology.html
    sha256: b817c57f08b3c9e6b0326d2e672a0a036d2b06952bf18db64eb0ec1e73da5500
    role: context
  - path: pages/data/traits.json
    sha256: 765761b8f1f76247971c5f39a1b741c92fe6dc8fe87da80aded59c5024fb3082
    role: context
  - path: pages/traits/physiology/nucleophagy.html
    sha256: 9d5306468aa2bbf5756403ea4cf5a40e9ad402a97adf30cefd9d55dc15a39d49
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: abf6607a3503d696c0ce088c6cc593928e2982d562a31c0582d40a6408abd16d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3db302e0fec324dcc6e34c829d63c5abe495fd503c89ed77e0cc8d220ab9cbce
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 204ea3707e0a9f8382904f978401b72e77b65321540c60a14c5b819f08de2e53
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 58cbc068ca96579bb0799b5ff3620fb0188963191f91dcaae7e864af38540ad1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 11c3f638fab5e69da19a76500029002e637c9a8de0888e4abe5336c4f1ad427c
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 301460fb87136bb7c6ad475a32f7a3f04406b965c176ed1c1ccd4dc9e71d231a
    role: context
  - path: research/nucleophagy-causal-research-2026-12-14.md
    sha256: 2e7e853d737eda14422fa13a649684c3825257870b937b742fc05f19e16c76de
    role: context
  - path: research/nucleophagy-causal-sources-2026-12-14.json
    sha256: d497919dee0f0d7170f0c8ce9ae9989fbc719fe1ef5a8a840253d64a32b08aca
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
- target_id: traitmech:000643
  path: data/traits/physiology/nucleophagy.yaml
  label: nucleophagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and every four-node/three-edge graph element, one protein
    reference, one laboratory reporter example, all seven new excerpts, discussions,
    history and products assessed. Five legacy citations retain historical scope.
  selection: One whole microbial phenotype record; no graph sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000643
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Legacy sources
    reason: Five older citations including the definition source were preserved without
      fresh acquisition.
  - target: Uninspected materials
    reason: Follow-up original pixels, supplements, raw data and stock sequences;
      Mochida raw source-data files and exact stock sequences.
  - target: Other mechanisms
    reason: Micro routes, whole-nucleus fungal routes, other receptors, Dnm1/Apq12
      fission chemistry and natural prevalence are not exhausted by this representative
      branch.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000643
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/inspect_nucph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/verify_nucph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Ten native objects, actual publication receipts and seven bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/verify_nucph_sources.py verify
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
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/check_nucph_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Atg39 reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/run_nucph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1083/jcb.202103178
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.xml?md5=92116b1a00584567f5edf44d5f0e0353
  accessed_at: '2026-12-14T05:29:02.014645Z'
  support: supports
  summary: Complete native scientific main text, seven main and six supplemental figure
    captions, all ten Methods subsections and scientific acknowledgments/conflicts
    read. Original figure pixels, separate strain/plasmid tables, raw source data
    and stock sequences not inspected.
  snapshot_sha256: 068332de8b522a533c1b36955783d539119494959058a53561d8e5d703009a73
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1083/jcb.202103178
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.pdf?md5=079394fd87bba5e49f8b2c114e1d708e
  accessed_at: '2026-12-14T05:29:02.052964Z'
  support: supports
  summary: 'Original 22-page PDF: 16 selected pages visually inspected (1, 3-11, 17-22),
    including all main Figures 1-7 and supplemental Figures S1-S6. Scientific text
    was read completely in the separate JATS representation. Original source-data
    files and stock sequences not inspected.'
  snapshot_sha256: 825022bf0b5a8a1ca0ff7ddcae0c720c7cc3f8100018ceae509f90288d2589cc
- evidence_id: source-3
  kind: primary_source
  reference: source:nucph-mochida2022strains:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS1.docx?md5=f3342911b73c28a726b0998fc2160b30
  accessed_at: '2026-12-14T05:29:02.054423Z'
  support: supports
  summary: 'All OOXML table rows and surrounding paragraphs decoded and read, without
    rendering or editing: 77 strain entries plus header. No exact stock or plasmid
    sequence authentication.'
  snapshot_sha256: affb78d7d116ec4702c98be1ddd6326bd1c9a20cb5f0126ea9b59a74f5045ae3
- evidence_id: source-4
  kind: primary_source
  reference: source:nucph-mochida2022plasmids:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS2.docx?md5=2f6fbae9209f14114042e82f4689c85a
  accessed_at: '2026-12-14T05:29:02.055331Z'
  support: supports
  summary: 'All OOXML table rows and surrounding paragraphs decoded and read, without
    rendering or editing: 16 plasmid entries plus header. No exact stock or plasmid
    sequence authentication.'
  snapshot_sha256: faf1e6b9db7717b1656e97b1684d90752e8b5393552d5a378e27b8b2e213525a
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1038/s41556-025-01612-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11908896.1/PMC11908896.1.xml?md5=8c996d5609bf55d653513961f8bda843
  accessed_at: '2026-12-14T05:29:02.058082Z'
  support: supports
  summary: Complete native scientific abstract, Introduction, six Results sections,
    Discussion, all Methods subsections, five main and nine extended-data captions,
    Data/Code Availability read. Original figure pixels, supplemental strain/plasmid
    tables, source data and exact stock sequences were not acquired or inspected.
    NIH accepted author manuscript with text-mining/fair-use permissions; not an open-license
    publisher PDF.
  snapshot_sha256: b1ed261cd2082b4c19400fecf03e6ae8463412cfc3122d505c0698d853a754ca
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1073/pnas.2620353123
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13643140.1/PMC13643140.1.xml?md5=9c5dbe9b97e9c52e195eb75dde7fe9e8
  accessed_at: '2026-12-14T05:29:02.060377Z'
  support: supports
  summary: Complete original JATS scientific abstract, Significance, seven introductory
    paragraphs, six Results sections, Discussion, all eight Methods subsections, seven
    main figure captions/accessibility descriptions and data/conflict statements read.
    No original figure pixels, supplementary PDF, separate strain/plasmid tables,
    source blots or exact sequences inspected. Native CC BY 4.0 publisher article.
  snapshot_sha256: d4345edd3b9656b4ae75c6948665d44ad0c26162a39d5d62b3ea52b76676e1a1
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q06159-json
  locator: https://rest.uniprot.org/uniprotkb/Q06159.json
  accessed_at: '2026-12-14T05:29:02.061757Z'
  support: context_only
  summary: 'Complete native response read: identity, entry/sequence versions, sequence/checksum,
    all comments, features, reference metadata and cross-references. Linked studies
    and exact experimental stocks were not independently authenticated through this
    response.'
  snapshot_sha256: 611d86e7d6d342041c3e528536dd04bfa8d7dd4807eb59b779a99817b9ca3421
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0160247-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247
  accessed_at: '2026-12-14T05:29:02.063080Z'
  support: context_only
  summary: Previously fully inspected native response reused unchanged; current catalog
    identity, native hash, local-object/record/receipt hashes, publication status
    and required semantic identity fields reverified for nucleophagy. No new remote
    acquisition or independently authenticated stock claimed.
  snapshot_sha256: e5c026d2b999a33ef46f1df9e41b5fc0608c0d1a4181bf20659ed493dd0c617c
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0044804-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044804
  accessed_at: '2026-12-14T05:29:02.063899Z'
  support: context_only
  summary: 'Complete native OLS response and retained locked GO term read: active
    identity, nuclear-parts/whole-nucleus definition, namespace, synonym scopes, definition
    citations and links. No additional hierarchy endpoint or cited paper was fetched
    through this response.'
  snapshot_sha256: 00fa7f08ed1a63b59cc75eb8c0a16d6a6d2c04521e6dd606a1defba159b73d90
- evidence_id: source-10
  kind: database
  reference: source:uniprot-taxonomy:4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T05:29:02.065204Z'
  support: context_only
  summary: Previously fully inspected native response reused unchanged; current catalog
    identity, native hash, local-object/record/receipt hashes, publication status
    and required semantic identity fields reverified for nucleophagy. No new remote
    acquisition or independently authenticated stock claimed.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: Nuclear-cargo phenotype and representative macro process
  outcome: supported
  summary: The unchanged definition retains micro/macro routes and nuclear portions/whole
    nuclei with source-specific selectivity. GO0044804 names a biological process
    and has a macroautophagy parent in the locked ontology; the graph instantiates
    that macro branch without imposing it universally or adding an exact phenotype
    mapping. Nuclear-envelope overlap with ER-phagy does not collapse the traits.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - source-1
  - source-9
- assessment_id: adaptor
  area: graph
  topic: Atg39 enables cargo-adaptor function; edge 0
  outcome: supported
  summary: Original Figures 1-4/S1-S3 support ONM association, perinuclear helices,
    graded machinery-dependent clustering and distinct basal puncta. Artificial liposomes
    bind a yeast-purified fragment; these experiments do not reconstitute full-length
    membrane bridging. Direct partner binding builds on cited prior work and registry
    context, while the current paper supplies functional perturbation evidence. The
    edge represents an integrated cellular adaptor function.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - source-1
  - source-2
  - source-8
- assessment_id: process
  area: graph
  topic: Adaptor contribution to nuclear turnover; edge 1
  outcome: supported
  summary: Expression-matched truncations and native-promoter rescue connect Atg39
    function with Tal1 processing. ALPS replacement separates restored targeting from
    failed tubulation/turnover. RO0002418 represents contribution within the process
    without sufficiency or an isolated physical rate law. Overexpression and atg1/ypt7
    microscopy remain distinct from ordinary reporter processing.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: phenotype
  area: graph
  topic: Controlled nuclear turnover supports the phenotype; edge 2
  outcome: supported
  summary: Nuclear and nucleolar reporter processing with Atg1/Atg39 controls supports
    conditional nuclear-cargo autophagy. Reporter ratios are not complete cargo balance;
    weak histone signal remains nonzero. Figure S2A retains some nvj1 effect alongside
    much stronger atg1/atg39 defects. No universal DNA exclusion, complete nucleus
    destruction or universal Atg39 requirement follows.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - source-1
  - source-2
  - source-9
- assessment_id: laboratory-example
  area: evidence
  topic: A qualified YKM1535 BY4741 reporter
  outcome: supported
  summary: All 77 original strain entries and sixteen plasmid entries were read. Table
    S1 identifies YKM1535 as BY4741 TAL1-EGFP-kanMX6 for Figure S2A, assessed after
    six-hour rapamycin treatment with separate mutant controls. This differs from
    BJ3505 topology, CUP1 overexpression and blocked autophagy strains. HRR25/CUP1,
    S1 tag labels and Heh1 truncations retain source discrepancies without reconstructing
    an authenticated stock.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-10
- assessment_id: grounding
  area: grounding
  topic: Reviewed reference and taxon-agnostic receptor identity
  outcome: supported
  summary: Q06159 entry133/sequence1 is reviewed S288c ATG39/YLR312C, 398 residues,
    taxon559292 and proteomeUP000002311. The focused live protein audit passes. The
    complete response contains no InterPro/Pfam cross-reference; no exhaustive absence
    is claimed. A taxon-specific PRO accession and GO function/process terms do not
    supply a generic whole-protein identity. Residue, mutagenesis-partner and predicted
    TM-boundary discrepancies remain explicit, without asserting exact laboratory-stock
    sequence equivalence.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - source-7
  - source-8
  - source-9
- assessment_id: release-context
  area: evidence
  topic: Later release studies remain conditional context
  outcome: supported
  summary: Mannino full author-manuscript text and captions implicate Dnm1 in a subset
    of delivery; tagged-protein effects, residual flux, single embedded samples and
    static ultrastructure limit universal claims. Liu full original main text and
    captions show persistent receptor recruitment despite failed delivery in apq12
    cells and conditional brl1/brr6 processing defects. Crosslinking/overexpression
    co-IP is direct-or-indirect association. Luminal collars, INM/ONM ordering, vesicle
    fusion and relationships to Scs2 remain unresolved. No speculative fission catalyst
    edge is added. Original follow-up pixels/supplements were not independently inspected.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - source-5
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Native records, bounded evidence and exact-source checks
  outcome: supported
  summary: 'Ten native objects represent three primary studies and four registry responses,
    with two cached identities reverified. Seven new excerpts pass; five legacy citations
    remain unchanged. Actual publication counts are {''pending'': 9, ''shared'': 1};
    pending is not shared. Native MD5/SHA256 provenance, staged inspection limits,
    corrected discovery identity and the NIH manuscript rights distinction are preserved.
    Guarded writing, both histories, maintained regeneration, exact-source full QC
    and target-scoped products pass. This is author self-review with PROPOSED status
    retained.'
  target_ids:
  - traitmech:000643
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
findings: []
actions: []
links:
- research/nucleophagy-causal-sources-2026-12-14.json
- research/nucleophagy-causal-research-2026-12-14.md
- history/records/nucleophagy/2026-12-14T053530Z-codex-45923d.yaml
limitations:
- One representative Atg39 branch is covered, not every nuclear-autophagy route. Protein
  identity, cargo-adaptor activity, biological process and phenotype remain distinct.
  GO:0044804 has a macroautophagy parent in the locked ontology, while the preserved
  TraitMech definition also includes micro routes and whole nuclei. Five legacy citations
  retain historical inspection scope without fresh acquisition; definition, definition
  source, hierarchy, identifier and PROPOSED status are unchanged.
- 'Mochida 2022: complete scientific JATS text, seven main and six supplemental captions,
  original Figures 1-7/S1-S6 on sixteen selected PDF pages 1, 3-11, 17-22, all 77
  strain entries and all 16 plasmid entries were inspected. The 22-page PDF includes
  15 main pages and supplemental material. Stage-specific canaries retain earlier
  limits and later extensions. Raw source data and exact sequences were not inspected.
  Proteinase protection/split-GFP topology, fragment liposome flotation, membrane
  targeting, machinery-dependent clustering, protrusions and Tal1 processing are different
  assays. Yeast-purified fragment association with artificial liposomes is not a full-length
  purified membrane bridge.'
- APH truncations/substitutions alter localization, abundance and turnover. Copper
  matching addresses abundance, while ALPS replacement restores targeting but fails
  tubulation/processing. Overexpressed Atg39 in atg1 cells produces exaggerated tubules;
  native 4-hour puncta and 24-hour blocked EM are different from normal flux. Late
  residual GFP and low histone processing preclude universal zero-flux or DNA-exclusion
  claims. Preserve Figure 3A CUP1 versus HRR25, S1A GFP versus mCherry, main Heh1
  1-480 versus supplemental 163-480 constructs and S4 axis wording. S5 frames displayed
  every 45 seconds derive from 15-second acquisition. A source model does not prove
  a complete event sequence or fission chemistry.
- The laboratory example is YKM1535, BY4741 TAL1-EGFP-kanMX6, original Table S1 and
  Figure S2A. Six-hour rapamycin processing is compared with distinct nvj1/atg1/atg39
  controls. It differs from Atg39 overexpression, atg1/ypt7 blocks and BJ3505 topology
  constructs. Routine 30 C culture and 200-ng/ml rapamycin are source conditions,
  not natural prevalence or exact stock authentication.
- 'Mannino 2025: complete NIH author-manuscript scientific text/Methods and five main/nine
  extended captions were read. Original pixels, supplementary tables and raw data
  were not inspected. Native cloud metadata is TDM and not open access; native permissions
  allow text mining/fair use without a Creative Commons grant. Six-hour red-only/total-focus
  flux, four-hour CLEM, three-hour live tracking and 24-hour cleavage differ. Dnm1
  loss stalls only a subset; tag effects require an untagged counterpart for robust
  association. Atg11 BiFC supports cellular proximity, not purified affinity. Thirty-two/29
  tomograms are from one embedded sample per genotype, with possible out-of-volume
  connections. Copy-number thresholds, INMDV fusion, 80-percent turnover estimate,
  cortical escape and phagophore timing remain qualified models. Section-thickness,
  pPM36, Figure 3I and Extended Data 8 wording issues remain source issues.'
- 'Liu 2026: complete original main text, seven main captions/accessibility descriptions
  and eight Methods subsections were read, without original pixels, supplement, raw
  blots or exact stocks. apq12 and conditional brl1/brr6 alleles impair reporter delivery
  with residual route/endpoint-dependent signals; GFP and Pho8 normalization differ.
  Endogenous Atg39-GFP differs from RTN1 triple-mCherry and CUP1/copper co-IP. DSP/overexpression
  strengthen association, with nonspecific bands disclosed. Nuclear-pore controls
  do not exclude all indirect effects and local lipid changes remain possible. Luminal
  collars, lipid mixing, ONM-only versus combined fission and relation to Dnm1 are
  unresolved, so no catalytic-release edge is added.'
- Q06159 is a reviewed 398-residue S288c ATG39/YLR312C reference, entry 133/sequence
  1, taxon 559292 and proteome UP000002311. Native W8/V11 and residues 52-59 match;
  nine replacement alanines for an eight-residue segment and partner wording discrepancies
  are not repaired. Predicted TM 148-164 and paper 145-164 boundaries differ. The
  inspected response has no InterPro/Pfam cross-reference; this bounded observation
  is not exhaustive absence. Taxon-specific PR:Q06159 is not a taxon-agnostic whole-protein
  identifier. Reviewed label-only protein identity remains separate from GO function/process
  and from BY4741 stocks. GO:0160247 and species 4932 are cached originals with fresh
  catalog/hash/receipt verification.
- Ten native objects represent three primary studies and four registry responses;
  two registry objects are reused. Seven new excerpt occurrences total 17 words from
  Mochida, 12 from Mannino and 14 from Liu. Multiple representations are one study.
  Actual receipts distinguish local durable import from Drive publication; pending
  is not shared. Empty catalog/get failure is not remote absence. Original files,
  MD5/SHA256 acquisition evidence and rights remain retained.
- The initial private discovery incorrectly conflated the Apq12 paper with previously
  acquired ER-phagy work; a separate correction preserves both records and identifies
  Liu 2026 DOI 10.1073/pnas.2620353123 versus Chen 2026 DOI 10.1126/sciadv.aee9856.
  Fission-yeast Ma 2026 DOI 10.1038/s41467-026-71237-x remains an abstract/metadata
  discovery lead, not a newly established mechanism in this graph. Bounded web discovery
  and retained CBORG budget failures do not establish exhaustive literature or notice
  clearance. No paid research, author contact, independent sign-off, PR or merge is
  claimed.
tags:
- microbiology
- budding-yeast
- nucleophagy
- Atg39
- primary-evidence
```
