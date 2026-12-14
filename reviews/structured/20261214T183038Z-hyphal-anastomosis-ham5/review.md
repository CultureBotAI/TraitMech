# Hyphal anastomosis: HAM-5 scaffold contribution

- Review: 20261214T183038Z-hyphal-anastomosis-ham5
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T16:41:52Z
- Finished UTC: 2026-12-14T18:30:38Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the HAM-5 scaffold contribution while separating complex organization, kinase phosphorylation, completed fusion and reference-construct limits.

## Scope And Provenance

Whole record, four nodes and three edges, one protein reference, one cited canonical reference background, five fresh excerpts, three historical excerpts, discussions, history and affected products.

Selection: One whole fungal physiological phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d90e5a5677c5ccf75900d522a89ffafd32d1df4b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000605 | data/traits/physiology/hyphal_anastomosis.yaml | maintained | hyphal anastomosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000605 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000605 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000605 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000605 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000605 | Nine selected objects, actual local library receipts and five bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000605 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000605 | One unreviewed OR74A reference protein with live proteome membership passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Completed vegetative fusion and broader trait scope

identity: supported. Targets: traitmech:000605.

The unchanged definition, identifier, parent and PROPOSED status concern vegetative hyphal fusion with cytoplasmic continuity. Homing, contact, growth and postfusion consequences are separate endpoints. The generic GO cell-fusion process is explicitly scoped to the represented fungal context; it is not declared equivalent to the organismal phenotype.

### Whole HAM-5 to MAPK scaffold activity; edge 0

graph: supported. Targets: traitmech:000605.

Co-localization and controlled co-IP support organization of MAK-2 cascade components. HAM-5 loss removes MAK-2/MEK-2 puncta and reduces detectable association. Nonspecific MAK-2-mCherry binding requires phospho-p42/44 detection. Native figures support the conditional complex-association interpretation, without purified binary binding, stoichiometry or a quantitative zero-interaction claim.

### Scaffold activity to vegetative fusion; edge 1

graph: supported. Targets: traitmech:000605.

Gene loss and full-length rescue support a scaffold contribution to fusion. Most causal assays use germlings; mature-hypha imaging supports the vegetative extension. Residual MAK-2 phosphorylation and fusion-defective mutants retaining puncta prevent sufficiency or obligatory phosphorylation claims. WD40-deletion abundance and conflicting point-mutant promoter labels remain explicit.

### Completed fusion to anastomosis; edge 2

graph: supported. Targets: traitmech:000605.

The Results describe germling cytoplasmic mixing and mature-hypha membrane merger, with representative postfusion oscillation. Figure7 is a time-course example rather than a universal rate. FigureS4 slant morphology is a distinct readout. No nuclear fusion, mating, recombination or universal compatibility is inferred.

### OR74A reference, live proteome and construct limits

grounding: supported. Targets: traitmech:000605.

Unreviewed V5IN79 entry47/sequence1 maps to ham-5/NCU01789, taxon367110 and live reference proteome UP000001805. NCBI includes study WT-A FGSC2489 under OR74A. Length1686, S506 and RRK1128–1136 match reported landmarks, without full sequence verification of every engineered assay stock. Automated nuclear/coactivator annotations are not imported as experimental mechanism.

### Whole-protein label, scaffold function and bounded alternative source

grounding: supported. Targets: traitmech:000605.

Whole HAM-5 remains reviewed label-only because the inspected domain/superfamily and differently named family cross-references do not establish an exact protein identity. Active GO0005078 and GO0140253 identify function and process separately. The Charlton so268/complement comparison is retained as bounded alternative context, with heterokaryotic so238, failed so75 rescue and partial-source limits; it is not forced into an unverified protein chain.

### Native source inspection and exact-source validation

provenance: supported. Targets: traitmech:000605.

Nine selected objects include eight native primary/database/ontology representations and one partial web artifact; one ontology object is reused. Five literal excerpts and three historical occurrences retain actual inspection scopes. Publication states are {'pending': 9}; pending is not shared. Guarded curation, append-only history, maintained regeneration, scoped products, live protein/proteome audit and exact-source QC passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:web:hypha-charlton2012-publisher-extraction; https://journals.asm.org/doi/10.1128/ec.00191-12 | context_only | Unrewritten primary publisher excerpt lines61-189 read: title, abstract, Introduction, complete displayed Methods, Table1, genetic/colony/fusion Results and Figures1-4 captions. This representation ends during the plant-effects Results. Later Results/Discussion, original figures and separate supplement were not verified. Rewritten continuation and supplement output are discovery only and are excluded from literal checks. Native XML timed out then returned500; configured LBNL PDF, native supplement and Figure3 requests returned403. Web screenshot output did not deliver inspectable pixels. |
| source-2 | doi:10.1371/journal.pgen.1004783; https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1004783&amp;type=manuscript | supports | Native PLOS XML title/identity/CC0 permissions, both abstracts, complete Introduction, seven Results subsections including Table 1 and Figures 1–7 captions, complete Discussion including Figure 8 caption, and complete Methods read. Native 16-page PDF metadata checked; pages 6, 7 and 9 rendered and visually inspected, including Figures 3–5 and 7. XML supplement metadata/captions inspected for discovery; separate assets and movies are not established as read by this assessment. References cited in the paper were not all independently retrieved. |
| source-3 | doi:10.1371/journal.pgen.1004783; https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004783&amp;type=printable | supports | Native PLOS XML title/identity/CC0 permissions, both abstracts, complete Introduction, seven Results subsections including Table 1 and Figures 1–7 captions, complete Discussion including Figure 8 caption, and complete Methods read. Native 16-page PDF metadata checked; pages 6, 7 and 9 rendered and visually inspected, including Figures 3–5 and 7. XML supplement metadata/captions inspected for discovery; separate assets and movies are not established as read by this assessment. References cited in the paper were not all independently retrieved. |
| source-4 | doi:10.1371/journal.pgen.1004783.s015; https://journals.plos.org/plosgenetics/article/file?type=supplementary&amp;id=10.1371/journal.pgen.1004783.s015 | supports | Complete two-page native PDF text extracted and read. Page 1 table and footnote visually inspected; page 2 contains the two remaining cited-reference entries and was read as text. Native article metadata links this supplementary DOI. Referenced papers are not independently reviewed by reading this list. |
| source-5 | source:hypha:jonkers2014-figure-S4; https://journals.plos.org/plosgenetics/article/file?type=supplementary&amp;id=10.1371/journal.pgen.1004783.s004 | supports | Original one-frame 2049×1818 TIFF acquired, preserved and converted without resampling to PNG for visual inspection of all panels A–F and lane labels. Full native XML caption read. No raw blot exposures, quantitative densitometry or underlying biological replicate data were available in this asset. |
| source-6 | source:hypha:uniprot-Neurospora-HAM5-all-candidates; https://rest.uniprot.org/uniprotkb/search?query=gene%3Aham-5%20AND%20taxonomy_id%3A5141&amp;format=json&amp;size=100 | context_only | Native result read for accession, entry type, versions, complete 1686-residue sequence, gene/locus, organism, comments, references, protein-existence level, all features and selected EMBL/RefSeq/GO/InterPro/Proteomes cross-references. An initially truncated features display was recovered with compact field-level output. The current sequence was checked at S506 and RRK1128–1136; this is not full assay-stock resequencing. |
| source-7 | source:hypha:NCBITaxon367110; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=367110&amp;retmode=xml | context_only | Complete native taxonomy XML read, including equivalent names, strain rank, species parent, lineage, genetic codes and dates. |
| source-8 | source:hypha:proteome-UP000001805; https://rest.uniprot.org/proteomes/UP000001805.json | context_only | Complete native proteome JSON read, including identifier/type, taxonomy, strain string, component/genome cross-references, assembly, citation metadata, dates and completeness statistics. Linked genome sequences and publications were not independently read through this metadata. |
| source-9 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Complete active GO:0005078 and GO:0140253 stanzas inspected in the previously acquired native GO-basic object, data-version 2026-07-26 from the 2026-08-05 release archive. No whole-ontology manual review or latest-release claim. |

## Limits And Additional Notes

- The graph represents a Neurospora HAM-5 scaffold contribution to vegetative fusion, not a complete or universal fungal mechanism. Generic cell-cell fusion is broader than the organismal hyphal-anastomosis phenotype; the graph explicitly scopes it to the tested vegetative context.
- Native Jonkers2014 scientific XML, Methods, Table1, figure captions and Discussion were read. Original PDF Figures3–5 and7 were inspected. Genetic loss/full-length fusion rescue, controlled co-IP and imaging support scaffold organization. Co-IP does not establish purified binary binding or stoichiometry; MAK-2-mCherry binds nonspecifically and the MAK-2 association uses phospho-p42/44 detection. Results describe lost MEK-2/MAK-2 association as undetectable, while the Figure5 caption describes a significant reduction.
- Basal phospho-MAK-2 remains detectable without HAM-5. Other fusion-defective mutants retain puncta, so puncta alone are not sufficient. WD40 deletion reduces protein abundance, confounding a pure binding-site interpretation. S506A/E and RRK1128AAA retain reported fusion function; no essential individual phosphorylation-site or docking-motif edge is asserted.
- Most genetic/biochemical tests concern germlings, while mature-hypha imaging supports the vegetative extension. Native-promoter localization is limited by weak expression; most imaging uses tef-1-driven tagged protein. TableS2 labels some point-mutant constructs with tef-1 whereas Results name ccg-1. Preserve this discrepancy, unnamed engineered strains and duplicate table rows without inventing replication counts or exact construct equivalence.
- Native FigureS4 panelsA–F and strain-table page1 were visually inspected; both strain-table pages were read as text. Slant growth, protein abundance and complex association are separate readouts from completed fusion. Movies, raw blot exposures and accompanying Dettmann experiments were not independently reviewed. Representative fusion timing, image counts and pooled flasks are not fixed biological replication or universal kinetic parameters.
- Unreviewed V5IN79 entry47/sequence1 represents ham-5/NCU01789 in live reference proteome UP000001805 and taxon367110. NCBI names OR74A and includes FGSC2489, the study WT-A strain. Current1686-residue length, S506 and RRK1128–1136 landmarks match the paper, but this is not complete sequencing of every assay stock or GFP construct. Automated nuclear/coactivator annotations are not adopted. Whole HAM-5 remains reviewed label-only; broad domains and differently named family cross-references are not forced into exact identity.
- Active GO0005078 identifies scaffold activity and GO0140253 identifies cell-cell fusion. Only selected stanzas of the reused pinned GO release2026-07-26 were inspected; no latest-release or exhaustive exact-term-absence claim is made. Extracellular signals, membrane docking and terminal fusogens remain unresolved.
- The Charlton2012 canary is an unrewritten partial primary-text excerpt through fusion Results, not complete article review. Its later rewritten continuation and supplement summaries are excluded from primary proof. Native XML/PDF/figure access attempts failed. The cleaner so268/complement comparison is distinguished from heterokaryotic so238 and failed so75 rescue. This alternative-mechanism context does not become a protein-resolved graph in this change.
- Nine selected objects include eight native primary/database/ontology representations and one partial web artifact, with one ontology reuse. Library records and original hashes are verified; pending Drive publication is not sharing, and failed catalog retrieval is not proof of remote absence. Exact original request URLs remain in acquisition provenance; library metadata uses canonical PLOS DOI links and permitted public request descriptors.
- Definition, source, identifier, hierarchy, PROPOSED status and prior history remain unchanged. A cited OR74A/FGSC2489 wild-type reference example is added from the primary fusion comparison, strain table and native taxonomy, with tagged-derivative and assay-stage limits. Three historical evidence excerpts retain their earlier inspection scopes. Five new literal excerpts are verified against native primary XML. This is author self-review without independent scientific sign-off, paid research, PR or merge.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T183038Z-hyphal-anastomosis-ham5
kind: record
repository: culturebotai/TraitMech
title: 'Hyphal anastomosis: HAM-5 scaffold contribution'
started_at: '2026-12-14T16:41:52Z'
finished_at: '2026-12-14T18:30:38Z'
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
summary: Assess the HAM-5 scaffold contribution while separating complex organization,
  kinase phosphorylation, completed fusion and reference-construct limits.
source:
  git_revision: d90e5a5677c5ccf75900d522a89ffafd32d1df4b
  state: git_commit
  inputs:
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
    sha256: 83ad16024b8e613581810331a3020c746693d9daea7cb988437dad27347d74ff
    role: context
  - path: app/dashboard/priority.json
    sha256: 39f7f583d8edc6c453ffb4e89ff528243e27adf8c96ee56f72b27ed41bff2af7
    role: context
  - path: app/discussions/data.js
    sha256: a1d63f2ec76b792d71fb06bfae256b67f278c43b5a12d66f5c96fde7a8694c04
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/hyphal_anastomosis.yaml
    sha256: 0f20e4c8860f3e38ce85697df7cbbc87ea98091072566f2d126ddf8fd6ce27d2
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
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
  - path: history/records/hyphal_anastomosis/2026-12-14T180540Z-codex-d800dd.yaml
    sha256: 166564164fb68c1148444c03d7b85cd04cad73fed22296567d50a3eca771361c
    role: context
  - path: pages/browse.html
    sha256: 2153f98c45af48c922e82e82396941ad2d56f9c43499ae5a2e8d2480c4ff04ff
    role: context
  - path: pages/category/metabolism.html
    sha256: 8f9b95903816f1ae220578cd4727c4f852fb6afa994574a6abf22556df5e35b9
    role: context
  - path: pages/data/traits.json
    sha256: 416a8db86199598e957fa85a1372bca9d0a2a778077a3e9e23990889175e7817
    role: context
  - path: pages/traits/physiology/hyphal_anastomosis.html
    sha256: 0db70529347ebb9a5fa4627b2e4d5021a7852eb501d89a9a7d41385c2caf0452
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b99c82b9ae52fbefd68caa94aad53dc0509650e7a5d46295935d9f3ad73a9b4d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e37b554134a6b84e7b8de9d422a692e8e7cfd7ba2af1a3faa163a3590af6e12c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 562c81119d8a1cba7ae672f94400e39543def539501b8bcd51e8de627df13c79
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a6fe5fbd2b7eb91f26ed5ba5b1b9fd0a05eaf36e3e236af15c3f176dd793b9fb
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 8510f6e4ced5a114cd365251c1670874be48a1c22636caf52165abf659b9476e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 85dd7a4c183d3472f8713898be969b250f74f04fee189e0e93df3e5a5d0cf946
    role: context
  - path: research/hyphal_anastomosis-causal-research-2026-12-14.md
    sha256: f7fb45e3299f7574996c84e2e51ae25e814a8c85958f369e739e28bfac8fa128
    role: context
  - path: research/hyphal_anastomosis-causal-sources-2026-12-14.json
    sha256: 41135c7c8316a90a9d4177678d7d258855799917a6cd85dbb96d315cf19d304d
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
- target_id: traitmech:000605
  path: data/traits/physiology/hyphal_anastomosis.yaml
  label: hyphal anastomosis
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, four nodes and three edges, one protein reference, one
    cited canonical reference background, five fresh excerpts, three historical excerpts,
    discussions, history and affected products.
  selection: One whole fungal physiological phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000605
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Movies, raw blot exposures, unselected original figure pixels and accompanying
      Dettmann experiments were not independently reviewed. The Charlton source is
      a partial primary excerpt; rewritten continuation is excluded.
  - target: Historical definition and boundary evidence
    reason: Three earlier evidence occurrences retain their historical inspection
      scope; not every earlier full-text or visual review was repeated.
  - target: Complete or universal fusion mechanism
    reason: No universal fungal dependency, sufficient puncta, obligatory basal kinase
      activation, purified binary binding, identified extracellular signal or terminal
      fusogen is asserted.
  - target: Exhaustive surveillance
    reason: Bounded source acquisition does not establish exhaustive literature or
      correction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000605
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000605
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000605
  command: uv run --offline python .temp/causal-20261210/inspect_hypha_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000605
  command: uv run --offline python .temp/causal-20261210/verify_hypha_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine selected objects, actual local library receipts and five bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000605
  command: uv run --offline python .temp/causal-20261210/verify_hypha_sources.py verify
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
  - traitmech:000605
  command: uv run --offline python .temp/causal-20261210/check_hypha_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One unreviewed OR74A reference protein with live proteome membership passed
    the live audit with explicit historical construct limits.
  target_ids:
  - traitmech:000605
  command: uv run --offline python .temp/causal-20261210/run_hypha_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:web:hypha-charlton2012-publisher-extraction
  locator: https://journals.asm.org/doi/10.1128/ec.00191-12
  accessed_at: '2026-12-14T18:04:07.675919Z'
  support: context_only
  summary: 'Unrewritten primary publisher excerpt lines61-189 read: title, abstract,
    Introduction, complete displayed Methods, Table1, genetic/colony/fusion Results
    and Figures1-4 captions. This representation ends during the plant-effects Results.
    Later Results/Discussion, original figures and separate supplement were not verified.
    Rewritten continuation and supplement output are discovery only and are excluded
    from literal checks. Native XML timed out then returned500; configured LBNL PDF,
    native supplement and Figure3 requests returned403. Web screenshot output did
    not deliver inspectable pixels.'
  snapshot_sha256: c1449806d43b29519284c5f7ae78958dbae12697a1ef600e38a9104844685539
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1004783
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1004783&type=manuscript
  accessed_at: '2026-12-14T18:04:07.678434Z'
  support: supports
  summary: Native PLOS XML title/identity/CC0 permissions, both abstracts, complete
    Introduction, seven Results subsections including Table 1 and Figures 1–7 captions,
    complete Discussion including Figure 8 caption, and complete Methods read. Native
    16-page PDF metadata checked; pages 6, 7 and 9 rendered and visually inspected,
    including Figures 3–5 and 7. XML supplement metadata/captions inspected for discovery;
    separate assets and movies are not established as read by this assessment. References
    cited in the paper were not all independently retrieved.
  snapshot_sha256: be8661062f60b3799093141f516f470c0ee8a426fcc9a26cc82e008a1cb4b81e
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1004783
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004783&type=printable
  accessed_at: '2026-12-14T18:04:07.689784Z'
  support: supports
  summary: Native PLOS XML title/identity/CC0 permissions, both abstracts, complete
    Introduction, seven Results subsections including Table 1 and Figures 1–7 captions,
    complete Discussion including Figure 8 caption, and complete Methods read. Native
    16-page PDF metadata checked; pages 6, 7 and 9 rendered and visually inspected,
    including Figures 3–5 and 7. XML supplement metadata/captions inspected for discovery;
    separate assets and movies are not established as read by this assessment. References
    cited in the paper were not all independently retrieved.
  snapshot_sha256: 3092843448d76ce717b6a5dd38ad0af0672310033a89fb787cd2630265de050c
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1004783.s015
  locator: https://journals.plos.org/plosgenetics/article/file?type=supplementary&id=10.1371/journal.pgen.1004783.s015
  accessed_at: '2026-12-14T18:04:07.691847Z'
  support: supports
  summary: Complete two-page native PDF text extracted and read. Page 1 table and
    footnote visually inspected; page 2 contains the two remaining cited-reference
    entries and was read as text. Native article metadata links this supplementary
    DOI. Referenced papers are not independently reviewed by reading this list.
  snapshot_sha256: 86555551efd1a648a4f100a7fe56760963fe120935e0a80a5396b50e6ac18b1f
- evidence_id: source-5
  kind: primary_source
  reference: source:hypha:jonkers2014-figure-S4
  locator: https://journals.plos.org/plosgenetics/article/file?type=supplementary&id=10.1371/journal.pgen.1004783.s004
  accessed_at: '2026-12-14T18:04:07.717892Z'
  support: supports
  summary: Original one-frame 2049×1818 TIFF acquired, preserved and converted without
    resampling to PNG for visual inspection of all panels A–F and lane labels. Full
    native XML caption read. No raw blot exposures, quantitative densitometry or underlying
    biological replicate data were available in this asset.
  snapshot_sha256: db69262ffae0a88a6520ac8d9964384f9910b47cc957dcb24d2e406f77ae0e3a
- evidence_id: source-6
  kind: database
  reference: source:hypha:uniprot-Neurospora-HAM5-all-candidates
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3Aham-5%20AND%20taxonomy_id%3A5141&format=json&size=100
  accessed_at: '2026-12-14T18:04:07.720031Z'
  support: context_only
  summary: Native result read for accession, entry type, versions, complete 1686-residue
    sequence, gene/locus, organism, comments, references, protein-existence level,
    all features and selected EMBL/RefSeq/GO/InterPro/Proteomes cross-references.
    An initially truncated features display was recovered with compact field-level
    output. The current sequence was checked at S506 and RRK1128–1136; this is not
    full assay-stock resequencing.
  snapshot_sha256: 05b8b58b725984749267de1ab2d962f3d1f478b55b481ab28d2cc9be6f35272d
- evidence_id: source-7
  kind: database
  reference: source:hypha:NCBITaxon367110
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=367110&retmode=xml
  accessed_at: '2026-12-14T18:04:07.724139Z'
  support: context_only
  summary: Complete native taxonomy XML read, including equivalent names, strain rank,
    species parent, lineage, genetic codes and dates.
  snapshot_sha256: a67f70b26ea54e25be7b9fdf59e820d242b8fec085ca6cf2779156fe528c3559
- evidence_id: source-8
  kind: database
  reference: source:hypha:proteome-UP000001805
  locator: https://rest.uniprot.org/proteomes/UP000001805.json
  accessed_at: '2026-12-14T18:04:07.726265Z'
  support: context_only
  summary: Complete native proteome JSON read, including identifier/type, taxonomy,
    strain string, component/genome cross-references, assembly, citation metadata,
    dates and completeness statistics. Linked genome sequences and publications were
    not independently read through this metadata.
  snapshot_sha256: c1509b93e1f6f03617d446f42a6e8461b16a1793e3fc1e3fb81a1616efed4fe1
- evidence_id: source-9
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-14T18:04:07.948082Z'
  support: context_only
  summary: Complete active GO:0005078 and GO:0140253 stanzas inspected in the previously
    acquired native GO-basic object, data-version 2026-07-26 from the 2026-08-05 release
    archive. No whole-ontology manual review or latest-release claim.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Completed vegetative fusion and broader trait scope
  outcome: supported
  summary: The unchanged definition, identifier, parent and PROPOSED status concern
    vegetative hyphal fusion with cytoplasmic continuity. Homing, contact, growth
    and postfusion consequences are separate endpoints. The generic GO cell-fusion
    process is explicitly scoped to the represented fungal context; it is not declared
    equivalent to the organismal phenotype.
  target_ids:
  - traitmech:000605
  evidence_ids:
  - source-2
  - source-3
  - source-9
- assessment_id: scaffold
  area: graph
  topic: Whole HAM-5 to MAPK scaffold activity; edge 0
  outcome: supported
  summary: Co-localization and controlled co-IP support organization of MAK-2 cascade
    components. HAM-5 loss removes MAK-2/MEK-2 puncta and reduces detectable association.
    Nonspecific MAK-2-mCherry binding requires phospho-p42/44 detection. Native figures
    support the conditional complex-association interpretation, without purified binary
    binding, stoichiometry or a quantitative zero-interaction claim.
  target_ids:
  - traitmech:000605
  evidence_ids:
  - source-2
  - source-3
  - source-5
- assessment_id: fusion-contribution
  area: graph
  topic: Scaffold activity to vegetative fusion; edge 1
  outcome: supported
  summary: Gene loss and full-length rescue support a scaffold contribution to fusion.
    Most causal assays use germlings; mature-hypha imaging supports the vegetative
    extension. Residual MAK-2 phosphorylation and fusion-defective mutants retaining
    puncta prevent sufficiency or obligatory phosphorylation claims. WD40-deletion
    abundance and conflicting point-mutant promoter labels remain explicit.
  target_ids:
  - traitmech:000605
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-5
- assessment_id: endpoint
  area: graph
  topic: Completed fusion to anastomosis; edge 2
  outcome: supported
  summary: The Results describe germling cytoplasmic mixing and mature-hypha membrane
    merger, with representative postfusion oscillation. Figure7 is a time-course example
    rather than a universal rate. FigureS4 slant morphology is a distinct readout.
    No nuclear fusion, mating, recombination or universal compatibility is inferred.
  target_ids:
  - traitmech:000605
  evidence_ids:
  - source-2
  - source-3
  - source-5
- assessment_id: reference-identity
  area: grounding
  topic: OR74A reference, live proteome and construct limits
  outcome: supported
  summary: Unreviewed V5IN79 entry47/sequence1 maps to ham-5/NCU01789, taxon367110
    and live reference proteome UP000001805. NCBI includes study WT-A FGSC2489 under
    OR74A. Length1686, S506 and RRK1128–1136 match reported landmarks, without full
    sequence verification of every engineered assay stock. Automated nuclear/coactivator
    annotations are not imported as experimental mechanism.
  target_ids:
  - traitmech:000605
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - source-4
  - source-2
- assessment_id: grounding-and-alternatives
  area: grounding
  topic: Whole-protein label, scaffold function and bounded alternative source
  outcome: supported
  summary: Whole HAM-5 remains reviewed label-only because the inspected domain/superfamily
    and differently named family cross-references do not establish an exact protein
    identity. Active GO0005078 and GO0140253 identify function and process separately.
    The Charlton so268/complement comparison is retained as bounded alternative context,
    with heterokaryotic so238, failed so75 rescue and partial-source limits; it is
    not forced into an unverified protein chain.
  target_ids:
  - traitmech:000605
  evidence_ids:
  - source-6
  - source-9
  - source-1
- assessment_id: provenance
  area: provenance
  topic: Native source inspection and exact-source validation
  outcome: supported
  summary: 'Nine selected objects include eight native primary/database/ontology representations
    and one partial web artifact; one ontology object is reused. Five literal excerpts
    and three historical occurrences retain actual inspection scopes. Publication
    states are {''pending'': 9}; pending is not shared. Guarded curation, append-only
    history, maintained regeneration, scoped products, live protein/proteome audit
    and exact-source QC passed. This is author self-review.'
  target_ids:
  - traitmech:000605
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
- research/hyphal_anastomosis-causal-sources-2026-12-14.json
- research/hyphal_anastomosis-causal-research-2026-12-14.md
- history/records/hyphal_anastomosis/2026-12-14T180540Z-codex-d800dd.yaml
limitations:
- The graph represents a Neurospora HAM-5 scaffold contribution to vegetative fusion,
  not a complete or universal fungal mechanism. Generic cell-cell fusion is broader
  than the organismal hyphal-anastomosis phenotype; the graph explicitly scopes it
  to the tested vegetative context.
- Native Jonkers2014 scientific XML, Methods, Table1, figure captions and Discussion
  were read. Original PDF Figures3–5 and7 were inspected. Genetic loss/full-length
  fusion rescue, controlled co-IP and imaging support scaffold organization. Co-IP
  does not establish purified binary binding or stoichiometry; MAK-2-mCherry binds
  nonspecifically and the MAK-2 association uses phospho-p42/44 detection. Results
  describe lost MEK-2/MAK-2 association as undetectable, while the Figure5 caption
  describes a significant reduction.
- Basal phospho-MAK-2 remains detectable without HAM-5. Other fusion-defective mutants
  retain puncta, so puncta alone are not sufficient. WD40 deletion reduces protein
  abundance, confounding a pure binding-site interpretation. S506A/E and RRK1128AAA
  retain reported fusion function; no essential individual phosphorylation-site or
  docking-motif edge is asserted.
- Most genetic/biochemical tests concern germlings, while mature-hypha imaging supports
  the vegetative extension. Native-promoter localization is limited by weak expression;
  most imaging uses tef-1-driven tagged protein. TableS2 labels some point-mutant
  constructs with tef-1 whereas Results name ccg-1. Preserve this discrepancy, unnamed
  engineered strains and duplicate table rows without inventing replication counts
  or exact construct equivalence.
- Native FigureS4 panelsA–F and strain-table page1 were visually inspected; both strain-table
  pages were read as text. Slant growth, protein abundance and complex association
  are separate readouts from completed fusion. Movies, raw blot exposures and accompanying
  Dettmann experiments were not independently reviewed. Representative fusion timing,
  image counts and pooled flasks are not fixed biological replication or universal
  kinetic parameters.
- Unreviewed V5IN79 entry47/sequence1 represents ham-5/NCU01789 in live reference
  proteome UP000001805 and taxon367110. NCBI names OR74A and includes FGSC2489, the
  study WT-A strain. Current1686-residue length, S506 and RRK1128–1136 landmarks match
  the paper, but this is not complete sequencing of every assay stock or GFP construct.
  Automated nuclear/coactivator annotations are not adopted. Whole HAM-5 remains reviewed
  label-only; broad domains and differently named family cross-references are not
  forced into exact identity.
- Active GO0005078 identifies scaffold activity and GO0140253 identifies cell-cell
  fusion. Only selected stanzas of the reused pinned GO release2026-07-26 were inspected;
  no latest-release or exhaustive exact-term-absence claim is made. Extracellular
  signals, membrane docking and terminal fusogens remain unresolved.
- The Charlton2012 canary is an unrewritten partial primary-text excerpt through fusion
  Results, not complete article review. Its later rewritten continuation and supplement
  summaries are excluded from primary proof. Native XML/PDF/figure access attempts
  failed. The cleaner so268/complement comparison is distinguished from heterokaryotic
  so238 and failed so75 rescue. This alternative-mechanism context does not become
  a protein-resolved graph in this change.
- Nine selected objects include eight native primary/database/ontology representations
  and one partial web artifact, with one ontology reuse. Library records and original
  hashes are verified; pending Drive publication is not sharing, and failed catalog
  retrieval is not proof of remote absence. Exact original request URLs remain in
  acquisition provenance; library metadata uses canonical PLOS DOI links and permitted
  public request descriptors.
- Definition, source, identifier, hierarchy, PROPOSED status and prior history remain
  unchanged. A cited OR74A/FGSC2489 wild-type reference example is added from the
  primary fusion comparison, strain table and native taxonomy, with tagged-derivative
  and assay-stage limits. Three historical evidence excerpts retain their earlier
  inspection scopes. Five new literal excerpts are verified against native primary
  XML. This is author self-review without independent scientific sign-off, paid research,
  PR or merge.
tags:
- microbiology
- hyphal-anastomosis
- ham5
- primary-evidence
```
