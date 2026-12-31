# Alkaline phosphatase: PhoA hydrolysis and RegX3 control

- Review: 20261213T004525Z-alkaline-phosphatase-phoa-regx3
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T23:42:13Z
- Finished UTC: 2026-12-13T00:45:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative PhoA hydrolysis and RegX3 expression-control graph, exact protein sequence attribution, assay chemistry and source-model boundaries, while retaining separate soil-isolate phenotype evidence.

## Scope And Provenance

Complete record, all nine nodes and eight edges, source evidence, protein examples, discussions, history and affected generated products.

Selection: One complete trait record, with a representative microbial mechanism; no whole-family or whole-corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bdc9cbb4e5f78199edeee61627cc75e1afba3d12.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000141 | data/traits/physiology/alkaline_phosphatase_activity.yaml | maintained | alkaline phosphatase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000141 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000141 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000141 | Public inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000141 | Rendered scientific fields agree; unrelated protein uses, mapping owners and ontology lock remain unchanged. |
| source-integrity | passed | True | traitmech:000141 | Eighteen source acquisitions, seventeen distinct byte objects and seventeen quotation occurrences verify; publication remains pending. |
| candidate-science | passed | True | traitmech:000141 | Final candidate passes all maintained graph, predicate, snippet, anchor, schema and grounding checks. Earlier reused/underspecified excerpt findings are retained in failed canaries. |
| focused-uniprot | passed | True | traitmech:000141 | A0QR75 and Q9F868 passed native accession, taxon, status, version and proteome checks. |

## Scientific And Domain Assessments

### Physiological phenotype and hierarchy

identity: supported. Targets: traitmech:000141.

The record denotes an organism-level activity phenotype, remains a child of phenotype and retains its PROPOSED identifier. The primary cloning/complementation experiments support the definition and existing species-level canonical example. GO0004035 is a molecular function rather than an equivalent TraitRecord xref. The parent record is context, not independent experimental evidence.

### PhoA family, enzyme activity and phenotype

graph: supported. Targets: traitmech:000141.

Nodes alph_phoa_family/alph_catalytic_function and edges0/7 connect the family, assayed function and phenotype. InterPro IPR001952 is the relevant family; gene symbols remain metadata. Cloning and complementation establish activity beyond sequence similarity. Table2 residual activity in the deletion strain prevents a universal PhoA-dependence assertion.

### Assay substrate and interpreted hydrolysis products

graph: supported. Targets: traitmech:000141.

Edges1–4 represent pNPP and water inputs and nitrophenol/inorganic-phosphate outputs. Primary experiments supply pNPP and measure optical activity. GO defines the hydrolysis class; water consumption and phosphate formation are chemical interpretations, not independent measurements. Reference atoms and charges balance; neutral nitrophenol is not claimed as the dominant colored species. Physiological substrate specificity and native growth benefit remain unresolved.

### Phosphorylation-dependent expression control

graph: supported. Targets: traitmech:000141.

Edges5–6 connect RegX3 participation in transcriptional regulation to increased PhoA activity through expression. Promoter binding/footprinting, controls and expression/activity tests support the branch. It is not direct allosteric activation. The represented role is conditional on phosphorylated RegX3 and the tested strain/construct context; differing senX3 insertion/deletion phenotypes and 2007 assay inconsistencies are retained.

### Exact sequence bridge and construct limits

grounding: supported. Targets: traitmech:000141.

A0QR75 entry131/sequence1 is an unreviewed mc2 155 reference with UP000000757. Its511-residue sequence equals AY069934/AAL50185.1 and Q8VP63. Two listed loci are not collapsed into a unique gene assignment, and this is not a merge or experimental-stock claim. Q8VP63 and I7FF26 lack the selected proteome route; the different predicted A0R3K8 is excluded. RegX3 Q9F868 entry143/sequence1 is reviewed and primary-linked; its domain cross-references are not used as an exact RegX3 family identity. Native precursors, mature enzyme and recombinant His6/D52N constructs remain distinct.

### Distinct assay and population scopes

evidence: supported. Targets: traitmech:000141.

The 2003 pH8/420nm assay specifies culture growth at37C without a separate assay reaction temperature. The 2007 experiments use no added versus50mM Pi. The 2025 pNPP reaction uses37C,405nm and different concentration/timing, with at least three biological replicates. Older SD does not establish culture replication. Soil API ZYM positivity concerns three urease-selected isolates and proves neither secretion nor PhoA identity; nearest relatives are not exact isolate identities.

### Sensing, maturation and native contribution

completeness: supported. Targets: traitmech:000141.

All eight represented edges have scoped support. The representative graph gap is resolved while the phenotype ontology gap and explicit upstream-sensing/native-role questions remain open. The2025 pstB and soluble-SenX3 experiments qualify an obligatory membrane-Pst model. Pi-binding residues, interfaces and intracellular Pi changes remain modeled or inferred; no universal essentiality, exact maturation, metal occupancy or physiological substrate claim is added.

### Source integrity and guarded completion

provenance: supported. Targets: traitmech:000141.

Eighteen selected acquisitions represent seventeen distinct byte objects, with separate query provenance for identical results. All library objects and immutable records verify; seventeen exact evidence occurrences accompany the guarded event and append-only history. Failed excerpt canaries remain preserved; the final canary, live protein audit, maintained regeneration, product checks and committed-source QC passed. Publication remains pending. No paid research, independent sign-off or status promotion is implied.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:web:alph-kriakov2003-publisher-extraction; https://journals.asm.org/doi/full/10.1128/jb.185.16.4983-4991.2003 | supports | Publisher extracted title, abstract, Methods, Results/Discussion, all figure captions and Tables1–2 read. No original figure pixels or underlying raw data. Primary experiments distinguished from E. coli background and computational predictions. |
| source-2 | source:web:alph-regx32007-publisher-extraction; https://journals.asm.org/doi/full/10.1128/jb.00190-07 | supports | Publisher extracted title, abstract, complete Methods, Results/Discussion, seven figure captions and plasmid table read. Native XML returned500. No original figures or raw data. Genetic/transcriptional/EMSA/footprint evidence distinguished from sensing-model proposals. |
| source-3 | doi:10.1016/j.jbc.2025.110435; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12301784/fullTextXML | supports | Native JATS metadata and license, full Results/Discussion and figure captions, plus Methods3.1/Table1,3.6,3.8,3.11 read. Methods on cloning, purification and qPCR were not fully assessed. No figure pixels, supplementary files or raw data inspected. |
| source-4 | source:uniprot:search-AY069934-json; https://rest.uniprot.org/uniprotkb/search?query=AY069934&amp;format=json&amp;size=25 | context_only | Native search returned one unreviewed PhoA entry Q8VP63, entry95/sequence1, with species taxon1772, the primary paper, AY069934/AAL50185.1 and IPR001952. Full source identity, sequence, annotations and references read; references/cross-references reread after a truncated combined display. No proteome or exact experimental-stock authentication established. Native accession and nucleotide entry follow-up planned. Requested page size: 25. |
| source-5 | source:uniprot:phoA-smegmatis-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AphoA%29%20AND%20%28taxonomy_id%3A1772%29&amp;format=json&amp;size=25 | context_only | The native gene/taxonomy search returns only Q8VP63 and is byte-identical to the separately registered AY069934 search result. This query outcome is not exhaustive evidence that no strain-matched proteome entry exists; an independent protein-name query of verified taxon246196 follows. |
| source-6 | source:uniprot:alkaline-phosphatase-246196-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28protein_name%3A%22alkaline%20phosphatase%22%29%20AND%20%28organism_id%3A246196%29&amp;format=json&amp;size=25 | context_only | All three names, statuses, versions, organisms, genes, sequences, reference metadata and relevant EMBL/RefSeq/Proteomes/InterPro cross-references inspected. Broad automatic annotations were not adopted as primary evidence. Search result is query-limited, not a complete proteome inventory. |
| source-7 | source:uniprot:Q8VP63-json; https://rest.uniprot.org/uniprotkb/Q8VP63.json | context_only | Native accession record matches the previously read complete search result. The full2233-base ENA record was read; its511-residue deposited translation equals UniProt Q8VP63 sequence1. Paper, accession, gene, taxon1772 and InterPro family match reciprocally. Neither database source has an explicit strain qualifier or proteome assignment for this accession; mc2 155 derivatives come from the paper. This is not an authenticated experimental-stock sequence. |
| source-8 | source:ena:AY069934-embl; https://www.ebi.ac.uk/ena/browser/api/embl/AY069934.1 | context_only | Native accession record matches the previously read complete search result. The full2233-base ENA record was read; its511-residue deposited translation equals UniProt Q8VP63 sequence1. Paper, accession, gene, taxon1772 and InterPro family match reciprocally. Neither database source has an explicit strain qualifier or proteome assignment for this accession; mc2 155 derivatives come from the paper. This is not an authenticated experimental-stock sequence. |
| source-9 | source:uniprot:A0QR75-json; https://rest.uniprot.org/uniprotkb/A0QR75.json | context_only | Native entry equals the inspected strain search result; primary accession, entry status, versions, organism, proteome, genes,511-residue sequence, reference metadata, relevant cross-references, catalytic/cofactor comments and automatic feature annotations checked. Native sequence exactly matches the AY069934/AAL50185.1 primary-study deposition and Q8VP63. Native entry contains two ordered loci and no direct mechanistic-paper reference; role evidence is independently traced to the primary deposition and experiments. |
| source-10 | source:uniprot:Q9F868-json; https://rest.uniprot.org/uniprotkb/Q9F868.json | context_only | Full native reviewed RegX3 entry143/sequence1 read: mc2 155/ATCC700084 taxon246196, MSMEG_0937, UP000000757,228-residue sequence and direct2007 citation. MutagenesisD52N and experimental construct context checked against primary text. Broader InterPro domains/families are not exact RegX3 identities. |
| source-11 | source:ols:GO0004035-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004035 | context_only | Native active alkaline-phosphatase molecular function, definition, synonyms, namespace and external mappings read. Rhea15017 is a broader reaction match. This term is not an equivalent organism-level phenotype class. |
| source-12 | source:ols:GO0006355-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0006355 | context_only | Native active term identity, namespace, definition, synonyms and mappings inspected. It grounds the general biological-process label; phoA-specific positive regulation is supplied by primary experimental context, not the ontology alone. |
| source-13 | source:interpro:IPR001952-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001952/ | context_only | Native family type, definition, member databases, hierarchy, literature and overlaps read. Q8VP63 membership confirmed separately. The core superfamily and active-site signature are distinct from the selected family. |
| source-14 | source:chebi:CHEBI61146-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/61146/ | context_only | Native active chemical identity, definition, full InChI, formula, formal charge and ontology relations read. The selected forms balance pNPP(2-)+water to neutral4-nitrophenol+HPO4(2-). This is a reference reaction, not measured solution speciation at pH8. |
| source-15 | source:chebi:CHEBI16836-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/16836/ | context_only | Native active chemical identity, definition, full InChI, formula, formal charge and ontology relations read. The selected forms balance pNPP(2-)+water to neutral4-nitrophenol+HPO4(2-). This is a reference reaction, not measured solution speciation at pH8. |
| source-16 | doi:10.1155/2021/8888641; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML | supports | Reused native JATS; Methods 2.8 and complete Results 3.3/Table 2 reread for alkaline phosphatase. Prior recorded assessment of isolate selection and taxonomy retained. API ZYM positivity in three urease-selected isolates does not establish secretion, prevalence or a PhoA identity. |
| source-17 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native identity, definition, formula, formal charge and full InChI inspected. These are reference chemical forms for hydrolysis. Water consumption and phosphate formation are chemical interpretation, not separately measured outputs of the cited pNPP whole-cell assays; phosphate speciation at pH 8 was not measured. |
| source-18 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native identity, definition, formula, formal charge and full InChI inspected. These are reference chemical forms for hydrolysis. Water consumption and phosphate formation are chemical interpretation, not separately measured outputs of the cited pNPP whole-cell assays; phosphate speciation at pH 8 was not measured. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research, agents, PRs, merges or mapping-status promotion.
- The 2003 and 2007 primary studies were inspected as publisher-text extractions including Methods, Results, captions and tables. Native fullTextXML requests returned HTTP500. Original figure pixels, supplementary files and raw measurements were not acquired.
- The 2003 pNPP assay uses substrate solution at2mM, pH8 and420nm. Cultures were grown at37C, but the assay reaction temperature is not separately stated. Table2 shows residual activity in the phoA deletion; it also reports no growth for the pstB mutant at both tested Pi concentrations. Supernatants were concentrated100-fold. SD does not establish independent-culture sample counts.
- A0QR75 is UNREVIEWED entry131/sequence1, assigned to UP000000757 and strain taxon246196. Its511-residue sequence exactly matches the independently read AY069934/AAL50185.1 deposition and Q8VP63. Two native ordered loci prevent a unique-locus claim; this is not an accession-merge assertion or experimental-stock authentication. Q8VP63 lacks the required proteome/experimental-structure route and is retained as context, not an example. I7FF26 has the same sequence but no proteome in the inspected result; A0R3K8 is a different predicted PhoD-like protein.
- RegX3 Q9F868 is REVIEWED entry143/sequence1,228residues, strain taxon246196 and UP000000757. Its specific protein identity is retained label-only because inspected cross-references denote broader families/domains. The direct mechanistic study used His6 constructs expressed in E. coli, D52N controls and truncated SenX3. Native reference and experimental constructs remain distinct.
- The 2007 study links phosphorylation-dependent promoter binding/footprinting to expression and activity. SenX3 insertion and deletion phenotypes differ and involve downstream regX3 context. No universal RegX3 essentiality or allosteric PhoA activation is asserted. DNA concentration differs100pM in Methods versus200pM in the Figure4 caption, and phoA fragment size differs167bp in Results versus157bp in that caption. These discrepancies are retained rather than silently reconciled. Reported SD does not establish culture replication.
- The 2025 native JATS was read for full Results/Discussion and captions plus selected Methods3.1/Table1,3.6,3.8,3.11. Cloning, purification and qPCR Methods were not fully assessed. The assay uses pH8,37C,4mM pNPP,40min and405nm, with Pi added to stop the reaction. At least three biological replicates are reported. These conditions are not interchangeable with2003 or2007.
- The 2025 pstB-deletion and soluble-SenX3 results challenge obligatory membrane Pst signaling. Intracellular Pi changes are interpretation of interventions, not direct concentration measurements. Purified proteins support a PhoU1/Pi-dependent shift in net RegX3 phosphorylation; proposed Pi-binding residues and contact interfaces remain models. Some mutant data are not shown. RegX3 was partly phosphorylated after expression in E. coli, and a Results sentence naming SenX3 conflicts with the Figure7 RegX3 substrate description.
- pNPP(2-)+H2O -&gt; neutral4-nitrophenol+HPO4(2-) balances reference atoms and charge. Actual solution speciation, independent water consumption and phosphate coproduct quantification were not measured in the selected whole-cell assays. Optical readout concerns the nitrophenol/phenolate pool. The graph separates primary assay observations from GO-supported hydrolysis interpretation and does not imply a physiological substrate or nutritional benefit.
- The retained API ZYM phenotype concerns three urease-selected soil isolates. Relevant native Methods and Table2 were reread; nearest-relative names are not exact isolate identities, and positivity does not prove secretion or PhoA identity. Native JATS says is-retracted=no, without an exhaustive retraction-registry claim.
- Eighteen selected acquisitions comprise seventeen distinct byte objects: two query-specific UniProt results are byte-identical and retain separate request provenance. Immutable library records and objects verify; current receipts remain pending, not confirmed sharing. Empty catalog results and failed gets do not prove remote absence. Water provider acquisition time is unknown and is not replaced by its library import time. Recorded CBORG budget failures and Elsevier429 were respected.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T004525Z-alkaline-phosphatase-phoa-regx3
kind: record
repository: culturebotai/TraitMech
title: 'Alkaline phosphatase: PhoA hydrolysis and RegX3 control'
started_at: '2026-12-12T23:42:13Z'
finished_at: '2026-12-13T00:45:25Z'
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
summary: Assess the representative PhoA hydrolysis and RegX3 expression-control graph,
  exact protein sequence attribution, assay chemistry and source-model boundaries,
  while retaining separate soil-isolate phenotype evidence.
source:
  git_revision: bdc9cbb4e5f78199edeee61627cc75e1afba3d12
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
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 4d48346b5152c542170de89f0395c571d989d2921365e37787b6fd6b861f40fd
    role: context
  - path: app/dashboard/priority.json
    sha256: 4638fcef5ccbd75984e6ece130c46ac230324819dc118f3f11fd29b8cbab9db6
    role: context
  - path: app/discussions/data.js
    sha256: a48b8d7295714bfa7fd0e2cfbf387dc2e700179e17bbe86b2938bad7fd9fcd97
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/alkaline_phosphatase_activity.yaml
    sha256: f7ea077a2c105edb73eb6276dc2d013b7321858eacedfc7fcc23e9f36ad91ada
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
  - path: history/records/alkaline_phosphatase_activity/2026-12-13T002302Z-codex-d98e4e.yaml
    sha256: e9ad16a1a2b53dd219f6f5f801930491357e9574ede6b841fb426694ac51b92a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 38601f14278b5b351fdbbe73a346a04ee063307073e0b129b9f479cfe780eb3b
    role: context
  - path: pages/category/physiology.html
    sha256: 37bedbb53e6779c4459e23bd00af4fbbf0efd7957f8558d940528933a53e3ef1
    role: context
  - path: pages/data/traits.json
    sha256: 1fe0c174e552c87e3bd0a13f86def9fd119eb5a052e524b35dd615572f98bcf1
    role: context
  - path: pages/traits/physiology/alkaline_phosphatase_activity.html
    sha256: 4f4b751430570bf794c2fbc9a1efb67f024e14379a4d166e185a9b4bbbf3b228
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 36706d91dd0b06ff277a33122684c0a9178e6ae7c46b414b27081a41875fe949
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: bd364510eaab6e507bf4d8c6eb145ff9e7c4dca4bd17fb0bf7884e81ef75a47d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2874074441ec2dffc441dccf34eda8104601bec7e7a8049df1417180f884375b
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7aabb75e1ca7b81043eb6be7868335ed7aff3b27681c8fee597a7aae116397b7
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
    sha256: 7ab99213060df3d629c21b8ba7aacdc367567925b80253a33e3a47575d07f234
    role: context
  - path: research/alkaline_phosphatase_activity-causal-research-2026-12-13.md
    sha256: 67cdd641c094e0abfe07683125a2c4ca9a2ae7d4863e191af0fbc8d3a15c5a95
    role: context
  - path: research/alkaline_phosphatase_activity-causal-sources-2026-12-13.json
    sha256: 441117d8f1a401ec1b9c54aac6544e44e5701cc32ae641652c0db60fe0faed46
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
- target_id: traitmech:000141
  path: data/traits/physiology/alkaline_phosphatase_activity.yaml
  label: alkaline phosphatase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record; definition, identifier,
    parent, canonical example and PROPOSED status retained.
scope:
  description: Complete record, all nine nodes and eight edges, source evidence, protein
    examples, discussions, history and affected generated products.
  selection: One complete trait record, with a representative microbial mechanism;
    no whole-family or whole-corpus completion claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000141
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged from the initial inventory.
  - target: Other phosphatases and unrelated microbial regulatory systems
    reason: PhoX, PhoD and E. coli PhoBR mechanisms are not assigned to the represented
      M. smegmatis PhoA route.
  - target: Uninspected source material
    reason: Original figure pixels, supplementary files and raw measurements; selected
      2025 cloning, purification and qPCR Methods retain their stated access limits.
  - target: Global mapping owners and parent graph
    reason: Parent identity and hierarchy context checked; no new scientific reassessment
      of its separate mechanism or shared mapping changes.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000141
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000141
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000141
  command: uv run --offline python .temp/causal-20261210/inspect_alph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unrelated protein uses, mapping owners
    and ontology lock remain unchanged.
  target_ids:
  - traitmech:000141
  command: uv run --offline python .temp/causal-20261210/verify_alph_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eighteen source acquisitions, seventeen distinct byte objects and seventeen
    quotation occurrences verify; publication remains pending.
  target_ids:
  - traitmech:000141
  command: uv run --offline python .temp/causal-20261210/verify_alph_sources_v3.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Final candidate passes all maintained graph, predicate, snippet, anchor,
    schema and grounding checks. Earlier reused/underspecified excerpt findings are
    retained in failed canaries.
  target_ids:
  - traitmech:000141
  command: uv run --offline python .temp/causal-20261210/check_alph_candidate_v3.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: A0QR75 and Q9F868 passed native accession, taxon, status, version and proteome
    checks.
  target_ids:
  - traitmech:000141
  command: uv run --offline python .temp/causal-20261210/run_alph_protein_check_v3.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:web:alph-kriakov2003-publisher-extraction
  locator: https://journals.asm.org/doi/full/10.1128/jb.185.16.4983-4991.2003
  accessed_at: '2026-12-12T23:46:50.789082Z'
  support: supports
  summary: Publisher extracted title, abstract, Methods, Results/Discussion, all figure
    captions and Tables1–2 read. No original figure pixels or underlying raw data.
    Primary experiments distinguished from E. coli background and computational predictions.
  snapshot_sha256: a05a3e78d8ed5d9a85a997c607e1c394f2e9e5c39338ba8538c22c7ebab7d747
- evidence_id: source-2
  kind: primary_source
  reference: source:web:alph-regx32007-publisher-extraction
  locator: https://journals.asm.org/doi/full/10.1128/jb.00190-07
  accessed_at: '2026-12-12T23:53:09.186171Z'
  support: supports
  summary: Publisher extracted title, abstract, complete Methods, Results/Discussion,
    seven figure captions and plasmid table read. Native XML returned500. No original
    figures or raw data. Genetic/transcriptional/EMSA/footprint evidence distinguished
    from sensing-model proposals.
  snapshot_sha256: f802f57ea6ddda42f7d88af878694ac263376cc063baa916abec6fc992edef8d
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/j.jbc.2025.110435
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12301784/fullTextXML
  accessed_at: '2026-12-12T23:52:08.906529Z'
  support: supports
  summary: Native JATS metadata and license, full Results/Discussion and figure captions,
    plus Methods3.1/Table1,3.6,3.8,3.11 read. Methods on cloning, purification and
    qPCR were not fully assessed. No figure pixels, supplementary files or raw data
    inspected.
  snapshot_sha256: 16f8c0d94e3ea556ec4dd0664c811be375c50a776f735d84c8917f5a50500145
- evidence_id: source-4
  kind: database
  reference: source:uniprot:search-AY069934-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=AY069934&format=json&size=25
  accessed_at: '2026-12-12T23:49:42.179673Z'
  support: context_only
  summary: 'Native search returned one unreviewed PhoA entry Q8VP63, entry95/sequence1,
    with species taxon1772, the primary paper, AY069934/AAL50185.1 and IPR001952.
    Full source identity, sequence, annotations and references read; references/cross-references
    reread after a truncated combined display. No proteome or exact experimental-stock
    authentication established. Native accession and nucleotide entry follow-up planned.
    Requested page size: 25.'
  snapshot_sha256: d13508ebf64dcc0cb80a458963856709d175a8b71ef5256b977cb52cc08882ca
- evidence_id: source-5
  kind: database
  reference: source:uniprot:phoA-smegmatis-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AphoA%29%20AND%20%28taxonomy_id%3A1772%29&format=json&size=25
  accessed_at: '2026-12-12T23:57:53.001853Z'
  support: context_only
  summary: The native gene/taxonomy search returns only Q8VP63 and is byte-identical
    to the separately registered AY069934 search result. This query outcome is not
    exhaustive evidence that no strain-matched proteome entry exists; an independent
    protein-name query of verified taxon246196 follows.
  snapshot_sha256: d13508ebf64dcc0cb80a458963856709d175a8b71ef5256b977cb52cc08882ca
- evidence_id: source-6
  kind: database
  reference: source:uniprot:alkaline-phosphatase-246196-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28protein_name%3A%22alkaline%20phosphatase%22%29%20AND%20%28organism_id%3A246196%29&format=json&size=25
  accessed_at: '2026-12-13T00:03:09.369305Z'
  support: context_only
  summary: All three names, statuses, versions, organisms, genes, sequences, reference
    metadata and relevant EMBL/RefSeq/Proteomes/InterPro cross-references inspected.
    Broad automatic annotations were not adopted as primary evidence. Search result
    is query-limited, not a complete proteome inventory.
  snapshot_sha256: 4aa2dc61992e3555676bea7a16a5a7d0075f218d47d91d8bc4208f87f8cf124f
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q8VP63-json
  locator: https://rest.uniprot.org/uniprotkb/Q8VP63.json
  accessed_at: '2026-12-12T23:53:24.778451Z'
  support: context_only
  summary: Native accession record matches the previously read complete search result.
    The full2233-base ENA record was read; its511-residue deposited translation equals
    UniProt Q8VP63 sequence1. Paper, accession, gene, taxon1772 and InterPro family
    match reciprocally. Neither database source has an explicit strain qualifier or
    proteome assignment for this accession; mc2 155 derivatives come from the paper.
    This is not an authenticated experimental-stock sequence.
  snapshot_sha256: e447e2c80cc5c9fc74788c5858b5aa5b2d6cfc5f3e9e454796330168b73e8dc1
- evidence_id: source-8
  kind: database
  reference: source:ena:AY069934-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/AY069934.1
  accessed_at: '2026-12-12T23:53:25.351571Z'
  support: context_only
  summary: Native accession record matches the previously read complete search result.
    The full2233-base ENA record was read; its511-residue deposited translation equals
    UniProt Q8VP63 sequence1. Paper, accession, gene, taxon1772 and InterPro family
    match reciprocally. Neither database source has an explicit strain qualifier or
    proteome assignment for this accession; mc2 155 derivatives come from the paper.
    This is not an authenticated experimental-stock sequence.
  snapshot_sha256: 0690da76700b9712971b618c8e01a963eaf02d4f88bb614a5fca04a0ba7e3fbf
- evidence_id: source-9
  kind: database
  reference: source:uniprot:A0QR75-json
  locator: https://rest.uniprot.org/uniprotkb/A0QR75.json
  accessed_at: '2026-12-13T00:05:04.692005Z'
  support: context_only
  summary: Native entry equals the inspected strain search result; primary accession,
    entry status, versions, organism, proteome, genes,511-residue sequence, reference
    metadata, relevant cross-references, catalytic/cofactor comments and automatic
    feature annotations checked. Native sequence exactly matches the AY069934/AAL50185.1
    primary-study deposition and Q8VP63. Native entry contains two ordered loci and
    no direct mechanistic-paper reference; role evidence is independently traced to
    the primary deposition and experiments.
  snapshot_sha256: d2b3e948b7079f91422bc5da9190d490bbea3611fcec6d3bbbed6b502f259125
- evidence_id: source-10
  kind: database
  reference: source:uniprot:Q9F868-json
  locator: https://rest.uniprot.org/uniprotkb/Q9F868.json
  accessed_at: '2026-12-12T23:56:09.741208Z'
  support: context_only
  summary: 'Full native reviewed RegX3 entry143/sequence1 read: mc2 155/ATCC700084
    taxon246196, MSMEG_0937, UP000000757,228-residue sequence and direct2007 citation.
    MutagenesisD52N and experimental construct context checked against primary text.
    Broader InterPro domains/families are not exact RegX3 identities.'
  snapshot_sha256: 0ef0a97035c35b772ba92d6a0eecb740ec8025faac9fcb2ebfb9737d61c1be4f
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0004035-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004035
  accessed_at: '2026-12-12T23:49:43.169568Z'
  support: context_only
  summary: Native active alkaline-phosphatase molecular function, definition, synonyms,
    namespace and external mappings read. Rhea15017 is a broader reaction match. This
    term is not an equivalent organism-level phenotype class.
  snapshot_sha256: dde22d65162f04e72e04f92caa6cfc9a62366f6300dc345c3ec74a8650b5d9c9
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0006355-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0006355
  accessed_at: '2026-12-13T00:07:22.946850Z'
  support: context_only
  summary: Native active term identity, namespace, definition, synonyms and mappings
    inspected. It grounds the general biological-process label; phoA-specific positive
    regulation is supplied by primary experimental context, not the ontology alone.
  snapshot_sha256: 74522d0020007be27bea0441ca043f24d124c6548b4eb60b77de3ee37cc578ba
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR001952-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001952/
  accessed_at: '2026-12-12T23:49:44.038081Z'
  support: context_only
  summary: Native family type, definition, member databases, hierarchy, literature
    and overlaps read. Q8VP63 membership confirmed separately. The core superfamily
    and active-site signature are distinct from the selected family.
  snapshot_sha256: 5ed98630c149db5daf3275b07e1a48b7981062b4c89b23e3ba81515d4955c825
- evidence_id: source-14
  kind: database
  reference: source:chebi:CHEBI61146-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/61146/
  accessed_at: '2026-12-12T23:56:08.082791Z'
  support: context_only
  summary: Native active chemical identity, definition, full InChI, formula, formal
    charge and ontology relations read. The selected forms balance pNPP(2-)+water
    to neutral4-nitrophenol+HPO4(2-). This is a reference reaction, not measured solution
    speciation at pH8.
  snapshot_sha256: 39bd1396271d476dd25c51b41c3c9381dddabb6efd416dfcf421040187a535d5
- evidence_id: source-15
  kind: database
  reference: source:chebi:CHEBI16836-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/16836/
  accessed_at: '2026-12-12T23:56:08.981793Z'
  support: context_only
  summary: Native active chemical identity, definition, full InChI, formula, formal
    charge and ontology relations read. The selected forms balance pNPP(2-)+water
    to neutral4-nitrophenol+HPO4(2-). This is a reference reaction, not measured solution
    speciation at pH8.
  snapshot_sha256: fc639b2985fbad84a7a3a0472f8f312eadd23e84a4b1acfe5dc29190d5b7011e
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1155/2021/8888641
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML
  accessed_at: '2026-12-12T23:27:41.540748Z'
  support: supports
  summary: Reused native JATS; Methods 2.8 and complete Results 3.3/Table 2 reread
    for alkaline phosphatase. Prior recorded assessment of isolate selection and taxonomy
    retained. API ZYM positivity in three urease-selected isolates does not establish
    secretion, prevalence or a PhoA identity.
  snapshot_sha256: 233c3e19323c48ff662ae8b0a73996106c27a0e6f6a0aaef0b69a1ab227eb1fc
- evidence_id: source-17
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T00:19:17.430179Z'
  support: context_only
  summary: Native identity, definition, formula, formal charge and full InChI inspected.
    These are reference chemical forms for hydrolysis. Water consumption and phosphate
    formation are chemical interpretation, not separately measured outputs of the
    cited pNPP whole-cell assays; phosphate speciation at pH 8 was not measured.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-13T00:19:17.430758Z'
  support: context_only
  summary: Native identity, definition, formula, formal charge and full InChI inspected.
    These are reference chemical forms for hydrolysis. Water consumption and phosphate
    formation are chemical interpretation, not separately measured outputs of the
    cited pNPP whole-cell assays; phosphate speciation at pH 8 was not measured.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
assessments:
- assessment_id: identity
  area: identity
  topic: Physiological phenotype and hierarchy
  outcome: supported
  summary: The record denotes an organism-level activity phenotype, remains a child
    of phenotype and retains its PROPOSED identifier. The primary cloning/complementation
    experiments support the definition and existing species-level canonical example.
    GO0004035 is a molecular function rather than an equivalent TraitRecord xref.
    The parent record is context, not independent experimental evidence.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-1
  - source-11
- assessment_id: catalytic-function
  area: graph
  topic: PhoA family, enzyme activity and phenotype
  outcome: supported
  summary: Nodes alph_phoa_family/alph_catalytic_function and edges0/7 connect the
    family, assayed function and phenotype. InterPro IPR001952 is the relevant family;
    gene symbols remain metadata. Cloning and complementation establish activity beyond
    sequence similarity. Table2 residual activity in the deletion strain prevents
    a universal PhoA-dependence assertion.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-1
  - source-13
  - source-11
- assessment_id: chemical-participants
  area: graph
  topic: Assay substrate and interpreted hydrolysis products
  outcome: supported
  summary: Edges1–4 represent pNPP and water inputs and nitrophenol/inorganic-phosphate
    outputs. Primary experiments supply pNPP and measure optical activity. GO defines
    the hydrolysis class; water consumption and phosphate formation are chemical interpretations,
    not independent measurements. Reference atoms and charges balance; neutral nitrophenol
    is not claimed as the dominant colored species. Physiological substrate specificity
    and native growth benefit remain unresolved.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-1
  - source-11
  - source-14
  - source-15
  - source-17
  - source-18
- assessment_id: regulatory-branch
  area: graph
  topic: Phosphorylation-dependent expression control
  outcome: supported
  summary: Edges5–6 connect RegX3 participation in transcriptional regulation to increased
    PhoA activity through expression. Promoter binding/footprinting, controls and
    expression/activity tests support the branch. It is not direct allosteric activation.
    The represented role is conditional on phosphorylated RegX3 and the tested strain/construct
    context; differing senX3 insertion/deletion phenotypes and 2007 assay inconsistencies
    are retained.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-2
  - source-10
  - source-12
- assessment_id: protein-identity
  area: grounding
  topic: Exact sequence bridge and construct limits
  outcome: supported
  summary: A0QR75 entry131/sequence1 is an unreviewed mc2 155 reference with UP000000757.
    Its511-residue sequence equals AY069934/AAL50185.1 and Q8VP63. Two listed loci
    are not collapsed into a unique gene assignment, and this is not a merge or experimental-stock
    claim. Q8VP63 and I7FF26 lack the selected proteome route; the different predicted
    A0R3K8 is excluded. RegX3 Q9F868 entry143/sequence1 is reviewed and primary-linked;
    its domain cross-references are not used as an exact RegX3 family identity. Native
    precursors, mature enzyme and recombinant His6/D52N constructs remain distinct.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-9
  - source-8
  - source-7
  - source-4
  - source-5
  - source-6
  - source-10
  - source-1
  - source-2
- assessment_id: assay-and-isolate-context
  area: evidence
  topic: Distinct assay and population scopes
  outcome: supported
  summary: The 2003 pH8/420nm assay specifies culture growth at37C without a separate
    assay reaction temperature. The 2007 experiments use no added versus50mM Pi. The
    2025 pNPP reaction uses37C,405nm and different concentration/timing, with at least
    three biological replicates. Older SD does not establish culture replication.
    Soil API ZYM positivity concerns three urease-selected isolates and proves neither
    secretion nor PhoA identity; nearest relatives are not exact isolate identities.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-16
- assessment_id: remaining-gaps
  area: completeness
  topic: Sensing, maturation and native contribution
  outcome: supported
  summary: All eight represented edges have scoped support. The representative graph
    gap is resolved while the phenotype ontology gap and explicit upstream-sensing/native-role
    questions remain open. The2025 pstB and soluble-SenX3 experiments qualify an obligatory
    membrane-Pst model. Pi-binding residues, interfaces and intracellular Pi changes
    remain modeled or inferred; no universal essentiality, exact maturation, metal
    occupancy or physiological substrate claim is added.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-3
  - source-2
  - source-1
  - source-11
- assessment_id: provenance
  area: provenance
  topic: Source integrity and guarded completion
  outcome: supported
  summary: Eighteen selected acquisitions represent seventeen distinct byte objects,
    with separate query provenance for identical results. All library objects and
    immutable records verify; seventeen exact evidence occurrences accompany the guarded
    event and append-only history. Failed excerpt canaries remain preserved; the final
    canary, live protein audit, maintained regeneration, product checks and committed-source
    QC passed. Publication remains pending. No paid research, independent sign-off
    or status promotion is implied.
  target_ids:
  - traitmech:000141
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-16
  - source-9
  - source-10
findings: []
actions: []
links:
- research/alkaline_phosphatase_activity-causal-sources-2026-12-13.json
- research/alkaline_phosphatase_activity-causal-research-2026-12-13.md
- history/records/alkaline_phosphatase_activity/2026-12-13T002302Z-codex-d98e4e.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research,
  agents, PRs, merges or mapping-status promotion.
- The 2003 and 2007 primary studies were inspected as publisher-text extractions including
  Methods, Results, captions and tables. Native fullTextXML requests returned HTTP500.
  Original figure pixels, supplementary files and raw measurements were not acquired.
- The 2003 pNPP assay uses substrate solution at2mM, pH8 and420nm. Cultures were grown
  at37C, but the assay reaction temperature is not separately stated. Table2 shows
  residual activity in the phoA deletion; it also reports no growth for the pstB mutant
  at both tested Pi concentrations. Supernatants were concentrated100-fold. SD does
  not establish independent-culture sample counts.
- A0QR75 is UNREVIEWED entry131/sequence1, assigned to UP000000757 and strain taxon246196.
  Its511-residue sequence exactly matches the independently read AY069934/AAL50185.1
  deposition and Q8VP63. Two native ordered loci prevent a unique-locus claim; this
  is not an accession-merge assertion or experimental-stock authentication. Q8VP63
  lacks the required proteome/experimental-structure route and is retained as context,
  not an example. I7FF26 has the same sequence but no proteome in the inspected result;
  A0R3K8 is a different predicted PhoD-like protein.
- RegX3 Q9F868 is REVIEWED entry143/sequence1,228residues, strain taxon246196 and
  UP000000757. Its specific protein identity is retained label-only because inspected
  cross-references denote broader families/domains. The direct mechanistic study used
  His6 constructs expressed in E. coli, D52N controls and truncated SenX3. Native
  reference and experimental constructs remain distinct.
- The 2007 study links phosphorylation-dependent promoter binding/footprinting to
  expression and activity. SenX3 insertion and deletion phenotypes differ and involve
  downstream regX3 context. No universal RegX3 essentiality or allosteric PhoA activation
  is asserted. DNA concentration differs100pM in Methods versus200pM in the Figure4
  caption, and phoA fragment size differs167bp in Results versus157bp in that caption.
  These discrepancies are retained rather than silently reconciled. Reported SD does
  not establish culture replication.
- The 2025 native JATS was read for full Results/Discussion and captions plus selected
  Methods3.1/Table1,3.6,3.8,3.11. Cloning, purification and qPCR Methods were not
  fully assessed. The assay uses pH8,37C,4mM pNPP,40min and405nm, with Pi added to
  stop the reaction. At least three biological replicates are reported. These conditions
  are not interchangeable with2003 or2007.
- The 2025 pstB-deletion and soluble-SenX3 results challenge obligatory membrane Pst
  signaling. Intracellular Pi changes are interpretation of interventions, not direct
  concentration measurements. Purified proteins support a PhoU1/Pi-dependent shift
  in net RegX3 phosphorylation; proposed Pi-binding residues and contact interfaces
  remain models. Some mutant data are not shown. RegX3 was partly phosphorylated after
  expression in E. coli, and a Results sentence naming SenX3 conflicts with the Figure7
  RegX3 substrate description.
- pNPP(2-)+H2O -> neutral4-nitrophenol+HPO4(2-) balances reference atoms and charge.
  Actual solution speciation, independent water consumption and phosphate coproduct
  quantification were not measured in the selected whole-cell assays. Optical readout
  concerns the nitrophenol/phenolate pool. The graph separates primary assay observations
  from GO-supported hydrolysis interpretation and does not imply a physiological substrate
  or nutritional benefit.
- The retained API ZYM phenotype concerns three urease-selected soil isolates. Relevant
  native Methods and Table2 were reread; nearest-relative names are not exact isolate
  identities, and positivity does not prove secretion or PhoA identity. Native JATS
  says is-retracted=no, without an exhaustive retraction-registry claim.
- 'Eighteen selected acquisitions comprise seventeen distinct byte objects: two query-specific
  UniProt results are byte-identical and retain separate request provenance. Immutable
  library records and objects verify; current receipts remain pending, not confirmed
  sharing. Empty catalog results and failed gets do not prove remote absence. Water
  provider acquisition time is unknown and is not replaced by its library import time.
  Recorded CBORG budget failures and Elsevier429 were respected.'
tags:
- microbiology
- alkaline-phosphatase
- phoa
- regx3
- protein-identity
- assay-scope
```
