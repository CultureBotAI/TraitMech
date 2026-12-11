# Tetrathionate respiration: terminal chemistry and native expression control

- Review: 20261211T103521Z-tetrathionate-reduction-native-control
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T09:50:06Z
- Finished UTC: 2026-12-11T10:35:21Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The existing graph is rebuilt around native Salmonella terminal reduction, growth and conditional expression control. Four incorrect semantic groundings are retracted; five qualified protein references distinguish modern sequences from historical constructs. Direct regulatory chemistry, energy coupling and broader taxonomic completeness remain unresolved.

## Scope And Provenance

All eleven graph nodes and eleven edges, all five protein examples, the revised canonical example and discussion notes, record/repository history and affected generated products. Inherited overview identity and evidence are preserved outside comprehensive revalidation.

Selection: One existing microbiology metabolism graph selected from the live corpus for primary-source reassessment after the related sulfur-respiration cohort. Exact initial and pre-mutation inputs retained; no paid provider or agent delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2ae895af6d28e2201422f7782641974c52e715c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000200 | data/traits/metabolism/tetrathionate_respiration.yaml | maintained | tetrathionate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| audit-graphs | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| audit-graph-protein-taxa | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| audit-predicate-domains | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| audit-snippets | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| audit-uniprot | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| ground-nodes | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| ground-predicates | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| audit-proposals | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| check-biolink-coverage | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| gen-pages | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| gen-priority-dashboard | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| gen-discussions-data | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| validate-history | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| validate-products | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| audit-writers | passed | True | traitmech:000200 | Maintained validation or regeneration command passed for the curated record and its affected products. |
| qc | passed | True | traitmech:000200 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000200 | Every declared public input hash matches its committed blob. |
| derived-products | passed | True | traitmech:000200 | The search entry and rendered graph scientific fields match the maintained record; other page changes are corpus timestamps only. |
| source-identity-canary | passed | True | traitmech:000200 | Schema, graph, predicate, snippet and protein checks passed. All 16 excerpts match retained native primary sources; chemical/family/sequence identities and TtrS annotation cautions are explicit. |

## Scientific And Domain Assessments

### Edges 0–2: TtrABC, substrate and product

graph: supported. Targets: traitmech:000200.

Hensel Table 2 genetic losses and plasmid rescue connect the structural locus to whole-cell tetrathionate-to-thiosulfate conversion. Native LT2a consumes 5.9 mM and produces 11.6 mM, measured by cyanolysis; duplicate assays from three cultures lack reported dispersion. Residual artificial-donor activity and OD-derived protein normalization prevent purified-kinetic or universal absolute-necessity claims. Predicted cofactors/topology are not promoted into measured steps.

### Edges 3–4 and the canonical example

graph: supported. Targets: traitmech:000200.

Minimal-medium glycerol growth is distinct from fermentable-LB product chemistry. Price-Carter native LT2-derived growth has genotype, no-carbon and no-acceptor controls, with CFU/microscopy validation. Late precipitation/chains confound OD and viability falls; sulfur localization/formation remains unresolved. Figure 4 B12 dose conflicts with Methods/Table 2. Heterologous E.coli sufficiency is a separate engineered context.

### Edges 5–6: native TtrS/TtrR expression control

graph: supported. Targets: traitmech:000200.

Primer extension and reporter genetics support conditional TtrS contribution and positive TtrR control. The ttrR deletion prevents induction, while promoter-bearing ttrS replacement and artificial promoters bypass normal regulation. Figure 8 is a proposed relay, not direct ligand-binding, kinase or phosphotransfer measurement; no universal absolute requirement is asserted.

### Edges 7–9: Fnr, anaerobiosis and tetrathionate

graph: supported. Targets: traitmech:000200.

Native fnr/OxrA genetics, unsuccessful formate rescue and reporter comparisons support a contribution to native expression. Residual aerobic/Fnr-mutant activity qualifies the response. Tetrathionate is an inducing condition in the tested reduction-deficient reporters without proving direct TtrS binding. Predicted promoter motifs do not demonstrate binding.

### Edge 10: structural expression contributes to growth

graph: supported. Targets: traitmech:000200.

Promoter-bypass results link ttrBCA expression with acid production and growth, with distinct outcomes at different promoter strengths. The edge is a conditional contribution, not a quantified protein-abundance response, measured energy yield or direct proof of membrane coupling.

### Tetrathionate/thiosulfate identities, activity and TtrABC assembly

grounding: supported. Targets: traitmech:000200.

Native chemical records establish CHEBI:15226/16094 as the respective inorganic dianions. CHEBI29892 is a bromine group, CHEBI26977 an ester, GO0018523 quinoline oxidation and IPR037946 a TtrA MopB domain. All four incorrect mappings are retracted. Exact activity and complete assembly remain reviewed labels; failure to verify an exact replacement is not a claim that none exists.

### Five protein references, two regulator families and excluded Fnr example

grounding: supported. Targets: traitmech:000200.

Native LT2 entries link AJ224978/AF282268, primary citations and the verified proteome/taxon. Current metadata and sequence MD5s were checked. TtrS 592 aa differs from historical 559 aa with explicit alternative-initiation cautions; reference identity is not stock certification. Fnr PE3 lacks the selected study citations and gets no exact-stock example. IPR053527/053534 family metadata and UniProt cross-references are used only for identity; their unreviewed LLM descriptions are excluded as science.

### Twelve selected assets, sixteen excerpts, visual assessment and histories

provenance: supported. Targets: traitmech:000200.

Original native source hashes, library object/record hashes and receipt states were checked. Hensel main figures and all eight Price-Carter images were visually assessed; PDF unit extraction artifacts were corrected against pixels. The figure ZIP is task-created from unchanged native images. Failed access/metadata-format attempts remain retained; publication-pending imports are not described as shared. Guarded record event and append-only history accompany regenerated products.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1046/j.1365-2958.1999.01345.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.1999.01345.x | supports | Native 13-page Wiley PDF identity verified; main scientific text and Methods through page11 read. Selected native figures/tables visually assessed. Sequence-derived cofactor/topology models remain hypotheses; no raw-data or experimental-stock certification. |
| source-2 | doi:10.1128/jb.183.8.2463-2475.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC95162/ | supports | Native PMC HTML title/DOI/body verified; main Methods, Results, Discussion, Tables1–5 and captions assessed. Figure image inspection is separate. No raw-data or full bibliography certification. OD/sulfur-precipitate confounding, late loss of viability and regulatory-bypass contexts remain explicit. |
| source-3 | source:uniprot:tetrathionate-lt2-regulator-subunit-search-json; https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ9Z4S6+OR+accession%3AQ7CQM9+OR+%28organism_id%3A99287+AND+%28gene_exact%3AttrR+OR+gene_exact%3AttrS+OR+gene_exact%3Afnr+OR+gene_exact%3AttrC%29%29&amp;format=json&amp;size=500 | context_only | Native six-entry reviewed LT2 reference query, release2026_04. Five Ttr component/regulator examples have primary genomic sequence references and PMID10231485/11274105 citations. TtrS is592aa with historical CAB37413.1/AAG31756.1 alternative-initiation cautions versus559aa in Hensel. Fnr P0A2T8 is PE3 and lacks the selected primary citations, so no stock-level example is added. Reference identity is not experimental-stock certification or proof of every database annotation. |
| source-4 | source:ols:CHEBI29892-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29892 | context_only | Native current OLS identity check: CHEBI29892 denotes dioxo-lambda(5)-bromanyloxy group, a neutral BrO3 group. The previous tetrathionate mapping is rejected. This is identity context, not biological evidence. |
| source-5 | source:ols:CHEBI26977-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A26977 | context_only | Native current OLS identity check: CHEBI26977 denotes ester of thiosulfuric acid, rather than inorganic thiosulfate dianion. The previous product mapping is rejected. This is identity context, not biological evidence. |
| source-6 | source:ols:GO0018523-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0018523 | context_only | Native current OLS identity check: GO0018523 denotes quinoline 2-oxidoreductase activity, not tetrathionate reductase activity. The previous mapping is rejected. This does not establish that no exact replacement term exists. |
| source-7 | source:interpro:IPR037946-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR037946/ | context_only | Native InterPro record identifies a TtrA MopB domain with related ArrA proteins, not the complete TtrABC assembly. The previous complex mapping is rejected; domain annotations do not establish whole-complex identity or substrate specificity. |
| source-8 | source:interpro:IPR053527-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053527/ | context_only | Native InterPro family accession/name and NCBIfamNF040750 mapping checked against the Q8ZPP6 cross-reference. The unreviewed LLM-generated description is explicitly excluded as scientific evidence. Primary experiments, not that generated text, support the graph; no direct ligand binding or phosphotransfer is asserted. |
| source-9 | source:interpro:IPR053534-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053534/ | context_only | Native InterPro family accession/name and NCBIfamNF040749 mapping checked against the Q7CQM8 cross-reference. The unreviewed LLM-generated description is explicitly excluded as scientific evidence. Primary experiments support expression control without certifying a direct phosphorelay. |
| source-10 | source:pmc:PMC95162-native-main-figures; https://pmc.ncbi.nlm.nih.gov/articles/PMC95162/ | supports | Eight unchanged native PMC main-figure images, all visually inspected, in a task-created ZIP with manifest. Figures1/2/7/8 are pathway/genetic models; Figure8 is not direct binding or phosphotransfer evidence. Figures3/4/6 show condition-specific growth; Figure4 CFU/microscopy qualify OD. Figure5 cell chains/precipitates do not establish sulfur localization or formation chemistry. Caption B12 dose conflicts with Methods/Table2; exact dose is not certified. No raw-data, image-integrity or supplement assessment. |
| source-11 | source:ols:CHEBI16094-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094 | context_only | Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-]. Appropriate standard input identity; no exact experimental protonation measurement is implied. |
| source-12 | source:ols:CHEBI15226-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15226 | context_only | Active tetrathionate(2-), O6S4 charge-2, is the standard tetrathionate dianion identity. This verifies identity only, not the mechanism of its enzymatic formation or hydrolysis. |

## Limits And Additional Notes

- The graph is bounded to selected LT2/LT2a native genetics, chemical conversion, expression and growth assays; recombinant E. coli is a separate engineered context.
- Purified-complex kinetics, physiological quinol identity, cofactor geometry, localization, direct ligand binding/phosphotransfer, proton coupling and ATP yield remain unresolved by the selected experiments.
- TtrS modern 592 aa reference differs from historical 559 aa annotation with native alternative-initiation cautions. Reference sequences are not stock or construct certification; no exact Fnr example is added.
- Late OD is confounded by sulfur precipitates and chains; CFU declines late. Figure 4 B12 dose conflicts with Methods/Table 2. No inferred sulfur localization or enzymatic formation mechanism.
- All main figures were viewed, but alignment residues, supplements, raw data, image integrity and complete bibliography were not independently assessed. Native PDF unit extraction errors were checked against rendered pages.
- InterPro IPR053527/IPR053534 unreviewed LLM-generated descriptions are excluded as scientific evidence; accession/type/name and UniProt cross-references supply identity context only.
- Shared-library receipt states are preserved exactly; local ingestion is not verified Drive publication. Failed lookup/access/format attempts remain private provenance.
- Inherited definition, hierarchy and PROPOSED status remain outside comprehensive revalidation. Self-review is not independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T103521Z-tetrathionate-reduction-native-control
kind: record
repository: culturebotai/TraitMech
title: 'Tetrathionate respiration: terminal chemistry and native expression control'
started_at: '2026-12-11T09:50:06Z'
finished_at: '2026-12-11T10:35:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The existing graph is rebuilt around native Salmonella terminal reduction,
  growth and conditional expression control. Four incorrect semantic groundings are
  retracted; five qualified protein references distinguish modern sequences from historical
  constructs. Direct regulatory chemistry, energy coupling and broader taxonomic completeness
  remain unresolved.
source:
  git_revision: 2ae895af6d28e2201422f7782641974c52e715c5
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
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 84e3a673235adfdb973940bebfed811921cfbd81a5ae9515c2f618dacb782e1c
    role: context
  - path: app/dashboard/priority.json
    sha256: d5f76c81926433598b269aafeca5168265cf49cec6cbcce64f5d1bce4985ea89
    role: context
  - path: app/discussions/data.js
    sha256: f94848ec068e99595b1c75a42a7d84058d16bae6af5abfa6adfa53b108a85714
    role: context
  - path: data/traits/metabolism/tetrathionate_respiration.yaml
    sha256: 0a46a56ed3874a3b27efef122893eafa7d3f46b680e9d7fa4beb4acea133995d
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/tetrathionate_respiration/2026-12-11T101540Z-codex-23d2ad.yaml
    sha256: e553fba46f797618d981181c921750cb9b858ae72ab4901bbe2094f6d553aedc
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 065384d96a6679a3c6bc7d68fd2e78f361bb54038f2b71c82417146b4ba976e0
    role: context
  - path: pages/traits/metabolism/tetrathionate_respiration.html
    sha256: b9a605ce87762d8f2af1537937fc6012b3f318b10b2f02c0974575b83d57afa8
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 312b721738b608f15a78e7f2035cd3911a1f23485820cb7277a4c78d97484c69
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 623ad52260014bb2483250390753e874094af590758a18152401517612291ad0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2aee24f49dd1b41f5e900bf2090f86b6a737eae8a556c0ff8350679145bc9b51
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4bc154ffb2e66d82b21fbe86cada396893467e4f3608cd59dd7971a66cbd92d7
    role: context
  - path: research/dark-sulfur-causal-sources-2026-12-11.json
    sha256: 1496b3a683150b04dc2356adb9fcdb8caf18636c0dfce5d801087a6cf3b59b1f
    role: context
  - path: research/sulfur-parent-causal-sources-2026-12-11.json
    sha256: a7c72c686b24d4032b0fe54381762264f3a8fb3039ed2056eb97e3a883de67d9
    role: context
  - path: research/tetrathionate-causal-research-2026-12-11.md
    sha256: b62195e69a7ef082617c2b9b5cfbd1f069a7fea0e3593ee31b15a9eb773d4012
    role: context
  - path: research/tetrathionate-causal-sources-2026-12-11.json
    sha256: b10ed5c4e75169e6c49667936f745bb98ac38ecc7fe75fc144f659309ffc9c2c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_tetrathionate_respiration_trait.py
    sha256: 79ac630d74f1d4ec3f1c713f7481d4a14641f0b76daae226173cfe8750109eae
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000200
  path: data/traits/metabolism/tetrathionate_respiration.yaml
  label: tetrathionate respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: All eleven graph nodes and eleven edges, all five protein examples,
    the revised canonical example and discussion notes, record/repository history
    and affected generated products. Inherited overview identity and evidence are
    preserved outside comprehensive revalidation.
  selection: One existing microbiology metabolism graph selected from the live corpus
    for primary-source reassessment after the related sulfur-respiration cohort. Exact
    initial and pre-mutation inputs retained; no paid provider or agent delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000200
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, synonym, hierarchy, PROPOSED status and overview
      evidence
    reason: Preserved outside this bounded graph assessment.
  - target: Other organisms, host effects, direct ligand binding/phosphorylation,
      physiological quinol identity, proton coupling and ATP yield
    reason: Not resolved by the selected evidence; OPEN follow-up retained.
  - target: Supplements, raw data, image integrity, residue-by-residue alignment and
      experimental-stock resequencing
    reason: Not assessed; native reference identities do not certify historical stocks.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just audit-uniprot --merge-existing --accession Q9Z4S6 --accession Q7CQM9
    --accession Q9Z4S7 --accession Q7CQM8 --accession Q8ZPP6
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration command passed for the curated record
    and its affected products.
  target_ids:
  - traitmech:000200
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000200
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input hash matches its committed blob.
  target_ids:
  - traitmech:000200
  command: uv run --offline python .temp/causal-20261210/inspect_tetrathionate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The search entry and rendered graph scientific fields match the maintained
    record; other page changes are corpus timestamps only.
  target_ids:
  - traitmech:000200
  command: uv run --offline python .temp/causal-20261210/verify_tetrathionate_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Schema, graph, predicate, snippet and protein checks passed. All 16 excerpts
    match retained native primary sources; chemical/family/sequence identities and
    TtrS annotation cautions are explicit.
  target_ids:
  - traitmech:000200
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_tetrathionate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.1999.01345.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.1999.01345.x
  accessed_at: '2026-12-11T09:53:06.322127Z'
  support: supports
  summary: Native 13-page Wiley PDF identity verified; main scientific text and Methods
    through page11 read. Selected native figures/tables visually assessed. Sequence-derived
    cofactor/topology models remain hypotheses; no raw-data or experimental-stock
    certification.
  snapshot_sha256: 2b748bf84dc4b085791c327a267aaa60e114c21d210b1a45521f46f30fccc1ec
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.183.8.2463-2475.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC95162/
  accessed_at: '2026-12-11T09:52:44.581033Z'
  support: supports
  summary: Native PMC HTML title/DOI/body verified; main Methods, Results, Discussion,
    Tables1–5 and captions assessed. Figure image inspection is separate. No raw-data
    or full bibliography certification. OD/sulfur-precipitate confounding, late loss
    of viability and regulatory-bypass contexts remain explicit.
  snapshot_sha256: 3584baf0698746818573b3fdc37d573b86c13187e9f83085117f463d84412d41
- evidence_id: source-3
  kind: database
  reference: source:uniprot:tetrathionate-lt2-regulator-subunit-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ9Z4S6+OR+accession%3AQ7CQM9+OR+%28organism_id%3A99287+AND+%28gene_exact%3AttrR+OR+gene_exact%3AttrS+OR+gene_exact%3Afnr+OR+gene_exact%3AttrC%29%29&format=json&size=500
  accessed_at: '2026-12-11T09:58:20.629183Z'
  support: context_only
  summary: Native six-entry reviewed LT2 reference query, release2026_04. Five Ttr
    component/regulator examples have primary genomic sequence references and PMID10231485/11274105
    citations. TtrS is592aa with historical CAB37413.1/AAG31756.1 alternative-initiation
    cautions versus559aa in Hensel. Fnr P0A2T8 is PE3 and lacks the selected primary
    citations, so no stock-level example is added. Reference identity is not experimental-stock
    certification or proof of every database annotation.
  snapshot_sha256: 0651c75edcb3058a1d17c23d6c7904f81542016bcc46ab137be227d2534de4fd
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI29892-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29892
  accessed_at: '2026-12-11T09:59:03.234253Z'
  support: context_only
  summary: 'Native current OLS identity check: CHEBI29892 denotes dioxo-lambda(5)-bromanyloxy
    group, a neutral BrO3 group. The previous tetrathionate mapping is rejected. This
    is identity context, not biological evidence.'
  snapshot_sha256: c7b1713292f5e649be5b2c50cbf117e837c7146f2c2d0696bbf70a323c1d8ae4
- evidence_id: source-5
  kind: database
  reference: source:ols:CHEBI26977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A26977
  accessed_at: '2026-12-11T10:00:13.513545Z'
  support: context_only
  summary: 'Native current OLS identity check: CHEBI26977 denotes ester of thiosulfuric
    acid, rather than inorganic thiosulfate dianion. The previous product mapping
    is rejected. This is identity context, not biological evidence.'
  snapshot_sha256: f83690db3c4297a1072f4bb87282376571d2087f684352a1ee52174dcc69aba3
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0018523-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0018523
  accessed_at: '2026-12-11T10:00:14.228057Z'
  support: context_only
  summary: 'Native current OLS identity check: GO0018523 denotes quinoline 2-oxidoreductase
    activity, not tetrathionate reductase activity. The previous mapping is rejected.
    This does not establish that no exact replacement term exists.'
  snapshot_sha256: abb2065487594e7528d24d2971e087ce58b96c4afdfdf0b0de24a56d22a52c58
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR037946-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR037946/
  accessed_at: '2026-12-11T10:01:29.788635Z'
  support: context_only
  summary: Native InterPro record identifies a TtrA MopB domain with related ArrA
    proteins, not the complete TtrABC assembly. The previous complex mapping is rejected;
    domain annotations do not establish whole-complex identity or substrate specificity.
  snapshot_sha256: 8b1a72a4811283498a2ed27418484810082df7d3b2ce72bbf432d99a511475cc
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR053527-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053527/
  accessed_at: '2026-12-11T10:03:08.944087Z'
  support: context_only
  summary: Native InterPro family accession/name and NCBIfamNF040750 mapping checked
    against the Q8ZPP6 cross-reference. The unreviewed LLM-generated description is
    explicitly excluded as scientific evidence. Primary experiments, not that generated
    text, support the graph; no direct ligand binding or phosphotransfer is asserted.
  snapshot_sha256: eff711024bff873ecfd4d220afb0fcc4b98fd9d90e5bfa278420abdcf51a9bbe
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR053534-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053534/
  accessed_at: '2026-12-11T10:05:38.446112Z'
  support: context_only
  summary: Native InterPro family accession/name and NCBIfamNF040749 mapping checked
    against the Q7CQM8 cross-reference. The unreviewed LLM-generated description is
    explicitly excluded as scientific evidence. Primary experiments support expression
    control without certifying a direct phosphorelay.
  snapshot_sha256: cf3cf00a03db08f765df8a1e4195a37cd5653ffdea762bda1c20292186619e07
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC95162-native-main-figures
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC95162/
  accessed_at: '2026-12-11T10:01:58.071147Z'
  support: supports
  summary: Eight unchanged native PMC main-figure images, all visually inspected,
    in a task-created ZIP with manifest. Figures1/2/7/8 are pathway/genetic models;
    Figure8 is not direct binding or phosphotransfer evidence. Figures3/4/6 show condition-specific
    growth; Figure4 CFU/microscopy qualify OD. Figure5 cell chains/precipitates do
    not establish sulfur localization or formation chemistry. Caption B12 dose conflicts
    with Methods/Table2; exact dose is not certified. No raw-data, image-integrity
    or supplement assessment.
  snapshot_sha256: 84e87cb51b498f820d456cb2a2ba7338847de8fa7bd28379cf83d822189aba1e
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI16094-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094
  accessed_at: '2026-12-11T07:56:36.585438Z'
  support: context_only
  summary: Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-].
    Appropriate standard input identity; no exact experimental protonation measurement
    is implied.
  snapshot_sha256: 583321c58bdb6c4664de3739874cb2af94c5421cdba122eaa23ef0415c7f0502
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI15226-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15226
  accessed_at: '2026-12-11T08:06:33.182240Z'
  support: context_only
  summary: Active tetrathionate(2-), O6S4 charge-2, is the standard tetrathionate
    dianion identity. This verifies identity only, not the mechanism of its enzymatic
    formation or hydrolysis.
  snapshot_sha256: 5b03907eb8ccce9940c342865438de4299e15de0da21c10396f82efe0dd2c6a3
assessments:
- assessment_id: terminal-chemistry
  area: graph
  topic: 'Edges 0–2: TtrABC, substrate and product'
  outcome: supported
  summary: Hensel Table 2 genetic losses and plasmid rescue connect the structural
    locus to whole-cell tetrathionate-to-thiosulfate conversion. Native LT2a consumes
    5.9 mM and produces 11.6 mM, measured by cyanolysis; duplicate assays from three
    cultures lack reported dispersion. Residual artificial-donor activity and OD-derived
    protein normalization prevent purified-kinetic or universal absolute-necessity
    claims. Predicted cofactors/topology are not promoted into measured steps.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-1
- assessment_id: native-growth
  area: graph
  topic: Edges 3–4 and the canonical example
  outcome: supported
  summary: Minimal-medium glycerol growth is distinct from fermentable-LB product
    chemistry. Price-Carter native LT2-derived growth has genotype, no-carbon and
    no-acceptor controls, with CFU/microscopy validation. Late precipitation/chains
    confound OD and viability falls; sulfur localization/formation remains unresolved.
    Figure 4 B12 dose conflicts with Methods/Table 2. Heterologous E.coli sufficiency
    is a separate engineered context.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-1
  - source-2
  - source-10
- assessment_id: ttrs-ttrr
  area: graph
  topic: 'Edges 5–6: native TtrS/TtrR expression control'
  outcome: supported
  summary: Primer extension and reporter genetics support conditional TtrS contribution
    and positive TtrR control. The ttrR deletion prevents induction, while promoter-bearing
    ttrS replacement and artificial promoters bypass normal regulation. Figure 8 is
    a proposed relay, not direct ligand-binding, kinase or phosphotransfer measurement;
    no universal absolute requirement is asserted.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-1
  - source-2
  - source-10
- assessment_id: fnr-conditions
  area: graph
  topic: 'Edges 7–9: Fnr, anaerobiosis and tetrathionate'
  outcome: supported
  summary: Native fnr/OxrA genetics, unsuccessful formate rescue and reporter comparisons
    support a contribution to native expression. Residual aerobic/Fnr-mutant activity
    qualifies the response. Tetrathionate is an inducing condition in the tested reduction-deficient
    reporters without proving direct TtrS binding. Predicted promoter motifs do not
    demonstrate binding.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-1
  - source-2
- assessment_id: expression-physiology
  area: graph
  topic: 'Edge 10: structural expression contributes to growth'
  outcome: supported
  summary: Promoter-bypass results link ttrBCA expression with acid production and
    growth, with distinct outcomes at different promoter strengths. The edge is a
    conditional contribution, not a quantified protein-abundance response, measured
    energy yield or direct proof of membrane coupling.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-2
- assessment_id: chemical-function-complex
  area: grounding
  topic: Tetrathionate/thiosulfate identities, activity and TtrABC assembly
  outcome: supported
  summary: Native chemical records establish CHEBI:15226/16094 as the respective inorganic
    dianions. CHEBI29892 is a bromine group, CHEBI26977 an ester, GO0018523 quinoline
    oxidation and IPR037946 a TtrA MopB domain. All four incorrect mappings are retracted.
    Exact activity and complete assembly remain reviewed labels; failure to verify
    an exact replacement is not a claim that none exists.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-12
  - source-11
  - source-4
  - source-5
  - source-6
  - source-7
- assessment_id: protein-family-identity
  area: grounding
  topic: Five protein references, two regulator families and excluded Fnr example
  outcome: supported
  summary: Native LT2 entries link AJ224978/AF282268, primary citations and the verified
    proteome/taxon. Current metadata and sequence MD5s were checked. TtrS 592 aa differs
    from historical 559 aa with explicit alternative-initiation cautions; reference
    identity is not stock certification. Fnr PE3 lacks the selected study citations
    and gets no exact-stock example. IPR053527/053534 family metadata and UniProt
    cross-references are used only for identity; their unreviewed LLM descriptions
    are excluded as science.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-1
  - source-3
  - source-8
  - source-9
- assessment_id: source-provenance
  area: provenance
  topic: Twelve selected assets, sixteen excerpts, visual assessment and histories
  outcome: supported
  summary: Original native source hashes, library object/record hashes and receipt
    states were checked. Hensel main figures and all eight Price-Carter images were
    visually assessed; PDF unit extraction artifacts were corrected against pixels.
    The figure ZIP is task-created from unchanged native images. Failed access/metadata-format
    attempts remain retained; publication-pending imports are not described as shared.
    Guarded record event and append-only history accompany regenerated products.
  target_ids:
  - traitmech:000200
  evidence_ids:
  - source-1
  - source-2
  - source-10
  - source-3
findings: []
actions: []
links:
- research/tetrathionate-causal-research-2026-12-11.md
- research/tetrathionate-causal-sources-2026-12-11.json
- history/records/tetrathionate_respiration/2026-12-11T101540Z-codex-23d2ad.yaml
limitations:
- The graph is bounded to selected LT2/LT2a native genetics, chemical conversion,
  expression and growth assays; recombinant E. coli is a separate engineered context.
- Purified-complex kinetics, physiological quinol identity, cofactor geometry, localization,
  direct ligand binding/phosphotransfer, proton coupling and ATP yield remain unresolved
  by the selected experiments.
- TtrS modern 592 aa reference differs from historical 559 aa annotation with native
  alternative-initiation cautions. Reference sequences are not stock or construct
  certification; no exact Fnr example is added.
- Late OD is confounded by sulfur precipitates and chains; CFU declines late. Figure
  4 B12 dose conflicts with Methods/Table 2. No inferred sulfur localization or enzymatic
  formation mechanism.
- All main figures were viewed, but alignment residues, supplements, raw data, image
  integrity and complete bibliography were not independently assessed. Native PDF
  unit extraction errors were checked against rendered pages.
- InterPro IPR053527/IPR053534 unreviewed LLM-generated descriptions are excluded
  as scientific evidence; accession/type/name and UniProt cross-references supply
  identity context only.
- Shared-library receipt states are preserved exactly; local ingestion is not verified
  Drive publication. Failed lookup/access/format attempts remain private provenance.
- Inherited definition, hierarchy and PROPOSED status remain outside comprehensive
  revalidation. Self-review is not independent or human scientific approval.
tags:
- microbiology
- tetrathionate
- respiration
- ttrabc
- gene-regulation
- primary-evidence
```
