# NT-26 AioAB arsenite oxidation has a bounded primary-evidence mechanism

- Review: 20261211T022319Z-arsenite-aioab-cytochrome-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T01:19:05Z
- Finished UTC: 2026-12-11T02:23:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The represented AioAB/cytochrome reaction has direct kinetic and structural support, exact source-protein/construct matches and an NT-26 phenotype bridge. This is completed review of the bounded applied graph, not coverage of every arsenite-oxidation pathway.

## Scope And Provenance

All seven nodes, six edges, three protein examples, one canonical example, changed 2000 excerpt and graph-scope discussions in the applied record.

Selection: Graphless microbiology record selected for primary-evidence curation; chemistry, protein identity and phenotype are assessed separately.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 377045a1e3b8bf6add02f7ad28dcda12d661cf8e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000189 | data/traits/metabolism/arsenite_oxidation.yaml | maintained | arsenite oxidation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| audit-graphs | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| audit-graph-protein-taxa | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| audit-predicate-domains | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| audit-snippets | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| audit-uniprot | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| ground-nodes | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| ground-predicates | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| audit-proposals | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| check-biolink-coverage | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| gen-pages | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| gen-priority-dashboard | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| gen-discussions-data | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| validate-history | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| validate-products | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| audit-writers | passed | True | traitmech:000189 | Maintained command passed. Structural checks are separate from the source-based scientific assessments below. |
| qc | passed | True | traitmech:000189 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000189 | Public input hashes match committed blobs; private source originals remain separately hash-pinned. |
| source-canary | passed | True | traitmech:000189 | Ten excerpts exactly match retained sources. Schema, graph, predicates, snippet rules, protein coverage and grounding canary passed; native structure/citation links and complete stated construct intervals were checked. |
| derived-products | passed | True | traitmech:000189 | Search entry equals the record, rendered graph scientific fields agree and other changed pages contain timestamp changes only. |

## Scientific And Domain Assessments

### Edges 0–2 and protein nodes

graph: supported. Targets: traitmech:000189.

Purified recombinant AioAB reduces the native-source cytochrome acceptor in concentration-dependent assays. AioA contains the molybdenum site and AioB the Rieske cluster in the experimental structure. The graph assigns component roles, not isolated subunit sufficiency or exclusive in-vivo cytochrome dependence. Chain L, predicted Pro122 tunnelling and unmeasured residue-specific rates are excluded.

### Edges 3–4 and oxidation-state pools

graph: supported. Targets: traitmech:000189.

Native-enzyme and whole-cell evidence supports As(III) input and As(V) output. The 2023 absorbance assay measures cytochrome reduction, not direct arsenic speciation. The chemical nodes represent aqueous assay pools without assigning unsupported single protonation states.

### Edge 5, canonical example and changed record excerpt

evidence: supported. Targets: traitmech:000189.

The original unmodified NT-26 isolate shows aerobic minimal-medium growth with arsenite/inorganic carbon, arsenite loss, arsenate formation and periplasmic enzyme activity. The canonical example is strain-qualified under species taxon 1125847; recombinant hosts and the later rifampin-resistant mutant are distinct. The earlier record excerpt was replaced by wording found in the inspected abstract, without asserting whole-paper absence of its old wording.

### Limits of the older genetic and growth evidence

scope: supported. Targets: traitmech:000189.

The 2004 single-crossover mutant supports complementary context, but unverified polarity/complementation and printed sequence discrepancies do not become strict necessity claims. Bounded original-publisher text supplies the stated older observations; actual older figures remain unviewed. The graph does not require quantitative reanalysis of those figures, an ATP yield or a terminal-oxidase assignment.

### Three unreviewed examples and construct intervals

grounding: supported. Targets: traitmech:000189.

Native Q6VAL8/Q6VAL9/Q2TV05 metadata, exact 2023 accession statements and supplementary sequences agree on the represented NT-26 references. Complete stated intervals match, with non-native tags retained explicitly. Entry versions 110/92/64 and sequence version 1 remain unreviewed; each native entry links protein-level evidence and experimental 8ED4 to the same primary DOI. The audit accepted the structure route without inventing proteome membership. This does not certify experimental stocks or every resolved residue.

### Rejected broader family and protonation-state identifiers

grounding: supported. Targets: traitmech:000189.

The Aio/Idr and class IA/IB cytochrome families are broader than the represented protein roles. The candidate ChEBI records denote arsenite(3-) and neutral arsenic acid, not generic As(III)/As(V) pools. Explicit protein label-only decisions and ungrounded chemical pools preserve the intended semantics.

### Retained source scope and immutable history

provenance: supported. Targets: traitmech:000189.

Fifteen selected source hashes and ten exact excerpt checks are retained with bounded read scope. Main 2023 text, all three figures and selected supplement pages were inspected; older web extractions are not represented as original complete HTML. Source library states are a timestamped snapshot, with pending or queued records not claimed shared. A separate append-only history correction identifies Codex as the actual actor after the scaffolder default name was retained in the initial event.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1107/S2059798323002103; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/fullTextXML | supports | All scientific main text, Methods, Tables 1–3 and captions read; all three original figures separately inspected. Recombinant-component kinetics and structure, not direct arsenic speciation or measured residue-specific transfer rates. |
| source-2 | source:iucr:cb5144sup1-pdf; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles ; archive member d-79-00345-sup1.pdf | supports | Original 12-page supplement. All extracted text read; actual pages 2,3,10,11,12 inspected, including construct sequences and activity table. Other figure images and raw structural data not reanalysed. |
| source-3 | source:iucr:cb5144fig1-jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles ; archive member d-79-00345-fig1.jpg | supports | Original main figure visually inspected with its caption; structural modelling and predicted electron routes distinguished from measured kinetic effects. |
| source-4 | source:iucr:cb5144fig2-jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles ; archive member d-79-00345-fig2.jpg | supports | Original main figure visually inspected with its caption; structural modelling and predicted electron routes distinguished from measured kinetic effects. |
| source-5 | source:iucr:cb5144fig3-jpg; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles ; archive member d-79-00345-fig3.jpg | supports | Original main figure visually inspected with its caption; structural modelling and predicted electron routes distinguished from measured kinetic effects. |
| source-6 | source:asm:santini-2000-publisher-web-extract; https://journals.asm.org/doi/full/10.1128/aem.66.1.92-97.2000 | supports | Primary publisher tool extraction, lines 75–212 read: abstract, relevant Methods, growth Results, Table1 and captions. Not original HTML or complete paper; actual figures not viewed. Exact retrieval timestamp unknown. Original retrieval time unknown; accessed_at is this review of the retained extraction, not a claimed download time. |
| source-7 | source:asm:santini-2004-publisher-web-extract; https://journals.asm.org/doi/full/10.1128/jb.186.6.1614-1619.2004 | supports | Primary publisher tool extraction, lines 75–177 read: abstract, Methods and selected Results/Discussion. Not original HTML or complete paper; actual figures not viewed. Genetic complementation/polarity remain unverified. Exact retrieval timestamp unknown. Original retrieval time unknown; accessed_at is this review of the retained extraction, not a claimed download time. |
| source-8 | source:uniprot:Q6VAL8-json; https://rest.uniprot.org/uniprotkb/Q6VAL8.json | context_only | Native accession, taxon, NT-26 source, entry/sequence versions, protein-level evidence and DOI-linked experimental PDB:8ED4 checked. Unreviewed status retained; no proteome declared. Complete construct reference intervals compared with supplementary TableS4. Automated functional annotations are not independent mechanism evidence. |
| source-9 | source:uniprot:Q6VAL9-json; https://rest.uniprot.org/uniprotkb/Q6VAL9.json | context_only | Native accession, taxon, NT-26 source, entry/sequence versions, protein-level evidence and DOI-linked experimental PDB:8ED4 checked. Unreviewed status retained; no proteome declared. Complete construct reference intervals compared with supplementary TableS4. Automated functional annotations are not independent mechanism evidence. |
| source-10 | source:uniprot:Q2TV05-json; https://rest.uniprot.org/uniprotkb/Q2TV05.json | context_only | Native accession, taxon, NT-26 source, entry/sequence versions, protein-level evidence and DOI-linked experimental PDB:8ED4 checked. Unreviewed status retained; no proteome declared. Complete construct reference intervals compared with supplementary TableS4. Automated functional annotations are not independent mechanism evidence. |
| source-11 | source:interpro:IPR014066-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014066/ | context_only | Native candidate identity and scope inspected. Family entries are broader than the arsenite-specific nodes; chemical entries denote specific protonation states, not the assay pools. Rejected as exact node groundings. |
| source-12 | source:interpro:IPR014067-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014067/ | context_only | Native candidate identity and scope inspected. Family entries are broader than the arsenite-specific nodes; chemical entries denote specific protonation states, not the assay pools. Rejected as exact node groundings. |
| source-13 | source:interpro:IPR002327-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002327/ | context_only | Native candidate identity and scope inspected. Family entries are broader than the arsenite-specific nodes; chemical entries denote specific protonation states, not the assay pools. Rejected as exact node groundings. |
| source-14 | source:chebi:CHEBI29866-html; https://www.ebi.ac.uk/chebi/CHEBI:29866 | context_only | Native candidate identity and scope inspected. Family entries are broader than the arsenite-specific nodes; chemical entries denote specific protonation states, not the assay pools. Rejected as exact node groundings. |
| source-15 | source:chebi:CHEBI18231-html; https://www.ebi.ac.uk/chebi/CHEBI:18231 | context_only | Native candidate identity and scope inspected. Family entries are broader than the arsenite-specific nodes; chemical entries denote specific protonation states, not the assay pools. Rejected as exact node groundings. |

## Limits And Additional Notes

- Scientific self-review of one representative graph, without independent sign-off or native mapping-status promotion.
- Older publisher text is bounded; original figures and complete downloads were unavailable. Their inaccessible content is not asserted as inspected.
- 2004 complementation/polarity and sequence discrepancy are unresolved context, not foundations for a strict genetic-necessity assertion.
- No exhaustive reanalysis of raw crystallographic data, unviewed supplementary figure pages or biological replicate independence.
- Alternative acceptors, terminal oxidases, ATP yields, Arx pathways, detoxification benefits and unchanged 2020/2024 citations remain outside this review.
- Library pending/queued states do not establish completed Drive publication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T022319Z-arsenite-aioab-cytochrome-mechanism
kind: record
repository: culturebotai/TraitMech
title: NT-26 AioAB arsenite oxidation has a bounded primary-evidence mechanism
started_at: '2026-12-11T01:19:05Z'
finished_at: '2026-12-11T02:23:19Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review, without independent or human scientific
    sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The represented AioAB/cytochrome reaction has direct kinetic and structural
  support, exact source-protein/construct matches and an NT-26 phenotype bridge. This
  is completed review of the bounded applied graph, not coverage of every arsenite-oxidation
  pathway.
source:
  git_revision: 377045a1e3b8bf6add02f7ad28dcda12d661cf8e
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 444f2c3ca5a479655d019c86dfe356f0c2ae425a287f99a5a21a9f571a78d631
    role: context
  - path: app/dashboard/priority.json
    sha256: 50d12a23f1aa08f06abde7e8577fdc7822b922ea425217e49b6ab7b605967259
    role: context
  - path: app/discussions/data.js
    sha256: 11cfedd60f61a075e75420cdda0da848544e9391062ced1fc718772031a48633
    role: context
  - path: conf/trait_priority.yaml
    sha256: ec041710b63331902ac2730fe2b0d8d2b2d28626933b56fe8441407b26b218d0
    role: context
  - path: data/traits/metabolism/arsenite_oxidation.yaml
    sha256: 34f945a8483f2402a65a727cb115b832569e94348cc2f8e4e36fe6499acf7b06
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
  - path: history/records/arsenite_oxidation/2026-12-11T014848Z-claude-code-3a169a.yaml
    sha256: 47f2d68b85e5738cf601f23e114a2c061bd87fd98024af5b48269e2c59af7836
    role: context
  - path: history/records/arsenite_oxidation/2026-12-11T014915Z-codex-9e738e.yaml
    sha256: 012d42c04d5563ade310c09d986ecf89295432d1f60c3bc9e5cd8ea49f8e2306
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 1aa46672c8014d7a99c153e773bc0d194edcb17f380fe24af3bf686b4d1eadbc
    role: context
  - path: pages/traits/metabolism/arsenite_oxidation.html
    sha256: f1c1c7662d7bbc2d587baa14467513915f8bba484ef1e2332b79a1b487332c02
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5b0e8684b7c2100a92334d016a3ac15eed27f85e2ebee792365d805b12613374
    role: context
  - path: research/arsenite-oxidation-causal-research-2026-12-11.md
    sha256: 1cd8e7a84e1737aa797bf3b28171e3248548898a501f2f6d8685438d68a74949
    role: context
  - path: research/arsenite-oxidation-causal-sources-2026-12-11.json
    sha256: 1bcc994fa1efe43a2eaffd42a31f55d75d6436edcc0a1d0185e4297f2a268269
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000189
  label: arsenite oxidation
  path: data/traits/metabolism/arsenite_oxidation.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/arsenite_oxidation.yaml
    role: authoritative trait record
scope:
  description: All seven nodes, six edges, three protein examples, one canonical example,
    changed 2000 excerpt and graph-scope discussions in the applied record.
  selection: Graphless microbiology record selected for primary-evidence curation;
    chemistry, protein identity and phenotype are assessed separately.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000189
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Unchanged 2020 review and 2024 isolate citations; alternative Arx and
      other physiological branches
    reason: Not re-audited or represented by this graph. No claim of exhaustive pathway
      coverage.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just audit-uniprot --merge-existing --accession Q6VAL8,Q6VAL9,Q2TV05
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed. Structural checks are separate from the source-based
    scientific assessments below.
  target_ids:
  - traitmech:000189
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000189
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match committed blobs; private source originals remain
    separately hash-pinned.
  target_ids:
  - traitmech:000189
  command: uv run python .temp/causal-20261210/inspect_arsenite_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Ten excerpts exactly match retained sources. Schema, graph, predicates,
    snippet rules, protein coverage and grounding canary passed; native structure/citation
    links and complete stated construct intervals were checked.
  target_ids:
  - traitmech:000189
  command: uv run python .temp/causal-20261210/check_arsenite_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the record, rendered graph scientific fields agree
    and other changed pages contain timestamp changes only.
  target_ids:
  - traitmech:000189
  command: uv run python .temp/causal-20261210/verify_arsenite_products.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1107/S2059798323002103
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/fullTextXML
  accessed_at: '2026-12-11T01:27:11Z'
  support: supports
  summary: All scientific main text, Methods, Tables 1–3 and captions read; all three
    original figures separately inspected. Recombinant-component kinetics and structure,
    not direct arsenic speciation or measured residue-specific transfer rates.
  snapshot_sha256: a811e115305d04cf23c1961bcd4639b0af85ba74f79bb5030c2dbe3c8ba176a9
- evidence_id: source-2
  kind: primary_source
  reference: source:iucr:cb5144sup1-pdf
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles
    ; archive member d-79-00345-sup1.pdf
  accessed_at: '2026-12-11T01:34:31Z'
  support: supports
  summary: Original 12-page supplement. All extracted text read; actual pages 2,3,10,11,12
    inspected, including construct sequences and activity table. Other figure images
    and raw structural data not reanalysed.
  snapshot_sha256: bfc66b6c1de02e8e31bfa759cb7237d4e42e213357afc1c20ccd97db2a6eb600
- evidence_id: source-3
  kind: primary_source
  reference: source:iucr:cb5144fig1-jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles
    ; archive member d-79-00345-fig1.jpg
  accessed_at: '2026-12-11T01:34:31Z'
  support: supports
  summary: Original main figure visually inspected with its caption; structural modelling
    and predicted electron routes distinguished from measured kinetic effects.
  snapshot_sha256: 57c27f3c36707822d8fddb69441ec3df0a86330644329336d10e08cf998662cf
- evidence_id: source-4
  kind: primary_source
  reference: source:iucr:cb5144fig2-jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles
    ; archive member d-79-00345-fig2.jpg
  accessed_at: '2026-12-11T01:34:31Z'
  support: supports
  summary: Original main figure visually inspected with its caption; structural modelling
    and predicted electron routes distinguished from measured kinetic effects.
  snapshot_sha256: 371505352f5437b437be0cda4afc8a89ac8510e863aab151c9d151349e808035
- evidence_id: source-5
  kind: primary_source
  reference: source:iucr:cb5144fig3-jpg
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10071563/supplementaryFiles
    ; archive member d-79-00345-fig3.jpg
  accessed_at: '2026-12-11T01:34:31Z'
  support: supports
  summary: Original main figure visually inspected with its caption; structural modelling
    and predicted electron routes distinguished from measured kinetic effects.
  snapshot_sha256: bbccf46a6fd6f9d1eb8ff488eb30209f256f47ca015b60ba1faaaedd9e15a695
- evidence_id: source-6
  kind: primary_source
  reference: source:asm:santini-2000-publisher-web-extract
  locator: https://journals.asm.org/doi/full/10.1128/aem.66.1.92-97.2000
  accessed_at: '2026-12-11T02:23:19Z'
  support: supports
  summary: 'Primary publisher tool extraction, lines 75–212 read: abstract, relevant
    Methods, growth Results, Table1 and captions. Not original HTML or complete paper;
    actual figures not viewed. Exact retrieval timestamp unknown. Original retrieval
    time unknown; accessed_at is this review of the retained extraction, not a claimed
    download time.'
  snapshot_sha256: 51d7e1ebc8af8d2b842d17c26041319c95ec109356b88c051655590307b96126
- evidence_id: source-7
  kind: primary_source
  reference: source:asm:santini-2004-publisher-web-extract
  locator: https://journals.asm.org/doi/full/10.1128/jb.186.6.1614-1619.2004
  accessed_at: '2026-12-11T02:23:19Z'
  support: supports
  summary: 'Primary publisher tool extraction, lines 75–177 read: abstract, Methods
    and selected Results/Discussion. Not original HTML or complete paper; actual figures
    not viewed. Genetic complementation/polarity remain unverified. Exact retrieval
    timestamp unknown. Original retrieval time unknown; accessed_at is this review
    of the retained extraction, not a claimed download time.'
  snapshot_sha256: f8d7914e97063de0e241ff2055d6b73a87e3fff6fa902a9119afc30e954bbdd7
- evidence_id: source-8
  kind: database
  reference: source:uniprot:Q6VAL8-json
  locator: https://rest.uniprot.org/uniprotkb/Q6VAL8.json
  accessed_at: '2026-12-11T01:31:10Z'
  support: context_only
  summary: Native accession, taxon, NT-26 source, entry/sequence versions, protein-level
    evidence and DOI-linked experimental PDB:8ED4 checked. Unreviewed status retained;
    no proteome declared. Complete construct reference intervals compared with supplementary
    TableS4. Automated functional annotations are not independent mechanism evidence.
  snapshot_sha256: f14d18604a85aed505d35ac207d377e5f9daa27e21255f5c7103ae4fed7fe9b3
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Q6VAL9-json
  locator: https://rest.uniprot.org/uniprotkb/Q6VAL9.json
  accessed_at: '2026-12-11T01:31:11Z'
  support: context_only
  summary: Native accession, taxon, NT-26 source, entry/sequence versions, protein-level
    evidence and DOI-linked experimental PDB:8ED4 checked. Unreviewed status retained;
    no proteome declared. Complete construct reference intervals compared with supplementary
    TableS4. Automated functional annotations are not independent mechanism evidence.
  snapshot_sha256: 29a95915611004f89ed0f0130520b7187eed382bf62a1942599f79c83408a997
- evidence_id: source-10
  kind: database
  reference: source:uniprot:Q2TV05-json
  locator: https://rest.uniprot.org/uniprotkb/Q2TV05.json
  accessed_at: '2026-12-11T01:31:12Z'
  support: context_only
  summary: Native accession, taxon, NT-26 source, entry/sequence versions, protein-level
    evidence and DOI-linked experimental PDB:8ED4 checked. Unreviewed status retained;
    no proteome declared. Complete construct reference intervals compared with supplementary
    TableS4. Automated functional annotations are not independent mechanism evidence.
  snapshot_sha256: e3f1b29fac6e104fe0fda908db37fba23001d17dacb629a72d9c90b45fed703f
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR014066-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014066/
  accessed_at: '2026-12-11T01:39:04Z'
  support: context_only
  summary: Native candidate identity and scope inspected. Family entries are broader
    than the arsenite-specific nodes; chemical entries denote specific protonation
    states, not the assay pools. Rejected as exact node groundings.
  snapshot_sha256: c21766360919e808f5b7a711f94e3fb1c7074e656573221540c41dd6f8ead174
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR014067-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014067/
  accessed_at: '2026-12-11T01:39:05Z'
  support: context_only
  summary: Native candidate identity and scope inspected. Family entries are broader
    than the arsenite-specific nodes; chemical entries denote specific protonation
    states, not the assay pools. Rejected as exact node groundings.
  snapshot_sha256: a869e8a2dbce8084df05c43a97310239907c747f529d239fae5fe33649079a65
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR002327-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002327/
  accessed_at: '2026-12-11T01:41:33Z'
  support: context_only
  summary: Native candidate identity and scope inspected. Family entries are broader
    than the arsenite-specific nodes; chemical entries denote specific protonation
    states, not the assay pools. Rejected as exact node groundings.
  snapshot_sha256: 8fb77f41efca25aad5ef8755fe88dc002438f5912c6a484f04766bd385a0657e
- evidence_id: source-14
  kind: database
  reference: source:chebi:CHEBI29866-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:29866
  accessed_at: '2026-12-11T01:41:35Z'
  support: context_only
  summary: Native candidate identity and scope inspected. Family entries are broader
    than the arsenite-specific nodes; chemical entries denote specific protonation
    states, not the assay pools. Rejected as exact node groundings.
  snapshot_sha256: 4f4f898cf5c5d34c7f0460821146f4abce9e4d3bf21b8e5a2d1872da05ee65b3
- evidence_id: source-15
  kind: database
  reference: source:chebi:CHEBI18231-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:18231
  accessed_at: '2026-12-11T01:41:37Z'
  support: context_only
  summary: Native candidate identity and scope inspected. Family entries are broader
    than the arsenite-specific nodes; chemical entries denote specific protonation
    states, not the assay pools. Rejected as exact node groundings.
  snapshot_sha256: e31609e1c643d3bbb8bc8a52d3f1aef92f91b0814ada5d00f864544707c33992
assessments:
- assessment_id: enzyme-components
  area: graph
  topic: Edges 0–2 and protein nodes
  outcome: supported
  summary: Purified recombinant AioAB reduces the native-source cytochrome acceptor
    in concentration-dependent assays. AioA contains the molybdenum site and AioB
    the Rieske cluster in the experimental structure. The graph assigns component
    roles, not isolated subunit sufficiency or exclusive in-vivo cytochrome dependence.
    Chain L, predicted Pro122 tunnelling and unmeasured residue-specific rates are
    excluded.
  target_ids:
  - traitmech:000189
  evidence_ids:
  - source-1
  - source-2
- assessment_id: reaction-direction
  area: graph
  topic: Edges 3–4 and oxidation-state pools
  outcome: supported
  summary: Native-enzyme and whole-cell evidence supports As(III) input and As(V)
    output. The 2023 absorbance assay measures cytochrome reduction, not direct arsenic
    speciation. The chemical nodes represent aqueous assay pools without assigning
    unsupported single protonation states.
  target_ids:
  - traitmech:000189
  evidence_ids:
  - source-1
  - source-7
  - source-6
- assessment_id: phenotype-bridge
  area: evidence
  topic: Edge 5, canonical example and changed record excerpt
  outcome: supported
  summary: The original unmodified NT-26 isolate shows aerobic minimal-medium growth
    with arsenite/inorganic carbon, arsenite loss, arsenate formation and periplasmic
    enzyme activity. The canonical example is strain-qualified under species taxon
    1125847; recombinant hosts and the later rifampin-resistant mutant are distinct.
    The earlier record excerpt was replaced by wording found in the inspected abstract,
    without asserting whole-paper absence of its old wording.
  target_ids:
  - traitmech:000189
  evidence_ids:
  - source-6
  - source-1
- assessment_id: experimental-controls
  area: scope
  topic: Limits of the older genetic and growth evidence
  outcome: supported
  summary: The 2004 single-crossover mutant supports complementary context, but unverified
    polarity/complementation and printed sequence discrepancies do not become strict
    necessity claims. Bounded original-publisher text supplies the stated older observations;
    actual older figures remain unviewed. The graph does not require quantitative
    reanalysis of those figures, an ATP yield or a terminal-oxidase assignment.
  target_ids:
  - traitmech:000189
  evidence_ids:
  - source-7
  - source-6
- assessment_id: protein-identity
  area: grounding
  topic: Three unreviewed examples and construct intervals
  outcome: supported
  summary: Native Q6VAL8/Q6VAL9/Q2TV05 metadata, exact 2023 accession statements and
    supplementary sequences agree on the represented NT-26 references. Complete stated
    intervals match, with non-native tags retained explicitly. Entry versions 110/92/64
    and sequence version 1 remain unreviewed; each native entry links protein-level
    evidence and experimental 8ED4 to the same primary DOI. The audit accepted the
    structure route without inventing proteome membership. This does not certify experimental
    stocks or every resolved residue.
  target_ids:
  - traitmech:000189
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-1
  - source-2
- assessment_id: semantic-grounding
  area: grounding
  topic: Rejected broader family and protonation-state identifiers
  outcome: supported
  summary: The Aio/Idr and class IA/IB cytochrome families are broader than the represented
    protein roles. The candidate ChEBI records denote arsenite(3-) and neutral arsenic
    acid, not generic As(III)/As(V) pools. Explicit protein label-only decisions and
    ungrounded chemical pools preserve the intended semantics.
  target_ids:
  - traitmech:000189
  evidence_ids:
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
- assessment_id: scope-provenance
  area: provenance
  topic: Retained source scope and immutable history
  outcome: supported
  summary: Fifteen selected source hashes and ten exact excerpt checks are retained
    with bounded read scope. Main 2023 text, all three figures and selected supplement
    pages were inspected; older web extractions are not represented as original complete
    HTML. Source library states are a timestamped snapshot, with pending or queued
    records not claimed shared. A separate append-only history correction identifies
    Codex as the actual actor after the scaffolder default name was retained in the
    initial event.
  target_ids:
  - traitmech:000189
  evidence_ids:
  - source-1
  - source-7
  - source-6
  - source-2
findings: []
actions: []
links:
- research/arsenite-oxidation-causal-research-2026-12-11.md
- research/arsenite-oxidation-causal-sources-2026-12-11.json
- history/records/arsenite_oxidation/2026-12-11T014848Z-claude-code-3a169a.yaml
- history/records/arsenite_oxidation/2026-12-11T014915Z-codex-9e738e.yaml
limitations:
- Scientific self-review of one representative graph, without independent sign-off
  or native mapping-status promotion.
- Older publisher text is bounded; original figures and complete downloads were unavailable.
  Their inaccessible content is not asserted as inspected.
- 2004 complementation/polarity and sequence discrepancy are unresolved context, not
  foundations for a strict genetic-necessity assertion.
- No exhaustive reanalysis of raw crystallographic data, unviewed supplementary figure
  pages or biological replicate independence.
- Alternative acceptors, terminal oxidases, ATP yields, Arx pathways, detoxification
  benefits and unchanged 2020/2024 citations remain outside this review.
- Library pending/queued states do not establish completed Drive publication.
tags:
- microbiology
- arsenite-oxidation
- causal-graphs
- primary-evidence
```
