# Photokinesis: conditional proteorhodopsin motor support

- Review: 20261212T230809Z-photokinesis-conditional-proteorhodopsin
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T22:12:58Z
- Finished UTC: 2026-12-12T23:08:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the conditional recombinant proteorhodopsin-to-motor mechanism and a separately sourced native AJ10 speed phenotype. Preserve protein-reference identity, respiratory controls, distinct motility readouts and unresolved alternative routes.

## Scope And Provenance

Complete representative graph, definition/source, canonical example, versioned protein reference, evidence, discussion, history and affected generated products.

Selection: One complete physiology record, not sampled edges or a bulk cohort.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b089dced236fbce7324e6ef787ad5a72f5cded6d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000587 | data/traits/physiology/photokinesis.yaml | maintained | photokinesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000587 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000587 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000587 | Public review inputs match the exact committed regular-file blobs. |
| derived-products | passed | True | traitmech:000587 | Graph/search fields and unchanged definition text agree across record and rendered indexes. Unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000587 | Twelve originals and immutable local library records verified; publication pending is not shared. |
| candidate-science | passed | True | traitmech:000587 | Fifteen exact evidence occurrences and full graph, predicate, anchor and grounding audits passed. |
| focused-uniprot | passed | True | traitmech:000587 | Reviewed Q9F7P4 passed the maintained live audit. Its EBAC31A08 identity does not authenticate the Walter construct or establish donor-organism photokinesis. |

## Scientific And Domain Assessments

### Speed response with concurrent orientation behaviors

identity: supported. Targets: traitmech:000587.

The definition, citation, parent, identifier and PROPOSED status remain unchanged. Rechecked CE2205 observations distinguish anoxic/sulfidic speed dependence from tested oxic nonresponse and separate phobic migration. The complete algal abstract distinguishes red and blue regimes while only inferring rhodopsin participation. A speed response neither requires direction sensing nor excludes coexisting taxis.

### Retinal-dependent active transport and motive force

graph: supported. Targets: traitmech:000587.

Beja heterologous cells and vesicles support the protein-to-function-to-pumping decomposition, retinal requirement and proton electrochemical-potential generation. Figure 4A/B, not Figure 5, contains the transport and potential results; Figure 5 is photocycle spectroscopy. No modeled residue relay, chromophore consumption per proton, universal pumping direction or complete cellular energy budget is asserted.

### Conditional rotation and swimming responses

graph: supported. Targets: traitmech:000587.

Walter supports green-light motor and swimming responses during respiratory impairment in recombinant RP437 DE3 delta-cheY. PR-negative and unimpaired-respiration controls, oxygen depletion and CCCP constrain the coupled interpretation. PMF is a motor-based readout, not an independent voltage or ATP assay. Tethered rotation and free swimming remain distinct; Figure 1 is one illustrated track, and Figure 3 cell-level counts are not independent culture replication.

### AJ10 phenotype without transfer of the pump mechanism

evidence: supported. Targets: traitmech:000587.

Xu main XML Results/Figure 1D support white/blue speed enhancement in AJ10 and the main Methods identify Aja River provenance. Three biological replicate means underlie the statistical comparisons. Taxonomy separately verifies species-level Vibrio cholerae, not a strain-specific authenticated genome. This native exemplar is not assigned the recombinant proteorhodopsin mechanism, and its spectral response is not generalized across strains.

### Taxon-agnostic family and exact reference boundaries

grounding: supported. Targets: traitmech:000587.

Reviewed Q9F7P4 entry 99/sequence 1 identifies EBAC31A08 proteorhodopsin, with primary pump evidence and a native taxon pair. It is not claimed identical to the Walter construct or evidence of donor-organism locomotion. The family, active-transport function, all-trans-retinal and proposed PMF state retain distinct identities. The protein source taxon need not equal the native phenotype exemplar.

### Signaling and archaeal energy-coupling gaps

completeness: supported. Targets: traitmech:000587.

AJ10 genetic and cAMP rescue results remain context pending exact CyaA mapping and downstream identity; the empty AJ10 query is not exhaustive absence. No named antiporter or direct cAMP-motor edge is invented. The Xu caption/prose recovery-half-time discrepancy remains unresolved. Streif supports ATP dependence while explicitly leaving direct ATP versus an ATP-generated nonproton gradient open. The separate earlier dissertation cannot substitute for the later experiment.

### Originals, extracted text and unavailable material

completeness: supported. Targets: traitmech:000587.

Both complete five-page Beja/Walter PDFs were visually reviewed. Xu main native XML and captions were read, but its original PDF, SI and raw data were unavailable. CE2205 is a preserved publisher text extraction without original figure pixels. The complete algal and Streif abstracts do not supply full Methods. Selected dissertation pages and context are explicitly bounded. Failed bodies and the final shared-library lookup results remain separate from scientific evidence.

### Guarded curation, retained sources and complete products

provenance: supported. Targets: traitmech:000587.

All ten represented edges and fifteen evidence occurrences were assessed. Twelve selected source objects and immutable local library records accompany the guarded curation event and append-only history. Maintained regeneration, focused protein audit, exact product verification and full source-commit QC passed. Pending publication is not shared. Prior CBORG and Elsevier failures were respected without retries or policy changes; no paid research or independent sign-off is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1073/pnas.2530860123; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13079933/fullTextXML | supports | Primary XML front matter, abstract, significance, complete Introduction, Results sections s2-s6 with all five main captions, Discussion, the main Methods bacterial-strain subsection, data-availability statement and reference 15 were read. Main figure pixels, original PDF, supplementary Methods/Figures/Movies, repository data files and cited primary papers were not inspected through this source. Most experimental procedures are explicitly deferred to the supplement. |
| source-2 | DOI:10.1073/pnas.2530860123; https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A666%29%20AND%20%28AJ10%29&amp;format=json&amp;size=500 | context_only | The complete native UniProt JSON response to taxonomy_id:666 AND AJ10 was inspected. It contains an empty results list. This is an exact-query coverage gap, not proof that no AJ10 sequence exists in UniProt or other databases; annotation synonyms, unindexed deposits and the paper supplement remain possible routes. |
| source-3 | source:ols:NCBITaxon666-json; https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A666 | context_only | Native single-term identity, current label, active status, species rank and alternative identifiers inspected. The species identifier is not an AJ10-specific taxon, genome or culture-deposit authentication; AJ10 phenotype/provenance must remain tied to the primary paper. |
| source-4 | DOI:10.1016/j.jmb.2008.08.057; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18786541%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete Europe PMC native core record and complete primary abstract inspected, including identity, bibliographic fields, abstract and full-text availability. The journal Methods, figures, detailed replication and source strain are unavailable in this object. The separately selected Staudinger dissertation remains a distinct primary source, not a recovered version of this journal article. |
| source-5 | DOI:10.5282/edoc.9276; https://edoc.ub.uni-muenchen.de/9276/1/Staudinger_Wilfried.pdf | supports | Original 190-page dissertation identity verified against the institutional MD5. Title/declaration pages and printed pages18 and77 (PDF pages1,2,32,91) were visually inspected; contents, the local photokinesis passages and surrounding conclusion were read from retained extraction. The remainder of the thesis, its primary biogenesis/chemotaxis experiments, cited Bibikov figures and unpublished experiments were not assessed. This is selected historical context, not full scientific review of the dissertation. |
| source-6 | DOI:10.1016/S0176-1617(00)80045-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A12090268%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC core record and primary abstract inspected. Full journal Methods, figures, source strain and detailed replication are unavailable in this object. Velocity and gravitaxis are distinct readouts; rhodopsin involvement is the authors' inference, not direct perturbation of an identified molecular sequence. |
| source-7 | DOI:10.1128/AEM.67.12.5410-5419.2001; https://journals.asm.org/doi/full/10.1128/aem.67.12.5410-5419.2001 | supports | Publisher HTML text extraction through the OpenAI web tool: complete main text, Methods, Results, Discussion and figure captions at lines73-273 read, including Fig2A/B. No original publisher HTML/PDF, figure pixels or underlying tracks acquired. Native EuropePMC XML returnedHTTP500 with its failed body retained; this extraction is a distinct provider artifact. |
| source-8 | doi:10.1126/science.289.5486.1902; https://hahana.soest.hawaii.edu/cmoreserver/summercourse/2012/documents/delong_06-07-12/bejascirhodop.pdf | supports | All five original PDF pages1902–1906 were rendered and visually read, including the complete target article, Figures1–5 and experimental notes17/20/34. Native layout text was checked as a search aid. The beginning of page1902 contains the preceding article references and the end of page1906 begins a different article; these incidental adjacent materials are preserved in the original PDF but excluded from the scientific assessment. Raw experimental data and cited external protocols were not independently inspected. Title/authors/journal/pages/date match the selected primary PubMed identity; the DOI is bibliographic identity, not a claim that a DOI string is printed inside this2000 PDF. |
| source-9 | source:uniprot:Q9F7P4-json; https://rest.uniprot.org/uniprotkb/Q9F7P4.json | context_only | Native accession, reviewed status, entry/sequence versions, taxon, recommended protein name, sequence length and residue231, function/subcellular/PTM comments, signal and modified-residue features, all GO/InterPro cross-references and bibliography titles/identifiers were inspected. Linked InterPro/GO pages and all cited papers were not thereby inspected; bibliography entries are discovery leads only. |
| source-10 | doi:10.1073/pnas.0611035104; https://liphardtlab.stanford.edu/pdfs/EColi.pdf | supports | All five original author-hosted PDF pages2408–2412 were rendered and visually read, including all three figures, captions, main text, Methods and references. Native text extraction was used as a search/identity aid. Supporting-information text, figures, tables, movies and raw data were not inspected. The rejected PMC HTML challenge and failed Europe PMC XML request remain separate failures. |
| source-11 | source:ols:CHEBI17898-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17898 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. The definition specifies all four exocyclic double bonds as trans; use this exact identity for the all-trans-retinal chromophore and formal cleavage product. |
| source-12 | source:ols:GO0015454-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015454 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. This active-transport molecular function is broader than proton transport. Use the canonical label and specify proton pumping in graph context. Do not transfer the protein registry electronic ion-channel annotation as the pump function. |

## Limits And Additional Notes

- Author self-review; no independent scientific sign-off, paid research, delegation, PR, merge or mapping-status promotion.
- Photokinesis denotes light-dependent locomotion-speed change. The represented increase does not imply that every response increases speed or that phototaxis, phobic responses and photokinesis are mutually exclusive.
- The Beja EBAC31A08 pump and Walter recombinant SAR86 variant are distinct assays. Q9F7P4 is the reviewed entry99/sequence1 pump reference from taxon133804, not authenticated Walter-construct identity or proof of native EBAC31A08 swimming. Both complete five-page original PDFs were visually inspected; adjacent non-target article material in Beja was excluded.
- Beja Figure4A/B measures whole-cell proton transport and right-side-out-vesicle electrical potential; Figure5 measures photocycle spectroscopy. Methods notes17/20 concern expression/vesicles, whereas note34 concerns flash photolysis. Residue-transfer assignments from structural modeling are not direct mechanistic edges.
- Walter uses engineered RP437 DE3 delta-cheY and separately measures free swimming and tethered rotation during azide inhibition or oxygen depletion. PR-negative and tested unimpaired-respiration controls constrain the response; CCCP abolishes movement without light rescue. PMF is inferred through the motor readout. ATP synthesis and pump backpressure are model components, not measured branches.
- Walter Figure1 illustrates one trajectory; its time samples are not population replication. Figure3 n=5–14 or5–6 denotes cells with within-cell normalization, not stated independent culture replicates. Supporting information, movies, raw trajectories and complete construct sequences remain uninspected.
- The native AJ10 exemplar comes from Xu main XML Results/Figure1D and the main Methods strain provenance. NCBITaxon666 is species-level Vibrio cholerae, not an AJ10-specific strain authentication. The reported white/blue speed response and Aja River provenance are not generalized to other strains. The original1985 isolation paper was inspected only as bibliographic metadata; detailed optical/culture procedures are deferred to unavailable SI.
- Xu main XML text and figure captions were inspected; original PDF/figure pixels, supplementary files and raw Mendeley data were not acquired. Genetic cAMP rescue evidence is retained as context pending exact AJ10 CyaA identity and downstream mapping. The empty AJ10 UniProt query is not global absence. No named antiporter, direct cAMP-motor interaction or definitive flavin identity is asserted. Figure4 recovery-half-time caption2.1min and prose approximately3min differ, so neither number is propagated.
- The CE2205 publisher extraction covers main text, Methods, Results, Discussion and captions, not original HTML/PDF or figure pixels. Upper-water-column exponential cells with sulfur inclusions exclude bottom aggregates; two-dimensional tracks and fixed visible:near-IR ratio1:8.3 constrain interpretation. Fig2 n5 is not stated independent culture replication. The oxygen/sulfide-specific response is retained without assigning unverified natural-isolate history or converting discussion-level ATP buffering into demonstrated edges.
- The complete Chlamydomonas primary abstract distinguishes red and blue response regimes; rhodopsin involvement remains inferential, with full Methods and strain unavailable. The complete Streif abstract supports ATP-dependent archaeal motility but leaves direct ATP versus an ATP-generated nonproton gradient open. The distinct Staudinger dissertation states relevant experiments were underway; it is not the later journal result. Only dissertation title/declaration/context pages1,2,32,91 and selected text were reviewed, not the entire190-page thesis.
- Native Xu OA lookup returned404 without a retained body; supplementary retrieval timed out without a body; the original-PDF route returned403 with failed HTML retained; Mendeley returned403 with failed text retained; the gracile XML route returned500 with failed body retained. Browser challenges were not executed. No source-access failure is evidence of biological absence. Library pins, timeouts and policy were unchanged.
- 12 selected source objects and immutable local library records verified; 12 publication receipts remain pending. Pending is not shared. Prior CBORG Tavily/Valency/Context7 budget failures and Elsevier429 were respected without retries.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T230809Z-photokinesis-conditional-proteorhodopsin
kind: record
repository: culturebotai/TraitMech
title: 'Photokinesis: conditional proteorhodopsin motor support'
started_at: '2026-12-12T22:12:58Z'
finished_at: '2026-12-12T23:08:09Z'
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
summary: Assess the conditional recombinant proteorhodopsin-to-motor mechanism and
  a separately sourced native AJ10 speed phenotype. Preserve protein-reference identity,
  respiratory controls, distinct motility readouts and unresolved alternative routes.
source:
  git_revision: b089dced236fbce7324e6ef787ad5a72f5cded6d
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: 8ad8644a99c7b2e900b4b69ec321b0e152f38710309c251b9a71faedab9fa709
    role: context
  - path: app/dashboard/priority.json
    sha256: 3d9dcfccf9b8720393153a0091a611a3b488f8d81826da1b8d48b6c76328aea9
    role: context
  - path: app/discussions/data.js
    sha256: 47935d6b5a8b638c7f7180a051451396e1c4db838c8d5c6c0d49a9081c92a44f
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
    sha256: b6d5606d9080c0e5c692f24cb457447ee1b5e9089a02d295d014d312366ac2ad
    role: context
  - path: data/traits/physiology/photokinesis.yaml
    sha256: 287b283272c4a626b6c3e6cb88ef056855aca1c5da1765e7cbdd9525179e417c
    role: target
  - path: data/traits/physiology/phototaxis.yaml
    sha256: 84c948f9ac1cb28fe433148d24462b6e44f51b7c864bf96b431cd48271bd1f18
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
  - path: history/records/photokinesis/2026-12-12T224947Z-codex-a282c6.yaml
    sha256: 2c94aecde8749fe81c8b882753dbf06e90669ca269ccba20f3b9391c93d4a817
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: mappings/trait_exact_match_review.tsv
    sha256: 448450df495cc65e8dcbe419ba6d761d0beb0fe01a9ae3130316102290324f2d
    role: context
  - path: pages/browse.html
    sha256: f3dd1515ca58025e5d59a01b66f79a2c1d57bf38a764b049296144aece0aad97
    role: context
  - path: pages/category/physiology.html
    sha256: aaba4b2e280d0d19cfb3cc41091296a96829baf617690f8d2beb365747e446fd
    role: context
  - path: pages/data/traits.json
    sha256: 11d5e1e74ad869a8950e21408d9cb59c9966ada5fb5bb6be465caaae30ba6994
    role: context
  - path: pages/traits/physiology/photokinesis.html
    sha256: 434899f3699903ceaf63ac9090d23fc3b0ec76a61280bd34040655008310f1cb
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f3aa03d36b4ea8fd0bd4f2845c3c71435a91ffaae4b9e6bc34f2a86edb9a1f62
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: aa87f19e0475608dec4bf7c36aa3288c28e4e72a701714875549c1f933c75927
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: fcac38a1877bf8b6cd0191613cef2619a834eb84f87ab11ae9ad4003f2302274
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ee61d5bd2adc22228943623324d53911ade9d3bfa15b09165d7f2818150b01de
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 1c45e115fd649c32207cdcdbf786c15ba9fa805f0d95f63bd7cc5a459a5bf74d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9fda5cf2bed387c57faa36ab90aa01061a296a5b7e6fc9250cc73eba22e3026b
    role: context
  - path: research/photokinesis-causal-research-2026-12-12.md
    sha256: 613a65b64306870865ad55301d0542612a21124f1b0ad9d70dc5e0d02180f336
    role: context
  - path: research/photokinesis-causal-sources-2026-12-12.json
    sha256: a6fa8bf1cd5f18f7f973dd93a4739aaab9d16c9ae8e06d8a39b0c1548c17b8cd
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-research-2026-12-12.md
    sha256: 19fd73e9f7e7d5c2559ebf673112302de56b4ae765efd40d41f22e2052fb4f8b
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
    sha256: 1b21f60e8912ac87621283d7b54c77da8532db725b170729ca052460b35ae0e0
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
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000587
  path: data/traits/physiology/photokinesis.yaml
  label: photokinesis
  kind: maintained
  ownership_note: Authorized guarded curation of one physiology record; broad definition,
    identifier, hierarchy and PROPOSED disposition retained.
scope:
  description: Complete representative graph, definition/source, canonical example,
    versioned protein reference, evidence, discussion, history and affected generated
    products.
  selection: One complete physiology record, not sampled edges or a bulk cohort.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000587
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other photokinesis implementations
    reason: The recombinant realization does not exhaust bacterial signaling, algal
      responses or archaeal energy coupling.
  - target: Uninspected source material
    reason: Xu and Walter supplementary material, raw datasets, the Xu original PDF/figure
      pixels and the complete Streif journal article remain uninspected.
  - target: Global mapping owners
    reason: Family, function, chemical and motive-force identities retain existing
      owners and the locked ontology snapshot.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000587
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000587
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match the exact committed regular-file blobs.
  target_ids:
  - traitmech:000587
  command: uv run --offline python .temp/causal-20261210/inspect_pkine_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Graph/search fields and unchanged definition text agree across record and
    rendered indexes. Unrelated protein uses, mapping owners and ontology lock are
    preserved.
  target_ids:
  - traitmech:000587
  command: uv run --offline python .temp/causal-20261210/verify_pkine_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twelve originals and immutable local library records verified; publication
    pending is not shared.
  target_ids:
  - traitmech:000587
  command: uv run --offline python .temp/causal-20261210/verify_pkine_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Fifteen exact evidence occurrences and full graph, predicate, anchor and
    grounding audits passed.
  target_ids:
  - traitmech:000587
  command: uv run --offline python .temp/causal-20261210/check_pkine_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Reviewed Q9F7P4 passed the maintained live audit. Its EBAC31A08 identity
    does not authenticate the Walter construct or establish donor-organism photokinesis.
  target_ids:
  - traitmech:000587
  command: uv run --offline python .temp/causal-20261210/run_pkine_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1073/pnas.2530860123
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13079933/fullTextXML
  accessed_at: '2026-12-12T22:47:04.100286Z'
  support: supports
  summary: Primary XML front matter, abstract, significance, complete Introduction,
    Results sections s2-s6 with all five main captions, Discussion, the main Methods
    bacterial-strain subsection, data-availability statement and reference 15 were
    read. Main figure pixels, original PDF, supplementary Methods/Figures/Movies,
    repository data files and cited primary papers were not inspected through this
    source. Most experimental procedures are explicitly deferred to the supplement.
  snapshot_sha256: 6db061ee8bd9f5fe8fd604501e728109407eb47bf42ce03a70ca478be2dd39dc
- evidence_id: source-2
  kind: database
  reference: DOI:10.1073/pnas.2530860123
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A666%29%20AND%20%28AJ10%29&format=json&size=500
  accessed_at: '2026-12-12T22:47:04.101803Z'
  support: context_only
  summary: The complete native UniProt JSON response to taxonomy_id:666 AND AJ10 was
    inspected. It contains an empty results list. This is an exact-query coverage
    gap, not proof that no AJ10 sequence exists in UniProt or other databases; annotation
    synonyms, unindexed deposits and the paper supplement remain possible routes.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-3
  kind: database
  reference: source:ols:NCBITaxon666-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A666
  accessed_at: '2026-12-12T22:47:04.102548Z'
  support: context_only
  summary: Native single-term identity, current label, active status, species rank
    and alternative identifiers inspected. The species identifier is not an AJ10-specific
    taxon, genome or culture-deposit authentication; AJ10 phenotype/provenance must
    remain tied to the primary paper.
  snapshot_sha256: 10fe1c5efba4f23194b6fae16df6238e63b9d6da882c1704e9b5b56140171f91
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1016/j.jmb.2008.08.057
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18786541%20AND%20SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T22:47:04.103488Z'
  support: supports
  summary: Complete Europe PMC native core record and complete primary abstract inspected,
    including identity, bibliographic fields, abstract and full-text availability.
    The journal Methods, figures, detailed replication and source strain are unavailable
    in this object. The separately selected Staudinger dissertation remains a distinct
    primary source, not a recovered version of this journal article.
  snapshot_sha256: c99273a38a872f085daf32f234ea6d2034a09ab36ed58f2d37df473ac988336d
- evidence_id: source-5
  kind: primary_source
  reference: DOI:10.5282/edoc.9276
  locator: https://edoc.ub.uni-muenchen.de/9276/1/Staudinger_Wilfried.pdf
  accessed_at: '2026-12-12T22:47:04.193534Z'
  support: supports
  summary: Original 190-page dissertation identity verified against the institutional
    MD5. Title/declaration pages and printed pages18 and77 (PDF pages1,2,32,91) were
    visually inspected; contents, the local photokinesis passages and surrounding
    conclusion were read from retained extraction. The remainder of the thesis, its
    primary biogenesis/chemotaxis experiments, cited Bibikov figures and unpublished
    experiments were not assessed. This is selected historical context, not full scientific
    review of the dissertation.
  snapshot_sha256: 1397dff6f50dbe2e862ee84c14ed3f0735e83b8108920316b3a3410f7cd214cd
- evidence_id: source-6
  kind: primary_source
  reference: DOI:10.1016/S0176-1617(00)80045-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A12090268%20AND%20SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T22:47:04.194101Z'
  support: supports
  summary: Complete native Europe PMC core record and primary abstract inspected.
    Full journal Methods, figures, source strain and detailed replication are unavailable
    in this object. Velocity and gravitaxis are distinct readouts; rhodopsin involvement
    is the authors' inference, not direct perturbation of an identified molecular
    sequence.
  snapshot_sha256: 3bd0b41347504bf9bb403a236cac7114bbe8a4ed0d3c813e24773d83bce351b5
- evidence_id: source-7
  kind: primary_source
  reference: DOI:10.1128/AEM.67.12.5410-5419.2001
  locator: https://journals.asm.org/doi/full/10.1128/aem.67.12.5410-5419.2001
  accessed_at: '2026-12-12T22:47:04.195042Z'
  support: supports
  summary: 'Publisher HTML text extraction through the OpenAI web tool: complete main
    text, Methods, Results, Discussion and figure captions at lines73-273 read, including
    Fig2A/B. No original publisher HTML/PDF, figure pixels or underlying tracks acquired.
    Native EuropePMC XML returnedHTTP500 with its failed body retained; this extraction
    is a distinct provider artifact.'
  snapshot_sha256: 18c1065ddee0f605c3639dd253d3e7e8182a4ca149dabe9d2e9e4a63f7a53eab
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1126/science.289.5486.1902
  locator: https://hahana.soest.hawaii.edu/cmoreserver/summercourse/2012/documents/delong_06-07-12/bejascirhodop.pdf
  accessed_at: '2026-12-12T22:47:04.197596Z'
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
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Q9F7P4-json
  locator: https://rest.uniprot.org/uniprotkb/Q9F7P4.json
  accessed_at: '2026-12-12T22:47:04.198178Z'
  support: context_only
  summary: Native accession, reviewed status, entry/sequence versions, taxon, recommended
    protein name, sequence length and residue231, function/subcellular/PTM comments,
    signal and modified-residue features, all GO/InterPro cross-references and bibliography
    titles/identifiers were inspected. Linked InterPro/GO pages and all cited papers
    were not thereby inspected; bibliography entries are discovery leads only.
  snapshot_sha256: a6287e4cd136d5166691a9f5fab76e6f9524ed077e51926d4b7df4f1e67bcf26
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1073/pnas.0611035104
  locator: https://liphardtlab.stanford.edu/pdfs/EColi.pdf
  accessed_at: '2026-12-12T22:47:04.213101Z'
  support: supports
  summary: All five original author-hosted PDF pages2408–2412 were rendered and visually
    read, including all three figures, captions, main text, Methods and references.
    Native text extraction was used as a search/identity aid. Supporting-information
    text, figures, tables, movies and raw data were not inspected. The rejected PMC
    HTML challenge and failed Europe PMC XML request remain separate failures.
  snapshot_sha256: 47e3fce8315b9e7cfab8220f17491054b16abd6fcf78b76db30462c97597c120
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI17898-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17898
  accessed_at: '2026-12-12T22:47:04.214302Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. The definition
    specifies all four exocyclic double bonds as trans; use this exact identity for
    the all-trans-retinal chromophore and formal cleavage product.
  snapshot_sha256: 6085ed9c25fd583672d2ee77c737950e7e433aec25bb8e8914521f9dff1d9398
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0015454-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015454
  accessed_at: '2026-12-12T22:47:04.214900Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. This active-transport
    molecular function is broader than proton transport. Use the canonical label and
    specify proton pumping in graph context. Do not transfer the protein registry
    electronic ion-channel annotation as the pump function.
  snapshot_sha256: 345f821f1f002aba6447d8a99c4cd727f5c23aeedfcfbc58a81bd6b0b1c3033d
assessments:
- assessment_id: identity-and-phenotype
  area: identity
  topic: Speed response with concurrent orientation behaviors
  outcome: supported
  summary: The definition, citation, parent, identifier and PROPOSED status remain
    unchanged. Rechecked CE2205 observations distinguish anoxic/sulfidic speed dependence
    from tested oxic nonresponse and separate phobic migration. The complete algal
    abstract distinguishes red and blue regimes while only inferring rhodopsin participation.
    A speed response neither requires direction sensing nor excludes coexisting taxis.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-7
  - source-6
- assessment_id: pump-mechanism
  area: graph
  topic: Retinal-dependent active transport and motive force
  outcome: supported
  summary: Beja heterologous cells and vesicles support the protein-to-function-to-pumping
    decomposition, retinal requirement and proton electrochemical-potential generation.
    Figure 4A/B, not Figure 5, contains the transport and potential results; Figure
    5 is photocycle spectroscopy. No modeled residue relay, chromophore consumption
    per proton, universal pumping direction or complete cellular energy budget is
    asserted.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-8
  - source-11
  - source-12
- assessment_id: motor-and-speed
  area: graph
  topic: Conditional rotation and swimming responses
  outcome: supported
  summary: Walter supports green-light motor and swimming responses during respiratory
    impairment in recombinant RP437 DE3 delta-cheY. PR-negative and unimpaired-respiration
    controls, oxygen depletion and CCCP constrain the coupled interpretation. PMF
    is a motor-based readout, not an independent voltage or ATP assay. Tethered rotation
    and free swimming remain distinct; Figure 1 is one illustrated track, and Figure
    3 cell-level counts are not independent culture replication.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-10
- assessment_id: native-canonical-example
  area: evidence
  topic: AJ10 phenotype without transfer of the pump mechanism
  outcome: supported
  summary: Xu main XML Results/Figure 1D support white/blue speed enhancement in AJ10
    and the main Methods identify Aja River provenance. Three biological replicate
    means underlie the statistical comparisons. Taxonomy separately verifies species-level
    Vibrio cholerae, not a strain-specific authenticated genome. This native exemplar
    is not assigned the recombinant proteorhodopsin mechanism, and its spectral response
    is not generalized across strains.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-1
  - source-3
- assessment_id: protein-and-grounding
  area: grounding
  topic: Taxon-agnostic family and exact reference boundaries
  outcome: supported
  summary: Reviewed Q9F7P4 entry 99/sequence 1 identifies EBAC31A08 proteorhodopsin,
    with primary pump evidence and a native taxon pair. It is not claimed identical
    to the Walter construct or evidence of donor-organism locomotion. The family,
    active-transport function, all-trans-retinal and proposed PMF state retain distinct
    identities. The protein source taxon need not equal the native phenotype exemplar.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-9
  - source-8
  - source-12
  - source-11
  - source-3
- assessment_id: alternative-routes
  area: completeness
  topic: Signaling and archaeal energy-coupling gaps
  outcome: supported
  summary: AJ10 genetic and cAMP rescue results remain context pending exact CyaA
    mapping and downstream identity; the empty AJ10 query is not exhaustive absence.
    No named antiporter or direct cAMP-motor edge is invented. The Xu caption/prose
    recovery-half-time discrepancy remains unresolved. Streif supports ATP dependence
    while explicitly leaving direct ATP versus an ATP-generated nonproton gradient
    open. The separate earlier dissertation cannot substitute for the later experiment.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-5
  - source-6
- assessment_id: source-access
  area: completeness
  topic: Originals, extracted text and unavailable material
  outcome: supported
  summary: Both complete five-page Beja/Walter PDFs were visually reviewed. Xu main
    native XML and captions were read, but its original PDF, SI and raw data were
    unavailable. CE2205 is a preserved publisher text extraction without original
    figure pixels. The complete algal and Streif abstracts do not supply full Methods.
    Selected dissertation pages and context are explicitly bounded. Failed bodies
    and the final shared-library lookup results remain separate from scientific evidence.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-8
  - source-10
  - source-1
  - source-7
  - source-6
  - source-4
  - source-5
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded curation, retained sources and complete products
  outcome: supported
  summary: All ten represented edges and fifteen evidence occurrences were assessed.
    Twelve selected source objects and immutable local library records accompany the
    guarded curation event and append-only history. Maintained regeneration, focused
    protein audit, exact product verification and full source-commit QC passed. Pending
    publication is not shared. Prior CBORG and Elsevier failures were respected without
    retries or policy changes; no paid research or independent sign-off is claimed.
  target_ids:
  - traitmech:000587
  evidence_ids:
  - source-8
  - source-10
  - source-1
  - source-7
  - source-9
findings: []
actions: []
links:
- research/photokinesis-causal-research-2026-12-12.md
- research/photokinesis-causal-sources-2026-12-12.json
- history/records/photokinesis/2026-12-12T224947Z-codex-a282c6.yaml
limitations:
- Author self-review; no independent scientific sign-off, paid research, delegation,
  PR, merge or mapping-status promotion.
- Photokinesis denotes light-dependent locomotion-speed change. The represented increase
  does not imply that every response increases speed or that phototaxis, phobic responses
  and photokinesis are mutually exclusive.
- The Beja EBAC31A08 pump and Walter recombinant SAR86 variant are distinct assays.
  Q9F7P4 is the reviewed entry99/sequence1 pump reference from taxon133804, not authenticated
  Walter-construct identity or proof of native EBAC31A08 swimming. Both complete five-page
  original PDFs were visually inspected; adjacent non-target article material in Beja
  was excluded.
- Beja Figure4A/B measures whole-cell proton transport and right-side-out-vesicle
  electrical potential; Figure5 measures photocycle spectroscopy. Methods notes17/20
  concern expression/vesicles, whereas note34 concerns flash photolysis. Residue-transfer
  assignments from structural modeling are not direct mechanistic edges.
- Walter uses engineered RP437 DE3 delta-cheY and separately measures free swimming
  and tethered rotation during azide inhibition or oxygen depletion. PR-negative and
  tested unimpaired-respiration controls constrain the response; CCCP abolishes movement
  without light rescue. PMF is inferred through the motor readout. ATP synthesis and
  pump backpressure are model components, not measured branches.
- Walter Figure1 illustrates one trajectory; its time samples are not population replication.
  Figure3 n=5–14 or5–6 denotes cells with within-cell normalization, not stated independent
  culture replicates. Supporting information, movies, raw trajectories and complete
  construct sequences remain uninspected.
- The native AJ10 exemplar comes from Xu main XML Results/Figure1D and the main Methods
  strain provenance. NCBITaxon666 is species-level Vibrio cholerae, not an AJ10-specific
  strain authentication. The reported white/blue speed response and Aja River provenance
  are not generalized to other strains. The original1985 isolation paper was inspected
  only as bibliographic metadata; detailed optical/culture procedures are deferred
  to unavailable SI.
- Xu main XML text and figure captions were inspected; original PDF/figure pixels,
  supplementary files and raw Mendeley data were not acquired. Genetic cAMP rescue
  evidence is retained as context pending exact AJ10 CyaA identity and downstream
  mapping. The empty AJ10 UniProt query is not global absence. No named antiporter,
  direct cAMP-motor interaction or definitive flavin identity is asserted. Figure4
  recovery-half-time caption2.1min and prose approximately3min differ, so neither
  number is propagated.
- The CE2205 publisher extraction covers main text, Methods, Results, Discussion and
  captions, not original HTML/PDF or figure pixels. Upper-water-column exponential
  cells with sulfur inclusions exclude bottom aggregates; two-dimensional tracks and
  fixed visible:near-IR ratio1:8.3 constrain interpretation. Fig2 n5 is not stated
  independent culture replication. The oxygen/sulfide-specific response is retained
  without assigning unverified natural-isolate history or converting discussion-level
  ATP buffering into demonstrated edges.
- The complete Chlamydomonas primary abstract distinguishes red and blue response
  regimes; rhodopsin involvement remains inferential, with full Methods and strain
  unavailable. The complete Streif abstract supports ATP-dependent archaeal motility
  but leaves direct ATP versus an ATP-generated nonproton gradient open. The distinct
  Staudinger dissertation states relevant experiments were underway; it is not the
  later journal result. Only dissertation title/declaration/context pages1,2,32,91
  and selected text were reviewed, not the entire190-page thesis.
- Native Xu OA lookup returned404 without a retained body; supplementary retrieval
  timed out without a body; the original-PDF route returned403 with failed HTML retained;
  Mendeley returned403 with failed text retained; the gracile XML route returned500
  with failed body retained. Browser challenges were not executed. No source-access
  failure is evidence of biological absence. Library pins, timeouts and policy were
  unchanged.
- 12 selected source objects and immutable local library records verified; 12 publication
  receipts remain pending. Pending is not shared. Prior CBORG Tavily/Valency/Context7
  budget failures and Elsevier429 were respected without retries.
tags:
- microbiology
- photokinesis
- proteorhodopsin
- motility
- assay-scope
- protein-identity
```
