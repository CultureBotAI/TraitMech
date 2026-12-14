# Fungal nematode-trap formation: conditional FIG2 contribution

- Review: 20261214T201842Z-fungal-nematode-trap-fig2
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T18:34:31Z
- Finished UTC: 2026-12-14T20:18:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a conditional whole-FIG2 developmental contribution across net and constricting-ring experiments, retaining missing-rescue, pleiotropy and source-reporting limits.

## Scope And Provenance

Whole record, three nodes, two edges, one qualified reference protein and one primary-study WT canonical example, seven new literal occurrences, four historical occurrences, discussions, history and products.

Selection: One whole fungal morphological phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dfa254058c7ee646cb9ca7fd09da1e0a3632426f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000718 | data/traits/morphology/fungal_nematode_trap_formation.yaml | maintained | fungal nematode-trap formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000718 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000718 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000718 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000718 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000718 | Nine selected native objects, actual local library receipts and seven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000718 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000718 | One unreviewed AoFIG2 strain-reference protein passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Trap formation spans morphologies and precedes capture competence

identity: supported. Targets: traitmech:000718.

The retained definition, identifier, parent and PROPOSED status describe differentiated trapping structures. Representative net and constricting-ring genetic evidence is meaningful parent-level developmental context; it does not define all traps by FIG2 or duplicate the child Fus3 graph. A separately cited2019 WT formation observation supplies the parent example while the child2011 example remains unchanged. Morphological formation, adhesion, inflation and later feeding remain distinct.

### AoFIG2 perturbation supports edge0

graph: supported. Targets: traitmech:000718.

The main experiment uses targeted disruption and equal initial ground-hyphal mass. Original supplementary TableS5 identifies both independent AoFIG2 isolates S59/S71 with zero reported traps at24/48h, each with five replicate columns. TablesS3/S4 preserve conidiation and growth pleiotropy. Selected PCR/genomic-gel/Southern pages establish the reported control scope but do not supply complementation, genome-wide insertion verification or measured transport. Biological independence and molecular mediation remain limited.

### DdaFIG2 RNAi corroborates edge0 in a ring-forming context

graph: supported. Targets: traitmech:000718.

Original TablesS3/S6 identify two FIG2 RNAi lines31/46 with lower transcript levels and formed-ring counts, resolving the earlier main-text-only selected-line question. Seven count columns per line/timepoint do not establish independent culture sampling. Growth/conidiation changes, possible RNAi off-target effects and missing resistant-allele rescue limit attribution. The same research groups studied both organisms; this is not independent-laboratory replication.

### Differentiation realizes the phenotype; edge1

graph: supported. Targets: traitmech:000718.

The observed net-trap and formed-ring measurements support the morphological endpoint. DdaFIG TableS6 is formation and TableS7 is inflation; relative-to-WT values are not absolute probabilities. Source panel references, a FIG1 comparator label and a displayed comparator SD are inconsistent. No quantitative effect estimate, significance claim or direct downstream feeding effect is imported.

### Qualified403-residue AoFIG2 reference

grounding: supported. Targets: traitmech:000718.

Native G1WZ65 entry40/sequence1 links AOL_s00004g576, XP_011117527.1 and UP000008784 at taxon756982. The primary study names the same locus, RefSeq accession and403-residue product; the registry names CBS115.81 as an ATCC24927 alias. Predicted/unreviewed status and preliminary WGS cautions remain explicit. No experimental-stock resequencing, independent genomic translation or identity with the separate DdaFIG2 protein is claimed.

### Whole FIG2 and specific differentiation retain reviewed labels

grounding: supported. Targets: traitmech:000718.

Broad Dni1/Fig1 InterPro/Pfam membership does not identify the exact FIG2 copy; organism-specific G1WZ65 stays in protein_examples. Reused GO trap-name/synonym results concern other entities, and generic fusion or appressorium formation is not equivalent to the represented differentiation. Three predicted membrane regions agree between AoFIG Results and UniProt; the DdaFIG2 four-region prediction is a different protein. These are predictions, not measured topology or calcium flux.

### Native originals, supplementary follow-up and maintained validation

provenance: supported. Targets: traitmech:000718.

Nine native source objects include four reused registrations and two original supplements. Complete supplementary text and nine selected original pages were assessed, with main-article images outside scope. Seven new literal occurrences and four historical root occurrences retain their actual scope. Publication statuses are {'pending': 9}; pending is not shared. Guarded curation, append-only history, maintained regeneration, product verification, focused live protein audit and full QC at the exact source commit passed. This is author self-review. A pre-commit scope-note error was corrected through the guarded writer: the 2019 WT canonical example was added, not preserved unchanged. Both repository history entries are retained and the maintained products were regenerated after that correction.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.isci.2020.101057; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML | context_only | Reused exact native XML,90380 bytes: complete abstract and scientific body text, Results, Discussion, Limitations, main figure captions and data-availability text newly read. Main Methods defers to Document S1, which was not newly inspected in this canary. No fresh original figure pixels, supplemental methods/tables, raw genomic data or computational reruns. Earlier parent/column inspections retain historical scope. |
| source-2 | doi:10.1038/s41598-019-40493-x; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6418195/fullTextXML | supports | Complete native JATS article identity, license, abstract and all75 indexed body units read, including Introduction, all Results, Discussion, full Materials and Methods, six main figure captions, data/supplement statements. Original figure pixels and the separate supplemental PDF have not yet been inspected. References are leads rather than independently verified primary mechanisms. |
| source-3 | doi:10.3390/jof9100975; https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_xml/PMC10607529/unicode | supports | Native NCBI BioC identity/license, scientific passages0–58 and all five main figure captions107–111 read, covering abstract, full Methods, Results, Discussion, conclusions and availability statements. The original JATS request timed out. No original figure pixels, supplemental ZIP contents, raw values or underlying genomic dataset have yet been inspected. Bibliography entries are not independent primary-source verification. |
| source-4 | source:doi:10.1038/s41598-019-40493-x:MOESM1-pdf; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6418195/supplementaryFiles | supports | Complete28-page PDF text extracted/read, covering title, TablesS1-S11, captionsS1-S10 and the presence/labels of two nucleotide datasets; sequence strings were not translated or aligned. Original PDF pages6,14,16,18 were rendered and visually inspected for TableS5 and AoFIG2 PCR/Southern controlsS2/S4/S6. Other page images, main-article figures, laboratory raw files and independent image-authenticity analysis were not inspected. |
| source-5 | source:doi:10.3390/jof9100975:s001-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10607529/supplementaryFiles | supports | The original ZIP contains exactly one16-page PDF, CRC verified. Complete PDF text read, covering title, TablesS1-S11 and captionsS1/S2. Original PDF pages3,4,7,8,15 visually inspected for expression labels, FIG2 transcript reductions, formation counts, separate inflation values and the RNAi-construct diagram. Other page images, main-article figures, laboratory raw files and an independent off-target analysis were not inspected. |
| source-6 | source:ftrap:uniprot-ATCC24927-AoFIG2-locus-candidates; https://rest.uniprot.org/uniprotkb/search | context_only | Complete native one-result UniProt JSON read: full identity, sequence, gene, versions, organism, references, comments, features, evidence codes, keywords and cross-references. Exact-locus/taxon query is bounded; no experimental-stock resequencing or exhaustive orthology search. |
| source-7 | source:adhnet:taxonomy756982; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Complete selected native response inspected for identity and provenance; no experimental function is inferred from registry membership or annotation.  |
| source-8 | source:adhnet:proteomeUP000008784; https://rest.uniprot.org/proteomes/UP000008784.json | context_only | Complete selected native response inspected for identity and provenance; no experimental function is inferred from registry membership or annotation.  |
| source-9 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Complete active GO0004707, GO0140253 and GO0000165 stanzas inspected in the reused native GO-basic release2026-07-26. Bounded name/synonym whole-word search for trap, trapping and adhesive-net returned unrelated TRAP complexes, insect bristles, receptor diffusion and neutrophil traps. No complete manual ontology review or latest-release/exhaustive exact-identity absence claim. |

## Limits And Additional Notes

- Representative FIG2 genetic contribution in net-forming Arthrobotrys/Orbilia oligospora CBS115.81 and constricting-ring-forming source-named Drechslerella dactyloides CGMCC3.20198. Native primary scientific text and complete supplementary text were read; nine selected supplemental pages were visually inspected. TableS5 covers both AoFIG2 deletion isolates and TablesS3/S6 cover both DdaFIG2 RNAi lines. Replicate columns, biological independence, growth pleiotropy, missing complementation and RNAi off-target effects remain qualified. Main-article figure pixels, full experimental-stock sequence equivalence and genome-wide off-target analysis were not assessed. No direct calcium-flux/channel mechanism, FIG2-to-MAPK/CRZ chain, universal requirement across trap types, quantitative effect estimate or complete adhesion/capture/feeding pathway is asserted.
- The umbrella-level graph represents a shared developmental contribution in two studied morphologies. It does not reproduce the child Fus3 graph or claim an exhaustive common mechanism for knobs, columns, nonconstricting rings or all fungi.
- AoFIG2 TableS5 includes both deletion isolates; TableS3/S4 show conidiation and growth effects. The trap assay uses equal initial ground-hyphal mass. Supplementary PCR/Southern views are qualitative control context, not independent insertion-site reconstruction, forensic image validation or complementation. No direct calcium uptake, addback rescue or purified transport is demonstrated.
- DdaFIG2 TablesS3/S6 support two RNAi lines. TableS2 mislabels the FIG1 comparator samples as FIG2Ri25/29; TableS6 FIG1Ri29 at16h prints SD4, inconsistent with the displayed values. Main-text panel/table references also differ. Preserve these source errors; do not silently repair them or import effect-size/significance estimates. The original supplementary table labels do not establish independence of all replicate columns.
- Current native UniProt G1WZ65 is predicted and unreviewed; its locus, RefSeq cross-reference,403-residue length and strain alias provide a qualified reference. Preliminary WGS sequence, electronic membrane/fusion annotations and primary perturbation evidence remain separate. No full reference-to-experimental-stock or cross-species sequence equivalence is claimed.
- Complete28-page AoFIG and16-page DdaFIG supplementary text was read; only nine selected pages were visually inspected. Main-article figure pixels, every stress-page layout, nucleotide-dataset translation/alignment and laboratory raw files were not assessed. A failed pdftoppm invocation was recovered with installed MuPDF; originals and both extraction attempts remain preserved.
- The earlier primary-source canaries describe main-text-only assessment at their recorded times. New supplementary assessments resolve the formerly pending line-level formation question. A separate correction notes that both AoFIG text and UniProt predict three membrane segments; DdaFIG2 separately predicts four. None is measured topology.
- Four historical root excerpts retain their previous definition/boundary/visual provenance. Ji's native main scientific text was re-read as context, not a new audit of all historical figures, supplements or notice status. The ontology is pinned2026-07-26. Bounded searches and retained earlier CBORG quota failures do not establish exhaustive literature, correction or ontology-absence clearance.
- Nine selected native objects include four reused registrations. Actual receipts govern shared versus pending status. The parent receives the separate2019 unmodified WT formation observation, while the child2011 canonical example remains unchanged. This is a cited phenotype-positive control under the tested induction, not a mutant or a universal strain phenotype. The record remains PROPOSED and review is author self-review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T201842Z-fungal-nematode-trap-fig2
kind: record
repository: culturebotai/TraitMech
title: 'Fungal nematode-trap formation: conditional FIG2 contribution'
started_at: '2026-12-14T18:34:31Z'
finished_at: '2026-12-14T20:18:42Z'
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
summary: Assess a conditional whole-FIG2 developmental contribution across net and
  constricting-ring experiments, retaining missing-rescue, pleiotropy and source-reporting
  limits.
source:
  git_revision: dfa254058c7ee646cb9ca7fd09da1e0a3632426f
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
    sha256: 3db82350ae6f4fa558b5b87ec4177b4685b37740e389b236bb042b5e0373d94c
    role: context
  - path: app/dashboard/priority.json
    sha256: d13bb647b55cf391e2886a8ac6dd08908cb29825e5410435cb2844074647319e
    role: context
  - path: app/discussions/data.js
    sha256: da1102d31b9aff1e4216ceeee42dcf9444b02529b3de0cb7c921da38877b49dd
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/fungal_constricting_ring_formation.yaml
    sha256: 09ce021ee0025ffd5544da9e60feab1257bd4f6f0391f30901aa01c4c7692dd9
    role: context
  - path: data/traits/morphology/fungal_nematode_trap_formation.yaml
    sha256: 78d5d0ef7799ec97128b594d26067c98bfc1779c620dcb06ad7e01b6d7dee48f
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
  - path: history/records/fungal_nematode_trap_formation/2026-12-14T195127Z-codex-8f7cc0.yaml
    sha256: a72da5776905cac767913f3be7f235d2d977211002ec3be34229500726ebae29
    role: context
  - path: history/records/fungal_nematode_trap_formation/2026-12-14T200029Z-codex-dae79e.yaml
    sha256: ec62e6e07019a732039a3855b8a7f9e4c071d8a268684bf185e8baf732bf5a41
    role: context
  - path: pages/browse.html
    sha256: 633261b1d52c9f5619a49fd05bd3769d3c67a118bcf99e80b39c1e59712f1901
    role: context
  - path: pages/category/metabolism.html
    sha256: 405728ec2468414605829fe2f4ea64f04a0576d46a79f348b6c271d9724b3ae6
    role: context
  - path: pages/data/traits.json
    sha256: cdbc675b1fada89ea8c2c2adc06cfeec428b803307e1717453f390369181637f
    role: context
  - path: pages/traits/morphology/fungal_nematode_trap_formation.html
    sha256: 36624e17fc9f1e476a4bdbd32128e3f365971206d37929ce622cbb8ef861f398
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1a18e2a35612ff157d18f17005f28ddd11cf2d907cdb2a4581b92188861e0685
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 532519ea6568cab18c6294d78c07ba0d0bfd0516c7553e0cf4cc6c5b3a20c682
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ed2b8af04f79ad28ff5b5f3caac9966164beb361b539f314dd4fbd7b0a64b71a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b3c12c4b050fed7a0860841cfde30b468b44ba629ac45498eb2a90b44a78c672
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ce8d177f9894afb156c0417fee1c2fdf6614cee03b3d7805a7a382a1ed44f263
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 102f0e9f8272d6f853e3fd4cf29d38bae712ab665e2c426d5eedc652046b8bbc
    role: context
  - path: research/fungal_nematode_trap_formation-causal-research-2026-12-14.md
    sha256: 691211dc5e25d1302143f17f9af1ff3dcedcf875111bcab4d0fd355afe2e2935
    role: context
  - path: research/fungal_nematode_trap_formation-causal-sources-2026-12-14.json
    sha256: f708e6b3683fb37fe328da34361fcbdf882760f78e780b04fe7c4d3f82602443
    role: context
  - path: research/traits/morphology/fungal_nematode_trap_formation-source-verification.json
    sha256: 7916da4542f094807d479014ebbfdeacccfe061269aac6762b85a37ce5b6fc55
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
- target_id: traitmech:000718
  path: data/traits/morphology/fungal_nematode_trap_formation.yaml
  label: fungal nematode-trap formation
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, three nodes, two edges, one qualified reference protein
    and one primary-study WT canonical example, seven new literal occurrences, four
    historical occurrences, discussions, history and products.
  selection: One whole fungal morphological phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000718
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original content
    reason: Complete native primary scientific text and both supplementary texts were
      read, with nine selected supplemental pages visually inspected. Main-article
      figure pixels, other supplemental layouts, independent raw-laboratory-data review
      and DNA translation/alignment were not assessed.
  - target: Untested molecular mediation
    reason: No measured calcium influx/channel activity, FIG2-to-MAPK/CRZ chain, isolated
      growth-independent effect, universal FIG2 dependency or full predation pathway
      is asserted.
  - target: Historical definition and exact stock equivalence
    reason: Four previous root excerpts retain historical scope. The native reference
      bridge does not establish all experimental-stock sequences or identify DdaFIG2
      with the AoFIG2 accession.
  - target: Exhaustive surveillance
    reason: Bounded source retrieval and retained prior CBORG quota failures do not
      establish complete literature, correction or ontology-absence clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000718
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000718
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000718
  command: uv run --offline python .temp/causal-20261210/inspect_ftrap_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000718
  command: uv run --offline python .temp/causal-20261210/verify_ftrap_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine selected native objects, actual local library receipts and seven bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000718
  command: uv run --offline python .temp/causal-20261210/verify_ftrap_sources.py verify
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
  - traitmech:000718
  command: uv run --offline python .temp/causal-20261210/check_ftrap_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One unreviewed AoFIG2 strain-reference protein passed the live audit with
    explicit historical construct limits.
  target_ids:
  - traitmech:000718
  command: uv run --offline python .temp/causal-20261210/run_ftrap_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.isci.2020.101057
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7186526/fullTextXML
  accessed_at: '2026-12-14T19:50:45.320716Z'
  support: context_only
  summary: 'Reused exact native XML,90380 bytes: complete abstract and scientific
    body text, Results, Discussion, Limitations, main figure captions and data-availability
    text newly read. Main Methods defers to Document S1, which was not newly inspected
    in this canary. No fresh original figure pixels, supplemental methods/tables,
    raw genomic data or computational reruns. Earlier parent/column inspections retain
    historical scope.'
  snapshot_sha256: 9d157e3002877b800895da5de05e24026b27cee29e1e93ee723a9abfe2e02452
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41598-019-40493-x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6418195/fullTextXML
  accessed_at: '2026-12-14T19:50:45.322048Z'
  support: supports
  summary: Complete native JATS article identity, license, abstract and all75 indexed
    body units read, including Introduction, all Results, Discussion, full Materials
    and Methods, six main figure captions, data/supplement statements. Original figure
    pixels and the separate supplemental PDF have not yet been inspected. References
    are leads rather than independently verified primary mechanisms.
  snapshot_sha256: 6342d472b92bfcd248f12dbdbcfa8076db328678c1fc26e06f7ac586f94a5cb8
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3390/jof9100975
  locator: https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_xml/PMC10607529/unicode
  accessed_at: '2026-12-14T19:50:45.323430Z'
  support: supports
  summary: Native NCBI BioC identity/license, scientific passages0–58 and all five
    main figure captions107–111 read, covering abstract, full Methods, Results, Discussion,
    conclusions and availability statements. The original JATS request timed out.
    No original figure pixels, supplemental ZIP contents, raw values or underlying
    genomic dataset have yet been inspected. Bibliography entries are not independent
    primary-source verification.
  snapshot_sha256: 5444d9a45abcd2fa175a4f64a3ff6880ff91ee0cba80fc26767378ad1f2c362d
- evidence_id: source-4
  kind: primary_source
  reference: source:doi:10.1038/s41598-019-40493-x:MOESM1-pdf
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6418195/supplementaryFiles
  accessed_at: '2026-12-14T19:50:45.331096Z'
  support: supports
  summary: Complete28-page PDF text extracted/read, covering title, TablesS1-S11,
    captionsS1-S10 and the presence/labels of two nucleotide datasets; sequence strings
    were not translated or aligned. Original PDF pages6,14,16,18 were rendered and
    visually inspected for TableS5 and AoFIG2 PCR/Southern controlsS2/S4/S6. Other
    page images, main-article figures, laboratory raw files and independent image-authenticity
    analysis were not inspected.
  snapshot_sha256: 8f79f4ca7d56df6cf306accdc2938396186c169dbc0180edd08bb75d9694e40b
- evidence_id: source-5
  kind: primary_source
  reference: source:doi:10.3390/jof9100975:s001-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10607529/supplementaryFiles
  accessed_at: '2026-12-14T19:50:45.337245Z'
  support: supports
  summary: The original ZIP contains exactly one16-page PDF, CRC verified. Complete
    PDF text read, covering title, TablesS1-S11 and captionsS1/S2. Original PDF pages3,4,7,8,15
    visually inspected for expression labels, FIG2 transcript reductions, formation
    counts, separate inflation values and the RNAi-construct diagram. Other page images,
    main-article figures, laboratory raw files and an independent off-target analysis
    were not inspected.
  snapshot_sha256: 796da9b677152a3f23b407a38200186f58fe04731f0b82d329177b9993075bd9
- evidence_id: source-6
  kind: database
  reference: source:ftrap:uniprot-ATCC24927-AoFIG2-locus-candidates
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-14T19:50:45.338624Z'
  support: context_only
  summary: 'Complete native one-result UniProt JSON read: full identity, sequence,
    gene, versions, organism, references, comments, features, evidence codes, keywords
    and cross-references. Exact-locus/taxon query is bounded; no experimental-stock
    resequencing or exhaustive orthology search.'
  snapshot_sha256: a7203135c35659c52a6d0219f2dc85923ffd4a52727c824e0dadd71047b37e42
- evidence_id: source-7
  kind: database
  reference: source:adhnet:taxonomy756982
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-14T19:50:45.339702Z'
  support: context_only
  summary: 'Complete selected native response inspected for identity and provenance;
    no experimental function is inferred from registry membership or annotation. '
  snapshot_sha256: 998667f2b474286f73e0e528eabbfe27d3a179cd740a0974d274390ced4b66f1
- evidence_id: source-8
  kind: database
  reference: source:adhnet:proteomeUP000008784
  locator: https://rest.uniprot.org/proteomes/UP000008784.json
  accessed_at: '2026-12-14T19:50:45.340675Z'
  support: context_only
  summary: 'Complete selected native response inspected for identity and provenance;
    no experimental function is inferred from registry membership or annotation. '
  snapshot_sha256: 631a63cd17ccc62aebf1910d03dd3766d1e2c10ac6860593ef78acf8cd5e8117
- evidence_id: source-9
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-14T19:50:45.496135Z'
  support: context_only
  summary: Complete active GO0004707, GO0140253 and GO0000165 stanzas inspected in
    the reused native GO-basic release2026-07-26. Bounded name/synonym whole-word
    search for trap, trapping and adhesive-net returned unrelated TRAP complexes,
    insect bristles, receptor diffusion and neutrophil traps. No complete manual ontology
    review or latest-release/exhaustive exact-identity absence claim.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Trap formation spans morphologies and precedes capture competence
  outcome: supported
  summary: The retained definition, identifier, parent and PROPOSED status describe
    differentiated trapping structures. Representative net and constricting-ring genetic
    evidence is meaningful parent-level developmental context; it does not define
    all traps by FIG2 or duplicate the child Fus3 graph. A separately cited2019 WT
    formation observation supplies the parent example while the child2011 example
    remains unchanged. Morphological formation, adhesion, inflation and later feeding
    remain distinct.
  target_ids:
  - traitmech:000718
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: aofig-contribution
  area: graph
  topic: AoFIG2 perturbation supports edge0
  outcome: supported
  summary: The main experiment uses targeted disruption and equal initial ground-hyphal
    mass. Original supplementary TableS5 identifies both independent AoFIG2 isolates
    S59/S71 with zero reported traps at24/48h, each with five replicate columns. TablesS3/S4
    preserve conidiation and growth pleiotropy. Selected PCR/genomic-gel/Southern
    pages establish the reported control scope but do not supply complementation,
    genome-wide insertion verification or measured transport. Biological independence
    and molecular mediation remain limited.
  target_ids:
  - traitmech:000718
  evidence_ids:
  - source-2
  - source-4
- assessment_id: ddfig-contribution
  area: graph
  topic: DdaFIG2 RNAi corroborates edge0 in a ring-forming context
  outcome: supported
  summary: Original TablesS3/S6 identify two FIG2 RNAi lines31/46 with lower transcript
    levels and formed-ring counts, resolving the earlier main-text-only selected-line
    question. Seven count columns per line/timepoint do not establish independent
    culture sampling. Growth/conidiation changes, possible RNAi off-target effects
    and missing resistant-allele rescue limit attribution. The same research groups
    studied both organisms; this is not independent-laboratory replication.
  target_ids:
  - traitmech:000718
  evidence_ids:
  - source-3
  - source-5
- assessment_id: formation-endpoint
  area: graph
  topic: Differentiation realizes the phenotype; edge1
  outcome: supported
  summary: The observed net-trap and formed-ring measurements support the morphological
    endpoint. DdaFIG TableS6 is formation and TableS7 is inflation; relative-to-WT
    values are not absolute probabilities. Source panel references, a FIG1 comparator
    label and a displayed comparator SD are inconsistent. No quantitative effect estimate,
    significance claim or direct downstream feeding effect is imported.
  target_ids:
  - traitmech:000718
  evidence_ids:
  - source-2
  - source-4
  - source-3
  - source-5
- assessment_id: reference-identity
  area: grounding
  topic: Qualified403-residue AoFIG2 reference
  outcome: supported
  summary: Native G1WZ65 entry40/sequence1 links AOL_s00004g576, XP_011117527.1 and
    UP000008784 at taxon756982. The primary study names the same locus, RefSeq accession
    and403-residue product; the registry names CBS115.81 as an ATCC24927 alias. Predicted/unreviewed
    status and preliminary WGS cautions remain explicit. No experimental-stock resequencing,
    independent genomic translation or identity with the separate DdaFIG2 protein
    is claimed.
  target_ids:
  - traitmech:000718
  evidence_ids:
  - source-2
  - source-6
  - source-7
  - source-8
- assessment_id: semantic-grounding
  area: grounding
  topic: Whole FIG2 and specific differentiation retain reviewed labels
  outcome: supported
  summary: Broad Dni1/Fig1 InterPro/Pfam membership does not identify the exact FIG2
    copy; organism-specific G1WZ65 stays in protein_examples. Reused GO trap-name/synonym
    results concern other entities, and generic fusion or appressorium formation is
    not equivalent to the represented differentiation. Three predicted membrane regions
    agree between AoFIG Results and UniProt; the DdaFIG2 four-region prediction is
    a different protein. These are predictions, not measured topology or calcium flux.
  target_ids:
  - traitmech:000718
  evidence_ids:
  - source-6
  - source-9
  - source-2
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Native originals, supplementary follow-up and maintained validation
  outcome: supported
  summary: 'Nine native source objects include four reused registrations and two original
    supplements. Complete supplementary text and nine selected original pages were
    assessed, with main-article images outside scope. Seven new literal occurrences
    and four historical root occurrences retain their actual scope. Publication statuses
    are {''pending'': 9}; pending is not shared. Guarded curation, append-only history,
    maintained regeneration, product verification, focused live protein audit and
    full QC at the exact source commit passed. This is author self-review. A pre-commit
    scope-note error was corrected through the guarded writer: the 2019 WT canonical
    example was added, not preserved unchanged. Both repository history entries are
    retained and the maintained products were regenerated after that correction.'
  target_ids:
  - traitmech:000718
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
- research/fungal_nematode_trap_formation-causal-sources-2026-12-14.json
- research/fungal_nematode_trap_formation-causal-research-2026-12-14.md
- history/records/fungal_nematode_trap_formation/2026-12-14T195127Z-codex-8f7cc0.yaml
- history/records/fungal_nematode_trap_formation/2026-12-14T200029Z-codex-dae79e.yaml
limitations:
- Representative FIG2 genetic contribution in net-forming Arthrobotrys/Orbilia oligospora
  CBS115.81 and constricting-ring-forming source-named Drechslerella dactyloides CGMCC3.20198.
  Native primary scientific text and complete supplementary text were read; nine selected
  supplemental pages were visually inspected. TableS5 covers both AoFIG2 deletion
  isolates and TablesS3/S6 cover both DdaFIG2 RNAi lines. Replicate columns, biological
  independence, growth pleiotropy, missing complementation and RNAi off-target effects
  remain qualified. Main-article figure pixels, full experimental-stock sequence equivalence
  and genome-wide off-target analysis were not assessed. No direct calcium-flux/channel
  mechanism, FIG2-to-MAPK/CRZ chain, universal requirement across trap types, quantitative
  effect estimate or complete adhesion/capture/feeding pathway is asserted.
- The umbrella-level graph represents a shared developmental contribution in two studied
  morphologies. It does not reproduce the child Fus3 graph or claim an exhaustive
  common mechanism for knobs, columns, nonconstricting rings or all fungi.
- AoFIG2 TableS5 includes both deletion isolates; TableS3/S4 show conidiation and
  growth effects. The trap assay uses equal initial ground-hyphal mass. Supplementary
  PCR/Southern views are qualitative control context, not independent insertion-site
  reconstruction, forensic image validation or complementation. No direct calcium
  uptake, addback rescue or purified transport is demonstrated.
- DdaFIG2 TablesS3/S6 support two RNAi lines. TableS2 mislabels the FIG1 comparator
  samples as FIG2Ri25/29; TableS6 FIG1Ri29 at16h prints SD4, inconsistent with the
  displayed values. Main-text panel/table references also differ. Preserve these source
  errors; do not silently repair them or import effect-size/significance estimates.
  The original supplementary table labels do not establish independence of all replicate
  columns.
- Current native UniProt G1WZ65 is predicted and unreviewed; its locus, RefSeq cross-reference,403-residue
  length and strain alias provide a qualified reference. Preliminary WGS sequence,
  electronic membrane/fusion annotations and primary perturbation evidence remain
  separate. No full reference-to-experimental-stock or cross-species sequence equivalence
  is claimed.
- Complete28-page AoFIG and16-page DdaFIG supplementary text was read; only nine selected
  pages were visually inspected. Main-article figure pixels, every stress-page layout,
  nucleotide-dataset translation/alignment and laboratory raw files were not assessed.
  A failed pdftoppm invocation was recovered with installed MuPDF; originals and both
  extraction attempts remain preserved.
- The earlier primary-source canaries describe main-text-only assessment at their
  recorded times. New supplementary assessments resolve the formerly pending line-level
  formation question. A separate correction notes that both AoFIG text and UniProt
  predict three membrane segments; DdaFIG2 separately predicts four. None is measured
  topology.
- Four historical root excerpts retain their previous definition/boundary/visual provenance.
  Ji's native main scientific text was re-read as context, not a new audit of all
  historical figures, supplements or notice status. The ontology is pinned2026-07-26.
  Bounded searches and retained earlier CBORG quota failures do not establish exhaustive
  literature, correction or ontology-absence clearance.
- Nine selected native objects include four reused registrations. Actual receipts
  govern shared versus pending status. The parent receives the separate2019 unmodified
  WT formation observation, while the child2011 canonical example remains unchanged.
  This is a cited phenotype-positive control under the tested induction, not a mutant
  or a universal strain phenotype. The record remains PROPOSED and review is author
  self-review.
tags:
- microbiology
- fungal-trap-formation
- fig2
- primary-evidence
```
