# Ethanol fermentation: Pdc, ADH and culture assay boundaries

- Review: 20261211T231448Z-ethanol-reactions-and-assay-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T21:24:24Z
- Finished UTC: 2026-12-11T23:14:48Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate Pdc and ADH activities connect the selected pyruvate-to-ethanol chemistry. Coupled enzyme assays, native ADH purification and Zm6 culture products remain distinct evidence systems.

## Scope And Provenance

One graph with 12 nodes, 13 edges, one refreshed protein example, three new primary record-evidence entries, one qualified canonical note, one OPEN discussion, both histories and affected products.

Selection: Existing bacterial Pdc-dependent ethanol-fermentation record; three primary studies, nine OLS identities and one current UniProt response. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 34896f5fd114b1ef38d20e605234911a45adf5f0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000028 | data/traits/metabolism/ethanol_fermentation.yaml | maintained | ethanol fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000028 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000028 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000028 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | traitmech:000028 | Rendered scientific fields and the search entry equal the record; other changed pages differ only by corpus timestamp. |
| source-canary | passed | True | traitmech:000028 | All 17 selected excerpt occurrences match native primary text case-sensitively after Unicode and whitespace normalization; each source contributes at most 25 quoted words. One unchanged inherited missing snippet matches the existing baseline, with no new findings or baseline edits. |
| native-identities | passed | True | traitmech:000028 | The same candidate verification checks nine active OLS identities and current P06672 taxon, sequence/version, locus and native protein cross-reference, separately from the primary experimental interpretation. |
| focused-uniprot | passed | True | traitmech:000028 | The maintained current-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### Edges 0-5: Pdc activity and the pyruvate branch

graph: supported. Targets: traitmech:000028.

The ZM4 promoter replacement and extract assay support Pdc participation. Added yeast ADH couples acetaldehyde production to NADH absorbance; this does not make NADH a Pdc substrate. Native reaction identity supplies formal hydron bookkeeping, and separate Zm6 culture gas measurements complement the CO2 output without claiming isolated-enzyme gas quantification.

### Edges 6-12: native ADH and NAD-dependent ethanol formation

graph: supported. Targets: traitmech:000028.

Purified native Zymomonas ZADH-1 and ZADH-2 preparations support acetaldehyde reduction with NADH and the opposite NAD-dependent oxidation direction. Oxidative extract activity is not an isoform-specific forward-flux measurement. Native activity chemistry supplies formal carrier/proton balance; no ATP-generating reaction is assigned.

### Zm6 gas and product evidence

graph: supported. Targets: traitmech:000028.

Three aerobic batches per strain compare Zm6 with a partial pdc insertion mutant. Outlet mass spectrometry and liquid-product assays support recovered ethanol/acetaldehyde-to-CO2 balance. This is neither complete glucose-carbon recovery nor the ZM4/P06672 stock. Forward ADH capacity, respiratory flux and ATP model terms remain distinct from direct measurements.

### P06672 and the qualified ZM4 example

graph: supported. Targets: traitmech:000028.

Current reviewed P06672 entry175/sequence1, taxon264203 and proteomeUP000001173 agree with ZMO1360/AAV89984.1 in Frohwitter2024. Native aliases and references do not establish exact historical stock or tagged/engineered construct equality. Residual Pdc and ethanol under promoter reduction preclude interpreting the experiment as a complete deletion.

### Protein, activity and chemical identities

grounding: supported. Targets: traitmech:000028.

The GO terms denote molecular functions, and their broader reversible/substrate-class scope is constrained by the selected experiments. Both proteins remain reviewed label-only. Seven checked chemical identities provide the formal reaction participants, without treating assay pH or carrier charge as direct intracellular-pool measurements.

### Explicit limitations on mechanistic scope

graph: supported. Targets: traitmech:000028.

The graph provides the defined bacterial Pdc/ADH branch without universal oxygen, complete pdc knockout, invariant yields, ATP generation or physical channeling. Exact native ADH identities, isoform flux shares and complete energy coupling remain OPEN. Rates, yields and inferred capacities are distinguished in edge evidence.

### Originals, library status and maintained checks

provenance: supported. Targets: traitmech:000028.

Thirteen selected originals and their library metadata/receipt hashes are verified, including six same-session reuses. Neale1987 access failures remain excluded as science. Remote-get errors do not prove absence and Drive publication remains pending. Repeated-excerpt canary failures were preserved and corrected before guarded curation; both histories, regeneration and exact-source QC cover the completed change.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1186/s12934-024-02419-9; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11110354/fullTextXML | supports | All main scientific prose, Methods, Results, Discussion, Tables 1-2 and figure captions 1-5 were read from the native XML extract. Mathematical LaTeX wrappers were stripped only for a read-only display while preserving the formulas. Figure pixels, supplementary material, linked sequence repository, raw data and cited older primary papers remain unassessed. |
| source-2 | doi:10.1111/j.1432-1033.1986.tb09366.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1986.tb09366.x | supports | All six PDF pages were extracted and visually inspected, including Methods, Results, Discussion, Tables 1-2 and Figures 1-3. PDF reading confirmed table alignment and plus signs obscured by extraction. Raw experimental data, cited earlier papers and full sequences remain unassessed. |
| source-3 | doi:10.1186/s13104-021-05625-5; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8161578/fullTextXML | supports | All native main text, Methods, Results/Discussion, Table1 and captions for Figures1-2 were read. Figure pixels, supplementary sequence/PCR data, model files and raw measurements remain unassessed. The final table nicotinamide-row label is retained as printed and is not silently reinterpreted as a different cofactor ratio. |
| source-4 | source:uniprot:P06672-json; https://rest.uniprot.org/uniprotkb/P06672.json | context_only | Reviewed 568-residue Pdc entry175/sequence1 for ZM4 taxon264203. Gene ZMO1360 and native AAV89984.1 cross-reference agree with Frohwitter2024. References also include ZM6 work; historical stock/construct sequence equality is not established. The generic Rhea 2-oxocarboxylate reaction includes hydron, but pyruvate specificity comes from the primary experiments. Cofactor binding and broad TPP-family annotations are not complete activity or phenotype proofs. |
| source-5 | source:ols:GO0004737-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004737 | context_only | Active pyruvate decarboxylase activity molecular-function term, whose current definition covers a general 2-oxo acid reaction. It is not a protein-family identity and does not prove exclusive pyruvate selectivity. Primary Zymomonas experiments identify the pyruvate/acetaldehyde branch; native reference chemistry supplies the formal reaction boundary. |
| source-6 | source:ols:GO0004022-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004022 | context_only | Active molecular-function term for broad NAD-dependent alcohol/aldehyde-or-ketone redox activity. Graph edges select the ethanol-producing direction established by the purified native Zymomonas assays, not every substrate in the ontology class. This is not a protein-family identifier; formal proton/cofactor bookkeeping does not establish cellular proton flux or NAD pool control. |
| source-7 | source:ols:CHEBI15343-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15343 | context_only | Active neutral acetaldehyde/ethanal identity, C2H4O, charge zero, verified by formula and structure descriptors. Identity supports the selected intermediate and formal balance; it is not evidence for concentration, compartment, physical channeling or a measured turnover rate. |
| source-8 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active native NADH(2-) identity and reference charge/formula rechecked for the ethanol reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-9 | source:ols:CHEBI57540-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540 | context_only | Active native NAD(1-) identity and reference charge/formula rechecked for the ethanol reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-10 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361 | context_only | Active native pyruvate identity and reference charge/formula rechecked for the ethanol reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-11 | source:ols:CHEBI16236-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16236 | context_only | Active native ethanol identity and reference charge/formula rechecked for the ethanol reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-12 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Active native carbon dioxide identity and reference charge/formula rechecked for the ethanol reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |
| source-13 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Active native hydron identity and reference charge/formula rechecked for the ethanol reactions. Reference species support an assigned balanced reaction; exact assay protonation, intracellular pool size and proton flux are not measured. |

## Limits And Additional Notes

- The Pdc assay is coupled through added yeast ADH; native ADH reactions are supported by a separate purification study. Culture gas/product measurements belong to Zm6, while the refreshed reference accession belongs to ZM4.
- Promoter replacement and partial insertion mutants retain Pdc activity. Rate changes, product yields, extract activity and estimated physiological capacities are distinct quantities.
- Formal proton/NAD chemistry is not a direct intracellular pool measurement, membrane-transport assertion or ATP-generating step. Physical channeling, fixed ADH isoform flux fractions and universal oxygen requirements are not asserted.
- All selected sources are locally registered with verified objects, metadata hashes and pending receipts. Remote publication is pending; remote availability remains unverified after generic get failures.
- Seventeen selected excerpt occurrences match native source text. The inherited missing-snippet warning is retained through the unchanged baseline. Private repeated-excerpt failures and revised canaries are preserved.
- Inspection scopes distinguish main text/tables/captions from unassessed figure pixels, supplements, raw data, cited older studies and full constructs. All six Neale1986 PDF pages were also visually inspected.
- Definition, hierarchy, canonical taxon identifiers/references, graph ID, REVIEWED status and earlier history are preserved. Only the ZM4 canonical note is qualified. Author self-review does not confer independent scientific sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T231448Z-ethanol-reactions-and-assay-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Ethanol fermentation: Pdc, ADH and culture assay boundaries'
started_at: '2026-12-11T21:24:24Z'
finished_at: '2026-12-11T23:14:48Z'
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
summary: Separate Pdc and ADH activities connect the selected pyruvate-to-ethanol
  chemistry. Coupled enzyme assays, native ADH purification and Zm6 culture products
  remain distinct evidence systems.
source:
  git_revision: 34896f5fd114b1ef38d20e605234911a45adf5f0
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: cfe5bdc96b3fc3a2936bf993120a970200e7df674d2c8740ba52c6b09476bda2
    role: context
  - path: app/dashboard/priority.json
    sha256: 9fcdb6f2c5091008a10c730faa5ec5a0026b076f3038407612e94e88de478d53
    role: context
  - path: app/discussions/data.js
    sha256: 2ca24ca011a70a8dca238d02fca65f84fb27bcd2f953fdd9d8726f35a2d07bc0
    role: context
  - path: data/traits/metabolism/ethanol_fermentation.yaml
    sha256: b89f3b7c191ebd2cd31a1304c332ce391659096e6a302b2c589c44f02889e04f
    role: target
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 9cf0339d8854fac011b7c10de38a819cc88f1c4cf63ced68c7c34ffae4d294c2
    role: context
  - path: data/traits/metabolism/lactic_acid_fermentation.yaml
    sha256: 7d4084b958a170fa4b92ce461919a573c354aafe98f42b5911451ce6112960c0
    role: context
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
    role: context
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
  - path: history/records/ethanol_fermentation/2026-12-11T225105Z-codex-f875c9.yaml
    sha256: 7dbcd1418fee074456d13f63ab61e7c93a8ceb8172ad1d355ca354d2073469ef
    role: context
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: cbd2198b8f5487bbfdc340af259598f87e86bacb5447151d7271653f2b301d67
    role: context
  - path: pages/traits/metabolism/ethanol_fermentation.html
    sha256: aed5de4eae695ac44835befdbee6ea584c0cc1ce973f3a3729752cdfd9d995ae
    role: context
  - path: pages/traits/metabolism/lactic_acid_fermentation.html
    sha256: 70f46a9eac11d89753736084f5c4a0f13d0ff79c4ad7b764e5963a50827e6fbc
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 84a32874bb05997c77402d15e6ae440f55c3b541c7414872dda48fa5bf9ab904
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2196f9cb02a80d69bd3e02eaf7f6895f2ae300499283c4b339eed5705058194d
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5b0942e231c1023e915b55c4d3665b62d8f587e4a276cfb97e22b3c6c2db5977
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5f2ec5f300f19a461ed7766367c48c691a466a3586896d07d37c447d9856fb57
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 2c3ae88deb2907dcdf3389e0daea42a45979d49ccbdc9849a4734fae1a806c89
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9391e0806ca13434b2cf078bf7ef220f2a18701fd67d8a63ae0c7cea162ab118
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fa06ba3b1c61f96f4ef75ff0eaae241d35365666878f6aebd01d2da378a29aae
    role: context
  - path: research/ethanol-causal-research-2026-12-11.md
    sha256: 4fb423e099ce399edddffd9e9dbc846c6351e9f360c3a130eba2560a8e8f6fb7
    role: context
  - path: research/ethanol-causal-sources-2026-12-11.json
    sha256: 479cd04f5fdb1600358d3677225299ced3fa1182fe0790565a7ec64bdaaecd5d
    role: context
  - path: research/traits/metabolism/ethanol_fermentation-deep-research-falcon.md
    sha256: ee04376596c507f44a6440519100f9ab9b5c4dd5a0165766fee230847e40f8be
    role: context
  - path: research/traits/metabolism/ethanol_fermentation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: aa9dbb10392003ad5e02e2e462816e6c58ee85248de650349d61c114a6cf5970
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-deep-research-falcon.md
    sha256: 6d81b4c007d634a2e920a3e4de6ce87c3ae18dbb528f935377695fecc24a46c9
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: ab87b8d6c4d8c94bf423a88c293e41be0aa140cfcbb47d2e29dec966425f7b59
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000028
  path: data/traits/metabolism/ethanol_fermentation.yaml
  label: ethanol fermentation
  kind: maintained
  ownership_note: Read-only assessment; later changes require guarded writer and both
    history layers.
scope:
  description: One graph with 12 nodes, 13 edges, one refreshed protein example, three
    new primary record-evidence entries, one qualified canonical note, one OPEN discussion,
    both histories and affected products.
  selection: Existing bacterial Pdc-dependent ethanol-fermentation record; three primary
    studies, nine OLS identities and one current UniProt response. No paid research
    or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000028
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, canonical taxon identifiers/references, REVIEWED
      status and earlier history
    reason: Preserved; inherited overview citations and the earlier species-level
      example were not newly assessed in full.
  - target: Exact native ADH accessions, isoform flux shares, physical channeling
      and other microbial ethanologens
    reason: Explicit limits; the selected mechanism does not reconstruct every lineage
      or complete glycolytic energy coupling.
  - target: Frohwitter/Rutkis figure pixels, supplements, raw measurements and full
      construct sequences
    reason: Unassessed; all six Neale PDF pages were visually inspected, while other
      source scopes are stated in the manifest.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just audit-uniprot --merge-existing --accession P06672
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000028
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000028
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - traitmech:000028
  command: uv run --offline python .temp/causal-20261210/inspect_ethanol_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the record; other
    changed pages differ only by corpus timestamp.
  target_ids:
  - traitmech:000028
  command: uv run --offline python .temp/causal-20261210/verify_ethanol_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 17 selected excerpt occurrences match native primary text case-sensitively
    after Unicode and whitespace normalization; each source contributes at most 25
    quoted words. One unchanged inherited missing snippet matches the existing baseline,
    with no new findings or baseline edits.
  target_ids:
  - traitmech:000028
  command: uv run --offline --with pymupdf==1.26.7 python .temp/causal-20261210/check_ethanol_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: The same candidate verification checks nine active OLS identities and current
    P06672 taxon, sequence/version, locus and native protein cross-reference, separately
    from the primary experimental interpretation.
  target_ids:
  - traitmech:000028
  command: uv run --offline --with pymupdf==1.26.7 python .temp/causal-20261210/check_ethanol_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The maintained current-accession audit passed with zero findings.
  target_ids:
  - traitmech:000028
  command: uv run --offline python .temp/causal-20261210/run_ethanol_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1186/s12934-024-02419-9
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11110354/fullTextXML
  accessed_at: '2026-12-11T22:07:53.865229Z'
  support: supports
  summary: All main scientific prose, Methods, Results, Discussion, Tables 1-2 and
    figure captions 1-5 were read from the native XML extract. Mathematical LaTeX
    wrappers were stripped only for a read-only display while preserving the formulas.
    Figure pixels, supplementary material, linked sequence repository, raw data and
    cited older primary papers remain unassessed.
  snapshot_sha256: 9cc00ab12383abc3f0352ee183d61d53fcde5d5084442d57b03beb662a92907a
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1986.tb09366.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1986.tb09366.x
  accessed_at: '2026-12-11T22:16:29.096413Z'
  support: supports
  summary: All six PDF pages were extracted and visually inspected, including Methods,
    Results, Discussion, Tables 1-2 and Figures 1-3. PDF reading confirmed table alignment
    and plus signs obscured by extraction. Raw experimental data, cited earlier papers
    and full sequences remain unassessed.
  snapshot_sha256: d44396ec852728e20ea8aadfb8cdf9fd8fc58ddede9438707ff0c62fc0d410f9
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1186/s13104-021-05625-5
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8161578/fullTextXML
  accessed_at: '2026-12-11T22:41:59.674078Z'
  support: supports
  summary: All native main text, Methods, Results/Discussion, Table1 and captions
    for Figures1-2 were read. Figure pixels, supplementary sequence/PCR data, model
    files and raw measurements remain unassessed. The final table nicotinamide-row
    label is retained as printed and is not silently reinterpreted as a different
    cofactor ratio.
  snapshot_sha256: c54640c9a8e9a1d2faef7b01b1178652a1b5d301920078d32ead9e163f217ef4
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P06672-json
  locator: https://rest.uniprot.org/uniprotkb/P06672.json
  accessed_at: '2026-12-11T22:23:46.364016Z'
  support: context_only
  summary: Reviewed 568-residue Pdc entry175/sequence1 for ZM4 taxon264203. Gene ZMO1360
    and native AAV89984.1 cross-reference agree with Frohwitter2024. References also
    include ZM6 work; historical stock/construct sequence equality is not established.
    The generic Rhea 2-oxocarboxylate reaction includes hydron, but pyruvate specificity
    comes from the primary experiments. Cofactor binding and broad TPP-family annotations
    are not complete activity or phenotype proofs.
  snapshot_sha256: 831720759a0747c1bd7c0caaa420d219430dbb9fc707d311aac38b7c289f307d
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0004737-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004737
  accessed_at: '2026-12-11T22:23:46.366582Z'
  support: context_only
  summary: Active pyruvate decarboxylase activity molecular-function term, whose current
    definition covers a general 2-oxo acid reaction. It is not a protein-family identity
    and does not prove exclusive pyruvate selectivity. Primary Zymomonas experiments
    identify the pyruvate/acetaldehyde branch; native reference chemistry supplies
    the formal reaction boundary.
  snapshot_sha256: 8f2d0287729577b87059c37a10e036c185e03db3fc210ae628bd79d587a762d0
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0004022-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004022
  accessed_at: '2026-12-11T22:31:50.116482Z'
  support: context_only
  summary: Active molecular-function term for broad NAD-dependent alcohol/aldehyde-or-ketone
    redox activity. Graph edges select the ethanol-producing direction established
    by the purified native Zymomonas assays, not every substrate in the ontology class.
    This is not a protein-family identifier; formal proton/cofactor bookkeeping does
    not establish cellular proton flux or NAD pool control.
  snapshot_sha256: bf99fe72d9202a13b8bc3393e9c789c5a17572e741807c4c0119b8979b54c312
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI15343-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15343
  accessed_at: '2026-12-11T22:31:50.118052Z'
  support: context_only
  summary: Active neutral acetaldehyde/ethanal identity, C2H4O, charge zero, verified
    by formula and structure descriptors. Identity supports the selected intermediate
    and formal balance; it is not evidence for concentration, compartment, physical
    channeling or a measured turnover rate.
  snapshot_sha256: a4d1928a47994b42ed2cc2a8a613c3e3a54e123acc022c0f833df210e59bb7c3
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-11T22:22:48.432355Z'
  support: context_only
  summary: Active native NADH(2-) identity and reference charge/formula rechecked
    for the ethanol reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI57540-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540
  accessed_at: '2026-12-11T22:22:48.432355Z'
  support: context_only
  summary: Active native NAD(1-) identity and reference charge/formula rechecked for
    the ethanol reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: 5a66b395c6a736017de3014d8bee86815110d2aa044d4e4d9df0a2683a3cf9c0
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361
  accessed_at: '2026-12-11T22:22:48.432355Z'
  support: context_only
  summary: Active native pyruvate identity and reference charge/formula rechecked
    for the ethanol reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI16236-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16236
  accessed_at: '2026-12-11T22:22:48.432355Z'
  support: context_only
  summary: Active native ethanol identity and reference charge/formula rechecked for
    the ethanol reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: 317a03ddbe5ccaa93aae3ceb23b35196df98d653da0e761aa290bd67ba7fe334
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T22:22:48.432355Z'
  support: context_only
  summary: Active native carbon dioxide identity and reference charge/formula rechecked
    for the ethanol reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-11T22:22:48.432355Z'
  support: context_only
  summary: Active native hydron identity and reference charge/formula rechecked for
    the ethanol reactions. Reference species support an assigned balanced reaction;
    exact assay protonation, intracellular pool size and proton flux are not measured.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
assessments:
- assessment_id: pdc-reaction
  area: graph
  topic: 'Edges 0-5: Pdc activity and the pyruvate branch'
  outcome: supported
  summary: The ZM4 promoter replacement and extract assay support Pdc participation.
    Added yeast ADH couples acetaldehyde production to NADH absorbance; this does
    not make NADH a Pdc substrate. Native reaction identity supplies formal hydron
    bookkeeping, and separate Zm6 culture gas measurements complement the CO2 output
    without claiming isolated-enzyme gas quantification.
  target_ids:
  - traitmech:000028
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-5
- assessment_id: adh-reaction
  area: graph
  topic: 'Edges 6-12: native ADH and NAD-dependent ethanol formation'
  outcome: supported
  summary: Purified native Zymomonas ZADH-1 and ZADH-2 preparations support acetaldehyde
    reduction with NADH and the opposite NAD-dependent oxidation direction. Oxidative
    extract activity is not an isoform-specific forward-flux measurement. Native activity
    chemistry supplies formal carrier/proton balance; no ATP-generating reaction is
    assigned.
  target_ids:
  - traitmech:000028
  evidence_ids:
  - source-2
  - source-3
  - source-6
- assessment_id: culture-boundaries
  area: graph
  topic: Zm6 gas and product evidence
  outcome: supported
  summary: Three aerobic batches per strain compare Zm6 with a partial pdc insertion
    mutant. Outlet mass spectrometry and liquid-product assays support recovered ethanol/acetaldehyde-to-CO2
    balance. This is neither complete glucose-carbon recovery nor the ZM4/P06672 stock.
    Forward ADH capacity, respiratory flux and ATP model terms remain distinct from
    direct measurements.
  target_ids:
  - traitmech:000028
  evidence_ids:
  - source-3
- assessment_id: reference-and-canonical
  area: graph
  topic: P06672 and the qualified ZM4 example
  outcome: supported
  summary: Current reviewed P06672 entry175/sequence1, taxon264203 and proteomeUP000001173
    agree with ZMO1360/AAV89984.1 in Frohwitter2024. Native aliases and references
    do not establish exact historical stock or tagged/engineered construct equality.
    Residual Pdc and ethanol under promoter reduction preclude interpreting the experiment
    as a complete deletion.
  target_ids:
  - traitmech:000028
  evidence_ids:
  - source-1
  - source-4
- assessment_id: grounding
  area: grounding
  topic: Protein, activity and chemical identities
  outcome: supported
  summary: The GO terms denote molecular functions, and their broader reversible/substrate-class
    scope is constrained by the selected experiments. Both proteins remain reviewed
    label-only. Seven checked chemical identities provide the formal reaction participants,
    without treating assay pH or carrier charge as direct intracellular-pool measurements.
  target_ids:
  - traitmech:000028
  evidence_ids:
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
- assessment_id: bounded-completeness
  area: graph
  topic: Explicit limitations on mechanistic scope
  outcome: supported
  summary: The graph provides the defined bacterial Pdc/ADH branch without universal
    oxygen, complete pdc knockout, invariant yields, ATP generation or physical channeling.
    Exact native ADH identities, isoform flux shares and complete energy coupling
    remain OPEN. Rates, yields and inferred capacities are distinguished in edge evidence.
  target_ids:
  - traitmech:000028
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: provenance-and-products
  area: provenance
  topic: Originals, library status and maintained checks
  outcome: supported
  summary: Thirteen selected originals and their library metadata/receipt hashes are
    verified, including six same-session reuses. Neale1987 access failures remain
    excluded as science. Remote-get errors do not prove absence and Drive publication
    remains pending. Repeated-excerpt canary failures were preserved and corrected
    before guarded curation; both histories, regeneration and exact-source QC cover
    the completed change.
  target_ids:
  - traitmech:000028
  evidence_ids:
  - source-1
  - source-2
  - source-3
findings: []
actions: []
links:
- research/ethanol-causal-research-2026-12-11.md
- research/ethanol-causal-sources-2026-12-11.json
- history/records/ethanol_fermentation/2026-12-11T225105Z-codex-f875c9.yaml
limitations:
- The Pdc assay is coupled through added yeast ADH; native ADH reactions are supported
  by a separate purification study. Culture gas/product measurements belong to Zm6,
  while the refreshed reference accession belongs to ZM4.
- Promoter replacement and partial insertion mutants retain Pdc activity. Rate changes,
  product yields, extract activity and estimated physiological capacities are distinct
  quantities.
- Formal proton/NAD chemistry is not a direct intracellular pool measurement, membrane-transport
  assertion or ATP-generating step. Physical channeling, fixed ADH isoform flux fractions
  and universal oxygen requirements are not asserted.
- All selected sources are locally registered with verified objects, metadata hashes
  and pending receipts. Remote publication is pending; remote availability remains
  unverified after generic get failures.
- Seventeen selected excerpt occurrences match native source text. The inherited missing-snippet
  warning is retained through the unchanged baseline. Private repeated-excerpt failures
  and revised canaries are preserved.
- Inspection scopes distinguish main text/tables/captions from unassessed figure pixels,
  supplements, raw data, cited older studies and full constructs. All six Neale1986
  PDF pages were also visually inspected.
- Definition, hierarchy, canonical taxon identifiers/references, graph ID, REVIEWED
  status and earlier history are preserved. Only the ZM4 canonical note is qualified.
  Author self-review does not confer independent scientific sign-off.
tags:
- microbiology
- fermentation
- ethanol
- primary-evidence
```
