# Acetogenic pathways: reaction chemistry and conditional physiology

- Review: 20261212T080342Z-acetogenic-chemistry-and-conditional-physiology
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T07:29:25Z
- Finished UTC: 2026-12-12T08:03:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Rebuild three distinct acetogenic graphs around source-scoped ACS chemistry, bacterial pathway branches, downstream acetate reactions and conditional A. woodii phenotypes. Preserve broad record identities and pinned pathway context while making unresolved variants explicit.

## Scope And Provenance

All 54 nodes and 59 edges across the three selected graphs, their three protein references, canonical examples, record-level evidence, preserved identity fields, provenance and generated products.

Selection: Existing acetogenesis, homoacetogenesis and Wood-Ljungdahl records share chemistry but denote distinct concepts; all three selected targets reviewed without sampling or lumping.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 443c28bad2ca91e58a7a87878c732aa064243216.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000845 | data/traits/metabolism/acetogenesis.yaml | maintained | Acetogenesis |
| METPO:1000846 | data/traits/metabolism/homoacetogenesis.yaml | maintained | Homoacetogenesis |
| traitmech:000022 | data/traits/metabolism/wood_ljungdahl_pathway.yaml | maintained | Wood-Ljungdahl pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Declared public inputs match exact committed regular-file blobs. |
| derived-products | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Rendered graphs and all three search entries match maintained records; unrelated protein uses are preserved. |
| source-canary | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Seventy-one excerpt occurrences match retained source representations with case-sensitive normalization; graph, predicate, snippet and anchor checks have zero findings. |
| native-identities | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Native function/chemical identities and balanced reference acetate-forming equations were checked; complete ACS carrier balance is not asserted. |
| focused-uniprot | passed | True | METPO:1000845, METPO:1000846, traitmech:000022 | Three current P27988 reference uses pass with zero findings; this is not historical construct authentication. |

## Scientific And Domain Assessments

### Protein, activity and reaction participants

graph: supported. Targets: METPO:1000845, METPO:1000846, traitmech:000022.

The shared acs_activity edges distinguish CO, CoA and methylated complete CFeSP inputs from labeled acetyl-CoA recovery and the ontology-assigned demethylated carrier. Forward product formation is separate from exchange, added recovery tracer and dephospho-CoA surrogate assays.

### Bacterial carbon-fixation context

graph: supported. Targets: METPO:1000845, METPO:1000846, traitmech:000022.

The Wood-Ljungdahl graph separates methyl and carbonyl branches and ACS membership; the phenotype graphs summarize CO2 input and acetyl-CoA output. Ragsdale supplies secondary branch context and GO defines the reductive endpoint. Neither source establishes every organism-specific cofactor variant.

### Downstream acetate-forming reactions

graph: supported. Targets: METPO:1000845, METPO:1000846.

Phosphotransacetylase and acetate kinase have distinct function nodes and selected reference inputs/outputs. Native GO identities and Ragsdale support the acetate-forming sequence; the kinase database equation is written in the reverse direction. Balanced reference forms do not establish exact assay speciation or whole-cell energy yield.

### Conditional A. woodii evidence

graph: supported. Targets: METPO:1000845, METPO:1000846.

Rnf edges refer to A. woodii DSM1030 deletion, membrane/vesicle assays and H2/CO2 growth. Added CO/CODH assay reductant is not native CO-growth evidence. Mutant residual resting-cell acetate, absent tested ATP-pool increase and failed growth remain separate, without a universal Rnf necessity or fixed Na/electron ratio.

### Condition-specific fermentation product panel

graph: supported. Targets: METPO:1000846.

Fructose_fermentation outputs acetate and has the quality of acetate-only detection under the reported wild-type conditions. The product panel and measured yield do not establish complete carbon/electron closure or universal exclusivity. Mueller abstract-only context cannot substitute for these primary phenotype observations.

### Current component versus historical stocks

grounding: supported. Targets: METPO:1000845, METPO:1000846, traitmech:000022.

P27988 entry 127/sequence 1 supplies the N. thermoacetica alpha-component reference. Loke donor/JM109 construct, Seravalli native DSM521 and separate BL21 recombinant preparation are distinguished. The accession is not an exact historical stock or complete complex identity; acsB is paper-supported rather than a missing native gene-field assertion.

### Avoid partial-entity equivalence

grounding: supported. Targets: METPO:1000845, METPO:1000846, traitmech:000022.

GO0043884 is an activity, not the ACS protein. IPR004461 family nomenclature does not resolve an exact bacterial component match; CHEBI85033 and CHEBI85035 are cobalt moieties rather than complete carrier states. Reviewed label-only nodes retain these boundaries.

### Distinct concepts and preserved pathway context

identity: supported. Targets: METPO:1000845, METPO:1000846, traitmech:000022.

Identifiers, definitions, hierarchy, synonyms, graph IDs, mapping status and pinned WP5019 links are preserved. The shared biochemical core does not make the traits synonymous. Representative bacterial and conditional phenotype support is positive within the graph scope, with broader definition/variant questions retained explicitly.

### Source scope and committed-source validation

provenance: supported. Targets: METPO:1000845, METPO:1000846, traitmech:000022.

Twenty-four selected objects have verified local originals, immutable records and pending receipts. Seventy-one excerpts match those representations. Guarded writes, three history records, maintained regeneration and exact-source QC are complete. Successful Drive publication, full native access to every paper and independent review are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:ols:CHEBI57287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57287 | context_only | Native chemical identity and reference protonation context; no physiological flux, growth or exact assay speciation is inferred. |
| source-2 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288 | context_only | Native chemical identity and reference protonation context; no physiological flux, growth or exact assay speciation is inferred. |
| source-3 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Native chemical identity and reference protonation context; no physiological flux, growth or exact assay speciation is inferred. |
| source-4 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Native chemical identity and reference protonation context; no physiological flux, growth or exact assay speciation is inferred. |
| source-5 | source:ols:CHEBI18276-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276 | context_only | Native chemical identity and reference protonation context; no physiological flux, growth or exact assay speciation is inferred. |
| source-6 | source:ols:CHEBI15351-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15351 | context_only | Native chemical identity and reference protonation context; no physiological flux, growth or exact assay speciation is inferred. |
| source-7 | source:ols:GO0008776-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776 | context_only | Native activity or chemical reference identity. Reaction direction in acetogenic cells is supported separately by the selected review; no exact protein gene, strain-specific flux or assay speciation is inferred. |
| source-8 | source:ols:GO0008959-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959 | context_only | Native activity or chemical reference identity. Reaction direction in acetogenic cells is supported separately by the selected review; no exact protein gene, strain-specific flux or assay speciation is inferred. |
| source-9 | source:ols:CHEBI22191-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191 | context_only | Native activity or chemical reference identity. Reaction direction in acetogenic cells is supported separately by the selected review; no exact protein gene, strain-specific flux or assay speciation is inferred. |
| source-10 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Native activity or chemical reference identity. Reaction direction in acetogenic cells is supported separately by the selected review; no exact protein gene, strain-specific flux or assay speciation is inferred. |
| source-11 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216 | context_only | Native activity or chemical reference identity. Reaction direction in acetogenic cells is supported separately by the selected review; no exact protein gene, strain-specific flux or assay speciation is inferred. |
| source-12 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474 | context_only | Native activity or chemical reference identity. Reaction direction in acetogenic cells is supported separately by the selected review; no exact protein gene, strain-specific flux or assay speciation is inferred. |
| source-13 | source:ols:GO0043884-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043884 | context_only | Native ACS catalytic activity, distinct from a protein and complete pathway; forward direction relies on primary product-formation evidence. |
| source-14 | doi:10.1073/pnas.220404397; https://pmc.ncbi.nlm.nih.gov/articles/PMC18798/ | supports | Primary recombinant subunit identification, nickel activation, CO oxidation and CO/acetyl-CoA exchange; not net forward acetyl-CoA or whole-cell acetogenesis. |
| source-15 | source:web:seravalli2008-acs-copy-text-json; https://www.academia.edu/25065931/Pulse_Chase_Studies_of_the_Synthesis_of_Acetyl_CoA_by_Carbon_Monoxide_Dehydrogenase_Acetyl_CoA_Synthase_EVIDENCE_FOR_A_RANDOM_MECHANISM_OF_METHYL_AND_CARBONYL_ADDITION | supports | Primary native/recombinant ACS pulse-chase product formation and random methyl/CO entry, with distinct preparations, surrogate substrates and product-recovery limits. |
| source-16 | source:web:westphal2018-rnf-pdf-text-json; https://journals.asm.org/doi/epdf/10.1128/jb.00357-18 | supports | Primary A. woodii DSM1030 rnf deletion, membrane/vesicle redox and transport, conditional growth and resting-cell/product phenotypes; residual mutant acetate is retained. |
| source-17 | source:web:ragsdale2008-review-copy-text-json; https://www.researchgate.net/publication/23267050_Acetogenesis_and_the_Wood-Ljungdahl_Pathway_of_CO2_Fixation | supports | Review-supported bacterial pathway, acetyl-CoA endpoint, downstream acetate chemistry and conditional homoacetogen terminology. Historical energy-coupling proposals are not direct 2018 evidence. |
| source-18 | source:uniprot:P27988-json; https://rest.uniprot.org/uniprotkb/P27988.json | context_only | Current reviewed ACS alpha reference component from N. thermoacetica, without native gene/proteome fields or exact historical construct authentication. |
| source-19 | source:ols:GO0030634-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0030634 | context_only | Native reductive carbon-fixation process identity ending at acetyl-CoA, distinct from downstream acetate production or reverse oxidation. |
| source-20 | source:ols:CHEBI17245-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17245 | context_only | Native neutral CO reference, distinct from CO2 and specific enzyme-bound carbonyl states. |
| source-21 | source:ols:CHEBI85033-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A85033 | context_only | Monatomic cobalt(I) candidate retained as context; not an exact grounding for the complete corrinoid carrier. |
| source-22 | source:ols:CHEBI85035-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A85035 | context_only | Methyl-cobalt moiety candidate retained as context; not an exact grounding for the complete methylated carrier. |
| source-23 | source:interpro:IPR004461-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004461/ | context_only | Native family candidate with nomenclature/functional ambiguity; not applied as an exact bacterial ACS component or whole-complex grounding. |
| source-24 | doi:10.1016/j.tibtech.2019.05.008; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.tibtech.2019.05.008%22&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Native review author abstract supports reductive acetyl-CoA formation and alternative downstream products; it is not direct evidence for universal acetate exclusivity. |

## Limits And Additional Notes

- These are representative bacterial mechanisms. Preserved broad definitions, complete archaeal cofactor variants and organism-matched details of the summarized branches remain explicit OPEN discussions.
- Three primary studies, a review copy, one author abstract and native identity responses have distinct evidence tiers. Research-provider reports and bibliography entries remain discovery inputs, not snippet sources.
- Public-copy/publisher-derived text and captions were read within their recorded extraction limits. Original PDFs, figure pixels, raw measurements and most separately cited assay-method sources were unavailable. Platform uploader authenticity and redistribution rights are unverified.
- P27988 entry 127, sequence 1, is a current N. thermoacetica alpha-component reference. It does not authenticate historic donor constructs, recombinant hosts or complete CODH/ACS assemblies. Its native response has no gene/proteome fields; acsB comes from the inspected paper.
- GO molecular functions are separated from proteins. IPR004461 mixed family nomenclature is insufficient for exact bacterial component grounding. CHEBI85033/85035 describe cobalt moieties, not complete corrinoid carrier states; carrier nodes remain reviewed labels.
- Reference phosphotransacetylase and acetate-kinase equations balance atoms and charge. This does not establish complete ACS carrier chemistry, assay protonation, cellular carbon/electron recovery or a fixed net ATP/ion yield.
- The Rnf/phenotype layer concerns A. woodii DSM1030 separately from thermoacetogen ACS preparations. Residual mutant acetate and conditional product detection prevent a universal Rnf requirement or acetate-exclusivity claim.
- All 24 selected source objects have verified local originals, immutable records and pending library receipts. Successful Drive publication is not claimed. Provider retrieval timestamps remain unknown for web text; response capture and library import are distinct.
- This is author self-review, not independent scientific sign-off. No paid research or delegation was used. The protected spore-germination record is excluded.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T080342Z-acetogenic-chemistry-and-conditional-physiology
kind: batch
repository: culturebotai/TraitMech
title: 'Acetogenic pathways: reaction chemistry and conditional physiology'
started_at: '2026-12-12T07:29:25Z'
finished_at: '2026-12-12T08:03:42Z'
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
summary: Rebuild three distinct acetogenic graphs around source-scoped ACS chemistry,
  bacterial pathway branches, downstream acetate reactions and conditional A. woodii
  phenotypes. Preserve broad record identities and pinned pathway context while making
  unresolved variants explicit.
source:
  git_revision: 443c28bad2ca91e58a7a87878c732aa064243216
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
    sha256: d0104cd3f33c46b4c5c8906e42596ca4c3d1a4283645a020937c9fe8e5a0cd1f
    role: context
  - path: app/dashboard/priority.json
    sha256: ab603d38ed1dd82861e577667c089ecb00b08a4f27b0439406ea25e78bb2dcd8
    role: context
  - path: app/discussions/data.js
    sha256: fdfff68af9e5691cfce1d66e9c8781861696cb24edfe07cbf84ef714b95478e9
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: e7fd45db3720209fac56f63f3e67a52c35b976bd50f1557e2016b2b748d82401
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: data/traits/metabolism/acetogenesis.yaml
    sha256: c6b2938f2bec50f352f3b2296919813ba67293fef9fcf45a6984a4c1b95d9f94
    role: target
  - path: data/traits/metabolism/homoacetogenesis.yaml
    sha256: 26dd963887266b012f672f654415a4212ab4dafc28032dc69067c3cf2e79c852
    role: target
  - path: data/traits/metabolism/wood_ljungdahl_pathway.yaml
    sha256: 2da8c6bf3a3daab1e489096264e2e53b55373fad1c8d256d22204df02ee17c9d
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
  - path: history/records/acetogenesis/2026-12-12T073433Z-codex-af5cf0.yaml
    sha256: e108a0dbf5b53fc2d63ee6ab1a5759d237007c0e72f804345d333afff72a6676
    role: context
  - path: history/records/homoacetogenesis/2026-12-12T073436Z-codex-5f9154.yaml
    sha256: 8b2ad516b6836027825860dd6bf3ddcb1a44193baea07521776c456af61611e5
    role: context
  - path: history/records/wood_ljungdahl_pathway/2026-12-12T073439Z-codex-b02f96.yaml
    sha256: 6150abd94d14342601ab53211675c0856fa9fb99a782beb189b48649b840148c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 7de34448db6aec5c2412fec0818a9a2bbf631dcffedef1a56f309baf8a918ac0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 681736256af4574f82d4c9694b2139b24470d89a296dfa65516b357f6a1f8899
    role: context
  - path: pages/category/metabolism.html
    sha256: 4b356d8873237e5c74c7d3173ff21d393c965f8bac2c37bc9c98bb9bb5b0bc48
    role: context
  - path: pages/data/traits.json
    sha256: 4f35e56ccef931b5c21d7b39159cba2f4dfc5415322763e8c93443bffb7e0c4e
    role: context
  - path: pages/traits/metabolism/acetogenesis.html
    sha256: 599844109bf77267a35ec1c93add3c80c188a64eae0fb80be9f7504dadc41951
    role: context
  - path: pages/traits/metabolism/homoacetogenesis.html
    sha256: 127d92308a524067d570ce338dca4d699f72f5ea1dabd25e8a4a39449ef973f7
    role: context
  - path: pages/traits/metabolism/wood_ljungdahl_pathway.html
    sha256: c04eab90a973497a7b53a01ee39b5fa28628479339c193096e347b6ecfc8c4aa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 27965f860c23f1edaf1b8e8f16bf61d04fdd2ac206ebc59e37010ba751586724
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 406e9bc5a77137319db71fcaa0f160ba130a33d8a4d8471268bd97f86430f659
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: f4c967d802f57de39564028f4ab9fb4282353a3ec66cf386729f504ad7872f8f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 0400ab73f5010a4db7a06c0b76b5a9a77ffbf2c5d27c839ebf5ab67b9aa95757
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 0277883ba8fb2cbad5557b9680c13bc17bc8fbd24e6fd2162e9483266dfc147e
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9278a5c1124a329369bc9dd52ebdc6673cef52e56aabb66bf6487b52f806399b
    role: context
  - path: research/acetogenic-causal-research-2026-12-12.md
    sha256: beb22db506a9178681cc8cdf38ae4e1a5631518d1934d6e8eade15533deee558
    role: context
  - path: research/acetogenic-causal-sources-2026-12-12.json
    sha256: 0397d1583de373724e42f8bcd59e5a916f5aa4f7a5ec0f5d34fddbe2fd8bc5af
    role: context
  - path: research/traits/metabolism/acetogenesis-deep-research-falcon.md
    sha256: aedfc63b2c3e312527f9a3f0df5a5d9b159a824c283fb22c07bc2297e7d8e460
    role: context
  - path: research/traits/metabolism/homoacetogenesis-deep-research-falcon.md
    sha256: f5c07f1f1f7df68c8ba35f76e55b02abd16bfbf1a293312698347d5d763092dc
    role: context
  - path: research/traits/metabolism/wood_ljungdahl_pathway-deep-research-falcon.md
    sha256: 41ea6b687c8d5ec828ee5d7eac86be88efb54047511c9f99853c7f1b360405ed
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
- target_id: METPO:1000845
  path: data/traits/metabolism/acetogenesis.yaml
  label: Acetogenesis
  kind: maintained
  ownership_note: Authorized microbiology causal-graph curation; exact concepts and
    scopes remain distinct, with guarded writes only after source review.
- target_id: METPO:1000846
  path: data/traits/metabolism/homoacetogenesis.yaml
  label: Homoacetogenesis
  kind: maintained
  ownership_note: Authorized microbiology causal-graph curation; exact concepts and
    scopes remain distinct, with guarded writes only after source review.
- target_id: traitmech:000022
  path: data/traits/metabolism/wood_ljungdahl_pathway.yaml
  label: Wood-Ljungdahl pathway
  kind: maintained
  ownership_note: Authorized microbiology causal-graph curation; exact concepts and
    scopes remain distinct, with guarded writes only after source review.
scope:
  description: All 54 nodes and 59 edges across the three selected graphs, their three
    protein references, canonical examples, record-level evidence, preserved identity
    fields, provenance and generated products.
  selection: Existing acetogenesis, homoacetogenesis and Wood-Ljungdahl records share
    chemistry but denote distinct concepts; all three selected targets reviewed without
    sampling or lumping.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Complete archaeal variants, detailed organism-matched branch chemistry
      and energy balances
    reason: Representative bacterial graphs; broader mechanisms and preserved definition
      scope remain OPEN discussions.
  - target: Historical construct sequence identity and complete carrier-state chemical
      balance
    reason: Current component references and native ontology identities do not establish
      these claims.
  - target: Unavailable original PDFs, figure pixels, raw data and full Mueller review
    reason: Only the source representations and access scopes recorded in the manifest
      were inspected.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public inputs match exact committed regular-file blobs.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: uv run --offline python .temp/causal-20261210/inspect_acetogenic_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graphs and all three search entries match maintained records;
    unrelated protein uses are preserved.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: uv run --offline python .temp/causal-20261210/verify_acetogenic_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Seventy-one excerpt occurrences match retained source representations with
    case-sensitive normalization; graph, predicate, snippet and anchor checks have
    zero findings.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_acetogenic_candidates.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Native function/chemical identities and balanced reference acetate-forming
    equations were checked; complete ACS carrier balance is not asserted.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_acetogenic_candidates.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Three current P27988 reference uses pass with zero findings; this is not
    historical construct authentication.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  command: uv run --offline python .temp/causal-20261210/run_acetogenic_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:ols:CHEBI57287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57287
  accessed_at: '2026-12-11T21:30:10.935367Z'
  support: context_only
  summary: Native chemical identity and reference protonation context; no physiological
    flux, growth or exact assay speciation is inferred.
  snapshot_sha256: 781e554ec3adfab8f3a7ba615f582ae8b066bbcb27a09f3fea4bfcf82d7d0dee
- evidence_id: source-2
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288
  accessed_at: '2026-12-11T21:30:10.936696Z'
  support: context_only
  summary: Native chemical identity and reference protonation context; no physiological
    flux, growth or exact assay speciation is inferred.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T20:59:25.186445Z'
  support: context_only
  summary: Native chemical identity and reference protonation context; no physiological
    flux, growth or exact assay speciation is inferred.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T20:59:25.188808Z'
  support: context_only
  summary: Native chemical identity and reference protonation context; no physiological
    flux, growth or exact assay speciation is inferred.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-5
  kind: database
  reference: source:ols:CHEBI18276-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276
  accessed_at: '2026-12-11T20:59:25.196496Z'
  support: context_only
  summary: Native chemical identity and reference protonation context; no physiological
    flux, growth or exact assay speciation is inferred.
  snapshot_sha256: f7d397d8173862f8c448f1c00cf8595d93531a56b090becf85b33f3fa0ec3434
- evidence_id: source-6
  kind: database
  reference: source:ols:CHEBI15351-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15351
  accessed_at: '2026-12-12T06:55:59.269084Z'
  support: context_only
  summary: Native chemical identity and reference protonation context; no physiological
    flux, growth or exact assay speciation is inferred.
  snapshot_sha256: 97393b17b750e0de6b45bdac3fee0faec29f3bbcd0cf6531a86223ebb31558ec
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0008776-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776
  accessed_at: '2026-12-11T20:59:25.183773Z'
  support: context_only
  summary: Native activity or chemical reference identity. Reaction direction in acetogenic
    cells is supported separately by the selected review; no exact protein gene, strain-specific
    flux or assay speciation is inferred.
  snapshot_sha256: 5b76d72ed893ecbf97a79f2f4ba3f01381fab380d81827bfc34582e423af2e79
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0008959-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959
  accessed_at: '2026-12-11T20:59:25.185454Z'
  support: context_only
  summary: Native activity or chemical reference identity. Reaction direction in acetogenic
    cells is supported separately by the selected review; no exact protein gene, strain-specific
    flux or assay speciation is inferred.
  snapshot_sha256: f6f78148fa62d0f2bebcacef4584c378ca63b53d13046bea6bd63cc7908d4a12
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI22191-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191
  accessed_at: '2026-12-11T20:59:25.187568Z'
  support: context_only
  summary: Native activity or chemical reference identity. Reaction direction in acetogenic
    cells is supported separately by the selected review; no exact protein gene, strain-specific
    flux or assay speciation is inferred.
  snapshot_sha256: 5721c531ea36977f69f5a409d59b6dec1a08a26e1aafa0816532916b31f5b75b
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-11T20:59:25.198482Z'
  support: context_only
  summary: Native activity or chemical reference identity. Reaction direction in acetogenic
    cells is supported separately by the selected review; no exact protein gene, strain-specific
    flux or assay speciation is inferred.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216
  accessed_at: '2026-12-11T21:30:10.938363Z'
  support: context_only
  summary: Native activity or chemical reference identity. Reaction direction in acetogenic
    cells is supported separately by the selected review; no exact protein gene, strain-specific
    flux or assay speciation is inferred.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474
  accessed_at: '2026-12-11T21:30:10.939806Z'
  support: context_only
  summary: Native activity or chemical reference identity. Reaction direction in acetogenic
    cells is supported separately by the selected review; no exact protein gene, strain-specific
    flux or assay speciation is inferred.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0043884-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043884
  accessed_at: '2026-12-12T06:50:58.607397Z'
  support: context_only
  summary: Native ACS catalytic activity, distinct from a protein and complete pathway;
    forward direction relies on primary product-formation evidence.
  snapshot_sha256: 5f3130c4ed23fd25e39720c253165851678aa338462a2655811e30097f323efd
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1073/pnas.220404397
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC18798/
  accessed_at: '2026-12-12T06:25:35.403962Z'
  support: supports
  summary: Primary recombinant subunit identification, nickel activation, CO oxidation
    and CO/acetyl-CoA exchange; not net forward acetyl-CoA or whole-cell acetogenesis.
  snapshot_sha256: 439a2519cc494c247eddb400dbd916f73232f29481e540d10ccfd9851e65ddbb
- evidence_id: source-15
  kind: primary_source
  reference: source:web:seravalli2008-acs-copy-text-json
  locator: https://www.academia.edu/25065931/Pulse_Chase_Studies_of_the_Synthesis_of_Acetyl_CoA_by_Carbon_Monoxide_Dehydrogenase_Acetyl_CoA_Synthase_EVIDENCE_FOR_A_RANDOM_MECHANISM_OF_METHYL_AND_CARBONYL_ADDITION
  accessed_at: '2026-12-12T06:42:16.133066Z'
  support: supports
  summary: Primary native/recombinant ACS pulse-chase product formation and random
    methyl/CO entry, with distinct preparations, surrogate substrates and product-recovery
    limits.
  snapshot_sha256: 481e74935d172f9f923c895e817c9580707ac0fe3dd83c559647e85a7df5739e
- evidence_id: source-16
  kind: primary_source
  reference: source:web:westphal2018-rnf-pdf-text-json
  locator: https://journals.asm.org/doi/epdf/10.1128/jb.00357-18
  accessed_at: '2026-12-12T06:42:15.627882Z'
  support: supports
  summary: Primary A. woodii DSM1030 rnf deletion, membrane/vesicle redox and transport,
    conditional growth and resting-cell/product phenotypes; residual mutant acetate
    is retained.
  snapshot_sha256: 24e05cf9ba08cd104b178be2313d41e3858b1920f4a94a4e0a8a92ed9bac4364
- evidence_id: source-17
  kind: authority
  reference: source:web:ragsdale2008-review-copy-text-json
  locator: https://www.researchgate.net/publication/23267050_Acetogenesis_and_the_Wood-Ljungdahl_Pathway_of_CO2_Fixation
  accessed_at: '2026-12-12T07:09:45.394737Z'
  support: supports
  summary: Review-supported bacterial pathway, acetyl-CoA endpoint, downstream acetate
    chemistry and conditional homoacetogen terminology. Historical energy-coupling
    proposals are not direct 2018 evidence.
  snapshot_sha256: 3925ae8469759f87780372ba5bc01490c7d869e51e223c7d86e075b9afe69848
- evidence_id: source-18
  kind: database
  reference: source:uniprot:P27988-json
  locator: https://rest.uniprot.org/uniprotkb/P27988.json
  accessed_at: '2026-12-12T06:58:37.717387Z'
  support: context_only
  summary: Current reviewed ACS alpha reference component from N. thermoacetica, without
    native gene/proteome fields or exact historical construct authentication.
  snapshot_sha256: d84501da096f819e6afc7a86215697bb5d5c67d37713753e631a9121235235d7
- evidence_id: source-19
  kind: database
  reference: source:ols:GO0030634-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0030634
  accessed_at: '2026-12-12T07:11:26.843349Z'
  support: context_only
  summary: Native reductive carbon-fixation process identity ending at acetyl-CoA,
    distinct from downstream acetate production or reverse oxidation.
  snapshot_sha256: b1e9c5a4cabd2b28c76bec21a23ceee3e36f2fb5fb1df60a151b4af144e06639
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI17245-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17245
  accessed_at: '2026-12-12T07:11:26.844600Z'
  support: context_only
  summary: Native neutral CO reference, distinct from CO2 and specific enzyme-bound
    carbonyl states.
  snapshot_sha256: 3fb6c97b4ac93511639faa6f0e7bf5e8a7d9740e26542255969bc48e92ea7151
- evidence_id: source-21
  kind: database
  reference: source:ols:CHEBI85033-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A85033
  accessed_at: '2026-12-12T07:17:09.885594Z'
  support: context_only
  summary: Monatomic cobalt(I) candidate retained as context; not an exact grounding
    for the complete corrinoid carrier.
  snapshot_sha256: 5966dfd7d8d764e612664a8c319505463e77829c5a6cfbf024a59f7b4cdc660c
- evidence_id: source-22
  kind: database
  reference: source:ols:CHEBI85035-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A85035
  accessed_at: '2026-12-12T07:11:26.845143Z'
  support: context_only
  summary: Methyl-cobalt moiety candidate retained as context; not an exact grounding
    for the complete methylated carrier.
  snapshot_sha256: a79540234edced5326598a1521ca09f43fbf3147cbdda74e7f78360295774d04
- evidence_id: source-23
  kind: database
  reference: source:interpro:IPR004461-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004461/
  accessed_at: '2026-12-12T07:11:26.845652Z'
  support: context_only
  summary: Native family candidate with nomenclature/functional ambiguity; not applied
    as an exact bacterial ACS component or whole-complex grounding.
  snapshot_sha256: 6e2a28c2720b65d3694a2ca8a5c63a797bd231d6239da545c11600b076edd927
- evidence_id: source-24
  kind: authority
  reference: doi:10.1016/j.tibtech.2019.05.008
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.tibtech.2019.05.008%22&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T07:26:34.313850Z'
  support: context_only
  summary: Native review author abstract supports reductive acetyl-CoA formation and
    alternative downstream products; it is not direct evidence for universal acetate
    exclusivity.
  snapshot_sha256: 20b69331f2917f9e5dd85f36cd3a2a422816b80776460e40a3308085e05a53fa
assessments:
- assessment_id: acs-chemistry
  area: graph
  topic: Protein, activity and reaction participants
  outcome: supported
  summary: The shared acs_activity edges distinguish CO, CoA and methylated complete
    CFeSP inputs from labeled acetyl-CoA recovery and the ontology-assigned demethylated
    carrier. Forward product formation is separate from exchange, added recovery tracer
    and dephospho-CoA surrogate assays.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  evidence_ids:
  - source-15
  - source-14
  - source-13
  - source-20
  - source-1
  - source-2
- assessment_id: pathway-branches
  area: graph
  topic: Bacterial carbon-fixation context
  outcome: supported
  summary: The Wood-Ljungdahl graph separates methyl and carbonyl branches and ACS
    membership; the phenotype graphs summarize CO2 input and acetyl-CoA output. Ragsdale
    supplies secondary branch context and GO defines the reductive endpoint. Neither
    source establishes every organism-specific cofactor variant.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  evidence_ids:
  - source-17
  - source-19
- assessment_id: acetate-chemistry
  area: graph
  topic: Downstream acetate-forming reactions
  outcome: supported
  summary: Phosphotransacetylase and acetate kinase have distinct function nodes and
    selected reference inputs/outputs. Native GO identities and Ragsdale support the
    acetate-forming sequence; the kinase database equation is written in the reverse
    direction. Balanced reference forms do not establish exact assay speciation or
    whole-cell energy yield.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  evidence_ids:
  - source-17
  - source-8
  - source-7
  - source-9
  - source-12
  - source-10
  - source-11
  - source-3
- assessment_id: rnf-physiology
  area: graph
  topic: Conditional A. woodii evidence
  outcome: supported
  summary: Rnf edges refer to A. woodii DSM1030 deletion, membrane/vesicle assays
    and H2/CO2 growth. Added CO/CODH assay reductant is not native CO-growth evidence.
    Mutant residual resting-cell acetate, absent tested ATP-pool increase and failed
    growth remain separate, without a universal Rnf necessity or fixed Na/electron
    ratio.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  evidence_ids:
  - source-16
- assessment_id: homoacetate-product
  area: graph
  topic: Condition-specific fermentation product panel
  outcome: supported
  summary: Fructose_fermentation outputs acetate and has the quality of acetate-only
    detection under the reported wild-type conditions. The product panel and measured
    yield do not establish complete carbon/electron closure or universal exclusivity.
    Mueller abstract-only context cannot substitute for these primary phenotype observations.
  target_ids:
  - METPO:1000846
  evidence_ids:
  - source-16
  - source-17
  - source-24
- assessment_id: reference-protein
  area: grounding
  topic: Current component versus historical stocks
  outcome: supported
  summary: P27988 entry 127/sequence 1 supplies the N. thermoacetica alpha-component
    reference. Loke donor/JM109 construct, Seravalli native DSM521 and separate BL21
    recombinant preparation are distinguished. The accession is not an exact historical
    stock or complete complex identity; acsB is paper-supported rather than a missing
    native gene-field assertion.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  evidence_ids:
  - source-18
  - source-14
  - source-15
- assessment_id: rejected-groundings
  area: grounding
  topic: Avoid partial-entity equivalence
  outcome: supported
  summary: GO0043884 is an activity, not the ACS protein. IPR004461 family nomenclature
    does not resolve an exact bacterial component match; CHEBI85033 and CHEBI85035
    are cobalt moieties rather than complete carrier states. Reviewed label-only nodes
    retain these boundaries.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  evidence_ids:
  - source-18
  - source-23
  - source-21
  - source-22
  - source-13
- assessment_id: identity-and-links
  area: identity
  topic: Distinct concepts and preserved pathway context
  outcome: supported
  summary: Identifiers, definitions, hierarchy, synonyms, graph IDs, mapping status
    and pinned WP5019 links are preserved. The shared biochemical core does not make
    the traits synonymous. Representative bacterial and conditional phenotype support
    is positive within the graph scope, with broader definition/variant questions
    retained explicitly.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  evidence_ids:
  - source-17
  - source-24
  - source-16
  - source-19
- assessment_id: provenance-products
  area: provenance
  topic: Source scope and committed-source validation
  outcome: supported
  summary: Twenty-four selected objects have verified local originals, immutable records
    and pending receipts. Seventy-one excerpts match those representations. Guarded
    writes, three history records, maintained regeneration and exact-source QC are
    complete. Successful Drive publication, full native access to every paper and
    independent review are not claimed.
  target_ids:
  - METPO:1000845
  - METPO:1000846
  - traitmech:000022
  evidence_ids:
  - source-15
  - source-14
  - source-16
  - source-17
  - source-24
findings: []
actions: []
links:
- research/acetogenic-causal-research-2026-12-12.md
- research/acetogenic-causal-sources-2026-12-12.json
- history/records/acetogenesis/2026-12-12T073433Z-codex-af5cf0.yaml
- history/records/homoacetogenesis/2026-12-12T073436Z-codex-5f9154.yaml
- history/records/wood_ljungdahl_pathway/2026-12-12T073439Z-codex-b02f96.yaml
limitations:
- These are representative bacterial mechanisms. Preserved broad definitions, complete
  archaeal cofactor variants and organism-matched details of the summarized branches
  remain explicit OPEN discussions.
- Three primary studies, a review copy, one author abstract and native identity responses
  have distinct evidence tiers. Research-provider reports and bibliography entries
  remain discovery inputs, not snippet sources.
- Public-copy/publisher-derived text and captions were read within their recorded
  extraction limits. Original PDFs, figure pixels, raw measurements and most separately
  cited assay-method sources were unavailable. Platform uploader authenticity and
  redistribution rights are unverified.
- P27988 entry 127, sequence 1, is a current N. thermoacetica alpha-component reference.
  It does not authenticate historic donor constructs, recombinant hosts or complete
  CODH/ACS assemblies. Its native response has no gene/proteome fields; acsB comes
  from the inspected paper.
- GO molecular functions are separated from proteins. IPR004461 mixed family nomenclature
  is insufficient for exact bacterial component grounding. CHEBI85033/85035 describe
  cobalt moieties, not complete corrinoid carrier states; carrier nodes remain reviewed
  labels.
- Reference phosphotransacetylase and acetate-kinase equations balance atoms and charge.
  This does not establish complete ACS carrier chemistry, assay protonation, cellular
  carbon/electron recovery or a fixed net ATP/ion yield.
- The Rnf/phenotype layer concerns A. woodii DSM1030 separately from thermoacetogen
  ACS preparations. Residual mutant acetate and conditional product detection prevent
  a universal Rnf requirement or acetate-exclusivity claim.
- All 24 selected source objects have verified local originals, immutable records
  and pending library receipts. Successful Drive publication is not claimed. Provider
  retrieval timestamps remain unknown for web text; response capture and library import
  are distinct.
- This is author self-review, not independent scientific sign-off. No paid research
  or delegation was used. The protected spore-germination record is excluded.
tags:
- microbiology
- acetogenesis
- wood-ljungdahl
- primary-evidence
- reaction-chemistry
```
