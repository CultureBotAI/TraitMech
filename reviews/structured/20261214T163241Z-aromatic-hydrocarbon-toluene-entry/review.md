# Aromatic hydrocarbon degradation: F1 toluene entry mechanism

- Review: 20261214T163241Z-aromatic-hydrocarbon-toluene-entry
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T14:59:44Z
- Finished UTC: 2026-12-14T16:32:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess component contributions to dioxygenase activity and its connection to nutritional toluene catabolism, preserving mutant, construct, annotation and source-access limits.

## Scope And Provenance

Whole record, seven nodes and six edges, four reference proteins, one parental strain example, eleven fresh excerpts, two historical excerpts, discussions, history and affected products.

Selection: One whole microbial catabolic phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a0df0f8d7ae7d1a6c3409f0e7fa2a42b1bdadcdb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000129 | data/traits/metabolism/aromatic_hydrocarbon_degradation.yaml | maintained | aromatic hydrocarbon degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000129 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000129 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000129 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000129 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000129 | Seven selected objects, actual local library receipts and eleven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000129 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000129 | Four reviewed F1 reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Aromatic hydrocarbon versus broader aromatic-compound scope

identity: supported. Targets: traitmech:000129.

The definition, identifier, two parents and PROPOSED status remain unchanged. Toluene is a representative aromatic hydrocarbon; its nutritional catabolism realizes the selected trait. Non-hydrocarbon aromatics and other aromatic-hydrocarbon mechanisms are not silently equated with this route. The canonical example cites parental F1, with the later fluorescently tagged experiment described separately.

### TodA and TodB contributions; edges 0 and 1

graph: supported. Targets: traitmech:000129.

Purified component addition restores activity in representative deficient F1 extracts. This is conditional biochemical rescue rather than whole-cell gene complementation or a clean sequence-defined loss. Random mutagenesis, multiple lesions, regulatory effects and F121 ambiguity remain explicit; exact OCR rates are not adopted. The later reconstitution paper explicitly names TodA/TodB. Database reaction direction does not override the NADH-driven assay.

### Alpha and beta jointly support activity; edges 2 and 3

graph: supported. Targets: traitmech:000129.

Purified alpha/beta reconstitution with redox partners supports productive activity; omission of either subunit removes detected activity under the reported conditions. Alpha reduction without beta does not establish catalysis. Reconstituted and native preparations are not kinetically equivalent by assertion, and independent n is not allocated. The table-footnote wording discrepancy, unavailable figure pixels and expression-host context remain explicit. Beta cofactor annotations and speculative substrate-specificity/structural mechanisms are not imported.

### Entry activity, catabolism and trait; edges 4 and 5

graph: supported. Targets: traitmech:000129.

Separate mutant growth tests connect deficient entry activity to nutritional use, with chemical-genetic limitations retained. Parental F1 growth on vapor-supplied toluene supplies the integrated endpoint. Indicator color with arginine, mutant monocultures and cross-feeding cocultures are separate observations. CFU/OD is not carbon balance, and the later adapted pathway diagram is not newly measured downstream chemistry. The graph does not identify acetate as the exchanged metabolite.

### Four reviewed F1 references and experimental-construct limits

grounding: supported. Targets: traitmech:000129.

Reviewed A5W4E9, A5W4F0, A5W4F2 and A5W4F1 identify TodA, TodB, alpha and beta with taxon 351746, loci, entry versions 98/87/99/87 and sequence version 1. Native historical references and cross-links plus the matching alpha N terminus support qualified strain-reference mapping, not full construct or laboratory-stock resequencing. Native UniProt metadata supplies identity, while primary experiments supply roles. The truncated alpha annotation dump limits manual inspection scope.

### Whole components, molecular function and process are distinct

grounding: supported. Targets: traitmech:000129.

Whole proteins retain reviewed label-only dispositions because inspected domains/families are broader. GO0018624 identifies joint dioxygenase activity and GO0042203 the broader catabolic process in its demonstrated nutritional context. GO0008860 remains reviewed context rather than whole-TodA identity. The pinned ontology review covers only three complete stanzas and makes no exhaustive term-absence claim.

### Native and extracted sources, guarded changes and exact-commit checks

provenance: supported. Targets: traitmech:000129.

Seven selected objects include five native representations, two web-extraction artifacts and one reused ontology. Tecon representations are one study, not independent experiments. Eleven literal excerpts and two historical occurrences retain actual inspection scopes. Actual publication statuses are {'pending': 6, 'shared': 1}; pending is not shared. Guarded curation, append-only history, maintained regeneration, scoped product checks, live protein audit and exact-source QC passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/srep43726; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5338011/fullTextXML | supports | Complete main scientific narrative: abstract, Introduction, Results sections2-5, Discussion, all Methods, captions of Figures1-5, native front matter/license and references31-34. Original figure pixels and supplementary PDF remain unread. Other reference-list entries, correction surveillance and old cited experiments are not claimed inspected. |
| source-2 | doi:10.1038/srep43726; https://www.nature.com/articles/srep43726.pdf | supports | All eleven original publisher PDF pages visually inspected, including Figures1-5, complete main text/Methods, reference pages, author contributions and page11 CC BY4.0 license. Native JATS scientific narrative was assessed separately. The supplementary file is not included in this PDF and remains uninspected at this assessment. |
| source-3 | source:web:aromh-finette1984-publisher-extraction; https://journals.asm.org/doi/pdf/10.1128/jb.160.3.1003-1009.1984?download=true | supports | Primary publisher PDF text read through the full main narrative, Methods, Results, Discussion, Table1 text and four figure captions, with selected bibliography. Captured line coverage0-495 checked. No native PDF or inspectable screenshot pixels; OCR table alignment and numerical columns are not certified. Only qualitative component-complementation and nutritional-context claims are eligible. |
| source-4 | source:web:aromh-jiang1999-pmc-extraction; https://pmc.ncbi.nlm.nih.gov/articles/PMC91022/ | supports | Complete PMC main scientific text, two tables, three figure captions and selected references including35/36 inspected through the web tool. Captured main line coverage checked. Native HTML acquisitions were challenge pages; native JATS returned503 then500. No original PDF or figure pixels were inspected. The web extraction is retained as its own artifact, not mislabeled as native HTML. |
| source-5 | source:aromh:uniprot-F1-tod-candidates; https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AA5W4E9+OR+accession%3AA5W4F0+OR+accession%3AA5W4F1+OR+accession%3AA5W4F2%29&amp;format=json&amp;size=10 | context_only | All four native entries inspected for accession, reviewed status, organism/strain, versions, complete sequences, gene aliases/loci, protein existence, reference citations, comments and selected EMBL/InterPro/Pfam cross-references. The alpha feature/cross-reference dump was truncated; this is a bounded identity assessment, not a claim to have read every annotation field. |
| source-6 | source:ncbitaxon:351746-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=351746 | context_only | Complete 2749-byte native NCBI taxonomy XML read: name, equivalents, strain rank, parent, lineage, genetic codes and record dates. |
| source-7 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Only complete GO0008860, GO0018624 and GO0042203 stanzas newly inspected in the verified native GO-basic object: data-version2026-07-26 from the2026-08-05 release archive. No whole-ontology manual review or latest-release claim. |

## Limits And Additional Notes

- One representative aerobic F1 entry route is supported: four whole-protein components contribute jointly to dioxygenase activity, the entry activity contributes to nutritional toluene catabolism, and that nutritional phenotype realizes the broader aromatic-hydrocarbon trait. Parallel contributions do not assert individual sufficiency, universal necessity or a complete downstream pathway.
- Finette 1984 was read through primary publisher text extraction: complete main narrative, Methods, Results, Discussion, Table 1 text and four figure captions. Native PDF attempts failed; a nominally successful institutional access-ladder output was a reCAPTCHA page and was rejected. No original figure pixels or certified numeric OCR column alignment were available. Only qualitative extract complementation and independently tested nutritional context are used. Arginine-supported indicator color is not a sole-carbon growth assay; chemical mutagenesis permits multiple lesions and regulatory effects. Extract rescue is not whole-cell genetic complementation.
- Jiang 1999, not 1998, was read through complete PMC scientific-text extraction, two tables, three figure captions and selected references. Native HTML was a challenge page; JATS attempts returned 503 then 500. No original PDF or figure pixels were acquired. Purified alpha and beta with TodA/TodB reconstitute activity. Alpha reduction without beta is distinct from productive catalysis. Reported reconstitution below native activity is not an equivalence test; independent n is not allocated. The Table 1 footnote and main reconstitution paragraph differ in their named additions, and that discrepancy is not silently corrected.
- The beta entry assigns iron/Rieske cofactors by homology, conflicting with the primary report of no detectable iron or sulfur in beta. Those annotations, a suggested substrate-specificity role, atomic interfaces and historical oligomeric stoichiometry are not converted into mechanism edges. TodA annotation/reaction wording toward NADH production is not used to reverse the primary NADH-driven assay direction.
- Tecon and Or 2017 was inspected as native JATS and all eleven original PDF pages, including all five figures and captions, scientific text, Methods and references. These are two representations of one study. Parental F1 growth, deficient monocultures and mutant coculture growth are separate observations. Fluorescent tags, washed LB precultures, minimal medium and vapor-phase exposure remain explicit. CFU/OD growth does not establish a full carbon balance. The adapted pathway cartoon is not a new chemical assay; acetate exchange remains a candidate. Supplementary material was not acquired, so supplemental controls are not claimed inspected.
- The canonical example cites the parental toluene-utilizing F1 context in Finette 1984; the later fluorescently tagged parental-lineage experiment is described separately. NCBI taxonomy 351746 is Pseudomonas putida F1, rank strain, parent 303. Taxonomy identifies the strain but neither proves growth nor establishes identity of all laboratory stocks.
- Reviewed references A5W4E9, A5W4F0, A5W4F2 and A5W4F1 represent TodA, TodB, TodC1 and TodC2, respectively. Entry versions are 98, 87, 99 and 87; all sequence versions are 1. Native genes/loci, source strain, complete current sequences and historical J04996/CP000712 cross-references were inspected. Alpha N-terminal MNQTDTSPIR matches the primary report. Complete historical constructs and exact assay-stock sequences were not independently acquired and compared. The alpha feature/cross-reference dump was truncated, so no whole-entry manual-review claim is made.
- Four whole-protein nodes retain reviewed label-only dispositions because inspected domain/family annotations are broader. GO:0018624 is used on the molecular-function node and GO:0042203 on the process node. GO:0008860 was reviewed as context, not used as whole-TodA identity. Only these three complete stanzas were newly assessed in the reused ontology, data-version 2026-07-26 from the August 5 archive. No latest-release or whole-ontology assessment is claimed.
- The definition, FAPROTAX source, two parents, identifier, PROPOSED status and earlier history remain unchanged. Two historical Smith review excerpt occurrences remain unverified at fresh full-text scope. Eleven new quote occurrences are checked literally against the selected scientific text; notes supply the precise experimental support and limitations. No independent human sign-off is implied.
- Seven selected objects comprise five native representations, two web-extraction artifacts and one reused ontology among the five native representations. Six new registrations were attempted. Library object, record and receipt hashes are verified; pending publication is not shared. Catalog/get failures do not establish remote absence. Bounded legal access attempts, including rejected challenge pages, remain private provenance. The inaccessible 1988/1989 sources are leads or database citation context, not independently inspected primary evidence. Prior CBORG Tavily, Valency and Context7 quota failures remain documented without redundant retries. No paid research, author contact, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T163241Z-aromatic-hydrocarbon-toluene-entry
kind: record
repository: culturebotai/TraitMech
title: 'Aromatic hydrocarbon degradation: F1 toluene entry mechanism'
started_at: '2026-12-14T14:59:44Z'
finished_at: '2026-12-14T16:32:41Z'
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
summary: Assess component contributions to dioxygenase activity and its connection
  to nutritional toluene catabolism, preserving mutant, construct, annotation and
  source-access limits.
source:
  git_revision: a0df0f8d7ae7d1a6c3409f0e7fa2a42b1bdadcdb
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
    sha256: bed297a09f84157579f90d42c34af08b12e603b2d25b6051d7c5713e02db94e5
    role: context
  - path: app/dashboard/priority.json
    sha256: 0ad64531721eb697873c670cd5b11cada65aef9e217280589f37e6f67b9b5be1
    role: context
  - path: app/discussions/data.js
    sha256: 240c3abeb4d5ef95c045582181937efb4f5907330d6f9fcef2aefabe6fe33082
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/aromatic_compound_degradation.yaml
    sha256: 81522ef5cff224909007aad549a1f043df3d2f518248b282c520114e5748aad7
    role: context
  - path: data/traits/metabolism/aromatic_hydrocarbon_degradation.yaml
    sha256: 92c21fdeb92853f67dd44585dadd746d6ea4d0c5bcd7f43539186c820565f22e
    role: target
  - path: data/traits/metabolism/hydrocarbon_degradation.yaml
    sha256: 9fbee5b9a17e203301df11faf8dcc37e96961b1b60115c4ff69c01711f49f94a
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
  - path: history/records/aromatic_hydrocarbon_degradation/2026-12-14T160854Z-codex-e90bc1.yaml
    sha256: 6c05fcbf81e1c4e163ae31f7566f47bff3b14e54e3ee33cfd616f83ed0f1deb5
    role: context
  - path: pages/browse.html
    sha256: c7a45912c40bf69920a75115b9a6ddfc8eb167cccdefd9c07f62cde68db0431c
    role: context
  - path: pages/category/metabolism.html
    sha256: 2d52aecb10d5c1afeeb30c91c0d7f123c10ba0845b22ad513fba059ce6709d4c
    role: context
  - path: pages/data/traits.json
    sha256: 78a53d77068c8234da7a6113c432943d4e7b36067e134087cb365bb6b6363341
    role: context
  - path: pages/traits/metabolism/aromatic_hydrocarbon_degradation.html
    sha256: 4f06168741628fd4752923b9810b7c5168bb6f5a1cf27271c36c990cb5aa99ae
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d3104016f277df0e7da75a59b4b82cf7c53bdf7adc1030b028ae9c51f5ff0b6e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3915b2e6eded5cb0fbe9829655fab0d8b8f7a678f650cd06079ba2f1a02f1c4e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be1eb4ddb45c2d34e1151340c8cf1420bc5deda43110b609595a238e84bfca99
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
    sha256: ccf8bf87f5f87f0e72ffb939cf6b0a697494c17d2383ae0cf6ab9f30ed5ddc76
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 03c145f16e96d70d630e31878faae84e7e4495f585e28813885a6b7445e83ed8
    role: context
  - path: research/aromatic_hydrocarbon_degradation-causal-research-2026-12-14.md
    sha256: 986522ac24c92f6aafe9fb221baa3197d169792ccb70e2da5c25baf3df148b05
    role: context
  - path: research/aromatic_hydrocarbon_degradation-causal-sources-2026-12-14.json
    sha256: fb3c32864775c4453696084ae878a56846ed2431431162eaf55ae06f02061c90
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
- target_id: traitmech:000129
  path: data/traits/metabolism/aromatic_hydrocarbon_degradation.yaml
  label: aromatic hydrocarbon degradation
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, seven nodes and six edges, four reference proteins, one
    parental strain example, eleven fresh excerpts, two historical excerpts, discussions,
    history and affected products.
  selection: One whole microbial catabolic phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000129
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original sources
    reason: The older Finette and Jiang scientific text is web-extracted; native original
      PDFs and figure pixels were unavailable. Tecon native JATS and all eleven PDF
      pages were inspected, but supplemental material was unavailable. Full historical
      sequence constructs were not independently compared.
  - target: Historical definition and review evidence
    reason: The FAPROTAX definition source and Smith broad-review excerpts retain
      historical scope, without fresh full-text verification.
  - target: Complete or universal mechanism
    reason: No complete ring-cleavage/assimilation pathway, carbon balance, universal
      substrate range, individual component sufficiency or identified acetate exchange
      is asserted.
  - target: Comprehensive surveillance
    reason: Bounded searches and recorded CBORG quota failures do not establish exhaustive
      literature or correction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000129
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000129
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000129
  command: uv run --offline python .temp/causal-20261210/inspect_aromh_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000129
  command: uv run --offline python .temp/causal-20261210/verify_aromh_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seven selected objects, actual local library receipts and eleven bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000129
  command: uv run --offline python .temp/causal-20261210/verify_aromh_sources.py verify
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
  - traitmech:000129
  command: uv run --offline python .temp/causal-20261210/check_aromh_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Four reviewed F1 reference proteins passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000129
  command: uv run --offline python .temp/causal-20261210/run_aromh_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/srep43726
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5338011/fullTextXML
  accessed_at: '2026-12-14T16:08:11.677262Z'
  support: supports
  summary: 'Complete main scientific narrative: abstract, Introduction, Results sections2-5,
    Discussion, all Methods, captions of Figures1-5, native front matter/license and
    references31-34. Original figure pixels and supplementary PDF remain unread. Other
    reference-list entries, correction surveillance and old cited experiments are
    not claimed inspected.'
  snapshot_sha256: a58a9f0eebbc142f4f5d703c164320afc59eb8d874cead9bda7c1e6d46744f20
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/srep43726
  locator: https://www.nature.com/articles/srep43726.pdf
  accessed_at: '2026-12-14T16:08:11.700990Z'
  support: supports
  summary: All eleven original publisher PDF pages visually inspected, including Figures1-5,
    complete main text/Methods, reference pages, author contributions and page11 CC
    BY4.0 license. Native JATS scientific narrative was assessed separately. The supplementary
    file is not included in this PDF and remains uninspected at this assessment.
  snapshot_sha256: b942fdefe92bd8b26e4fcf8bfcd69b1b90f5eed22e1b9a8babf258101a01b4e2
- evidence_id: source-3
  kind: primary_source
  reference: source:web:aromh-finette1984-publisher-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/jb.160.3.1003-1009.1984?download=true
  accessed_at: '2026-12-14T16:08:11.702199Z'
  support: supports
  summary: Primary publisher PDF text read through the full main narrative, Methods,
    Results, Discussion, Table1 text and four figure captions, with selected bibliography.
    Captured line coverage0-495 checked. No native PDF or inspectable screenshot pixels;
    OCR table alignment and numerical columns are not certified. Only qualitative
    component-complementation and nutritional-context claims are eligible.
  snapshot_sha256: cfcbabd0a2badd4d3871c8dded75a2a30e60223cf34848d466fc59cd2529f34c
- evidence_id: source-4
  kind: primary_source
  reference: source:web:aromh-jiang1999-pmc-extraction
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC91022/
  accessed_at: '2026-12-14T16:08:11.703302Z'
  support: supports
  summary: Complete PMC main scientific text, two tables, three figure captions and
    selected references including35/36 inspected through the web tool. Captured main
    line coverage checked. Native HTML acquisitions were challenge pages; native JATS
    returned503 then500. No original PDF or figure pixels were inspected. The web
    extraction is retained as its own artifact, not mislabeled as native HTML.
  snapshot_sha256: f3f3f0aa1b8c4ff990788dea7cec6797a60595656250aab993b4934482fd5274
- evidence_id: source-5
  kind: database
  reference: source:aromh:uniprot-F1-tod-candidates
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AA5W4E9+OR+accession%3AA5W4F0+OR+accession%3AA5W4F1+OR+accession%3AA5W4F2%29&format=json&size=10
  accessed_at: '2026-12-14T16:08:11.704586Z'
  support: context_only
  summary: All four native entries inspected for accession, reviewed status, organism/strain,
    versions, complete sequences, gene aliases/loci, protein existence, reference
    citations, comments and selected EMBL/InterPro/Pfam cross-references. The alpha
    feature/cross-reference dump was truncated; this is a bounded identity assessment,
    not a claim to have read every annotation field.
  snapshot_sha256: 4f42a56914d76d183240b07d8284f3460bfa76ea4393106c7d4f6ad162ccfad7
- evidence_id: source-6
  kind: database
  reference: source:ncbitaxon:351746-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=351746
  accessed_at: '2026-12-14T16:08:11.705709Z'
  support: context_only
  summary: 'Complete 2749-byte native NCBI taxonomy XML read: name, equivalents, strain
    rank, parent, lineage, genetic codes and record dates.'
  snapshot_sha256: 520c8bfdd8b80403fdd380a15048ef154001b502efbeed36afa8cc80cbf19b5b
- evidence_id: source-7
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-14T16:08:11.886905Z'
  support: context_only
  summary: 'Only complete GO0008860, GO0018624 and GO0042203 stanzas newly inspected
    in the verified native GO-basic object: data-version2026-07-26 from the2026-08-05
    release archive. No whole-ontology manual review or latest-release claim.'
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Aromatic hydrocarbon versus broader aromatic-compound scope
  outcome: supported
  summary: The definition, identifier, two parents and PROPOSED status remain unchanged.
    Toluene is a representative aromatic hydrocarbon; its nutritional catabolism realizes
    the selected trait. Non-hydrocarbon aromatics and other aromatic-hydrocarbon mechanisms
    are not silently equated with this route. The canonical example cites parental
    F1, with the later fluorescently tagged experiment described separately.
  target_ids:
  - traitmech:000129
  evidence_ids:
  - source-3
  - source-1
  - source-2
  - source-6
- assessment_id: redox-components
  area: graph
  topic: TodA and TodB contributions; edges 0 and 1
  outcome: supported
  summary: Purified component addition restores activity in representative deficient
    F1 extracts. This is conditional biochemical rescue rather than whole-cell gene
    complementation or a clean sequence-defined loss. Random mutagenesis, multiple
    lesions, regulatory effects and F121 ambiguity remain explicit; exact OCR rates
    are not adopted. The later reconstitution paper explicitly names TodA/TodB. Database
    reaction direction does not override the NADH-driven assay.
  target_ids:
  - traitmech:000129
  evidence_ids:
  - source-3
  - source-4
  - source-5
- assessment_id: oxygenase-subunits
  area: graph
  topic: Alpha and beta jointly support activity; edges 2 and 3
  outcome: supported
  summary: Purified alpha/beta reconstitution with redox partners supports productive
    activity; omission of either subunit removes detected activity under the reported
    conditions. Alpha reduction without beta does not establish catalysis. Reconstituted
    and native preparations are not kinetically equivalent by assertion, and independent
    n is not allocated. The table-footnote wording discrepancy, unavailable figure
    pixels and expression-host context remain explicit. Beta cofactor annotations
    and speculative substrate-specificity/structural mechanisms are not imported.
  target_ids:
  - traitmech:000129
  evidence_ids:
  - source-4
  - source-5
- assessment_id: nutritional-connection
  area: graph
  topic: Entry activity, catabolism and trait; edges 4 and 5
  outcome: supported
  summary: Separate mutant growth tests connect deficient entry activity to nutritional
    use, with chemical-genetic limitations retained. Parental F1 growth on vapor-supplied
    toluene supplies the integrated endpoint. Indicator color with arginine, mutant
    monocultures and cross-feeding cocultures are separate observations. CFU/OD is
    not carbon balance, and the later adapted pathway diagram is not newly measured
    downstream chemistry. The graph does not identify acetate as the exchanged metabolite.
  target_ids:
  - traitmech:000129
  evidence_ids:
  - source-3
  - source-1
  - source-2
- assessment_id: protein-references
  area: grounding
  topic: Four reviewed F1 references and experimental-construct limits
  outcome: supported
  summary: Reviewed A5W4E9, A5W4F0, A5W4F2 and A5W4F1 identify TodA, TodB, alpha and
    beta with taxon 351746, loci, entry versions 98/87/99/87 and sequence version
    1. Native historical references and cross-links plus the matching alpha N terminus
    support qualified strain-reference mapping, not full construct or laboratory-stock
    resequencing. Native UniProt metadata supplies identity, while primary experiments
    supply roles. The truncated alpha annotation dump limits manual inspection scope.
  target_ids:
  - traitmech:000129
  evidence_ids:
  - source-5
  - source-6
  - source-4
  - source-3
- assessment_id: semantic-grounding
  area: grounding
  topic: Whole components, molecular function and process are distinct
  outcome: supported
  summary: Whole proteins retain reviewed label-only dispositions because inspected
    domains/families are broader. GO0018624 identifies joint dioxygenase activity
    and GO0042203 the broader catabolic process in its demonstrated nutritional context.
    GO0008860 remains reviewed context rather than whole-TodA identity. The pinned
    ontology review covers only three complete stanzas and makes no exhaustive term-absence
    claim.
  target_ids:
  - traitmech:000129
  evidence_ids:
  - source-5
  - source-7
- assessment_id: provenance
  area: provenance
  topic: Native and extracted sources, guarded changes and exact-commit checks
  outcome: supported
  summary: 'Seven selected objects include five native representations, two web-extraction
    artifacts and one reused ontology. Tecon representations are one study, not independent
    experiments. Eleven literal excerpts and two historical occurrences retain actual
    inspection scopes. Actual publication statuses are {''pending'': 6, ''shared'':
    1}; pending is not shared. Guarded curation, append-only history, maintained regeneration,
    scoped product checks, live protein audit and exact-source QC passed. This is
    author self-review.'
  target_ids:
  - traitmech:000129
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
findings: []
actions: []
links:
- research/aromatic_hydrocarbon_degradation-causal-sources-2026-12-14.json
- research/aromatic_hydrocarbon_degradation-causal-research-2026-12-14.md
- history/records/aromatic_hydrocarbon_degradation/2026-12-14T160854Z-codex-e90bc1.yaml
limitations:
- 'One representative aerobic F1 entry route is supported: four whole-protein components
  contribute jointly to dioxygenase activity, the entry activity contributes to nutritional
  toluene catabolism, and that nutritional phenotype realizes the broader aromatic-hydrocarbon
  trait. Parallel contributions do not assert individual sufficiency, universal necessity
  or a complete downstream pathway.'
- 'Finette 1984 was read through primary publisher text extraction: complete main
  narrative, Methods, Results, Discussion, Table 1 text and four figure captions.
  Native PDF attempts failed; a nominally successful institutional access-ladder output
  was a reCAPTCHA page and was rejected. No original figure pixels or certified numeric
  OCR column alignment were available. Only qualitative extract complementation and
  independently tested nutritional context are used. Arginine-supported indicator
  color is not a sole-carbon growth assay; chemical mutagenesis permits multiple lesions
  and regulatory effects. Extract rescue is not whole-cell genetic complementation.'
- Jiang 1999, not 1998, was read through complete PMC scientific-text extraction,
  two tables, three figure captions and selected references. Native HTML was a challenge
  page; JATS attempts returned 503 then 500. No original PDF or figure pixels were
  acquired. Purified alpha and beta with TodA/TodB reconstitute activity. Alpha reduction
  without beta is distinct from productive catalysis. Reported reconstitution below
  native activity is not an equivalence test; independent n is not allocated. The
  Table 1 footnote and main reconstitution paragraph differ in their named additions,
  and that discrepancy is not silently corrected.
- The beta entry assigns iron/Rieske cofactors by homology, conflicting with the primary
  report of no detectable iron or sulfur in beta. Those annotations, a suggested substrate-specificity
  role, atomic interfaces and historical oligomeric stoichiometry are not converted
  into mechanism edges. TodA annotation/reaction wording toward NADH production is
  not used to reverse the primary NADH-driven assay direction.
- Tecon and Or 2017 was inspected as native JATS and all eleven original PDF pages,
  including all five figures and captions, scientific text, Methods and references.
  These are two representations of one study. Parental F1 growth, deficient monocultures
  and mutant coculture growth are separate observations. Fluorescent tags, washed
  LB precultures, minimal medium and vapor-phase exposure remain explicit. CFU/OD
  growth does not establish a full carbon balance. The adapted pathway cartoon is
  not a new chemical assay; acetate exchange remains a candidate. Supplementary material
  was not acquired, so supplemental controls are not claimed inspected.
- The canonical example cites the parental toluene-utilizing F1 context in Finette
  1984; the later fluorescently tagged parental-lineage experiment is described separately.
  NCBI taxonomy 351746 is Pseudomonas putida F1, rank strain, parent 303. Taxonomy
  identifies the strain but neither proves growth nor establishes identity of all
  laboratory stocks.
- Reviewed references A5W4E9, A5W4F0, A5W4F2 and A5W4F1 represent TodA, TodB, TodC1
  and TodC2, respectively. Entry versions are 98, 87, 99 and 87; all sequence versions
  are 1. Native genes/loci, source strain, complete current sequences and historical
  J04996/CP000712 cross-references were inspected. Alpha N-terminal MNQTDTSPIR matches
  the primary report. Complete historical constructs and exact assay-stock sequences
  were not independently acquired and compared. The alpha feature/cross-reference
  dump was truncated, so no whole-entry manual-review claim is made.
- Four whole-protein nodes retain reviewed label-only dispositions because inspected
  domain/family annotations are broader. GO:0018624 is used on the molecular-function
  node and GO:0042203 on the process node. GO:0008860 was reviewed as context, not
  used as whole-TodA identity. Only these three complete stanzas were newly assessed
  in the reused ontology, data-version 2026-07-26 from the August 5 archive. No latest-release
  or whole-ontology assessment is claimed.
- The definition, FAPROTAX source, two parents, identifier, PROPOSED status and earlier
  history remain unchanged. Two historical Smith review excerpt occurrences remain
  unverified at fresh full-text scope. Eleven new quote occurrences are checked literally
  against the selected scientific text; notes supply the precise experimental support
  and limitations. No independent human sign-off is implied.
- Seven selected objects comprise five native representations, two web-extraction
  artifacts and one reused ontology among the five native representations. Six new
  registrations were attempted. Library object, record and receipt hashes are verified;
  pending publication is not shared. Catalog/get failures do not establish remote
  absence. Bounded legal access attempts, including rejected challenge pages, remain
  private provenance. The inaccessible 1988/1989 sources are leads or database citation
  context, not independently inspected primary evidence. Prior CBORG Tavily, Valency
  and Context7 quota failures remain documented without redundant retries. No paid
  research, author contact, PR or merge is claimed.
tags:
- microbiology
- aromatic-hydrocarbon-degradation
- toluene-dioxygenase
- primary-evidence
```
