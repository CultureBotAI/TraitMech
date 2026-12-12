# Proteorhodopsin phototrophy: pumping and energy coupling

- Review: 20261212T143520Z-proteorhodopsin-energy-transduction
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T14:12:05Z
- Finished UTC: 2026-12-12T14:35:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate retinal-dependent proton pumping, motive force, ATP-synthase chemistry and conditional motor support; correct citation and identity errors while preserving experimental boundaries.

## Scope And Provenance

All20 nodes and19 edges, Q9F7P4 example, definition and canonical-example provenance, evidence, preserved identity fields, discussion, history and affected products.

Selection: One complete proteorhodopsin-phototrophy record, without sampling; other phototrophy records remain separate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 555054105c102f5fbb8d8a45576e830d8f1b84e2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000036 | data/traits/metabolism/proteorhodopsin_phototrophy.yaml | maintained | proteorhodopsin phototrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000036 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000036 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000036 | Declared public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000036 | Rendered scientific fields, search record, definition indexes and unrelated protein-audit uses verified. |
| source-integrity | passed | True | traitmech:000036 | Nineteen originals, immutable library objects, records and pending receipts verified. |
| candidate-science | passed | True | traitmech:000036 | Twenty-three source-exact excerpt occurrences, typed graph, two reference equations and full-corpus node-type compatibility checked. |
| focused-uniprot | passed | True | traitmech:000036 | The current EBAC31A08 example passed live checks with zero findings. |

## Scientific And Domain Assessments

### Preserved trait identity with a bounded definition

identity: supported. Targets: traitmech:000036.

Identifier, parent, synonym, mapping status and graph ID are preserved. The definition now states the supported retinal-dependent pump mechanism without an unassessed prevalence claim. The trait is distinct from the pumping process and PMF state. The whole-cell NAD(P)H-negative edge was removed because the selected evidence does not establish that universal limitation.

### Protein, active transport and chemical identities

grounding: supported. Targets: traitmech:000036.

The proteorhodopsin protein is separated from GO0015454 active transport, the pumping process and the ATP-synthase complex/function/process. GO0015454 is broader than proton transport and retains its canonical label. Q9F7P4 entry99/sequence1 is an EBAC31A08 reference, not the sequence identity of every recombinant system. Its electronic ion-channel annotation is rejected as the pump function. Blh remains a reviewed taxon-agnostic label-only protein role. CHEBI17898 exactly identifies all-trans-retinal; CHEBI15035 is retained only as a rejected broader candidate.

### Direct pump evidence with separate readouts

graph: supported. Targets: traitmech:000036.

Edges from proteorhodopsin to pr_light_driven_transport_activity, its retinal/light dependencies, proton_pumping and proton_motive_force are supported by recombinant functional expression. External acidification and right-side-out-vesicle TPP uptake establish different components of the evidence. No universal pH-dependent direction, native SAR86 growth or exact retinal-residue relay is asserted. METPO1007500 remains a repository proposal grounding for the PMF state.

### Explicit Blh function and balanced retinal synthesis

graph: supported. Targets: traitmech:000036.

The pr_blh_protein branch separates protein from pr_blh_cleavage_activity and its beta-carotene/dioxygen inputs and two all-trans-retinal products. The complete Kim2009 abstract supports central cleavage and oxygen originating from molecular oxygen. The atom/charge balance uses verified reference formulas; detailed oxygen-origin assay methods are not invented. Biosynthesis is not universal because the original pump experiment supplied retinal externally.

### ATP-pool evidence replaces a model-caption citation

graph: supported. Targets: traitmech:000036.

The PMF-to-pr_atp_synthase_activity branch uses Martinez2007 ATP-pool measurements and CCCP/DCCD perturbations in environmental-fosmid expression hosts. This is cellular inhibitor evidence, not an ATP-synthase deletion or purified reconstitution. The chemical projection consumes ADP3−, hydrogenphosphate and one hydron and produces ATP4− and water. Atoms and charge balance; transferred proton number, Mg coordination, photon/ATP ratio and gross synthesis flux remain unspecified.

### Distinct physiological systems and outcomes

evidence: supported. Targets: traitmech:000036.

The PMF-to-pr_flagellar_rotation edge retains Walter2007 impaired-respiration conditions and its motor-based reporter. ATP synthesis in that paper is a model component, not a measured ATP output. The MED134 canonical example now cites Kimura2011 conditional low-carbon growth and retinal-inhibition evidence together with a sodium-linked metabolic contribution. It neither attributes growth to PR alone nor treats inhibition as a PR-gene knockout; the unrelated Pelagibacter note was removed.

### Primary inspection scope and open mechanisms

evidence: supported. Targets: traitmech:000036.

Two full native PDFs and their figures were visually inspected; Martinez2007 text and captions were read without figure pixels. Kim2009 and Kimura2011 remain complete-abstract evidence. Failed challenge/XML responses were rejected, existing provider prose remains discovery context, and the unchanged synonym source was not newly authenticated. Native-host budgets, pH-dependent transport, detailed photocycle steps and growth mechanisms remain explicit discussion topics.

### Verified sources and completed maintained checks

provenance: supported. Targets: traitmech:000036.

Nineteen source objects and23 exact excerpt occurrences were verified, with per-source quotation occurrence totals within25 words. Guarded mutation, append-only history,18 maintained validation/regeneration commands, the live protein check and exact-source QC passed. Rendered graph fields, definition indexes and search data agree with the record; unrelated protein-audit uses are preserved. Drive publication remains pending and this is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.0611470104; https://pmc.ncbi.nlm.nih.gov/articles/PMC1838496/ | supports | Native bibliographic identity, complete scientific main text (h2/h3/p blocks17–68) and all three figure captions were read, including Methods, Results and Discussion. Truncated discussion blocks50–51 were separately reread in full. Figure pixels, supplementary tables and raw data were not inspected. PMC HTML was read directly; the web-browser access challenge and search discovery remain separate provenance. |
| source-2 | doi:10.1126/science.289.5486.1902; https://hahana.soest.hawaii.edu/cmoreserver/summercourse/2012/documents/delong_06-07-12/bejascirhodop.pdf | supports | All five original PDF pages1902–1906 were rendered and visually read, including the complete target article, Figures1–5 and experimental notes17/20/34. Native layout text was checked as a search aid. The beginning of page1902 contains the preceding article references and the end of page1906 begins a different article; these incidental adjacent materials are preserved in the original PDF but excluded from the scientific assessment. Raw experimental data and cited external protocols were not independently inspected. Title/authors/journal/pages/date match the selected primary PubMed identity; the DOI is bibliographic identity, not a claim that a DOI string is printed inside this2000 PDF. |
| source-3 | source:uniprot:Q9F7P4-json; https://rest.uniprot.org/uniprotkb/Q9F7P4.json | context_only | Native accession, reviewed status, entry/sequence versions, taxon, recommended protein name, sequence length and residue231, function/subcellular/PTM comments, signal and modified-residue features, all GO/InterPro cross-references and bibliography titles/identifiers were inspected. Linked InterPro/GO pages and all cited papers were not thereby inspected; bibliography entries are discovery leads only. |
| source-4 | doi:10.1073/pnas.0611035104; https://liphardtlab.stanford.edu/pdfs/EColi.pdf | supports | All five original author-hosted PDF pages2408–2412 were rendered and visually read, including all three figures, captions, main text, Methods and references. Native text extraction was used as a search/identity aid. Supporting-information text, figures, tables, movies and raw data were not inspected. The rejected PMC HTML challenge and failed Europe PMC XML request remain separate failures. |
| source-5 | doi:10.1074/jbc.m109.002618; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:19366683%20AND%20SRC:MED&amp;resultType=core&amp;format=json | supports | Native Europe PMC MED bibliographic identity and complete primary abstract were read. The API marks the paper isOpenAccess=N. Full detailed Methods, figure pixels, supplements, raw data and exact inhibitor/strain construction details were not inspected. Initial web-reader access showed only an abstract and partial article window; subsequent full-window requests returned browser challenges. Native HTML and XML access failures are preserved; no full-text inspection is claimed. |
| source-6 | doi:10.1038/ismej.2011.36; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21472017%20AND%20SRC:MED&amp;resultType=core&amp;format=json | supports | Native Europe PMC MED bibliographic identity and complete primary abstract were read. The API marks the paper isOpenAccess=N. Full detailed Methods, figure pixels, supplements, raw data and exact inhibitor/strain construction details were not inspected. Initial web-reader access showed only an abstract and partial article window; subsequent full-window requests returned browser challenges. Native HTML and XML access failures are preserved; no full-text inspection is claimed. |
| source-7 | source:ols:CHEBI17579-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17579 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. The stereospecified beta-carotene identity supplies the formal substrate formula; its registry definition is not evidence for microbial retinal biosynthesis. |
| source-8 | source:ols:CHEBI15035-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15035 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. The definition and structure leave double-bond geometry unspecified. Retain as an assessed rejected exact-grounding candidate; do not assign it to the all-trans-retinal node. |
| source-9 | source:ols:CHEBI17898-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17898 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. The definition specifies all four exocyclic double bonds as trans; use this exact identity for the all-trans-retinal chromophore and formal cleavage product. |
| source-10 | source:ols:GO0015454-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015454 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. This active-transport molecular function is broader than proton transport. Use the canonical label and specify proton pumping in graph context. Do not transfer the protein registry electronic ion-channel annotation as the pump function. |
| source-11 | source:ols:GO0046933-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0046933 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. The reference definition supplies gradient-driven rotational ATP synthesis. Its five-out/four-in proton expression is not a measured or universal H+/ATP ratio for the selected proteorhodopsin expression systems. |
| source-12 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. Formula, formal charge and available structure fields establish reference species; no measured intracellular speciation or Mg coordination is asserted. |
| source-13 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. Formula, formal charge and available structure fields establish reference species; no measured intracellular speciation or Mg coordination is asserted. |
| source-14 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. Formula, formal charge and available structure fields establish reference species; no measured intracellular speciation or Mg coordination is asserted. |
| source-15 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. Formula, formal charge and available structure fields establish reference species; no measured intracellular speciation or Mg coordination is asserted. |
| source-16 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. Formula, formal charge and available structure fields establish reference species; no measured intracellular speciation or Mg coordination is asserted. |
| source-17 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. Formula, formal charge and available structure fields establish reference species; no measured intracellular speciation or Mg coordination is asserted. |
| source-18 | source:ols:GO0045259-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. This term denotes the F-type ATP synthase complex. Registry identity does not establish the exact host subunit genotype or assay-specific coupling stoichiometry. |
| source-19 | source:ols:GO0015986-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Reused native identity snapshot inspected; original, content-addressed object, library record and receipt hashes reverified. Original retrieval date retained. The process is driven by proton motive force. Do not use the definition wording to reverse this causal direction; the selected primary experiments establish the gradient-to-ATP branch. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off.
- The EBAC31A08 pump, environmental alphaproteobacterial fosmids, Walter recombinant motor system, purified66A03 Blh and MED134 growth assays are distinct contexts.
- No universal pH-dependent transport direction, growth benefit, carbon fixation, whole-cell reducing-equivalent limitation, photon/ATP ratio or H+/ATP ratio is asserted.
- The formal ATP-synthesis chemical projection omits transported protons, Mg coordination and complete cellular energy budgets; measured ATP accumulation is a net pool change.
- Kim2009 and Kimura2011 were inspected as complete native abstracts; detailed Methods and figures remain unavailable.
- Beja2000 and Walter2007 native PDFs and figures were visually inspected. Martinez2007 text and captions were read without inspecting figure pixels. Supplements and raw data were not assessed.
- The unchanged synonym source and every historical provider-report citation were not newly authenticated. Existing provider output is discovery context only.
- Detailed photocycle and residue-relay mechanisms, native-host energetic budgets and organism-matched growth mechanisms remain open discussion topics.
- Nineteen source objects are verified in the local shared-library store, with Drive publication pending. Retained provider budget and publication failures were not bypassed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T143520Z-proteorhodopsin-energy-transduction
kind: record
repository: culturebotai/TraitMech
title: 'Proteorhodopsin phototrophy: pumping and energy coupling'
started_at: '2026-12-12T14:12:05Z'
finished_at: '2026-12-12T14:35:20Z'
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
summary: Separate retinal-dependent proton pumping, motive force, ATP-synthase chemistry
  and conditional motor support; correct citation and identity errors while preserving
  experimental boundaries.
source:
  git_revision: 555054105c102f5fbb8d8a45576e830d8f1b84e2
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 70b8b58ef6ac7b3c4f7a25f3ea7d13a1259b9c2397762f00993e6b35ed930be0
    role: context
  - path: app/dashboard/priority.json
    sha256: 1867503bd80c7a9026f77b5c77b6a466ea8fb133dd79a5ec637ca53580041a07
    role: context
  - path: app/discussions/data.js
    sha256: 4b71e18bc8a83ae8c1cf41cfc791fba223d20b3ebc74efb74c9e7e1a8c79d19c
    role: context
  - path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
    sha256: b6d5606d9080c0e5c692f24cb457447ee1b5e9089a02d295d014d312366ac2ad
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
  - path: history/records/proteorhodopsin_phototrophy/2026-12-12T141639Z-codex-12f055.yaml
    sha256: 3291d5ae48d7251a22c54d8e3b9e31d3caf2d3960c4ccde1d8282406eeeaa08a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4c2c64b511cf965f4f99f4ab831388cdb185cb810864a4b010bb874262aa004f
    role: context
  - path: pages/category/metabolism.html
    sha256: e96a9c8fe50ef2f864794c6d279f88f4994cadac4acfcf13675ec673991f195b
    role: context
  - path: pages/data/traits.json
    sha256: e5892feffd47d24b272e18e1faa3b131c49f6d76e07146273bf5d6cc13384dac
    role: context
  - path: pages/traits/metabolism/proteorhodopsin_phototrophy.html
    sha256: 933d9f0b1c0a7f4d79dbb5643087c4b8df6cb8b191d2d96885a5c02c8b0ec475
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: ab10b8f2e11ca73f183a1a401a98f98bbbb7fe451350ba5053ed90926d54be0e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b5295a9e8218cc11cbaa7dd3799e137f549b49beaca79f48dab71e6ebbee358a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b50c76e7338866eab71944099acaef1f149d6d489af04b4fd8adc0858c7bc886
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c12022c53871df4aa69520f6e93a2224b3f4b06255a9fabaa83e5b8eb1a5a083
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c97112ffa580e33678eb8a698b35da795e6a3d26b078b276f96083ade7a434da
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0be45f8e5358c7a180c804cfae52261db712daa38b29808c2ef203e9f9daf7b3
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-research-2026-12-12.md
    sha256: 19fd73e9f7e7d5c2559ebf673112302de56b4ae765efd40d41f22e2052fb4f8b
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
    sha256: 1b21f60e8912ac87621283d7b54c77da8532db725b170729ca052460b35ae0e0
    role: context
  - path: research/traits/metabolism/proteorhodopsin_phototrophy-deep-research-falcon.md
    sha256: 1b05b6f5c6b9f8916ab1679ad2d2d670d28a9c6634171e41a5f116efd940af17
    role: context
  - path: research/traits/metabolism/proteorhodopsin_phototrophy-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: 76d65bf434bfb5bd85f60c4ff7099613e54f7ef38774792a30ee7eb782a708a1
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
- target_id: traitmech:000036
  path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
  label: proteorhodopsin phototrophy
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; exact target retained
    from frozen inspection.
scope:
  description: All20 nodes and19 edges, Q9F7P4 example, definition and canonical-example
    provenance, evidence, preserved identity fields, discussion, history and affected
    products.
  selection: One complete proteorhodopsin-phototrophy record, without sampling; other
    phototrophy records remain separate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000036
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Legacy synonym citation
    reason: The unchanged synonym source was not newly authenticated.
  - target: Uninspected primary materials
    reason: Kim2009 and Kimura2011 are abstract-only. Martinez2007 figure pixels,
      all supplements and raw data were not assessed. Beja2000 and Walter2007 PDFs
      and figures were visually inspected.
  - target: Universal transport and cellular energy budgets
    reason: The selected experiments do not establish these quantities.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000036
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/inspect_proteorhodopsin_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields, search record, definition indexes and unrelated
    protein-audit uses verified.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/verify_proteorhodopsin_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nineteen originals, immutable library objects, records and pending receipts
    verified.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/prepare_proteorhodopsin_sources.py
    assemble --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Twenty-three source-exact excerpt occurrences, typed graph, two reference
    equations and full-corpus node-type compatibility checked.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/check_proteorhodopsin_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current EBAC31A08 example passed live checks with zero findings.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/run_proteorhodopsin_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.0611470104
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1838496/
  accessed_at: '2026-12-12T14:11:59.270667Z'
  support: supports
  summary: Native bibliographic identity, complete scientific main text (h2/h3/p blocks17–68)
    and all three figure captions were read, including Methods, Results and Discussion.
    Truncated discussion blocks50–51 were separately reread in full. Figure pixels,
    supplementary tables and raw data were not inspected. PMC HTML was read directly;
    the web-browser access challenge and search discovery remain separate provenance.
  snapshot_sha256: e26c581d05da0723e4bba65a646758af039265bcdeed4c1ecf4b37677d627523
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1126/science.289.5486.1902
  locator: https://hahana.soest.hawaii.edu/cmoreserver/summercourse/2012/documents/delong_06-07-12/bejascirhodop.pdf
  accessed_at: '2026-12-12T14:11:59.276641Z'
  support: supports
  summary: All five original PDF pages1902–1906 were rendered and visually read, including
    the complete target article, Figures1–5 and experimental notes17/20/34. Native
    layout text was checked as a search aid. The beginning of page1902 contains the
    preceding article references and the end of page1906 begins a different article;
    these incidental adjacent materials are preserved in the original PDF but excluded
    from the scientific assessment. Raw experimental data and cited external protocols
    were not independently inspected. Title/authors/journal/pages/date match the selected
    primary PubMed identity; the DOI is bibliographic identity, not a claim that a
    DOI string is printed inside this2000 PDF.
  snapshot_sha256: a6c0a622bd0b97836b28a3c7cac914b05b3b4d5e9274f100c5c890a2d4d9986c
- evidence_id: source-3
  kind: database
  reference: source:uniprot:Q9F7P4-json
  locator: https://rest.uniprot.org/uniprotkb/Q9F7P4.json
  accessed_at: '2026-12-12T14:11:59.277744Z'
  support: context_only
  summary: Native accession, reviewed status, entry/sequence versions, taxon, recommended
    protein name, sequence length and residue231, function/subcellular/PTM comments,
    signal and modified-residue features, all GO/InterPro cross-references and bibliography
    titles/identifiers were inspected. Linked InterPro/GO pages and all cited papers
    were not thereby inspected; bibliography entries are discovery leads only.
  snapshot_sha256: a6287e4cd136d5166691a9f5fab76e6f9524ed077e51926d4b7df4f1e67bcf26
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.0611035104
  locator: https://liphardtlab.stanford.edu/pdfs/EColi.pdf
  accessed_at: '2026-12-12T14:11:59.307505Z'
  support: supports
  summary: All five original author-hosted PDF pages2408–2412 were rendered and visually
    read, including all three figures, captions, main text, Methods and references.
    Native text extraction was used as a search/identity aid. Supporting-information
    text, figures, tables, movies and raw data were not inspected. The rejected PMC
    HTML challenge and failed Europe PMC XML request remain separate failures.
  snapshot_sha256: 47e3fce8315b9e7cfab8220f17491054b16abd6fcf78b76db30462c97597c120
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1074/jbc.m109.002618
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:19366683%20AND%20SRC:MED&resultType=core&format=json
  accessed_at: '2026-12-12T14:11:59.308695Z'
  support: supports
  summary: Native Europe PMC MED bibliographic identity and complete primary abstract
    were read. The API marks the paper isOpenAccess=N. Full detailed Methods, figure
    pixels, supplements, raw data and exact inhibitor/strain construction details
    were not inspected. Initial web-reader access showed only an abstract and partial
    article window; subsequent full-window requests returned browser challenges. Native
    HTML and XML access failures are preserved; no full-text inspection is claimed.
  snapshot_sha256: 8745e58efe7d6bae12aea3a8e4f93f54aa199ae545dd5848284f4f6764c80f40
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1038/ismej.2011.36
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21472017%20AND%20SRC:MED&resultType=core&format=json
  accessed_at: '2026-12-12T14:11:59.309525Z'
  support: supports
  summary: Native Europe PMC MED bibliographic identity and complete primary abstract
    were read. The API marks the paper isOpenAccess=N. Full detailed Methods, figure
    pixels, supplements, raw data and exact inhibitor/strain construction details
    were not inspected. Initial web-reader access showed only an abstract and partial
    article window; subsequent full-window requests returned browser challenges. Native
    HTML and XML access failures are preserved; no full-text inspection is claimed.
  snapshot_sha256: 0f14b6bbc20d1c3857b56f208d1d52ea766acc3a6d4e8942d5cce3254babe354
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI17579-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17579
  accessed_at: '2026-12-12T14:11:59.310628Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. The stereospecified
    beta-carotene identity supplies the formal substrate formula; its registry definition
    is not evidence for microbial retinal biosynthesis.
  snapshot_sha256: 1395c422761be9d66db530af3a956625f53b375b759a11563f25099d5d35cb42
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI15035-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15035
  accessed_at: '2026-12-12T14:11:59.311400Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. The definition
    and structure leave double-bond geometry unspecified. Retain as an assessed rejected
    exact-grounding candidate; do not assign it to the all-trans-retinal node.
  snapshot_sha256: 9c04d70430020d60ba158ccf64fb27dbb1dc700dee4337bfaa35c2834b6236b7
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI17898-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17898
  accessed_at: '2026-12-12T14:11:59.312264Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. The definition
    specifies all four exocyclic double bonds as trans; use this exact identity for
    the all-trans-retinal chromophore and formal cleavage product.
  snapshot_sha256: 6085ed9c25fd583672d2ee77c737950e7e433aec25bb8e8914521f9dff1d9398
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0015454-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015454
  accessed_at: '2026-12-12T14:11:59.313035Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. This active-transport
    molecular function is broader than proton transport. Use the canonical label and
    specify proton pumping in graph context. Do not transfer the protein registry
    electronic ion-channel annotation as the pump function.
  snapshot_sha256: 345f821f1f002aba6447d8a99c4cd727f5c23aeedfcfbc58a81bd6b0b1c3033d
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0046933-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0046933
  accessed_at: '2026-12-12T14:11:59.313871Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. The reference
    definition supplies gradient-driven rotational ATP synthesis. Its five-out/four-in
    proton expression is not a measured or universal H+/ATP ratio for the selected
    proteorhodopsin expression systems.
  snapshot_sha256: 2df03ac15c77dc5ef2d3d965713a6249462d5f19dbe47040837d8f9aa6f17977
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T14:11:59.314698Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. Formula, formal charge and available structure fields establish reference
    species; no measured intracellular speciation or Mg coordination is asserted.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T14:11:59.315491Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. Formula, formal charge and available structure fields establish reference
    species; no measured intracellular speciation or Mg coordination is asserted.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-14
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T14:11:59.316210Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. Formula, formal charge and available structure fields establish reference
    species; no measured intracellular speciation or Mg coordination is asserted.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T14:11:59.317092Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. Formula, formal charge and available structure fields establish reference
    species; no measured intracellular speciation or Mg coordination is asserted.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T14:11:59.317942Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. Formula, formal charge and available structure fields establish reference
    species; no measured intracellular speciation or Mg coordination is asserted.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T14:11:59.318719Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. Formula, formal charge and available structure fields establish reference
    species; no measured intracellular speciation or Mg coordination is asserted.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-18
  kind: database
  reference: source:ols:GO0045259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-12T14:11:59.319440Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. This term denotes the F-type ATP synthase complex. Registry identity
    does not establish the exact host subunit genotype or assay-specific coupling
    stoichiometry.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: source-19
  kind: database
  reference: source:ols:GO0015986-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-12T14:11:59.319984Z'
  support: context_only
  summary: Reused native identity snapshot inspected; original, content-addressed
    object, library record and receipt hashes reverified. Original retrieval date
    retained. The process is driven by proton motive force. Do not use the definition
    wording to reverse this causal direction; the selected primary experiments establish
    the gradient-to-ATP branch.
  snapshot_sha256: cdf49bae5592991e0fa74aff7895310568601c55994a43d22c3a58de9dab296c
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Preserved trait identity with a bounded definition
  outcome: supported
  summary: Identifier, parent, synonym, mapping status and graph ID are preserved.
    The definition now states the supported retinal-dependent pump mechanism without
    an unassessed prevalence claim. The trait is distinct from the pumping process
    and PMF state. The whole-cell NAD(P)H-negative edge was removed because the selected
    evidence does not establish that universal limitation.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-2
  - source-1
- assessment_id: protein-function-and-grounding
  area: grounding
  topic: Protein, active transport and chemical identities
  outcome: supported
  summary: The proteorhodopsin protein is separated from GO0015454 active transport,
    the pumping process and the ATP-synthase complex/function/process. GO0015454 is
    broader than proton transport and retains its canonical label. Q9F7P4 entry99/sequence1
    is an EBAC31A08 reference, not the sequence identity of every recombinant system.
    Its electronic ion-channel annotation is rejected as the pump function. Blh remains
    a reviewed taxon-agnostic label-only protein role. CHEBI17898 exactly identifies
    all-trans-retinal; CHEBI15035 is retained only as a rejected broader candidate.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-3
  - source-10
  - source-18
  - source-11
  - source-19
  - source-9
  - source-8
- assessment_id: pump-and-motive-force
  area: graph
  topic: Direct pump evidence with separate readouts
  outcome: supported
  summary: Edges from proteorhodopsin to pr_light_driven_transport_activity, its retinal/light
    dependencies, proton_pumping and proton_motive_force are supported by recombinant
    functional expression. External acidification and right-side-out-vesicle TPP uptake
    establish different components of the evidence. No universal pH-dependent direction,
    native SAR86 growth or exact retinal-residue relay is asserted. METPO1007500 remains
    a repository proposal grounding for the PMF state.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-2
  - source-1
  - source-3
- assessment_id: retinal-cleavage-chemistry
  area: graph
  topic: Explicit Blh function and balanced retinal synthesis
  outcome: supported
  summary: The pr_blh_protein branch separates protein from pr_blh_cleavage_activity
    and its beta-carotene/dioxygen inputs and two all-trans-retinal products. The
    complete Kim2009 abstract supports central cleavage and oxygen originating from
    molecular oxygen. The atom/charge balance uses verified reference formulas; detailed
    oxygen-origin assay methods are not invented. Biosynthesis is not universal because
    the original pump experiment supplied retinal externally.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-5
  - source-2
  - source-7
  - source-17
  - source-9
- assessment_id: atp-synthesis-coupling
  area: graph
  topic: ATP-pool evidence replaces a model-caption citation
  outcome: supported
  summary: The PMF-to-pr_atp_synthase_activity branch uses Martinez2007 ATP-pool measurements
    and CCCP/DCCD perturbations in environmental-fosmid expression hosts. This is
    cellular inhibitor evidence, not an ATP-synthase deletion or purified reconstitution.
    The chemical projection consumes ADP3−, hydrogenphosphate and one hydron and produces
    ATP4− and water. Atoms and charge balance; transferred proton number, Mg coordination,
    photon/ATP ratio and gross synthesis flux remain unspecified.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-1
  - source-11
  - source-19
  - source-16
  - source-15
  - source-12
  - source-13
- assessment_id: conditional-motor-and-growth
  area: evidence
  topic: Distinct physiological systems and outcomes
  outcome: supported
  summary: The PMF-to-pr_flagellar_rotation edge retains Walter2007 impaired-respiration
    conditions and its motor-based reporter. ATP synthesis in that paper is a model
    component, not a measured ATP output. The MED134 canonical example now cites Kimura2011
    conditional low-carbon growth and retinal-inhibition evidence together with a
    sodium-linked metabolic contribution. It neither attributes growth to PR alone
    nor treats inhibition as a PR-gene knockout; the unrelated Pelagibacter note was
    removed.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-4
  - source-6
- assessment_id: evidence-boundaries
  area: evidence
  topic: Primary inspection scope and open mechanisms
  outcome: supported
  summary: Two full native PDFs and their figures were visually inspected; Martinez2007
    text and captions were read without figure pixels. Kim2009 and Kimura2011 remain
    complete-abstract evidence. Failed challenge/XML responses were rejected, existing
    provider prose remains discovery context, and the unchanged synonym source was
    not newly authenticated. Native-host budgets, pH-dependent transport, detailed
    photocycle steps and growth mechanisms remain explicit discussion topics.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-2
  - source-1
  - source-4
  - source-5
  - source-6
- assessment_id: source-integrity-and-validation
  area: provenance
  topic: Verified sources and completed maintained checks
  outcome: supported
  summary: Nineteen source objects and23 exact excerpt occurrences were verified,
    with per-source quotation occurrence totals within25 words. Guarded mutation,
    append-only history,18 maintained validation/regeneration commands, the live protein
    check and exact-source QC passed. Rendered graph fields, definition indexes and
    search data agree with the record; unrelated protein-audit uses are preserved.
    Drive publication remains pending and this is author self-review.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - source-2
  - source-1
  - source-4
  - source-5
  - source-6
  - source-3
findings: []
actions: []
links:
- research/proteorhodopsin-phototrophy-causal-research-2026-12-12.md
- research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
- history/records/proteorhodopsin_phototrophy/2026-12-12T141639Z-codex-12f055.yaml
limitations:
- Author self-review; no independent or human scientific sign-off.
- The EBAC31A08 pump, environmental alphaproteobacterial fosmids, Walter recombinant
  motor system, purified66A03 Blh and MED134 growth assays are distinct contexts.
- No universal pH-dependent transport direction, growth benefit, carbon fixation,
  whole-cell reducing-equivalent limitation, photon/ATP ratio or H+/ATP ratio is asserted.
- The formal ATP-synthesis chemical projection omits transported protons, Mg coordination
  and complete cellular energy budgets; measured ATP accumulation is a net pool change.
- Kim2009 and Kimura2011 were inspected as complete native abstracts; detailed Methods
  and figures remain unavailable.
- Beja2000 and Walter2007 native PDFs and figures were visually inspected. Martinez2007
  text and captions were read without inspecting figure pixels. Supplements and raw
  data were not assessed.
- The unchanged synonym source and every historical provider-report citation were
  not newly authenticated. Existing provider output is discovery context only.
- Detailed photocycle and residue-relay mechanisms, native-host energetic budgets
  and organism-matched growth mechanisms remain open discussion topics.
- Nineteen source objects are verified in the local shared-library store, with Drive
  publication pending. Retained provider budget and publication failures were not
  bypassed.
tags:
- microbiology
- proteorhodopsin
- phototrophy
- reaction-chemistry
- primary-evidence
```
