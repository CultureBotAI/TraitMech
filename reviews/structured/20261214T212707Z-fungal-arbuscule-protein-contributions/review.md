# Fungal arbuscule development: conditional fungal protein contributions

- Review: 20261214T212707Z-fungal-arbuscule-protein-contributions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T20:20:27Z
- Finished UTC: 2026-12-14T21:27:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess three separate fungal protein contributions to arbuscule development and maintenance, retaining endpoint, RNAi and broader fitness limitations.

## Scope And Provenance

Whole record, five nodes, four edges, three strain-qualified reference proteins, unchanged canonical example and historical evidence, discussions, history and affected products.

Selection: One whole fungal morphological phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cdf83d52c508d6453813dd904e2c6215e15b022f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000664 | data/traits/morphology/fungal_arbuscule_formation.yaml | maintained | fungal arbuscule formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000664 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000664 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000664 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000664 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000664 | Nine selected native objects, actual local library receipts and eight bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000664 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000664 | Three unreviewed DAOM197198 reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Plant-cell arbuscule morphology remains broader than the representative mechanism

identity: supported. Targets: traitmech:000664.

The identifier, definition, parent, PROPOSED status and Entrophospora canonical example are unchanged. Living plant cells includes liverwort thallus cells; fungal branches remain separated from host cytoplasm by the interface. Rhizophagus root experiments are representative protein evidence, not a taxon-wide dependency or a transfer of mechanism to the canonical example. Historical onset and hierarchy questions remain explicit.

### Separate RiSte11, RiPbs2 and RiHog1 contributions; edges 0-2

graph: supported. Targets: traitmech:000664.

HIGS in Astragalus sinicus and TRV VIGS in Nicotiana benthamiana target fungal DAOM197198 transcripts. Original Figures 5/6 and S9/S10 show reduced arbuscule abundance and abnormal collapsed or degenerating structures under the tested water regimes. Empty-vector controls and fungal transcript reductions support conditional contributions. Residual colonization, one-paper provenance, missing native rescue and possible broader stress/growth effects preclude universal necessity or direct morphogenesis specificity. Distinct short excerpts identify each gene-specific HIGS reduction clause; notes specify the colonization and arbuscule measurements.

### Branched development realizes the phenotype; edge 3

graph: supported. Targets: traitmech:000664.

Mature branched controls support morphological realization. The endpoint cannot distinguish initiation from later maintenance or degeneration, and the images are not a viability assay. S10G significance letters do not support reduced colonization intensity for Ste11 or Hog1, despite broader prose. F% is not statistically distinguished; non-significance is not equivalence. No precise effect estimates, nutrient-transfer measurements or host drought-protection mediation are imported.

### Original supplemental controls constrain causal interpretation

evidence: supported. Targets: traitmech:000664.

S13 exists in the original supplement and Table S2 documents two designed target regions per gene, but the displayed morphology is not independently attributable to both regions. S11 shows increases in some host MAPK transcripts despite its unaffected-expression caption, leaving secondary host effects and unmeasured off-targets open. Figure-specific five-biological-replicate captions differ from generic three-by-three qPCR Methods. Pull-down association and yeast complementation/localization do not establish native phosphorylation, kinase order, arbuscule rescue or direct transcriptional targets.

### Three exact strain-reference sequence bridges

grounding: supported. Targets: traitmech:000664.

Primary RefSeq XP_025172837.1, XP_025178881.1 and XP_025185210.1 match complete UniProt A0ACH0H0F8, A0ACH0HG21 and A0ACH0HJJ9 sequences at 680, 351 and 359 residues. Native records identify DAOM197198, species 588596 and proteome UP001652987; all UniProt entries are unreviewed at entry 3/sequence 1. Table S1 has a 2043-bp Ste11 ORF compatible with 680 residues plus stop, whereas main Results says 690; reversed table kinase-level product labels are not propagated. This is reference identity, not experimental-stock or construct resequencing.

### Whole proteins, family grounding and endpoint process stay distinct

grounding: supported. Targets: traitmech:000664.

Native InterPro:IPR038783 is the fungal Sty1/Hog1 family and is assigned to the exact RiHog1 example. Its broader parent IPR008352 includes additional MAP kinases. Generic kinase domains and GO activities do not identify whole Ste11 or Pbs2, which retain reviewed labels. Seven arbuscule-related stanzas in the pinned GO release distinguish symbiont formation/regulation, structure and host membrane; none is asserted exactly equivalent to the combined development/maintenance endpoint. These registry terms do not provide independent phenotype or catalytic evidence.

### Native originals, corrected canary and exact-source validation

provenance: supported. Targets: traitmech:000664.

Nine native source objects include one reused GO registration. All main figures and the stated supplemental scope were assessed. Eight new literal occurrences total 23 words; two historical root occurrences retain prior scope. Private audits flagged two bare-label excerpts and then reuse of one morphology excerpt across three edges. The final candidate uses distinct gene-specific reduction clauses with measurement context and passed unchanged validators. Publication statuses are {'pending': 8, 'shared': 1}; pending is not shared. Guarded curation, append-only history, maintained regeneration, product verification, live protein audit and full QC at the exact source commit passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/pbi.14006; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10037146/fullTextXML | supports | Complete native JATS identity, license, abstract, all scientific main-text paragraphs0-56 and all eight main-figure captions read; the corresponding official Wiley scientific text was also read. Original figure pixels and the separate AppendixS1 PDF remain uninspected at this canary. References are discovery leads only. No broad literature completeness or correction-free guarantee. |
| source-2 | source:pmc:PMC10037146:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10037146/supplementaryFiles | supports | All eight native main JPEGs visually inspected. Complete22-page AppendixS1 extracted text read, covering FiguresS1-S13, TablesS1-S3 and Supporting MethodsS1; original rendered pages1-14 visually inspected, including all supplemental figures and the identity/target-primer tables. Pages15-22 were text-reviewed rather than rendered. DenseS13 alignment layout and target boxes were viewed, but every nucleotide was not independently transcribed or realigned. No raw-data reconstruction, image-forensics audit or experimental-stock resequencing. |
| source-3 | source:ncbi:protein:RiSte11-RiPbs2-RiHog1-Wang2023-genpept; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Complete native three-entry GenPept response read, including all metadata, qualifiers, domains, old/new loci and sequences; complete native three-result UniProt JSON read in separate untruncated entry outputs after a first combined output truncated. Full pairwise exact sequence equality was checked. No experimental-stock resequencing, broad homology inference or independent genome-study review. |
| source-4 | source:uniprot:RiSte11-RiPbs2-RiHog1-Wang2023-candidates-json; https://rest.uniprot.org/uniprotkb/search | context_only | Complete native three-entry GenPept response read, including all metadata, qualifiers, domains, old/new loci and sequences; complete native three-result UniProt JSON read in separate untruncated entry outputs after a first combined output truncated. Full pairwise exact sequence equality was checked. No experimental-stock resequencing, broad homology inference or independent genome-study review. |
| source-5 | source:ncbi:taxonomy:588596-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both complete InterPro entry JSON responses read, including names, hierarchy, descriptions, source references, GO assignments and member signatures. Cited external papers remain uninspected leads. These are registry and ontology checks, not fresh phenotype assays. |
| source-6 | source:uniprot:proteome:UP001652987-json; https://rest.uniprot.org/proteomes/UP001652987.json | context_only | Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both complete InterPro entry JSON responses read, including names, hierarchy, descriptions, source references, GO assignments and member signatures. Cited external papers remain uninspected leads. These are registry and ontology checks, not fresh phenotype assays. |
| source-7 | source:interpro:IPR038783-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR038783/ | context_only | Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both complete InterPro entry JSON responses read, including names, hierarchy, descriptions, source references, GO assignments and member signatures. Cited external papers remain uninspected leads. These are registry and ontology checks, not fresh phenotype assays. |
| source-8 | source:interpro:IPR008352-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR008352/ | context_only | Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both complete InterPro entry JSON responses read, including names, hierarchy, descriptions, source references, GO assignments and member signatures. Cited external papers remain uninspected leads. These are registry and ontology checks, not fresh phenotype assays. |
| source-9 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Bounded name/synonym arbuscul search in native GO-basic data-version2026-07-26 (release archive2026-08-05), with all seven returned stanzas read completely. No latest-release or complete ontology-absence claim. Reused source bytes, original retrieval time and prior registration; no new acquisition or new publication attempt is asserted. |

## Limits And Additional Notes

- Representative fungal mechanism in Rhizophagus irregularis DAOM197198, tested by host-induced silencing in Astragalus sinicus hairy roots and TRV virus-induced silencing in Nicotiana benthamiana. Around 500 germinating spores per seedling, modified Long Ashton with 30 micromolar phosphate, 28 days establishment followed by 14 days at 75% or 25% field water capacity; harvest 42 dpi. Separate gene perturbations support contributions of Ste11, Pbs2 and Hog1 to normal arbuscule development/maintenance and abundance. Each protein edge is conditional; their order and direct phosphorylation relationships are not established. Native Figures 5/6 and S9/S10 show residual colonization and abnormal/collapsed arbuscules; they do not separate failed initiation from later degeneration or establish cell death. A% decreases in both host systems and water regimes; F% is not statistically distinguished. S10G does not show significant M% reductions for Ste11 or Hog1. Empty-vector controls, fungal transcript checks and two host delivery systems support attribution, but no native rescue or RNAi-resistant complementation was reported. S13 and Table S2 document two designed regions per gene without separate morphology results for each. S11 shows some increased host MAPK transcripts despite its unaffected-expression caption, so off-target and secondary host effects remain unresolved. Figure-specific captions report five biological replicates while generic qPCR Methods state three biological by three technical replicates; no new statistical estimates are inferred. Protein binding in vitro and yeast complementation/localization do not establish the proposed native kinase sequence, receptor, transcription-factor targets, nutrient transfer or host drought-protection mediation. One-paper evidence is not independent-laboratory replication. The phenotype remains broad enough for liverwort thallus cells; this mechanism is not generalized to every arbuscule-forming taxon. Broader effects on fungal growth or stress fitness are not separated from a specific morphogenesis mechanism.
- All eight original main figures were viewed. Complete text from the 22-page original Appendix S1 was read; pages 1-14 were rendered and visually inspected. Pages 15-22 received text review only. The dense S13 alignment was viewed, but not every nucleotide was transcribed or independently realigned. No raw laboratory data or image-forensics audit was performed.
- Original supplementary assessment resolves the earlier main-text canary's pending S9-S13 and figure questions. S10G does not support significant M% reductions for Ste11 or Hog1; S11 shows some increased host MAPK transcripts despite its caption. Table S1 reverses the Ste11/Hog1 kinase-level labels. Its 2043-bp Ste11 ORF is compatible with 680 residues plus stop, whereas main Results says 690. These discrepancies are retained explicitly.
- The three complete RefSeq sequences exactly match their UniProt counterparts and identify DAOM197198 reference material. This reference bridge does not resequence the experimental culture or silencing constructs. All three UniProt entries are unreviewed, entry version 3 and sequence version 1. Electronic annotations do not supply independent phenotype or kinase-substrate experiments.
- InterPro:IPR038783 identifies the fungal Sty1/Hog1 family; the broader IPR008352 includes other MAP kinases. Generic kinase domains and activities are not whole Ste11 or Pbs2 identities. Reviewed labels retain those proteins and the development/maintenance process. Seven arbuscule-related GO stanzas were assessed in the pinned release; no complete ontology-absence or latest-release claim is made.
- The definition, parent, PROPOSED status, Entrophospora canonical example, historical root excerpts and prior scope discussion are retained. The historical 2019 onset discrepancy remains unresolved. This Rhizophagus mechanism is not transferred to that canonical example or to all liverwort-associated fungi.
- Nine native objects include one reused GO registration. Actual receipts govern successful sharing versus durable local import with publication pending. Generic failed library retrieval is not proof of remote absence. CBORG access remains budget-blocked; retained failed access attempts for the MST2 lead do not support graph edges. This is author self-review, not independent sign-off or exhaustive literature clearance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T212707Z-fungal-arbuscule-protein-contributions
kind: record
repository: culturebotai/TraitMech
title: 'Fungal arbuscule development: conditional fungal protein contributions'
started_at: '2026-12-14T20:20:27Z'
finished_at: '2026-12-14T21:27:07Z'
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
summary: Assess three separate fungal protein contributions to arbuscule development
  and maintenance, retaining endpoint, RNAi and broader fitness limitations.
source:
  git_revision: cdf83d52c508d6453813dd904e2c6215e15b022f
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: ed60bed14b35c23b22ed3c9891923e5537dd55e267a16b1bc614ef62676f2e88
    role: context
  - path: app/dashboard/priority.json
    sha256: 3d40668867d71deaf15a2546b97623fda725e2c10f2e14d7fb1b67e55e5f7a50
    role: context
  - path: app/discussions/data.js
    sha256: 9bb389f140cf32e6dff8367af865ae94decf38acf970b17bc860ec5af1776ff4
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 4057ca5a930476ebe1cfa3761294dba69072a603b77f3443d83bdba612b77c6c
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
  - path: history/records/fungal_arbuscule_formation/2026-12-14T210911Z-codex-545b34.yaml
    sha256: ba62b55172dd3668df0ca003feeaa80fb16fe0618683ed74924a05e50e00e913
    role: context
  - path: pages/browse.html
    sha256: d47ccc818bdd0adbc9428e168f37022f345477015e844ff584f7c7a5e2f7b163
    role: context
  - path: pages/category/morphology.html
    sha256: b946660fae97bda8fe03c5e38332b73b2366c94d1aa4bd8f6f45204ff8ab4b31
    role: context
  - path: pages/data/traits.json
    sha256: e67d914004c498cd9e9c05493a89474f236549286076fb8375bc1fc03ccab92e
    role: context
  - path: pages/traits/morphology/fungal_arbuscule_formation.html
    sha256: 60a4e3864dbe8e174f7132b638b7f3a585c418b3fc0305522b153e1ad034ad5b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b98fe1320fb7392595478f285d6cd8982c9a305732b1368ab99e6bba8b7bb85b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 33a690345867fe16b777e8129c25219365c660b145c847678a586feb20c6179b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 85e6991b12eb2759d52e3ed0b21b733a1a562fc5bf3a754d65f4b2442bb54b0a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 8bfe05e4b4b7d2d5a9376f1b2ba03813f0439f677d11c15bb07293105ea0c31a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 5a7262daa2f8f8eff64df68b1a8df2c22ff6ef2248a17f67bd270d4d7f21792d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: e0b0313ba14944c09f2239505eb1d226fd760a675530994646b372bd0ae54f9c
    role: context
  - path: research/fungal_arbuscule_formation-causal-research-2026-12-14.md
    sha256: bce6e4ba96286cecc1edf60879b7ed7864b0ef27499574288050092f3d4c3c78
    role: context
  - path: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
    sha256: ed50cd5c8d89ebe66286015fc36b4f11e96e662bb9014b0bf22c94e6aa015e7b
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
- target_id: traitmech:000664
  path: data/traits/morphology/fungal_arbuscule_formation.yaml
  label: fungal arbuscule formation
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes, four edges, three strain-qualified reference
    proteins, unchanged canonical example and historical evidence, discussions, history
    and affected products.
  selection: One whole fungal morphological phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000664
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original content
    reason: All eight original main figures and rendered supplemental pages 1-14 were
      viewed. All 22 supplemental pages were text-reviewed; pages 15-22 were not rendered.
      Dense S13 alignment was not independently transcribed or realigned. Raw laboratory
      data and image forensics were outside scope.
  - target: Unmeasured mediation
    reason: No direct native phosphorylation sequence, transcription-factor targets,
      nutrient flux, cell viability, initial-formation-only effect or isolated growth-independent
      contribution is asserted.
  - target: Historical sources and experimental-stock identity
    reason: The two historical root excerpts, canonical example and prior scope review
      retain their recorded assessment. Exact registry sequence matching does not
      resequence the experimental culture or silencing constructs.
  - target: Exhaustive surveillance
    reason: Bounded notice/literature/ontology searches and budget-blocked CBORG access
      do not establish exhaustive clearance. The unresolved MST2 source-access lead
      supplies no graph edge.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000664
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000664
  command: uv run --offline python .temp/causal-20261210/inspect_arbuscule_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000664
  command: uv run --offline python .temp/causal-20261210/verify_arbuscule_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine selected native objects, actual local library receipts and eight bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000664
  command: uv run --offline python .temp/causal-20261210/verify_arbuscule_sources.py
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
  - traitmech:000664
  command: uv run --offline python .temp/causal-20261210/check_arbuscule_candidate_v3.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Three unreviewed DAOM197198 reference proteins passed the live audit with
    explicit historical construct limits.
  target_ids:
  - traitmech:000664
  command: uv run --offline python .temp/causal-20261210/run_arbuscule_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/pbi.14006
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10037146/fullTextXML
  accessed_at: '2026-12-14T21:07:49.233110Z'
  support: supports
  summary: Complete native JATS identity, license, abstract, all scientific main-text
    paragraphs0-56 and all eight main-figure captions read; the corresponding official
    Wiley scientific text was also read. Original figure pixels and the separate AppendixS1
    PDF remain uninspected at this canary. References are discovery leads only. No
    broad literature completeness or correction-free guarantee.
  snapshot_sha256: 94042ffe4eaec84839caaeb16fd282b9deb6b566aa52800667170f40db977fa4
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC10037146:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10037146/supplementaryFiles
  accessed_at: '2026-12-14T21:07:49.286086Z'
  support: supports
  summary: All eight native main JPEGs visually inspected. Complete22-page AppendixS1
    extracted text read, covering FiguresS1-S13, TablesS1-S3 and Supporting MethodsS1;
    original rendered pages1-14 visually inspected, including all supplemental figures
    and the identity/target-primer tables. Pages15-22 were text-reviewed rather than
    rendered. DenseS13 alignment layout and target boxes were viewed, but every nucleotide
    was not independently transcribed or realigned. No raw-data reconstruction, image-forensics
    audit or experimental-stock resequencing.
  snapshot_sha256: e027952ee5cb5c17f2e5249ffcb4cd8c9d98c641640dc902028fe9c55ff5d51d
- evidence_id: source-3
  kind: database
  reference: source:ncbi:protein:RiSte11-RiPbs2-RiHog1-Wang2023-genpept
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-14T21:07:49.287213Z'
  support: context_only
  summary: Complete native three-entry GenPept response read, including all metadata,
    qualifiers, domains, old/new loci and sequences; complete native three-result
    UniProt JSON read in separate untruncated entry outputs after a first combined
    output truncated. Full pairwise exact sequence equality was checked. No experimental-stock
    resequencing, broad homology inference or independent genome-study review.
  snapshot_sha256: 78b6050c0ba9b414bc5f7e6050a27eed7b766cbdc275523ca70e14250334fe31
- evidence_id: source-4
  kind: database
  reference: source:uniprot:RiSte11-RiPbs2-RiHog1-Wang2023-candidates-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-14T21:07:49.288373Z'
  support: context_only
  summary: Complete native three-entry GenPept response read, including all metadata,
    qualifiers, domains, old/new loci and sequences; complete native three-result
    UniProt JSON read in separate untruncated entry outputs after a first combined
    output truncated. Full pairwise exact sequence equality was checked. No experimental-stock
    resequencing, broad homology inference or independent genome-study review.
  snapshot_sha256: 34eecec87534801c62a751f2e3e2d7e43a87aadb04f5d878a2477b78d5c73a8c
- evidence_id: source-5
  kind: database
  reference: source:ncbi:taxonomy:588596-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-14T21:07:49.289531Z'
  support: context_only
  summary: Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both
    complete InterPro entry JSON responses read, including names, hierarchy, descriptions,
    source references, GO assignments and member signatures. Cited external papers
    remain uninspected leads. These are registry and ontology checks, not fresh phenotype
    assays.
  snapshot_sha256: de017a008ec5f5a10bbc19e59ee78d4943d9bb4a7813af93e7a42c218da389a8
- evidence_id: source-6
  kind: database
  reference: source:uniprot:proteome:UP001652987-json
  locator: https://rest.uniprot.org/proteomes/UP001652987.json
  accessed_at: '2026-12-14T21:07:49.290464Z'
  support: context_only
  summary: Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both
    complete InterPro entry JSON responses read, including names, hierarchy, descriptions,
    source references, GO assignments and member signatures. Cited external papers
    remain uninspected leads. These are registry and ontology checks, not fresh phenotype
    assays.
  snapshot_sha256: 8831fdbb92ebfa0aea65dce1f1efc76b907e52dd22038050e6fc276e94ee9301
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR038783-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR038783/
  accessed_at: '2026-12-14T21:07:49.291388Z'
  support: context_only
  summary: Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both
    complete InterPro entry JSON responses read, including names, hierarchy, descriptions,
    source references, GO assignments and member signatures. Cited external papers
    remain uninspected leads. These are registry and ontology checks, not fresh phenotype
    assays.
  snapshot_sha256: bad4033f42821291a55cba70a4ad1b169927dd5f9f9220e1f1d706c14d9b6080
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR008352-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR008352/
  accessed_at: '2026-12-14T21:07:49.292398Z'
  support: context_only
  summary: Complete native NCBI taxonomy XML, complete UniProt proteome JSON and both
    complete InterPro entry JSON responses read, including names, hierarchy, descriptions,
    source references, GO assignments and member signatures. Cited external papers
    remain uninspected leads. These are registry and ontology checks, not fresh phenotype
    assays.
  snapshot_sha256: bf2f968b0dc0c8494e0d2dbc83e4cec28432a894cd7e186816a96e1466c88354
- evidence_id: source-9
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-14T21:07:49.460709Z'
  support: context_only
  summary: Bounded name/synonym arbuscul search in native GO-basic data-version2026-07-26
    (release archive2026-08-05), with all seven returned stanzas read completely.
    No latest-release or complete ontology-absence claim. Reused source bytes, original
    retrieval time and prior registration; no new acquisition or new publication attempt
    is asserted.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Plant-cell arbuscule morphology remains broader than the representative mechanism
  outcome: supported
  summary: The identifier, definition, parent, PROPOSED status and Entrophospora canonical
    example are unchanged. Living plant cells includes liverwort thallus cells; fungal
    branches remain separated from host cytoplasm by the interface. Rhizophagus root
    experiments are representative protein evidence, not a taxon-wide dependency or
    a transfer of mechanism to the canonical example. Historical onset and hierarchy
    questions remain explicit.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - source-1
  - source-9
- assessment_id: protein-contributions
  area: graph
  topic: Separate RiSte11, RiPbs2 and RiHog1 contributions; edges 0-2
  outcome: supported
  summary: HIGS in Astragalus sinicus and TRV VIGS in Nicotiana benthamiana target
    fungal DAOM197198 transcripts. Original Figures 5/6 and S9/S10 show reduced arbuscule
    abundance and abnormal collapsed or degenerating structures under the tested water
    regimes. Empty-vector controls and fungal transcript reductions support conditional
    contributions. Residual colonization, one-paper provenance, missing native rescue
    and possible broader stress/growth effects preclude universal necessity or direct
    morphogenesis specificity. Distinct short excerpts identify each gene-specific
    HIGS reduction clause; notes specify the colonization and arbuscule measurements.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - source-1
  - source-2
- assessment_id: morphological-endpoint
  area: graph
  topic: Branched development realizes the phenotype; edge 3
  outcome: supported
  summary: Mature branched controls support morphological realization. The endpoint
    cannot distinguish initiation from later maintenance or degeneration, and the
    images are not a viability assay. S10G significance letters do not support reduced
    colonization intensity for Ste11 or Hog1, despite broader prose. F% is not statistically
    distinguished; non-significance is not equivalence. No precise effect estimates,
    nutrient-transfer measurements or host drought-protection mediation are imported.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - source-1
  - source-2
- assessment_id: attribution-controls
  area: evidence
  topic: Original supplemental controls constrain causal interpretation
  outcome: supported
  summary: S13 exists in the original supplement and Table S2 documents two designed
    target regions per gene, but the displayed morphology is not independently attributable
    to both regions. S11 shows increases in some host MAPK transcripts despite its
    unaffected-expression caption, leaving secondary host effects and unmeasured off-targets
    open. Figure-specific five-biological-replicate captions differ from generic three-by-three
    qPCR Methods. Pull-down association and yeast complementation/localization do
    not establish native phosphorylation, kinase order, arbuscule rescue or direct
    transcriptional targets.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - source-1
  - source-2
- assessment_id: reference-identity
  area: grounding
  topic: Three exact strain-reference sequence bridges
  outcome: supported
  summary: Primary RefSeq XP_025172837.1, XP_025178881.1 and XP_025185210.1 match
    complete UniProt A0ACH0H0F8, A0ACH0HG21 and A0ACH0HJJ9 sequences at 680, 351 and
    359 residues. Native records identify DAOM197198, species 588596 and proteome
    UP001652987; all UniProt entries are unreviewed at entry 3/sequence 1. Table S1
    has a 2043-bp Ste11 ORF compatible with 680 residues plus stop, whereas main Results
    says 690; reversed table kinase-level product labels are not propagated. This
    is reference identity, not experimental-stock or construct resequencing.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
- assessment_id: semantic-grounding
  area: grounding
  topic: Whole proteins, family grounding and endpoint process stay distinct
  outcome: supported
  summary: Native InterPro:IPR038783 is the fungal Sty1/Hog1 family and is assigned
    to the exact RiHog1 example. Its broader parent IPR008352 includes additional
    MAP kinases. Generic kinase domains and GO activities do not identify whole Ste11
    or Pbs2, which retain reviewed labels. Seven arbuscule-related stanzas in the
    pinned GO release distinguish symbiont formation/regulation, structure and host
    membrane; none is asserted exactly equivalent to the combined development/maintenance
    endpoint. These registry terms do not provide independent phenotype or catalytic
    evidence.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - source-4
  - source-7
  - source-8
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Native originals, corrected canary and exact-source validation
  outcome: supported
  summary: 'Nine native source objects include one reused GO registration. All main
    figures and the stated supplemental scope were assessed. Eight new literal occurrences
    total 23 words; two historical root occurrences retain prior scope. Private audits
    flagged two bare-label excerpts and then reuse of one morphology excerpt across
    three edges. The final candidate uses distinct gene-specific reduction clauses
    with measurement context and passed unchanged validators. Publication statuses
    are {''pending'': 8, ''shared'': 1}; pending is not shared. Guarded curation,
    append-only history, maintained regeneration, product verification, live protein
    audit and full QC at the exact source commit passed. This is author self-review.'
  target_ids:
  - traitmech:000664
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
findings: []
actions: []
links:
- research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
- research/fungal_arbuscule_formation-causal-research-2026-12-14.md
- history/records/fungal_arbuscule_formation/2026-12-14T210911Z-codex-545b34.yaml
limitations:
- Representative fungal mechanism in Rhizophagus irregularis DAOM197198, tested by
  host-induced silencing in Astragalus sinicus hairy roots and TRV virus-induced silencing
  in Nicotiana benthamiana. Around 500 germinating spores per seedling, modified Long
  Ashton with 30 micromolar phosphate, 28 days establishment followed by 14 days at
  75% or 25% field water capacity; harvest 42 dpi. Separate gene perturbations support
  contributions of Ste11, Pbs2 and Hog1 to normal arbuscule development/maintenance
  and abundance. Each protein edge is conditional; their order and direct phosphorylation
  relationships are not established. Native Figures 5/6 and S9/S10 show residual colonization
  and abnormal/collapsed arbuscules; they do not separate failed initiation from later
  degeneration or establish cell death. A% decreases in both host systems and water
  regimes; F% is not statistically distinguished. S10G does not show significant M%
  reductions for Ste11 or Hog1. Empty-vector controls, fungal transcript checks and
  two host delivery systems support attribution, but no native rescue or RNAi-resistant
  complementation was reported. S13 and Table S2 document two designed regions per
  gene without separate morphology results for each. S11 shows some increased host
  MAPK transcripts despite its unaffected-expression caption, so off-target and secondary
  host effects remain unresolved. Figure-specific captions report five biological
  replicates while generic qPCR Methods state three biological by three technical
  replicates; no new statistical estimates are inferred. Protein binding in vitro
  and yeast complementation/localization do not establish the proposed native kinase
  sequence, receptor, transcription-factor targets, nutrient transfer or host drought-protection
  mediation. One-paper evidence is not independent-laboratory replication. The phenotype
  remains broad enough for liverwort thallus cells; this mechanism is not generalized
  to every arbuscule-forming taxon. Broader effects on fungal growth or stress fitness
  are not separated from a specific morphogenesis mechanism.
- All eight original main figures were viewed. Complete text from the 22-page original
  Appendix S1 was read; pages 1-14 were rendered and visually inspected. Pages 15-22
  received text review only. The dense S13 alignment was viewed, but not every nucleotide
  was transcribed or independently realigned. No raw laboratory data or image-forensics
  audit was performed.
- Original supplementary assessment resolves the earlier main-text canary's pending
  S9-S13 and figure questions. S10G does not support significant M% reductions for
  Ste11 or Hog1; S11 shows some increased host MAPK transcripts despite its caption.
  Table S1 reverses the Ste11/Hog1 kinase-level labels. Its 2043-bp Ste11 ORF is compatible
  with 680 residues plus stop, whereas main Results says 690. These discrepancies
  are retained explicitly.
- The three complete RefSeq sequences exactly match their UniProt counterparts and
  identify DAOM197198 reference material. This reference bridge does not resequence
  the experimental culture or silencing constructs. All three UniProt entries are
  unreviewed, entry version 3 and sequence version 1. Electronic annotations do not
  supply independent phenotype or kinase-substrate experiments.
- InterPro:IPR038783 identifies the fungal Sty1/Hog1 family; the broader IPR008352
  includes other MAP kinases. Generic kinase domains and activities are not whole
  Ste11 or Pbs2 identities. Reviewed labels retain those proteins and the development/maintenance
  process. Seven arbuscule-related GO stanzas were assessed in the pinned release;
  no complete ontology-absence or latest-release claim is made.
- The definition, parent, PROPOSED status, Entrophospora canonical example, historical
  root excerpts and prior scope discussion are retained. The historical 2019 onset
  discrepancy remains unresolved. This Rhizophagus mechanism is not transferred to
  that canonical example or to all liverwort-associated fungi.
- Nine native objects include one reused GO registration. Actual receipts govern successful
  sharing versus durable local import with publication pending. Generic failed library
  retrieval is not proof of remote absence. CBORG access remains budget-blocked; retained
  failed access attempts for the MST2 lead do not support graph edges. This is author
  self-review, not independent sign-off or exhaustive literature clearance.
tags:
- microbiology
- arbuscule-development
- fungal-symbiosis
- primary-evidence
```
