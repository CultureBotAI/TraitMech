# Nitrogen fixation: catalysis and conditional oxygen protection

- Review: 20261212T135505Z-nitrogenase-catalysis-and-protection
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T13:34:32Z
- Finished UTC: 2026-12-12T13:55:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate Mo-nitrogenase proteins, catalytic functions, reference chemistry and electron-delivery timing, and distinguish conditional respiratory protection from FeSII activity preservation and starvation-associated component degradation.

## Scope And Provenance

All 29 nodes and 39 edges, the current NifH example, definition provenance, canonical example, evidence, preserved identity fields, discussion, history and affected products.

Selection: The nitrogen-fixation record was reviewed without sampling; other nitrogen-cycle traits remain separate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2c161f9e2d4bc6cdb52b6eaaedb20041feda6240.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000103 | data/traits/metabolism/nitrogen_fixation.yaml | maintained | nitrogen fixation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000103 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000103 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000103 | Declared public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000103 | Rendered scientific fields, search record, definition indexes and unrelated protein-audit uses verified. |
| source-integrity | passed | True | traitmech:000103 | Twenty originals, immutable library objects, records and pending receipts verified. |
| candidate-science | passed | True | traitmech:000103 | Forty-two source-exact excerpt occurrences, typed graph, four reference equations and full-corpus node-type compatibility checked. |
| focused-uniprot | passed | True | traitmech:000103 | The current A. vinelandii NifH example passed live checks with zero findings. |

## Scientific And Domain Assessments

### Preserved trait identity and bounded mechanism

identity: supported. Targets: traitmech:000103.

Identifier, hierarchy, synonym, mapping status and graph ID are preserved. The definition text is unchanged with its source corrected to inspected primary background. Canonical A. vinelandii provenance now points to UW136 growth/respiration evidence, without claiming direct isotope flux. The graph represents the Mo-nitrogenase reference mechanism and selected conditional A. vinelandii protection experiments.

### Distinct catalytic entities and functions

grounding: supported. Targets: traitmech:000103.

The nitrogenase complex is separated from the nitrogenase molecular function and the complex-dependent ATP-hydrolysis function. NifH and MoFe components are distinct protein entities; P and FeMo cofactors are parts of MoFe. NifH alone is not asserted to be an autonomous ATPase. Three protein roles remain reviewed label-only identities; semantic grounding does not conflate protein and molecular function.

### Deficit-spending relay and measured nucleotide sequence

graph: supported. Targets: traitmech:000103.

Variant and apo-protein assays support gated P-to-M transfer followed by Fe-to-P backfill; the fast burst exceeds instrument resolution. Duval2013 ensemble kinetics place electron transfer before ATP hydrolysis, followed by phosphate release and dissociation. The graph does not turn electron-flow direction into a reversed event order, assert hydrolysis drives the preceding transfer, universalize fitted rates, or imply a direct structural movie. Specific donor-regeneration chemistry remains outside scope.

### Four formal balanced equations and a bounded projection

graph: supported. Targets: traitmech:000103.

Four atom-and-charge checks cover NH3 and NH4 redox half-reactions, ATP hydrolysis and the coupled NH4 reference. The graph specifies N2, 16 ATP(4-), 16 waters, two NH4, H2, 16 ADP(3-), 16 hydrogenphosphates and six hydrons. Eight reducing equivalents are a capacity requirement; formal electrons are bookkeeping. Physiological carrier redox pairs, regeneration and Mg coordination are omitted, so this is not a full cellular budget.

### Reference sequence and bounded UW97 mutant evidence

evidence: supported. Targets: traitmech:000103.

Native reviewed P00459 entry169/sequence2 is the reference wild-type A. vinelandii NifH1, taxon354. Native initiator removal makes paper mature-chain Ser44 consistent with full-sequence Ser45; this correspondence is explicitly inferred. The Pulakat1996 complete native abstract establishes S44F genotype/phenotype and assembly context, with S44A retaining Nif. It does not directly measure an electron-transfer rate, and P00459 is not presented as the sequenced UW97 mutant.

### Cytochrome bd protection limited to measured contexts

graph: supported. Targets: traitmech:000103.

Kelly1990 native scans separate cydB-region mutant growth, spectra and membrane respiration. Air versus low-O2 nitrogen-free growth and respiratory-substrate differences support conditional protection, without directly measuring intracellular O2 or establishing universal high affinity, proton pumping or a monotonic benefit from bd abundance. Colony density and low-O2 overproducer limitations are retained in source scope.

### Activity inactivation differs from component degradation

graph: supported. Targets: traitmech:000103.

The complete native Moshiri1994 abstract supports oxygen-sensitive extract activity and separate energy-starvation-associated in-vivo Fe/MoFe component degradation. FeSII negatively regulates these bounded outcomes, while normal diazotrophic growth can remain similar without FeSII. Component degradation uses the two components as separate inputs; no intact-complex proteolysis or specific protease is asserted. Alternative-nitrogenase results are not generalized to the Mo branch.

### Verified evidence and completed maintained checks

provenance: supported. Targets: traitmech:000103.

Twenty source objects and 42 case-sensitive normalized excerpt occurrences were verified, with source-specific quotation occurrence totals within 25 words. Guarded mutation, append-only history, 18 maintained validation/regeneration commands, the live NifH check and exact-source full QC passed. All rendered graph fields and search data agree with the record; unrelated protein audit uses are preserved. Native full-text/scan versus abstract-only scopes and provider discovery limits remain explicit. Drive publication is pending; this is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.1311218110; https://pmc.ncbi.nlm.nih.gov/articles/PMC3799366/ | supports | Complete scientific main text, significance, abstract, introduction, Results, Discussion and Methods (article h2/h3/p blocks14–74), including all five figure captions, read. Blocks47–49 were reread after output truncation. The three equation tables contain image files without textual equations and their pixels were not inspected. Figure pixels, supplemental files and raw experimental data were not independently inspected. Native PMC HTML followed an official Europe PMC XML HTTP500; both acquisition records and lookup snapshots are retained. |
| source-2 | doi:10.1021/bi201003a; https://pmc.ncbi.nlm.nih.gov/articles/PMC3202676/ | supports | Complete native scientific main text and all eight figure captions read (h2/h3/p blocks13–78), including abstract, introduction, Methods, Results and Discussion. Figure pixels, equation-image pixels and raw data were not inspected. The source is native PMC HTML, not a provider summary. |
| source-3 | doi:10.1074/jbc.271.4.1884; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:8567634%20AND%20SRC:MED&amp;resultType=core&amp;format=json | supports | Native Europe PMC MED bibliographic identity and entire primary abstract read. Publisher full text, Methods, figures, tables, raw data and exact residue-numbering convention were not inspected; DOI wrapper, publisher403 and failed web-access attempts remain separate acquisition failures. |
| source-4 | doi:10.1128/jb.172.10.6010-6019.1990; https://pmc.ncbi.nlm.nih.gov/articles/PMC526923/ | supports | All ten native PMC scanned pages6010–6019 visually read, including the complete scientific text, Figures1–5, Tables1–2 and references. No OCR, publisher PDF, raw data or additional supplement was inspected. The archive is a local preservation bundle of unmodified native page PNGs, the native abstract HTML and acquisition receipts; it is not an original publisher PDF. |
| source-5 | doi:10.1111/j.1365-2958.1994.tb01270.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:7830548%20AND%20SRC:MED&amp;resultType=core&amp;format=json | supports | Native Europe PMC MED bibliographic identity and entire primary abstract read. Full text, exact strain identifiers, detailed assay protocols, figures, tables and raw data were not inspected. Selection followed the verified bibliography of the native P00459 entry; its source-protein identity is not attributed to this paper merely from that cross-reference. |
| source-6 | source:uniprot:P00459-json; https://rest.uniprot.org/uniprotkb/P00459.json | context_only | Native accession, reviewed status, protein/gene/taxon identity, entry and sequence versions, first70sequence residues, initiator removal/processed-chain features, function/catalytic/subunit annotations, InterPro cross-references and bibliographic titles/identifiers read. The current sequence has Ser45; removal of residue1 is consistent with mature-chain Ser44. The paper numbering is retained and this correspondence is identified as an inference, not a sequenced UW97 accession. P00459 is the reference wild-type example; database annotation alone is not experimental evidence. |
| source-7 | source:ols:GO0016610-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016610 | context_only | Native active identifier, label, definition, semantic namespace and returned scientific annotations checked. This establishes the term or chemical identity, not an independent organism-specific experiment. The term denotes the whole two-component complex; it does not denote only the MoFe component or the catalytic activity. |
| source-8 | source:ols:GO0009399-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009399 | context_only | Native active identifier, label, definition, semantic namespace and returned scientific annotations checked. This establishes the term or chemical identity, not an independent organism-specific experiment. This biological process is distinct from the organism disposition represented by the TraitMech trait. |
| source-9 | source:ols:GO0016163-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016163 | context_only | Native active identifier, label, definition, semantic namespace and returned scientific annotations checked. This establishes the term or chemical identity, not an independent organism-specific experiment. The reference reaction uses reduced/oxidized2Fe2S ferredoxin,16ATP and water, and ammonium, H2, ADP, phosphate and hydron products. This reference carrier does not identify the physiological A.vinelandii donor; the graph must state its projection and protonation convention. |
| source-10 | source:ols:GO0016887-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016887 | context_only | Native active identifier, label, definition, semantic namespace and returned scientific annotations checked. This establishes the term or chemical identity, not an independent organism-specific experiment. This generic ATP-hydrolysis function is used only for the ATPase step of associated nitrogenase, not for autonomous hydrolysis by isolated Fe protein. |
| source-11 | source:ols:CHEBI17997-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17997 | context_only | Native active identifier, label, definition, semantic namespace and returned scientific annotations checked. This establishes the term or chemical identity, not an independent organism-specific experiment. Formula, charge and available structure fields are reference-species identity evidence; cellular speciation is not measured by the registry. |
| source-12 | source:ols:CHEBI16134-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16134 | context_only | Native active identifier, label, definition, semantic namespace and returned scientific annotations checked. This establishes the term or chemical identity, not an independent organism-specific experiment. Formula, charge and available structure fields are reference-species identity evidence; cellular speciation is not measured by the registry. |
| source-13 | source:ols:CHEBI28938-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28938 | context_only | Native active identifier, label, definition, semantic namespace and returned scientific annotations checked. This establishes the term or chemical identity, not an independent organism-specific experiment. Formula, charge and available structure fields are reference-species identity evidence; cellular speciation is not measured by the registry. |
| source-14 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active/released identity, label, definition where supplied, reference formula, formal charge and structure inspected. Original, content-addressed object, library record and receipt hashes were reverified; source retrieval time remains the original time, not this reuse. Reference charge/protonation does not assert a measured intracellular pool or Mg coordination. |
| source-15 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active/released identity, label, definition where supplied, reference formula, formal charge and structure inspected. Original, content-addressed object, library record and receipt hashes were reverified; source retrieval time remains the original time, not this reuse. Reference charge/protonation does not assert a measured intracellular pool or Mg coordination. |
| source-16 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Reused native snapshot: active/released identity, label, definition where supplied, reference formula, formal charge and structure inspected. Original, content-addressed object, library record and receipt hashes were reverified; source retrieval time remains the original time, not this reuse. Reference charge/protonation does not assert a measured intracellular pool or Mg coordination. |
| source-17 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active/released identity, label, definition where supplied, reference formula, formal charge and structure inspected. Original, content-addressed object, library record and receipt hashes were reverified; source retrieval time remains the original time, not this reuse. Reference charge/protonation does not assert a measured intracellular pool or Mg coordination. |
| source-18 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active/released identity, label, definition where supplied, reference formula, formal charge and structure inspected. Original, content-addressed object, library record and receipt hashes were reverified; source retrieval time remains the original time, not this reuse. Reference charge/protonation does not assert a measured intracellular pool or Mg coordination. |
| source-19 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active/released identity, label, definition where supplied, reference formula, formal charge and structure inspected. Original, content-addressed object, library record and receipt hashes were reverified; source retrieval time remains the original time, not this reuse. Reference charge/protonation does not assert a measured intracellular pool or Mg coordination. |
| source-20 | source:ols:CHEBI18276-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active/released identity, label, definition where supplied, reference formula, formal charge and structure inspected. Original, content-addressed object, library record and receipt hashes were reverified; source retrieval time remains the original time, not this reuse. Reference charge/protonation does not assert a measured intracellular pool or Mg coordination. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off.
- Mo-nitrogenase chemistry and selected A. vinelandii assays do not establish universal rates, carrier identity, alternative-nitrogenase behavior or complete cellular energy and ion budgets.
- The Pulakat1996 and Moshiri1994 sources were inspected as complete native abstracts; their full Methods, figures and exact experimental strain details were unavailable.
- All ten Kelly1990 native page images were visually inspected. Danyal2011 and Duval2013 native text and captions were read, but figure pixels, equation images, supplements and raw data were not independently assessed.
- P00459 is a reference wild-type protein, not a sequenced UW97 mutant accession; paper Ser44 correspondence to processed-chain Ser44/full-sequence Ser45 is explicitly an inference.
- Existing provider research is discovery context only; every historical citation and truncated bibliography passage was not reassessed.
- Physiological carrier regeneration, detailed maturation and regulation, alternative nitrogenases and finer structural mechanisms remain an open discussion.
- Twenty source objects are verified in the local shared-library store, with Drive publication pending. Retained provider budget and publication failures were not bypassed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T135505Z-nitrogenase-catalysis-and-protection
kind: record
repository: culturebotai/TraitMech
title: 'Nitrogen fixation: catalysis and conditional oxygen protection'
started_at: '2026-12-12T13:34:32Z'
finished_at: '2026-12-12T13:55:05Z'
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
summary: Separate Mo-nitrogenase proteins, catalytic functions, reference chemistry
  and electron-delivery timing, and distinguish conditional respiratory protection
  from FeSII activity preservation and starvation-associated component degradation.
source:
  git_revision: 2c161f9e2d4bc6cdb52b6eaaedb20041feda6240
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: d0104cd3f33c46b4c5c8906e42596ca4c3d1a4283645a020937c9fe8e5a0cd1f
    role: context
  - path: app/dashboard/priority.json
    sha256: f48451f3332910fabcfa0525f0ee9f0aefede9961c0f8fab7fa7d68d27edcffb
    role: context
  - path: app/discussions/data.js
    sha256: 654fddded4d189146495a6a5510ce73b2308c6297236e09813caa75485c89006
    role: context
  - path: data/traits/metabolism/nitrogen_fixation.yaml
    sha256: c34880e3348fa56d8e873e94ffe0bcf324db62b8535641a85b79d0220e222008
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
  - path: history/records/nitrogen_fixation/2026-12-12T133859Z-codex-1cddbd.yaml
    sha256: a6ea710cd06aaca43f1cb9e36940b83dcb95c3eeed54d8d72feb962d0807be48
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 039069eefb395bbbb66b2436a8bbc33537038759c084f3a0563f7c1aaa233a56
    role: context
  - path: pages/category/metabolism.html
    sha256: cdb3a8c27988b65714a9e266d88a0407dc3d1b4be725635e4f3c870352fbaa66
    role: context
  - path: pages/data/traits.json
    sha256: 6a5a8c6b1a0e864ef642d377564c07fe9a5e9bfb2cb05946a9e7ae0b0a41d639
    role: context
  - path: pages/traits/metabolism/nitrogen_fixation.html
    sha256: 6d55d482d3a614576c84e0b3b29185ebc760cc7be23823a5c10f0f6b7cd3b524
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 1fcfb2e9ba6b026355abba19d176b50e68bc04253b7b57603e16218e9919aba6
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6e541cc7608d21ef1a622ccb2e90bc64f13e6c9d576a2bae0008df906d4db6cb
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c83a65cd2de3fe8f1983ae056351be46b20c51dba64460fd5ce2e915d1995353
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3007244e94598db4b95b75ef0945bf7574e9664a64ad672c430d3681bbae6bca
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: af67311fb6a6da7a5aa84e22c11196bd540a066eee03b34c5ef111b417222173
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 48bff7fe617286d032c457d4d2f80d0a57adf05385208fff564a16cdce7a62b1
    role: context
  - path: research/nitrogen-fixation-causal-research-2026-12-12.md
    sha256: f0e5f3b83fee346f6b6e0d8f885d54540dfabcd578f078db7c7907c2e97e942a
    role: context
  - path: research/nitrogen-fixation-causal-sources-2026-12-12.json
    sha256: 63c7a3f31b5d262951abc6fbb966bf7874601eb1273961b2134dfa138729fd0f
    role: context
  - path: research/traits/metabolism/nitrogen_fixation-deep-research-falcon.md
    sha256: e6c9f9990f039ef2a98ad249cb34467c3b6fbd81f8f2e4b0c339e75331346e52
    role: context
  - path: research/traits/metabolism/nitrogen_fixation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: 01f5046374276e0f5b9d8ba8121f0b96e4888a021569916448bf67036fcfb63d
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
- target_id: traitmech:000103
  path: data/traits/metabolism/nitrogen_fixation.yaml
  label: nitrogen fixation
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; exact target retained
    from frozen inspection.
scope:
  description: All 29 nodes and 39 edges, the current NifH example, definition provenance,
    canonical example, evidence, preserved identity fields, discussion, history and
    affected products.
  selection: The nitrogen-fixation record was reviewed without sampling; other nitrogen-cycle
    traits remain separate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000103
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Legacy synonym source authentication
    reason: The unchanged synonym citation was not newly authenticated.
  - target: Uninspected primary materials
    reason: Pulakat1996 and Moshiri1994 are abstract-only. Danyal2011 and Duval2013
      figure pixels, equation images, supplements and raw data were not assessed.
      Kelly1990 native scans were visually inspected in full.
  - target: Complete cellular donor, energetic and ion budgets
    reason: The selected experiments and formal reference balances do not establish
      these quantities.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000103
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000103
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000103
  command: uv run --offline python .temp/causal-20261210/inspect_nfix_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields, search record, definition indexes and unrelated
    protein-audit uses verified.
  target_ids:
  - traitmech:000103
  command: uv run --offline python .temp/causal-20261210/verify_nfix_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty originals, immutable library objects, records and pending receipts
    verified.
  target_ids:
  - traitmech:000103
  command: uv run --offline python .temp/causal-20261210/prepare_nfix_sources.py assemble
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Forty-two source-exact excerpt occurrences, typed graph, four reference
    equations and full-corpus node-type compatibility checked.
  target_ids:
  - traitmech:000103
  command: uv run --offline python .temp/causal-20261210/check_nfix_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current A. vinelandii NifH example passed live checks with zero findings.
  target_ids:
  - traitmech:000103
  command: uv run --offline python .temp/causal-20261210/run_nfix_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.1311218110
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3799366/
  accessed_at: '2026-12-12T13:34:29.830234Z'
  support: supports
  summary: Complete scientific main text, significance, abstract, introduction, Results,
    Discussion and Methods (article h2/h3/p blocks14–74), including all five figure
    captions, read. Blocks47–49 were reread after output truncation. The three equation
    tables contain image files without textual equations and their pixels were not
    inspected. Figure pixels, supplemental files and raw experimental data were not
    independently inspected. Native PMC HTML followed an official Europe PMC XML HTTP500;
    both acquisition records and lookup snapshots are retained.
  snapshot_sha256: 3bf153f6543c47cf5b96886a37a1bcca725406c9dbf70993ee747abfa63eb1dc
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1021/bi201003a
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3202676/
  accessed_at: '2026-12-12T13:34:29.832284Z'
  support: supports
  summary: Complete native scientific main text and all eight figure captions read
    (h2/h3/p blocks13–78), including abstract, introduction, Methods, Results and
    Discussion. Figure pixels, equation-image pixels and raw data were not inspected.
    The source is native PMC HTML, not a provider summary.
  snapshot_sha256: bbf695fc2735550ef81ce7d3c5a9232ba2cc12262e6d8856604999c3584cc59c
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1074/jbc.271.4.1884
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:8567634%20AND%20SRC:MED&resultType=core&format=json
  accessed_at: '2026-12-12T13:34:29.832816Z'
  support: supports
  summary: Native Europe PMC MED bibliographic identity and entire primary abstract
    read. Publisher full text, Methods, figures, tables, raw data and exact residue-numbering
    convention were not inspected; DOI wrapper, publisher403 and failed web-access
    attempts remain separate acquisition failures.
  snapshot_sha256: 624aa390b4e8b7d9d652ae455d763eec61b284d35a6fc4b0300a1060e32499fe
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/jb.172.10.6010-6019.1990
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC526923/
  accessed_at: '2026-12-12T13:34:29.839478Z'
  support: supports
  summary: All ten native PMC scanned pages6010–6019 visually read, including the
    complete scientific text, Figures1–5, Tables1–2 and references. No OCR, publisher
    PDF, raw data or additional supplement was inspected. The archive is a local preservation
    bundle of unmodified native page PNGs, the native abstract HTML and acquisition
    receipts; it is not an original publisher PDF.
  snapshot_sha256: 4ce8915930d9b08b278c3cc5c234f7b270bb4a7f8c5f944ad0a20439c1411e82
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.1994.tb01270.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:7830548%20AND%20SRC:MED&resultType=core&format=json
  accessed_at: '2026-12-12T13:34:29.840106Z'
  support: supports
  summary: Native Europe PMC MED bibliographic identity and entire primary abstract
    read. Full text, exact strain identifiers, detailed assay protocols, figures,
    tables and raw data were not inspected. Selection followed the verified bibliography
    of the native P00459 entry; its source-protein identity is not attributed to this
    paper merely from that cross-reference.
  snapshot_sha256: 1d9b804d4200913fe02feca62cb7d8c976aa8cef8794b162eefc57f6e41b3b4f
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P00459-json
  locator: https://rest.uniprot.org/uniprotkb/P00459.json
  accessed_at: '2026-12-12T13:34:29.840809Z'
  support: context_only
  summary: Native accession, reviewed status, protein/gene/taxon identity, entry and
    sequence versions, first70sequence residues, initiator removal/processed-chain
    features, function/catalytic/subunit annotations, InterPro cross-references and
    bibliographic titles/identifiers read. The current sequence has Ser45; removal
    of residue1 is consistent with mature-chain Ser44. The paper numbering is retained
    and this correspondence is identified as an inference, not a sequenced UW97 accession.
    P00459 is the reference wild-type example; database annotation alone is not experimental
    evidence.
  snapshot_sha256: 97b6a6babefa2991812d0982bd0b874c039c833d9dbc26d88b458b4a4e24135a
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0016610-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016610
  accessed_at: '2026-12-12T13:34:29.841364Z'
  support: context_only
  summary: Native active identifier, label, definition, semantic namespace and returned
    scientific annotations checked. This establishes the term or chemical identity,
    not an independent organism-specific experiment. The term denotes the whole two-component
    complex; it does not denote only the MoFe component or the catalytic activity.
  snapshot_sha256: 5105939be5ea060943e3d3e51e0ad545b7a30fcbe76d11fbd78999dd2d25c052
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0009399-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009399
  accessed_at: '2026-12-12T13:34:29.841884Z'
  support: context_only
  summary: Native active identifier, label, definition, semantic namespace and returned
    scientific annotations checked. This establishes the term or chemical identity,
    not an independent organism-specific experiment. This biological process is distinct
    from the organism disposition represented by the TraitMech trait.
  snapshot_sha256: 7343d692b75a34234661bbab778e688e475a585e8d59bfbff0a5412f5e5029dd
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0016163-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016163
  accessed_at: '2026-12-12T13:34:29.842399Z'
  support: context_only
  summary: Native active identifier, label, definition, semantic namespace and returned
    scientific annotations checked. This establishes the term or chemical identity,
    not an independent organism-specific experiment. The reference reaction uses reduced/oxidized2Fe2S
    ferredoxin,16ATP and water, and ammonium, H2, ADP, phosphate and hydron products.
    This reference carrier does not identify the physiological A.vinelandii donor;
    the graph must state its projection and protonation convention.
  snapshot_sha256: 8c3b01fa9f7ff469b2d4ba5d0b5757d9f990c960630fddf8420d9c65e1c152e1
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0016887-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016887
  accessed_at: '2026-12-12T13:34:29.842944Z'
  support: context_only
  summary: Native active identifier, label, definition, semantic namespace and returned
    scientific annotations checked. This establishes the term or chemical identity,
    not an independent organism-specific experiment. This generic ATP-hydrolysis function
    is used only for the ATPase step of associated nitrogenase, not for autonomous
    hydrolysis by isolated Fe protein.
  snapshot_sha256: 633792982bd2a2b5ff5fb5ec5be119ca7e68ecee560e19123eef46510767f21c
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI17997-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17997
  accessed_at: '2026-12-12T13:34:29.843481Z'
  support: context_only
  summary: Native active identifier, label, definition, semantic namespace and returned
    scientific annotations checked. This establishes the term or chemical identity,
    not an independent organism-specific experiment. Formula, charge and available
    structure fields are reference-species identity evidence; cellular speciation
    is not measured by the registry.
  snapshot_sha256: b9af1c694e2d3128854e379b332c44be991ef888abda4307b433624b12133287
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI16134-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16134
  accessed_at: '2026-12-12T13:34:29.844052Z'
  support: context_only
  summary: Native active identifier, label, definition, semantic namespace and returned
    scientific annotations checked. This establishes the term or chemical identity,
    not an independent organism-specific experiment. Formula, charge and available
    structure fields are reference-species identity evidence; cellular speciation
    is not measured by the registry.
  snapshot_sha256: 071ad9fe9c29fbd21f15251012e774fcc54483c7d451ec949cc659b3de18ba7b
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI28938-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28938
  accessed_at: '2026-12-12T13:34:29.844598Z'
  support: context_only
  summary: Native active identifier, label, definition, semantic namespace and returned
    scientific annotations checked. This establishes the term or chemical identity,
    not an independent organism-specific experiment. Formula, charge and available
    structure fields are reference-species identity evidence; cellular speciation
    is not measured by the registry.
  snapshot_sha256: 546a7c413861efcd0bfc48ce0eb9ac3b45ea44e6490768358b626d5c4e107054
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T13:34:29.845126Z'
  support: context_only
  summary: 'Reused native snapshot: active/released identity, label, definition where
    supplied, reference formula, formal charge and structure inspected. Original,
    content-addressed object, library record and receipt hashes were reverified; source
    retrieval time remains the original time, not this reuse. Reference charge/protonation
    does not assert a measured intracellular pool or Mg coordination.'
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T13:34:29.845641Z'
  support: context_only
  summary: 'Reused native snapshot: active/released identity, label, definition where
    supplied, reference formula, formal charge and structure inspected. Original,
    content-addressed object, library record and receipt hashes were reverified; source
    retrieval time remains the original time, not this reuse. Reference charge/protonation
    does not assert a measured intracellular pool or Mg coordination.'
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-16
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T13:34:29.846214Z'
  support: context_only
  summary: 'Reused native snapshot: active/released identity, label, definition where
    supplied, reference formula, formal charge and structure inspected. Original,
    content-addressed object, library record and receipt hashes were reverified; source
    retrieval time remains the original time, not this reuse. Reference charge/protonation
    does not assert a measured intracellular pool or Mg coordination.'
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T13:34:29.846759Z'
  support: context_only
  summary: 'Reused native snapshot: active/released identity, label, definition where
    supplied, reference formula, formal charge and structure inspected. Original,
    content-addressed object, library record and receipt hashes were reverified; source
    retrieval time remains the original time, not this reuse. Reference charge/protonation
    does not assert a measured intracellular pool or Mg coordination.'
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T13:34:29.847294Z'
  support: context_only
  summary: 'Reused native snapshot: active/released identity, label, definition where
    supplied, reference formula, formal charge and structure inspected. Original,
    content-addressed object, library record and receipt hashes were reverified; source
    retrieval time remains the original time, not this reuse. Reference charge/protonation
    does not assert a measured intracellular pool or Mg coordination.'
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T13:34:29.847851Z'
  support: context_only
  summary: 'Reused native snapshot: active/released identity, label, definition where
    supplied, reference formula, formal charge and structure inspected. Original,
    content-addressed object, library record and receipt hashes were reverified; source
    retrieval time remains the original time, not this reuse. Reference charge/protonation
    does not assert a measured intracellular pool or Mg coordination.'
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI18276-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T13:34:29.848384Z'
  support: context_only
  summary: 'Reused native snapshot: active/released identity, label, definition where
    supplied, reference formula, formal charge and structure inspected. Original,
    content-addressed object, library record and receipt hashes were reverified; source
    retrieval time remains the original time, not this reuse. Reference charge/protonation
    does not assert a measured intracellular pool or Mg coordination.'
  snapshot_sha256: f7d397d8173862f8c448f1c00cf8595d93531a56b090becf85b33f3fa0ec3434
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Preserved trait identity and bounded mechanism
  outcome: supported
  summary: Identifier, hierarchy, synonym, mapping status and graph ID are preserved.
    The definition text is unchanged with its source corrected to inspected primary
    background. Canonical A. vinelandii provenance now points to UW136 growth/respiration
    evidence, without claiming direct isotope flux. The graph represents the Mo-nitrogenase
    reference mechanism and selected conditional A. vinelandii protection experiments.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-2
  - source-4
  - source-8
- assessment_id: protein-and-function
  area: grounding
  topic: Distinct catalytic entities and functions
  outcome: supported
  summary: The nitrogenase complex is separated from the nitrogenase molecular function
    and the complex-dependent ATP-hydrolysis function. NifH and MoFe components are
    distinct protein entities; P and FeMo cofactors are parts of MoFe. NifH alone
    is not asserted to be an autonomous ATPase. Three protein roles remain reviewed
    label-only identities; semantic grounding does not conflate protein and molecular
    function.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-2
  - source-1
  - source-6
  - source-7
  - source-9
  - source-10
- assessment_id: electron-and-atp-timing
  area: graph
  topic: Deficit-spending relay and measured nucleotide sequence
  outcome: supported
  summary: Variant and apo-protein assays support gated P-to-M transfer followed by
    Fe-to-P backfill; the fast burst exceeds instrument resolution. Duval2013 ensemble
    kinetics place electron transfer before ATP hydrolysis, followed by phosphate
    release and dissociation. The graph does not turn electron-flow direction into
    a reversed event order, assert hydrolysis drives the preceding transfer, universalize
    fitted rates, or imply a direct structural movie. Specific donor-regeneration
    chemistry remains outside scope.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-2
  - source-1
- assessment_id: reference-chemistry
  area: graph
  topic: Four formal balanced equations and a bounded projection
  outcome: supported
  summary: Four atom-and-charge checks cover NH3 and NH4 redox half-reactions, ATP
    hydrolysis and the coupled NH4 reference. The graph specifies N2, 16 ATP(4-),
    16 waters, two NH4, H2, 16 ADP(3-), 16 hydrogenphosphates and six hydrons. Eight
    reducing equivalents are a capacity requirement; formal electrons are bookkeeping.
    Physiological carrier redox pairs, regeneration and Mg coordination are omitted,
    so this is not a full cellular budget.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-6
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-15
  - source-18
  - source-17
  - source-14
  - source-20
- assessment_id: nifh-reference-and-mutant
  area: evidence
  topic: Reference sequence and bounded UW97 mutant evidence
  outcome: supported
  summary: Native reviewed P00459 entry169/sequence2 is the reference wild-type A.
    vinelandii NifH1, taxon354. Native initiator removal makes paper mature-chain
    Ser44 consistent with full-sequence Ser45; this correspondence is explicitly inferred.
    The Pulakat1996 complete native abstract establishes S44F genotype/phenotype and
    assembly context, with S44A retaining Nif. It does not directly measure an electron-transfer
    rate, and P00459 is not presented as the sequenced UW97 mutant.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-3
  - source-6
- assessment_id: respiratory-protection
  area: graph
  topic: Cytochrome bd protection limited to measured contexts
  outcome: supported
  summary: Kelly1990 native scans separate cydB-region mutant growth, spectra and
    membrane respiration. Air versus low-O2 nitrogen-free growth and respiratory-substrate
    differences support conditional protection, without directly measuring intracellular
    O2 or establishing universal high affinity, proton pumping or a monotonic benefit
    from bd abundance. Colony density and low-O2 overproducer limitations are retained
    in source scope.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-4
- assessment_id: fesii-and-degradation
  area: graph
  topic: Activity inactivation differs from component degradation
  outcome: supported
  summary: The complete native Moshiri1994 abstract supports oxygen-sensitive extract
    activity and separate energy-starvation-associated in-vivo Fe/MoFe component degradation.
    FeSII negatively regulates these bounded outcomes, while normal diazotrophic growth
    can remain similar without FeSII. Component degradation uses the two components
    as separate inputs; no intact-complex proteolysis or specific protease is asserted.
    Alternative-nitrogenase results are not generalized to the Mo branch.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-5
- assessment_id: source-integrity-and-validation
  area: provenance
  topic: Verified evidence and completed maintained checks
  outcome: supported
  summary: Twenty source objects and 42 case-sensitive normalized excerpt occurrences
    were verified, with source-specific quotation occurrence totals within 25 words.
    Guarded mutation, append-only history, 18 maintained validation/regeneration commands,
    the live NifH check and exact-source full QC passed. All rendered graph fields
    and search data agree with the record; unrelated protein audit uses are preserved.
    Native full-text/scan versus abstract-only scopes and provider discovery limits
    remain explicit. Drive publication is pending; this is author self-review.
  target_ids:
  - traitmech:000103
  evidence_ids:
  - source-2
  - source-1
  - source-3
  - source-4
  - source-5
  - source-6
findings: []
actions: []
links:
- research/nitrogen-fixation-causal-research-2026-12-12.md
- research/nitrogen-fixation-causal-sources-2026-12-12.json
- history/records/nitrogen_fixation/2026-12-12T133859Z-codex-1cddbd.yaml
limitations:
- Author self-review; no independent or human scientific sign-off.
- Mo-nitrogenase chemistry and selected A. vinelandii assays do not establish universal
  rates, carrier identity, alternative-nitrogenase behavior or complete cellular energy
  and ion budgets.
- The Pulakat1996 and Moshiri1994 sources were inspected as complete native abstracts;
  their full Methods, figures and exact experimental strain details were unavailable.
- All ten Kelly1990 native page images were visually inspected. Danyal2011 and Duval2013
  native text and captions were read, but figure pixels, equation images, supplements
  and raw data were not independently assessed.
- P00459 is a reference wild-type protein, not a sequenced UW97 mutant accession;
  paper Ser44 correspondence to processed-chain Ser44/full-sequence Ser45 is explicitly
  an inference.
- Existing provider research is discovery context only; every historical citation
  and truncated bibliography passage was not reassessed.
- Physiological carrier regeneration, detailed maturation and regulation, alternative
  nitrogenases and finer structural mechanisms remain an open discussion.
- Twenty source objects are verified in the local shared-library store, with Drive
  publication pending. Retained provider budget and publication failures were not
  bypassed.
tags:
- microbiology
- nitrogen-fixation
- nitrogenase
- reaction-chemistry
- primary-evidence
```
