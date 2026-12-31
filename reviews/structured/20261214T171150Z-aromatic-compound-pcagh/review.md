# Aromatic compound degradation: ADP1 PcaG/PcaH mechanism

- Review: 20261214T171150Z-aromatic-compound-pcagh
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T15:48:47Z
- Finished UTC: 2026-12-14T17:11:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess conditional PcaG/PcaH contributions to joint enzyme function and nutritional aromatic catabolism, retaining selection, sequence and source-access limits.

## Scope And Provenance

Whole record, five nodes and four edges, two reference proteins, one wild-type strain example, seven fresh excerpts, two historical excerpts, discussions, history and affected products.

Selection: One whole microbial catabolic phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 18a79a8fb5cdbb58c47699d76962419c1ff22bcb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000130 | data/traits/metabolism/aromatic_compound_degradation.yaml | maintained | aromatic compound degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000130 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000130 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000130 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000130 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000130 | Eight selected objects, actual local library receipts and seven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000130 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000130 | Two reviewed ADP1 reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Aromatic compounds including non-hydrocarbon substrates

identity: supported. Targets: traitmech:000130.

The retained definition, identifier, parent and PROPOSED status cover aromatic compounds beyond hydrocarbons. Protocatechuate-supported growth realizes one representative non-hydrocarbon route. The canonical example is the2001 wild-type ADP1 context, distinct from genetic-selection and reporter derivatives. Native taxonomy connects historical names with current ADP1 identity.

### Conditional PcaG and PcaH contributions; edges0–1

graph: supported. Targets: traitmech:000130.

Sequence-defined lesions, marker rescue and linked suppressors support joint subunit contributions. Initial selection relieves toxic intermediate accumulation on succinate; later nutritional tests follow downstream pcaBDK restoration. The regulatory exception is separated. These are genetic functional inferences, not purified kinetic or thermal-denaturation measurements for each variant. Structural models and conflicting table residue notation are not adopted as atomic edges.

### Joint activity, catabolism and trait; edges2–3

graph: supported. Targets: traitmech:000130.

The genetic study connects the protocatechuate branch with p-hydroxybenzoate-supported growth, without relabeling that precursor assay direct protocatechuate growth. The2001 study separately measures native extract activity and growth on protocatechuate itself. Reporter signals and technical repeat counts are distinct from native activity and biological sampling. The edge integrates conditional primary observations without individual sufficiency, complete carbon accounting or engineered catechol substrate-range generalization.

### Reviewed reference identity and deposited/current comparison

grounding: supported. Targets: traitmech:000130.

P20371/PcaG entry167/sequence3 and P20372/PcaH entry172/sequence2 have verified native strain, locus and version metadata. Full deposited translations confirm identity of PcaH to the current beta reference and one linear64 Ser/Gly difference in PcaG. The currently served L05770.5 is an updated deposition, not an archived original release. Structural residue coordinates and actual mutant constructs remain separate; no full assay-stock identity is claimed.

### Whole-subunit families versus activity and process

grounding: supported. Targets: traitmech:000130.

Native IPR012786 and IPR012785 definitions represent alpha and beta families, rather than shared domains or one strain accession. GO0018578 identifies joint function and GO0019619 identifies protocatechuate catabolism. The InterPro chemical gloss error and electronic alpha iron-binding implications are not imported. The GO review covers only three exact stanzas in a reused pinned release and makes no latest-release or global-absence claim.

### Primary text, tables, captions and inaccessible originals

evidence: supported. Targets: traitmech:000130.

The1999 scientific text includes three tables and three figure captions; the2001 text includes Table1 and eight captions. The first institutional-ladder return was a rejected browser challenge; other attempted native routes failed. No original article or figure pixels were acquired. Source findings preserve selection, sampling, proposed regulatory explanations and full-text/figure limits; database statements do not substitute for primary experiments.

### Guarded mutation, actual receipts and exact-source checks

provenance: supported. Targets: traitmech:000130.

Eight selected objects include six native database/ontology representations, one reused among them, and two web-extracted primary articles. Seven literal excerpts and two historical occurrences retain their verified scopes. Actual publication statuses are {'pending': 8}; pending is not shared. Guarded writing, append-only history, maintained regeneration, scoped product checks, live reference-protein audit and exact-source QC passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:web:aromc-dargenio1999-publisher-extraction; https://journals.asm.org/doi/full/10.1128/jb.181.20.6478-6487.1999 | supports | Publisher scientific text through the complete Discussion, Methods, Results, all three tables and three figure captions read; main lines 0-318 retained, with selected subsequent references. No native article file or figure pixels acquired. Initial PMC discovery, its later challenge responses, failed native XML/HTML and rejected institutional-ladder challenge are distinct from the accepted web-extraction artifact. |
| source-2 | source:web:aromc-trautwein2001-publisher-extraction; https://journals.asm.org/doi/full/10.1128/jb.183.3.873-881.2001 | supports | Publisher scientific text from title through complete Discussion read, including Methods, Results, Table1 and all eight figure captions, with selected reference metadata. Native JATS returned500 and configured LBNL access resolved a EuropePMC route that returned403; PMC web was a browser challenge. No native original, figure pixels or independent reinspection of the earlier assay-method paper was available. |
| source-3 | source:aromc:uniprot-reviewed-A-baylyi-pca-candidates; https://rest.uniprot.org/uniprotkb/search?query=%28gene%3ApcaG+OR+gene%3ApcaH%29+AND+organism_name%3A%22Acinetobacter+baylyi%22+AND+reviewed%3Atrue&amp;format=json&amp;size=100 | context_only | Both native entries inspected for identity, reviewed status, taxon/strain aliases, versions, complete current sequences, gene/locus names, comments, reference metadata, selected EMBL/RefSeq/Proteomes/GO/InterPro/Pfam cross-references and all non-secondary-structure features. Initial verbose output was truncated; focused follow-up recovered the selected reference/cross-reference and feature fields. No manual review of every secondary-structure or external cross-reference field is claimed. |
| source-4 | source:ncbitaxon:62977-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=62977&amp;retmode=xml | context_only | Complete2616-byte native XML read, including equivalent names, strain rank, parent, lineage, genetic codes and dates. |
| source-5 | source:ena:L05770-embl; https://www.ebi.ac.uk/ena/browser/api/embl/L05770 | context_only | Native EMBL header, version/update history, all19 reference metadata entries, source-strain block, article cross-references and complete pcaH/pcaG CDS qualifiers/translations read. Complete deposited PcaH and PcaG translations were compared position-by-position with the current UniProt sequences. Other CDS annotations and the full45324-base sequence were not manually reviewed. |
| source-6 | source:interpro:IPR012785-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012785/ | context_only | Complete native InterPro JSON read: family identity, full description, integrated signatures, hierarchy, GO annotations, references and metadata. Linked papers and structures were not independently acquired through this object. |
| source-7 | source:interpro:IPR012786-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012786/ | context_only | Complete native InterPro JSON read: family identity, full description, integrated signatures, hierarchy, GO annotations, references and metadata. Linked papers and structures were not independently acquired through this object. |
| source-8 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Only complete GO0018578, GO0019619 and GO0043639 stanzas newly read in the reused GO-basic object: data-version2026-07-26 from the2026-08-05 archive. No whole-ontology manual-review or latest-release claim. |

## Limits And Additional Notes

- One representative aerobic ADP1 pathway is supported. Two whole-subunit families contribute jointly to the dioxygenase system, which contributes to nutritional aromatic catabolism. No individual subunit sufficiency, universal necessity or complete downstream pathway is asserted.
- D'Argenio1999 was read as complete primary publisher scientific text, all three tables and three figure captions. Native JATS returned500, publisher HTML403, and an institutional-ladder file nominally returned successfully but contained a reCAPTCHA page; it was rejected. No original figure pixels were inspected. Initial succinate-plus-aromatic resistance selection relieves toxic intermediate accumulation, whereas growth on p-hydroxybenzoate as sole carbon and energy is tested after restoration of pcaBDK. Marker rescue, linked suppressors and donor-DNA transfer support conditional genetic function; they are not purified kinetics or thermal-denaturation measurements for every mutant. One PcaU mutant is a separate exception.
- The1999 structural residue numbering contains alignment gaps and beta coordinates beginning around300. Its Gly60/Ser60 background distinction is retained without silent linear-coordinate conversion. The Q(88a)H/N(88a)H table discrepancy, proposed amplification suppressors and atomistic structural consequences are not converted into positive edges. Engineered R133H catechol use in a transposed, restored downstream pathway is excluded from the native substrate scope.
- Trautwein and Gerischer2001 was read through the complete scientific text, Table1 and all eight figure captions. Native JATS returned500 and configured LBNL access resolved a EuropePMC route returning403; no native original or figure pixels were obtained. Its earlier referenced assay-method paper was not independently reacquired. Native extract enzyme activity and wild-type growth are distinct from lacZ reporters in recA-negative derivatives. Technical extract repetitions are not biological n. Between-culture variation is reported without a fixed sample count for every comparison. Proposed internal inducer, transport and molecular-regulatory explanations are not established edges.
- The canonical example uses the2001 wild-type ADP1 context in mineral medium at30C with5mM aromatic substrate, not the reporter or selected mutant strains. NCBI taxon62977 connects Acinetobacter baylyi ADP1 with historical Acinetobacter calcoaceticus ADP1/BD413 naming. Taxonomy establishes identity, not growth or exact laboratory-stock sequence.
- Reviewed P20371/PcaG, entry167/sequence3,209 residues and P20372/PcaH, entry172/sequence2,241 residues have native strain/locus metadata. The full currently served L05770.5 translations were compared: AAC37153.1/PcaH is identical to P20372, whereas AAC37154.1/PcaG differs from P20371 only at linear64, Ser versus Gly. The deposited object was updated after the original sequence publications; it is not an archived1990 release. Complete protein comparison is not full assay-stock resequencing or verification of every engineered construct. The full nucleotide sequence and unrelated cluster CDS features were not manually reviewed.
- Native InterPro IPR012786 and IPR012785 are alpha/beta whole-subunit families, distinct from shared intradiol domains and strain accessions. Their protocatechuate-as-dihydroxybenzene gloss is erroneous and not adopted. Electronic alpha iron-binding implications do not establish an alpha catalytic iron site. No cofactor stoichiometry, structural or kinetic claim is imported from registry prose. Active GO0018578 and GO0019619 identify joint function and process. Only three selected GO stanzas were newly inspected in the reused2026-07-26 ontology object from the August5 archive; no latest-release or whole-ontology review is claimed.
- Eight source objects include six native database/ontology representations and two primary-text web artifacts, with one reused ontology. Seven new registrations are attempted; actual verified receipts distinguish pending from shared. No original primary article file was acquired in this record pass. Catalog/get failures establish no remote absence. Prior CBORG quota failures remain documented without redundant retries or an exhaustive-search claim.
- Definition, FAPROTAX source, parent, identifier, PROPOSED status and earlier history are retained. Two historical Seo review occurrences were not freshly full-text verified. Seven new literal excerpts are checked case-sensitively against the primary scientific text. The graph keeps downstream product and assimilation gaps open and claims no complete carbon balance or universal aromatic chemistry. This is author self-review, without independent scientific sign-off, paid research, PR or merge.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T171150Z-aromatic-compound-pcagh
kind: record
repository: culturebotai/TraitMech
title: 'Aromatic compound degradation: ADP1 PcaG/PcaH mechanism'
started_at: '2026-12-14T15:48:47Z'
finished_at: '2026-12-14T17:11:50Z'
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
summary: Assess conditional PcaG/PcaH contributions to joint enzyme function and nutritional
  aromatic catabolism, retaining selection, sequence and source-access limits.
source:
  git_revision: 18a79a8fb5cdbb58c47699d76962419c1ff22bcb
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
    sha256: 6d656f8b3eccf35d15ef88d647e3942296d411a675bf86c0be9956e8e42e236c
    role: context
  - path: app/dashboard/priority.json
    sha256: 9bd3719d8202eb32f95ba54683ee24c9226cbcfbcee3f78aef3a1ea4f0e88c1f
    role: context
  - path: app/discussions/data.js
    sha256: de87cebfa9700ad2ea2fce8157352b2b09612046d8e341eca87face2502667c7
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/aromatic_compound_degradation.yaml
    sha256: 8b8c545dadf91c9e9fccffb615a8fd88fa06bfaa8a9ddfe339ef0a28bce84403
    role: target
  - path: data/traits/metabolism/aromatic_hydrocarbon_degradation.yaml
    sha256: 92c21fdeb92853f67dd44585dadd746d6ea4d0c5bcd7f43539186c820565f22e
    role: context
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 320e76a3e73693cb8878ddbc82382428b4f47ecb202f5e200525a0c0afefa2be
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
  - path: history/records/aromatic_compound_degradation/2026-12-14T164255Z-codex-937168.yaml
    sha256: 73230e1347dc8777ad9f5dd5bf26f3b7f064250552c140c7899ff2ab9e82d1c1
    role: context
  - path: pages/browse.html
    sha256: c5ea0e4b9d9c3501f58abf8f80489136cc4f424ec9917bbbf88c1786829bbae7
    role: context
  - path: pages/category/metabolism.html
    sha256: 0405671914d18b5105d4523893bd52bca83e8a3f5c33e2328147f55b0c862e2b
    role: context
  - path: pages/data/traits.json
    sha256: a29545917aecc68bf4933de3d54f94039a75d876974da47def62f16061d3fe34
    role: context
  - path: pages/traits/metabolism/aromatic_compound_degradation.html
    sha256: 881e2dd0b5a391081322233046024e4a445b23378ccfcc105e3a973a09b77bec
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2cf3224491038a4759b347278632fea2f3f3083e6537d44881d100e2ae79bb50
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1d4ce187c2da89b96a2c8110622a0ddc45d27cd53b706c43ae66d89910221acb
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 770d94b83604a457bd48eb64d47b1ff26df40b0c95332b16bd0ee76ba2a8caee
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: fb2720dd339b49f438e583f0522ffcc57fda7650225b80f7ae64aef4722fc1f4
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 4862aa87c8aa6282d1662e42ad2e7779b317289793523da8becdc44964a2c2bf
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 2174f0c539ea5ae9115cc90a9c157372efd13331ed250e5c7c417d82081e624d
    role: context
  - path: research/aromatic_compound_degradation-causal-research-2026-12-14.md
    sha256: 5ca9eef7d0bb09add7a4bf6e31d464e8bbacc6e93ed8db987d98ba4ef12621a9
    role: context
  - path: research/aromatic_compound_degradation-causal-sources-2026-12-14.json
    sha256: 3d2a746e43048bb377cb78119002181a8a803ad3111e63783097c06ae39dde6b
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
- target_id: traitmech:000130
  path: data/traits/metabolism/aromatic_compound_degradation.yaml
  label: aromatic compound degradation
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes and four edges, two reference proteins, one
    wild-type strain example, seven fresh excerpts, two historical excerpts, discussions,
    history and affected products.
  selection: One whole microbial catabolic phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000130
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Primary scientific text, tables and captions were available through web
      extraction; original article files and figure pixels were unavailable through
      attempted routes. The earlier referenced extract-assay method paper and every
      historical construct were not independently reacquired.
  - target: Historical definition and review evidence
    reason: FAPROTAX definition source and Seo review occurrences retain historical
      scope without fresh full-text verification.
  - target: Complete or universal mechanism
    reason: No complete product/assimilation pathway, carbon budget, universal substrate
      range, individual subunit sufficiency, atomistic structural consequence or engineered
      catechol range is asserted.
  - target: Exhaustive surveillance
    reason: Bounded searches and preserved CBORG quota failures do not establish exhaustive
      literature or correction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000130
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000130
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000130
  command: uv run --offline python .temp/causal-20261210/inspect_aromc_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000130
  command: uv run --offline python .temp/causal-20261210/verify_aromc_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eight selected objects, actual local library receipts and seven bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000130
  command: uv run --offline python .temp/causal-20261210/verify_aromc_sources.py verify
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
  - traitmech:000130
  command: uv run --offline python .temp/causal-20261210/check_aromc_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Two reviewed ADP1 reference proteins passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000130
  command: uv run --offline python .temp/causal-20261210/run_aromc_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:web:aromc-dargenio1999-publisher-extraction
  locator: https://journals.asm.org/doi/full/10.1128/jb.181.20.6478-6487.1999
  accessed_at: '2026-12-14T16:41:34.522497Z'
  support: supports
  summary: Publisher scientific text through the complete Discussion, Methods, Results,
    all three tables and three figure captions read; main lines 0-318 retained, with
    selected subsequent references. No native article file or figure pixels acquired.
    Initial PMC discovery, its later challenge responses, failed native XML/HTML and
    rejected institutional-ladder challenge are distinct from the accepted web-extraction
    artifact.
  snapshot_sha256: fb8c1e5750310b51a733687e3e5977f77f0632e24eb3381ba4eb3ef6ab3e3267
- evidence_id: source-2
  kind: primary_source
  reference: source:web:aromc-trautwein2001-publisher-extraction
  locator: https://journals.asm.org/doi/full/10.1128/jb.183.3.873-881.2001
  accessed_at: '2026-12-14T16:41:34.524562Z'
  support: supports
  summary: Publisher scientific text from title through complete Discussion read,
    including Methods, Results, Table1 and all eight figure captions, with selected
    reference metadata. Native JATS returned500 and configured LBNL access resolved
    a EuropePMC route that returned403; PMC web was a browser challenge. No native
    original, figure pixels or independent reinspection of the earlier assay-method
    paper was available.
  snapshot_sha256: 4e01baa9a92ed7c96bf10bbc2fe6e500524cf065b33203583c62581341ee2862
- evidence_id: source-3
  kind: database
  reference: source:aromc:uniprot-reviewed-A-baylyi-pca-candidates
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene%3ApcaG+OR+gene%3ApcaH%29+AND+organism_name%3A%22Acinetobacter+baylyi%22+AND+reviewed%3Atrue&format=json&size=100
  accessed_at: '2026-12-14T16:41:34.526104Z'
  support: context_only
  summary: Both native entries inspected for identity, reviewed status, taxon/strain
    aliases, versions, complete current sequences, gene/locus names, comments, reference
    metadata, selected EMBL/RefSeq/Proteomes/GO/InterPro/Pfam cross-references and
    all non-secondary-structure features. Initial verbose output was truncated; focused
    follow-up recovered the selected reference/cross-reference and feature fields.
    No manual review of every secondary-structure or external cross-reference field
    is claimed.
  snapshot_sha256: b32c76bf61dcb8bc673ed85b87899f96b808990b20d7ca32d8d7d761a17bf07f
- evidence_id: source-4
  kind: database
  reference: source:ncbitaxon:62977-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=62977&retmode=xml
  accessed_at: '2026-12-14T16:41:34.527371Z'
  support: context_only
  summary: Complete2616-byte native XML read, including equivalent names, strain rank,
    parent, lineage, genetic codes and dates.
  snapshot_sha256: fe380b2b82b33937ffa34eda8155f70206fe9ed4c2c1446a6aa2dd0c7e93f042
- evidence_id: source-5
  kind: database
  reference: source:ena:L05770-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/L05770
  accessed_at: '2026-12-14T16:41:34.529283Z'
  support: context_only
  summary: Native EMBL header, version/update history, all19 reference metadata entries,
    source-strain block, article cross-references and complete pcaH/pcaG CDS qualifiers/translations
    read. Complete deposited PcaH and PcaG translations were compared position-by-position
    with the current UniProt sequences. Other CDS annotations and the full45324-base
    sequence were not manually reviewed.
  snapshot_sha256: 2ed2017218d9b3e34d6ede95344e58e9952f4465688ae74f54f5dac2aeb11e98
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR012785-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012785/
  accessed_at: '2026-12-14T16:41:34.530625Z'
  support: context_only
  summary: 'Complete native InterPro JSON read: family identity, full description,
    integrated signatures, hierarchy, GO annotations, references and metadata. Linked
    papers and structures were not independently acquired through this object.'
  snapshot_sha256: c59e6c00098208fdd9ecadeb95b4d9e4a4ff8823bc7510fe76c74ceae1e0a1ea
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR012786-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012786/
  accessed_at: '2026-12-14T16:41:34.531885Z'
  support: context_only
  summary: 'Complete native InterPro JSON read: family identity, full description,
    integrated signatures, hierarchy, GO annotations, references and metadata. Linked
    papers and structures were not independently acquired through this object.'
  snapshot_sha256: f630b3ff2c0279443080a65a179b5a3470bf8cf71591831120780bf409b85b4b
- evidence_id: source-8
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-14T16:41:34.750168Z'
  support: context_only
  summary: 'Only complete GO0018578, GO0019619 and GO0043639 stanzas newly read in
    the reused GO-basic object: data-version2026-07-26 from the2026-08-05 archive.
    No whole-ontology manual-review or latest-release claim.'
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Aromatic compounds including non-hydrocarbon substrates
  outcome: supported
  summary: The retained definition, identifier, parent and PROPOSED status cover aromatic
    compounds beyond hydrocarbons. Protocatechuate-supported growth realizes one representative
    non-hydrocarbon route. The canonical example is the2001 wild-type ADP1 context,
    distinct from genetic-selection and reporter derivatives. Native taxonomy connects
    historical names with current ADP1 identity.
  target_ids:
  - traitmech:000130
  evidence_ids:
  - source-1
  - source-2
  - source-4
- assessment_id: subunits
  area: graph
  topic: Conditional PcaG and PcaH contributions; edges0–1
  outcome: supported
  summary: Sequence-defined lesions, marker rescue and linked suppressors support
    joint subunit contributions. Initial selection relieves toxic intermediate accumulation
    on succinate; later nutritional tests follow downstream pcaBDK restoration. The
    regulatory exception is separated. These are genetic functional inferences, not
    purified kinetic or thermal-denaturation measurements for each variant. Structural
    models and conflicting table residue notation are not adopted as atomic edges.
  target_ids:
  - traitmech:000130
  evidence_ids:
  - source-1
  - source-2
- assessment_id: nutritional-pathway
  area: graph
  topic: Joint activity, catabolism and trait; edges2–3
  outcome: supported
  summary: The genetic study connects the protocatechuate branch with p-hydroxybenzoate-supported
    growth, without relabeling that precursor assay direct protocatechuate growth.
    The2001 study separately measures native extract activity and growth on protocatechuate
    itself. Reporter signals and technical repeat counts are distinct from native
    activity and biological sampling. The edge integrates conditional primary observations
    without individual sufficiency, complete carbon accounting or engineered catechol
    substrate-range generalization.
  target_ids:
  - traitmech:000130
  evidence_ids:
  - source-1
  - source-2
- assessment_id: reference-sequences
  area: grounding
  topic: Reviewed reference identity and deposited/current comparison
  outcome: supported
  summary: P20371/PcaG entry167/sequence3 and P20372/PcaH entry172/sequence2 have
    verified native strain, locus and version metadata. Full deposited translations
    confirm identity of PcaH to the current beta reference and one linear64 Ser/Gly
    difference in PcaG. The currently served L05770.5 is an updated deposition, not
    an archived original release. Structural residue coordinates and actual mutant
    constructs remain separate; no full assay-stock identity is claimed.
  target_ids:
  - traitmech:000130
  evidence_ids:
  - source-3
  - source-5
  - source-4
  - source-1
- assessment_id: semantic-grounding
  area: grounding
  topic: Whole-subunit families versus activity and process
  outcome: supported
  summary: Native IPR012786 and IPR012785 definitions represent alpha and beta families,
    rather than shared domains or one strain accession. GO0018578 identifies joint
    function and GO0019619 identifies protocatechuate catabolism. The InterPro chemical
    gloss error and electronic alpha iron-binding implications are not imported. The
    GO review covers only three exact stanzas in a reused pinned release and makes
    no latest-release or global-absence claim.
  target_ids:
  - traitmech:000130
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - source-3
- assessment_id: representation-scope
  area: evidence
  topic: Primary text, tables, captions and inaccessible originals
  outcome: supported
  summary: The1999 scientific text includes three tables and three figure captions;
    the2001 text includes Table1 and eight captions. The first institutional-ladder
    return was a rejected browser challenge; other attempted native routes failed.
    No original article or figure pixels were acquired. Source findings preserve selection,
    sampling, proposed regulatory explanations and full-text/figure limits; database
    statements do not substitute for primary experiments.
  target_ids:
  - traitmech:000130
  evidence_ids:
  - source-1
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Guarded mutation, actual receipts and exact-source checks
  outcome: supported
  summary: 'Eight selected objects include six native database/ontology representations,
    one reused among them, and two web-extracted primary articles. Seven literal excerpts
    and two historical occurrences retain their verified scopes. Actual publication
    statuses are {''pending'': 8}; pending is not shared. Guarded writing, append-only
    history, maintained regeneration, scoped product checks, live reference-protein
    audit and exact-source QC passed. This is author self-review.'
  target_ids:
  - traitmech:000130
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
findings: []
actions: []
links:
- research/aromatic_compound_degradation-causal-sources-2026-12-14.json
- research/aromatic_compound_degradation-causal-research-2026-12-14.md
- history/records/aromatic_compound_degradation/2026-12-14T164255Z-codex-937168.yaml
limitations:
- One representative aerobic ADP1 pathway is supported. Two whole-subunit families
  contribute jointly to the dioxygenase system, which contributes to nutritional aromatic
  catabolism. No individual subunit sufficiency, universal necessity or complete downstream
  pathway is asserted.
- D'Argenio1999 was read as complete primary publisher scientific text, all three
  tables and three figure captions. Native JATS returned500, publisher HTML403, and
  an institutional-ladder file nominally returned successfully but contained a reCAPTCHA
  page; it was rejected. No original figure pixels were inspected. Initial succinate-plus-aromatic
  resistance selection relieves toxic intermediate accumulation, whereas growth on
  p-hydroxybenzoate as sole carbon and energy is tested after restoration of pcaBDK.
  Marker rescue, linked suppressors and donor-DNA transfer support conditional genetic
  function; they are not purified kinetics or thermal-denaturation measurements for
  every mutant. One PcaU mutant is a separate exception.
- The1999 structural residue numbering contains alignment gaps and beta coordinates
  beginning around300. Its Gly60/Ser60 background distinction is retained without
  silent linear-coordinate conversion. The Q(88a)H/N(88a)H table discrepancy, proposed
  amplification suppressors and atomistic structural consequences are not converted
  into positive edges. Engineered R133H catechol use in a transposed, restored downstream
  pathway is excluded from the native substrate scope.
- Trautwein and Gerischer2001 was read through the complete scientific text, Table1
  and all eight figure captions. Native JATS returned500 and configured LBNL access
  resolved a EuropePMC route returning403; no native original or figure pixels were
  obtained. Its earlier referenced assay-method paper was not independently reacquired.
  Native extract enzyme activity and wild-type growth are distinct from lacZ reporters
  in recA-negative derivatives. Technical extract repetitions are not biological n.
  Between-culture variation is reported without a fixed sample count for every comparison.
  Proposed internal inducer, transport and molecular-regulatory explanations are not
  established edges.
- The canonical example uses the2001 wild-type ADP1 context in mineral medium at30C
  with5mM aromatic substrate, not the reporter or selected mutant strains. NCBI taxon62977
  connects Acinetobacter baylyi ADP1 with historical Acinetobacter calcoaceticus ADP1/BD413
  naming. Taxonomy establishes identity, not growth or exact laboratory-stock sequence.
- 'Reviewed P20371/PcaG, entry167/sequence3,209 residues and P20372/PcaH, entry172/sequence2,241
  residues have native strain/locus metadata. The full currently served L05770.5 translations
  were compared: AAC37153.1/PcaH is identical to P20372, whereas AAC37154.1/PcaG differs
  from P20371 only at linear64, Ser versus Gly. The deposited object was updated after
  the original sequence publications; it is not an archived1990 release. Complete
  protein comparison is not full assay-stock resequencing or verification of every
  engineered construct. The full nucleotide sequence and unrelated cluster CDS features
  were not manually reviewed.'
- Native InterPro IPR012786 and IPR012785 are alpha/beta whole-subunit families, distinct
  from shared intradiol domains and strain accessions. Their protocatechuate-as-dihydroxybenzene
  gloss is erroneous and not adopted. Electronic alpha iron-binding implications do
  not establish an alpha catalytic iron site. No cofactor stoichiometry, structural
  or kinetic claim is imported from registry prose. Active GO0018578 and GO0019619
  identify joint function and process. Only three selected GO stanzas were newly inspected
  in the reused2026-07-26 ontology object from the August5 archive; no latest-release
  or whole-ontology review is claimed.
- Eight source objects include six native database/ontology representations and two
  primary-text web artifacts, with one reused ontology. Seven new registrations are
  attempted; actual verified receipts distinguish pending from shared. No original
  primary article file was acquired in this record pass. Catalog/get failures establish
  no remote absence. Prior CBORG quota failures remain documented without redundant
  retries or an exhaustive-search claim.
- Definition, FAPROTAX source, parent, identifier, PROPOSED status and earlier history
  are retained. Two historical Seo review occurrences were not freshly full-text verified.
  Seven new literal excerpts are checked case-sensitively against the primary scientific
  text. The graph keeps downstream product and assimilation gaps open and claims no
  complete carbon balance or universal aromatic chemistry. This is author self-review,
  without independent scientific sign-off, paid research, PR or merge.
tags:
- microbiology
- aromatic-compound-degradation
- protocatechuate
- primary-evidence
```
