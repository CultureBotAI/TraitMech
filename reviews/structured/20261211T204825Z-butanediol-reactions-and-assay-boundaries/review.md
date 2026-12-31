# Butanediol fermentation: reaction activities and assay boundaries

- Review: 20261211T204825Z-butanediol-reactions-and-assay-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T19:52:00Z
- Finished UTC: 2026-12-11T20:48:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Upstream catabolic assignments and terminal acetoin-reduction evidence retain distinct strains, assay tiers and stereochemical boundaries; the generic product identity is corrected.

## Scope And Provenance

One graph with16 nodes,17 edges,one refreshed reference protein,four bounded primary record-evidence entries,one new OPEN gap,both history layers and affected products.

Selection: Existing microbiology fermentation record selected after AOM. Four primary studies and native identities support a representative composite. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0bec3ff25e78a290eb4ce4516f2d42ab021e2bae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000181 | data/traits/metabolism/butanediol_fermentation.yaml | maintained | 2,3-butanediol fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000181 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000181 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000181 | Every declared public input matches its exact committed blob. |
| derived-products | passed | True | traitmech:000181 | Rendered graph scientific fields and search entry equal the record; other changed pages contain timestamp changes only. |
| source-canary | passed | True | traitmech:000181 | All22 excerpt occurrences match acquired primary text case-sensitively after Unicode and whitespace normalization. The first failed private canary and a wording preview are preserved; corrected excerpts pass all focused checks. Per-source totals remain below25 words. |
| native-identities | passed | True | traitmech:000181 | Nine native identity responses support active chemistry, InterPro family and current reviewed Q48436 metadata. CHEBI16982 is specifically R,R and cannot ground the generic product. Direct ENA equality remains unclaimed after timed-out retrievals. |
| focused-uniprot | passed | True | traitmech:000181 | Maintained live current-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### Edges0-2: BudB-associated acetolactate formation

graph: supported. Targets: traitmech:000181.

Differential complementation of E.coli MI262 and substrate-dependent VP phenotypes support the catabolic BudB assignment from K.terrigena. Pyruvate and acetolactate placement is explicit functional inference with native chemical identities, not a purified-enzyme stoichiometric flux measurement.

### Edges3-5: BudA-associated acetoin formation

graph: supported. Targets: traitmech:000181.

Added-substrate extract assays and a reported chromatographic product check support acetolactate-to-acetoin conversion. Initial plate color is not treated as chemically specific proof; raw GC data were not shown. Neither purified BudA nor an exact acetoin enantiomer is asserted.

### Edges6-8: BudC,DhaD and BdhA evidence tiers

graph: supported. Targets: traitmech:000181.

Purified recombinant CGMCC1.6366 BudC and DhaD support different substrate-dependent product patterns. The B.subtilis BdhA assignment instead uses insertion-mutant and extract evidence without purified enzyme or rescue. These source-specific activities do not imply interchangeable enzymes, exact stock identity or universal necessity.

### Edges9-12: acetoin,NADH,butanediol and NAD

graph: supported. Targets: traitmech:000181.

Wardwell substrate-omission controls and NADH monitoring support reductase activity, while Chen chiral-product assays distinguish terminal products. Chemical reference forms do not establish exact assay protonation or a cellular redox balance. Wardwell GC coelution cannot establish stereochemistry; its conflicting acetoin values are not used quantitatively.

### Edges13-16: bounded pathway placement

graph: supported. Targets: traitmech:000181.

Cloning/organization, culture measurements and genetic perturbations support a representative pyruvate-diversion pathway. Chen cultures receive air; Nicholson cultures use limited aeration. Residual mutant products and conditional heterologous conversion limit sufficiency and necessity. A metabolite pool,VP test or family hit alone does not confer the whole phenotype.

### Generic product versus the R,R stereoisomer

grounding: supported. Targets: traitmech:000181.

Native CHEBI16982 denotes R,R-butane-2,3-diol,whereas CHEBI62064 denotes the unspecified product class. The corrected generic identity accommodates measured enzyme-specific stereochemistry. Other active chemical terms identify reference forms without assigning measured intracellular speciation.

### Current reviewed Q48436 and source-defined protein labels

grounding: supported. Targets: traitmech:000181.

Q48436 entry140/sequence2 is a256-residue reviewed reference with native CG21 citation and AF098800/AAC78679.1 cross-reference. IAM1063 has a separate conflict annotation. Direct ENA retrieval timed out,so exact deposited-sequence equality is not claimed. The CGMCC1.6366 preparation remains distinct. Four other proteins retain reviewed source-defined labels rather than invented accessions.

### Primary article scope and unresolved discrepancies

provenance: supported. Targets: traitmech:000181.

Native Blomqvist scans were preserved and scientific prose checked visually; raw alignments were not reconstructed. Wardwell and Chen selected PDF pages support methods,tables and figures. Chen Results conflicts with Figure6A on diacetyl-derived acetoin,and its dual-axis acetoin panels conflict with captions; the affected branch and exact titres remain uncurated. Nicholson pixels and raw data were not assessed.

### Registered originals,guarded history and exact-source validation

provenance: supported. Targets: traitmech:000181.

Fourteen unchanged source objects match immutable library records and current receipts. Twenty-two short excerpts pass source checking after preserved private corrections. Guarded writer,per-record event,append-only history,regeneration and exact-source QC pass. Publication remains pending and the scientific review is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/sj.jim.7000179; https://link.springer.com/content/pdf/10.1038/sj.jim.7000179.pdf | supports | Complete eight-page primary PDF text assessed; pages2-7 visually assessed including plasmids, sequence figure, gel, Tables1-2 and assay conditions. CG21 ard expression gives acetoin-dependent NADH consumption in crude extracts and conditional culture product formation. GC cannot separate butanediol stereoisomers. Expressing ard alone in C.acetobutylicum does not establish sugar-to-butanediol conversion; added racemic acetoin enables a small product pool. Residual-acetoin values differ between text and Table2, and the stated conversion percentage is not adopted. No purified CG21 enzyme, stereospecific culture product, substrate-availability mechanism or native CGMCC1.6366 equivalence is asserted. |
| source-2 | doi:10.1007/s00253-014-5526-9; https://link.springer.com/content/pdf/10.1007/s00253-014-5526-9.pdf | supports | Complete scientific main text assessed through native publisher HTML and PDF; PDF pages2-4,6-10 visually assessed including Figures1-6 and Tables1-3. CGMCC1.6366 budC/dhaD deletions and recombinant purified proteins support distinct, substrate-dependent contributions; cultures receive4L/min air and are not strictly anoxic. No genetic rescue, raw chromatograms or replicate-level data assessed. Results assigns R-acetoin to BudC diacetyl reduction, whereas Figure6A/Abstract/Discussion assign S-acetoin; that branch is not adopted as resolved. Figure2H and4H acetoin-axis labels conflict with marker captions; no exact isomer titres are curated from those panels. Residual products preclude universal enzyme necessity. Rate constants, cellular stoichiometry and ATP yield are not established. |
| source-3 | doi:10.1128/jb.175.5.1392-1404.1993; https://pmc.ncbi.nlm.nih.gov/articles/PMC193226/ | context_only | Native PMC landing HTML has abstract and main-paper scan links, not searchable main text. The thirteen unchanged page PNGs are separately registered as a task-created archive. Scientific prose read through OCR and checked visually on printed pages1392,1393,1396,1397,1399,1401,1402; sequence alignments were not independently reconstructed. BudB inference uses differential auxotrophic complementation and VP phenotypes; BudA uses added-substrate extract assays and a reported GC product check whose raw data are not shown; BudC uses NADH consumption in extracts. No purified enzymes or new FNR-binding mechanism demonstrated. Historical taxon/strain names retained as reported. |
| source-4 | doi:10.1128/AEM.00881-08; https://pmc.ncbi.nlm.nih.gov/articles/PMC2583490/ | supports | Complete native PMC main text, Methods, Results/Discussion, Tables1-3 and Figures1-4 captions assessed; figure pixels, raw chromatograms and supplementary data unassessed. B.subtilis WN1038/WN1075 insertion mutant and yycR control support BdhA involvement using cell-lysate AR/BDH assays and culture HPLC under limited aeration. No purified BdhA or genetic rescue. Mutant culture has low but detectable butanediol at96h, so sole-enzyme necessity is not asserted. Assays do not resolve exact butanediol stereochemistry. No universal growth or energy-yield claim. |
| source-5 | source:uniprot:Q48436-json; https://rest.uniprot.org/uniprotkb/Q48436.json | context_only | Active reviewed256-residue BudC reference at entry140,sequence2,taxon573. Native records cite Wardwell2001 CG21 nucleotide sequence AF098800/AAC78679.1 and separately annotate the IAM1063 sequence conflict at52-54. Direct ENA retrieval timed out including bounded retries; exact equality to the deposited CG21 translation is not asserted. This accession does not identify the CGMCC1.6366 purified proteins or confer fermentation. No structural equivalence is claimed. |
| source-6 | source:interpro:IPR014007-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014007/ | context_only | Native InterPro acetoin-reductase family identity, type family, cross-referenced by current Q48436. Family membership and GO cross-references are not direct experimental proof, universal stereospecificity or an organismal phenotype. |
| source-7 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361 | context_only | Active pyruvate reference anion,charge-1. Chemical identity does not establish enzyme activity or metabolic flux. |
| source-8 | source:ols:CHEBI57774-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57774 | context_only | Active generic2-acetyllactate reference anion,charge-1,without specified stereochemistry. Native extract chemistry is not assigned an exact enantiomer or protonation fraction. |
| source-9 | source:ols:CHEBI15688-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15688 | context_only | Active generic acetoin identity,neutral C4H8O2. R,S and racemic source preparations remain distinct in assay interpretation. |
| source-10 | source:ols:CHEBI16982-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16982 | context_only | Active R,R-butane-2,3-diol identity,neutral C4H10O2,with stereochemical InChI. It is rejected as the grounding of the old generic product node. |
| source-11 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active NADH2-minus reference form. It identifies the reducing cofactor without establishing cellular cofactor balance or exact assay protonation. |
| source-12 | source:ols:CHEBI57540-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540 | context_only | Active NAD1-minus reference form. It identifies the oxidized cofactor without establishing measured cellular NAD accumulation or ATP yield. |
| source-13 | source:ols:CHEBI62064-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:62064 | context_only | Active generic butane-2,3-diol identity,neutral C4H10O2,with unspecified stereochemical InChI. It replaces the former R,R-specific identifier at the generic product node. |
| source-14 | source:traitmech:butanediol-blomqvist1993-main-scans-20261211; https://pmc.ncbi.nlm.nih.gov/articles/PMC193226/ | supports | Task-created ZIP preserves13 unchanged native PMC page PNGs,original landing HTML and acquisition metadata. This is the main paper, not a publisher supplement. Scientific prose and methods assessed through OCR with visual checks on printed pages1392,1393,1396,1397,1399,1401,1402; raw sequences/alignments not independently reconstructed. OCR errors do not override the original scans. Extract activity, differential complementation and transcript evidence are separate from purified-enzyme proof; the FNR mechanism remains a hypothesis. |

## Limits And Additional Notes

- This is a representative composite, not a reconstituted complete pathway from a single strain. Cloned-gene complementation, extract activity, purified terminal enzymes and culture assays have different evidential roles.
- BudB substrate/output assignments are bounded functional inference. BudA product GC is reported with raw data not shown; native purified upstream enzymes were not independently assessed.
- Wardwell2001 GC coelutes stereoisomers. Expression alone did not establish the complete phenotype in C.acetobutylicum. Text/table residual-acetoin conflicts and the claimed conversion percentage are not adopted.
- Chen2014 cultures receive air. Its diacetyl-to-acetoin stereochemistry conflicts between Results and Figure6A/Abstract/Discussion, and Figures2H/4H acetoin-axis labels conflict with marker captions. No exact titres or universal sole-enzyme necessity are asserted.
- Nicholson2008 provides insertion-mutant and extract evidence without purified enzyme or genetic rescue. Low late mutant butanediol remains; exact stereochemistry was not resolved.
- Q48436 is a cited reviewed reference with current native metadata. Direct AF098800 retrieval failed, so exact sequence equality and equivalence to the CGMCC1.6366 preparations remain unclaimed. Four other protein nodes keep reviewed labels without exact examples.
- Fourteen unchanged source objects are registered and checked against immutable records and receipts. Publication remains pending; successful Drive sharing is not claimed. Originals remain outside tracked research prose.
- The first private canary flagged15 underspecified excerpts. Its outputs and candidate were preserved; phrases were expanded, one PDF-boundary wording mismatch was corrected, and the new canary passed. Twenty-two short occurrences match acquired text; per-source quoted totals are Wardwell11,Chen9,Blomqvist19,Nicholson9 words.
- Definition,hierarchy,canonical example,PROPOSED status and inherited historical discussions are retained without a new complete review of their citations. Stereochemical conflicts,residual routes,exact upstream accessions,energy coupling and other lineages remain OPEN. Scientific review is author self-review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T204825Z-butanediol-reactions-and-assay-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Butanediol fermentation: reaction activities and assay boundaries'
started_at: '2026-12-11T19:52:00Z'
finished_at: '2026-12-11T20:48:25Z'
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
summary: Upstream catabolic assignments and terminal acetoin-reduction evidence retain
  distinct strains, assay tiers and stereochemical boundaries; the generic product
  identity is corrected.
source:
  git_revision: 0bec3ff25e78a290eb4ce4516f2d42ab021e2bae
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
    sha256: 473d0c226059e304b2aff261b1ce16aa637aa24619b30d655082b7f1cb3c9d30
    role: context
  - path: app/dashboard/priority.json
    sha256: ca8828d650fc7a7e0ddc03df5d713241f52570aa4b63f11672f9b70b3030e497
    role: context
  - path: app/discussions/data.js
    sha256: 120a4b18c4fe9dd4b82d5909292a84a746c0b473d4bfc57623cdcef3a3a005d1
    role: context
  - path: data/traits/metabolism/butanediol_fermentation.yaml
    sha256: 07df0f35a3a5b2a2ef4ace1af32021b695844792ddc1af1da395482c75828be9
    role: target
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 9cf0339d8854fac011b7c10de38a819cc88f1c4cf63ced68c7c34ffae4d294c2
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
  - path: history/records/butanediol_fermentation/2026-12-11T202640Z-codex-4d9834.yaml
    sha256: 41d68d3ef60233912f2cf7952028ee700aff4a94050bfa1268f5dc7a3f724312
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
    sha256: 2591e232ebd059ef3659ba1453e97509074a13a7b0e8fe5c694a8ed6036d6e12
    role: context
  - path: pages/traits/metabolism/butanediol_fermentation.html
    sha256: 455899d56ce84e64afbfe497bc16604b6ed9207f24a37f81c119bb0167ae0c23
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 5d526d5e99a69af5da5ae44d0e10cc23d06e9ba44068feeb0b36bfdacb0b72ca
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 5b0e104698aec2b62bc8fc09ae5272e271cc67bfd3d0b415e70e58898e21c20a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 89fd2e216858ec6ee99f87d799ad45581e0215e74bb1848f4fc35e21708e8b4b
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ac363bf632de60e35aa1caea4cd899dd2ba4f33d405c3d77b7b8f7e64a506f02
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 3401974535b948697d5b708abaa14b059d7fa0d744002b4fc7855768207c4d6b
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9391e0806ca13434b2cf078bf7ef220f2a18701fd67d8a63ae0c7cea162ab118
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 82a33a4f445262439e71e577ee1a55f9d7e95113a703c432ce7f35892aa3df43
    role: context
  - path: research/butanediol-causal-research-2026-12-11.md
    sha256: 9a102e3c04e86ea9c8baabb09fdc9439e103bac68dc672726245e1a7ce92d26b
    role: context
  - path: research/butanediol-causal-sources-2026-12-11.json
    sha256: 87b4fcdcada5a2e8ab7aa1ea04babcdf38637e75d1df996dd40e74acc8cfb574
    role: context
  - path: research/traits/metabolism/ethanol_fermentation-deep-research-falcon.md
    sha256: ee04376596c507f44a6440519100f9ab9b5c4dd5a0165766fee230847e40f8be
    role: context
  - path: research/traits/metabolism/mixed_acid_fermentation-deep-research-falcon.md
    sha256: aa8588c47da23560164c8c372f5c5b1962f10156d9d6a1554da8986a76a4f66d
    role: context
  - path: research/traits/metabolism/respiration-deep-research-falcon.md
    sha256: d7e48eecdfc2ed624424f1218c566f1c74921789aa13cf540372678d7ddcf57f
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
- target_id: traitmech:000181
  path: data/traits/metabolism/butanediol_fermentation.yaml
  label: 2,3-butanediol fermentation
  kind: maintained
  ownership_note: Maintained TraitRecord; use guarded writer and both history layers
    for changes.
scope:
  description: One graph with16 nodes,17 edges,one refreshed reference protein,four
    bounded primary record-evidence entries,one new OPEN gap,both history layers and
    affected products.
  selection: Existing microbiology fermentation record selected after AOM. Four primary
    studies and native identities support a representative composite. No paid research
    or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000181
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition,hierarchy,canonical example,PROPOSED status and inherited historical
      discussions
    reason: Preserved; inherited overview/protocol citations were not newly assessed
      in full.
  - target: Unresolved diacetyl stereochemistry,exact upstream accessions,energy coupling
      and other lineages
    reason: Explicit OPEN gap; no universal pathway or sole-enzyme necessity claim.
  - target: Native AF098800 sequence,raw chromatograms,sequence alignments and Nicholson
      figure pixels
    reason: ENA retrieval timed out. These materials were not independently assessed;
      exact stock equality remains unclaimed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just audit-uniprot --merge-existing --accession Q48436
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000181
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000181
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its exact committed blob.
  target_ids:
  - traitmech:000181
  command: uv run --offline python .temp/causal-20261210/inspect_butanediol_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph scientific fields and search entry equal the record; other
    changed pages contain timestamp changes only.
  target_ids:
  - traitmech:000181
  command: uv run --offline python .temp/causal-20261210/verify_butanediol_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All22 excerpt occurrences match acquired primary text case-sensitively
    after Unicode and whitespace normalization. The first failed private canary and
    a wording preview are preserved; corrected excerpts pass all focused checks. Per-source
    totals remain below25 words.
  target_ids:
  - traitmech:000181
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_butanediol_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Nine native identity responses support active chemistry, InterPro family
    and current reviewed Q48436 metadata. CHEBI16982 is specifically R,R and cannot
    ground the generic product. Direct ENA equality remains unclaimed after timed-out
    retrievals.
  target_ids:
  - traitmech:000181
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_butanediol_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Maintained live current-accession audit passed with zero findings.
  target_ids:
  - traitmech:000181
  command: uv run --offline python .temp/causal-20261210/run_butanediol_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/sj.jim.7000179
  locator: https://link.springer.com/content/pdf/10.1038/sj.jim.7000179.pdf
  accessed_at: '2026-12-11T20:11:55.298002Z'
  support: supports
  summary: Complete eight-page primary PDF text assessed; pages2-7 visually assessed
    including plasmids, sequence figure, gel, Tables1-2 and assay conditions. CG21
    ard expression gives acetoin-dependent NADH consumption in crude extracts and
    conditional culture product formation. GC cannot separate butanediol stereoisomers.
    Expressing ard alone in C.acetobutylicum does not establish sugar-to-butanediol
    conversion; added racemic acetoin enables a small product pool. Residual-acetoin
    values differ between text and Table2, and the stated conversion percentage is
    not adopted. No purified CG21 enzyme, stereospecific culture product, substrate-availability
    mechanism or native CGMCC1.6366 equivalence is asserted.
  snapshot_sha256: 1f5d196071dd30e5ab2c547091bd3623a6683e49cb1915a15eb90a7874969b36
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1007/s00253-014-5526-9
  locator: https://link.springer.com/content/pdf/10.1007/s00253-014-5526-9.pdf
  accessed_at: '2026-12-11T20:11:55.497938Z'
  support: supports
  summary: Complete scientific main text assessed through native publisher HTML and
    PDF; PDF pages2-4,6-10 visually assessed including Figures1-6 and Tables1-3. CGMCC1.6366
    budC/dhaD deletions and recombinant purified proteins support distinct, substrate-dependent
    contributions; cultures receive4L/min air and are not strictly anoxic. No genetic
    rescue, raw chromatograms or replicate-level data assessed. Results assigns R-acetoin
    to BudC diacetyl reduction, whereas Figure6A/Abstract/Discussion assign S-acetoin;
    that branch is not adopted as resolved. Figure2H and4H acetoin-axis labels conflict
    with marker captions; no exact isomer titres are curated from those panels. Residual
    products preclude universal enzyme necessity. Rate constants, cellular stoichiometry
    and ATP yield are not established.
  snapshot_sha256: 4418628bf1a0f4c79a84f53cf61fa9a70bf67f155b8c364575e1f06dc04e9ab9
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/jb.175.5.1392-1404.1993
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC193226/
  accessed_at: '2026-12-11T20:11:55.557283Z'
  support: context_only
  summary: Native PMC landing HTML has abstract and main-paper scan links, not searchable
    main text. The thirteen unchanged page PNGs are separately registered as a task-created
    archive. Scientific prose read through OCR and checked visually on printed pages1392,1393,1396,1397,1399,1401,1402;
    sequence alignments were not independently reconstructed. BudB inference uses
    differential auxotrophic complementation and VP phenotypes; BudA uses added-substrate
    extract assays and a reported GC product check whose raw data are not shown; BudC
    uses NADH consumption in extracts. No purified enzymes or new FNR-binding mechanism
    demonstrated. Historical taxon/strain names retained as reported.
  snapshot_sha256: 70857c6011f666432ef7932b1f9ea2d4deff640e5fb1cfe51c1e77d13bd372df
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/AEM.00881-08
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2583490/
  accessed_at: '2026-12-11T20:11:55.687617Z'
  support: supports
  summary: Complete native PMC main text, Methods, Results/Discussion, Tables1-3 and
    Figures1-4 captions assessed; figure pixels, raw chromatograms and supplementary
    data unassessed. B.subtilis WN1038/WN1075 insertion mutant and yycR control support
    BdhA involvement using cell-lysate AR/BDH assays and culture HPLC under limited
    aeration. No purified BdhA or genetic rescue. Mutant culture has low but detectable
    butanediol at96h, so sole-enzyme necessity is not asserted. Assays do not resolve
    exact butanediol stereochemistry. No universal growth or energy-yield claim.
  snapshot_sha256: 9d523b45df08b7874f9f1159eaf600c41e4101a5914fe882c527f40f77d93917
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q48436-json
  locator: https://rest.uniprot.org/uniprotkb/Q48436.json
  accessed_at: '2026-12-11T20:15:53.401791Z'
  support: context_only
  summary: Active reviewed256-residue BudC reference at entry140,sequence2,taxon573.
    Native records cite Wardwell2001 CG21 nucleotide sequence AF098800/AAC78679.1
    and separately annotate the IAM1063 sequence conflict at52-54. Direct ENA retrieval
    timed out including bounded retries; exact equality to the deposited CG21 translation
    is not asserted. This accession does not identify the CGMCC1.6366 purified proteins
    or confer fermentation. No structural equivalence is claimed.
  snapshot_sha256: 888e16de7ae2040badade4ad880841d5cee68a56e37b6e9439dce48879ae8741
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR014007-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014007/
  accessed_at: '2026-12-11T20:15:53.403455Z'
  support: context_only
  summary: Native InterPro acetoin-reductase family identity, type family, cross-referenced
    by current Q48436. Family membership and GO cross-references are not direct experimental
    proof, universal stereospecificity or an organismal phenotype.
  snapshot_sha256: beede7d29ca14b9965ec8021c073da6a2e0a0f9315d594affa1ad8ded8a1ca3c
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361
  accessed_at: '2026-12-11T20:15:53.404334Z'
  support: context_only
  summary: Active pyruvate reference anion,charge-1. Chemical identity does not establish
    enzyme activity or metabolic flux.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI57774-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57774
  accessed_at: '2026-12-11T20:15:53.405195Z'
  support: context_only
  summary: Active generic2-acetyllactate reference anion,charge-1,without specified
    stereochemistry. Native extract chemistry is not assigned an exact enantiomer
    or protonation fraction.
  snapshot_sha256: 168dc043e8117b3aa5e44c9ff1399a1dda338ea3e8342fbaa3e284bc740b2ed3
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI15688-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15688
  accessed_at: '2026-12-11T20:15:53.406142Z'
  support: context_only
  summary: Active generic acetoin identity,neutral C4H8O2. R,S and racemic source
    preparations remain distinct in assay interpretation.
  snapshot_sha256: d29279bf22c90e6acee879498aa8b5e6e2ac6cca1d2df0ebe354abcabd640c2e
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI16982-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16982
  accessed_at: '2026-12-11T20:15:53.407019Z'
  support: context_only
  summary: Active R,R-butane-2,3-diol identity,neutral C4H10O2,with stereochemical
    InChI. It is rejected as the grounding of the old generic product node.
  snapshot_sha256: dd4e7e8ec447747a14aba52965db87263d27660f5e35a18d91d44220688eb78a
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-11T20:15:53.408047Z'
  support: context_only
  summary: Active NADH2-minus reference form. It identifies the reducing cofactor
    without establishing cellular cofactor balance or exact assay protonation.
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI57540-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540
  accessed_at: '2026-12-11T20:15:53.408861Z'
  support: context_only
  summary: Active NAD1-minus reference form. It identifies the oxidized cofactor without
    establishing measured cellular NAD accumulation or ATP yield.
  snapshot_sha256: 5a66b395c6a736017de3014d8bee86815110d2aa044d4e4d9df0a2683a3cf9c0
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI62064-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:62064
  accessed_at: '2026-12-11T20:15:53.409767Z'
  support: context_only
  summary: Active generic butane-2,3-diol identity,neutral C4H10O2,with unspecified
    stereochemical InChI. It replaces the former R,R-specific identifier at the generic
    product node.
  snapshot_sha256: 96a3e2c46d664ed7c805c9527f8694037aeec42092c7464655d3e6dcbaef316a
- evidence_id: source-14
  kind: primary_source
  reference: source:traitmech:butanediol-blomqvist1993-main-scans-20261211
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC193226/
  accessed_at: '2026-12-11T20:15:53.441563Z'
  support: supports
  summary: Task-created ZIP preserves13 unchanged native PMC page PNGs,original landing
    HTML and acquisition metadata. This is the main paper, not a publisher supplement.
    Scientific prose and methods assessed through OCR with visual checks on printed
    pages1392,1393,1396,1397,1399,1401,1402; raw sequences/alignments not independently
    reconstructed. OCR errors do not override the original scans. Extract activity,
    differential complementation and transcript evidence are separate from purified-enzyme
    proof; the FNR mechanism remains a hypothesis.
  snapshot_sha256: d5c665c8e8c880eb8c91e2305b2ccf18ed6c1ae79a881ffdcb2c66fc38463873
assessments:
- assessment_id: upstream-catabolic-assignment
  area: graph
  topic: 'Edges0-2: BudB-associated acetolactate formation'
  outcome: supported
  summary: Differential complementation of E.coli MI262 and substrate-dependent VP
    phenotypes support the catabolic BudB assignment from K.terrigena. Pyruvate and
    acetolactate placement is explicit functional inference with native chemical identities,
    not a purified-enzyme stoichiometric flux measurement.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-14
- assessment_id: acetolactate-decarboxylation
  area: graph
  topic: 'Edges3-5: BudA-associated acetoin formation'
  outcome: supported
  summary: Added-substrate extract assays and a reported chromatographic product check
    support acetolactate-to-acetoin conversion. Initial plate color is not treated
    as chemically specific proof; raw GC data were not shown. Neither purified BudA
    nor an exact acetoin enantiomer is asserted.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-14
- assessment_id: terminal-protein-activities
  area: graph
  topic: 'Edges6-8: BudC,DhaD and BdhA evidence tiers'
  outcome: supported
  summary: Purified recombinant CGMCC1.6366 BudC and DhaD support different substrate-dependent
    product patterns. The B.subtilis BdhA assignment instead uses insertion-mutant
    and extract evidence without purified enzyme or rescue. These source-specific
    activities do not imply interchangeable enzymes, exact stock identity or universal
    necessity.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-2
  - source-4
- assessment_id: cofactor-and-products
  area: graph
  topic: 'Edges9-12: acetoin,NADH,butanediol and NAD'
  outcome: supported
  summary: Wardwell substrate-omission controls and NADH monitoring support reductase
    activity, while Chen chiral-product assays distinguish terminal products. Chemical
    reference forms do not establish exact assay protonation or a cellular redox balance.
    Wardwell GC coelution cannot establish stereochemistry; its conflicting acetoin
    values are not used quantitatively.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-1
  - source-2
- assessment_id: pathway-and-phenotype
  area: graph
  topic: 'Edges13-16: bounded pathway placement'
  outcome: supported
  summary: Cloning/organization, culture measurements and genetic perturbations support
    a representative pyruvate-diversion pathway. Chen cultures receive air; Nicholson
    cultures use limited aeration. Residual mutant products and conditional heterologous
    conversion limit sufficiency and necessity. A metabolite pool,VP test or family
    hit alone does not confer the whole phenotype.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-14
  - source-2
  - source-4
  - source-1
- assessment_id: chemical-identity-correction
  area: grounding
  topic: Generic product versus the R,R stereoisomer
  outcome: supported
  summary: Native CHEBI16982 denotes R,R-butane-2,3-diol,whereas CHEBI62064 denotes
    the unspecified product class. The corrected generic identity accommodates measured
    enzyme-specific stereochemistry. Other active chemical terms identify reference
    forms without assigning measured intracellular speciation.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
- assessment_id: protein-reference-boundaries
  area: grounding
  topic: Current reviewed Q48436 and source-defined protein labels
  outcome: supported
  summary: Q48436 entry140/sequence2 is a256-residue reviewed reference with native
    CG21 citation and AF098800/AAC78679.1 cross-reference. IAM1063 has a separate
    conflict annotation. Direct ENA retrieval timed out,so exact deposited-sequence
    equality is not claimed. The CGMCC1.6366 preparation remains distinct. Four other
    proteins retain reviewed source-defined labels rather than invented accessions.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-5
  - source-6
  - source-1
  - source-2
- assessment_id: source-conflicts-and-visuals
  area: provenance
  topic: Primary article scope and unresolved discrepancies
  outcome: supported
  summary: Native Blomqvist scans were preserved and scientific prose checked visually;
    raw alignments were not reconstructed. Wardwell and Chen selected PDF pages support
    methods,tables and figures. Chen Results conflicts with Figure6A on diacetyl-derived
    acetoin,and its dual-axis acetoin panels conflict with captions; the affected
    branch and exact titres remain uncurated. Nicholson pixels and raw data were not
    assessed.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-14
  - source-3
  - source-1
  - source-2
  - source-4
- assessment_id: provenance-and-products
  area: provenance
  topic: Registered originals,guarded history and exact-source validation
  outcome: supported
  summary: Fourteen unchanged source objects match immutable library records and current
    receipts. Twenty-two short excerpts pass source checking after preserved private
    corrections. Guarded writer,per-record event,append-only history,regeneration
    and exact-source QC pass. Publication remains pending and the scientific review
    is author self-review.
  target_ids:
  - traitmech:000181
  evidence_ids:
  - source-14
  - source-1
  - source-2
  - source-4
findings: []
actions: []
links:
- research/butanediol-causal-research-2026-12-11.md
- research/butanediol-causal-sources-2026-12-11.json
- history/records/butanediol_fermentation/2026-12-11T202640Z-codex-4d9834.yaml
limitations:
- This is a representative composite, not a reconstituted complete pathway from a
  single strain. Cloned-gene complementation, extract activity, purified terminal
  enzymes and culture assays have different evidential roles.
- BudB substrate/output assignments are bounded functional inference. BudA product
  GC is reported with raw data not shown; native purified upstream enzymes were not
  independently assessed.
- Wardwell2001 GC coelutes stereoisomers. Expression alone did not establish the complete
  phenotype in C.acetobutylicum. Text/table residual-acetoin conflicts and the claimed
  conversion percentage are not adopted.
- Chen2014 cultures receive air. Its diacetyl-to-acetoin stereochemistry conflicts
  between Results and Figure6A/Abstract/Discussion, and Figures2H/4H acetoin-axis
  labels conflict with marker captions. No exact titres or universal sole-enzyme necessity
  are asserted.
- Nicholson2008 provides insertion-mutant and extract evidence without purified enzyme
  or genetic rescue. Low late mutant butanediol remains; exact stereochemistry was
  not resolved.
- Q48436 is a cited reviewed reference with current native metadata. Direct AF098800
  retrieval failed, so exact sequence equality and equivalence to the CGMCC1.6366
  preparations remain unclaimed. Four other protein nodes keep reviewed labels without
  exact examples.
- Fourteen unchanged source objects are registered and checked against immutable records
  and receipts. Publication remains pending; successful Drive sharing is not claimed.
  Originals remain outside tracked research prose.
- The first private canary flagged15 underspecified excerpts. Its outputs and candidate
  were preserved; phrases were expanded, one PDF-boundary wording mismatch was corrected,
  and the new canary passed. Twenty-two short occurrences match acquired text; per-source
  quoted totals are Wardwell11,Chen9,Blomqvist19,Nicholson9 words.
- Definition,hierarchy,canonical example,PROPOSED status and inherited historical
  discussions are retained without a new complete review of their citations. Stereochemical
  conflicts,residual routes,exact upstream accessions,energy coupling and other lineages
  remain OPEN. Scientific review is author self-review.
tags:
- microbiology
- fermentation
- primary-evidence
- stereochemistry
```
