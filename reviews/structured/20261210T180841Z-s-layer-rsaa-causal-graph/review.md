# RsaA S-layer assembly and O-antigen attachment

- Review: 20261210T180841Z-s-layer-rsaa-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T17:22:18Z
- Finished UTC: 2026-12-10T18:08:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

One representative bacterial mechanism distinguishes RsaA identity, calcium-dependent O-antigen association, lattice organization and the attached physical surface layer.

## Scope And Provenance

All seven nodes and nine edges of the replacement graph, one native protein example, new CB15 canonical example and explicit diversity gap.

Selection: A generic microbial surface-structure sketch with an unsupported class-wide N-terminal assembly generalization.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fa5f9e587a80373be0c92c534607080d2869fcd5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000064 | data/traits/morphology/s_layer.yaml | maintained | S-layer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-graphs | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-predicate-domains | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-snippets | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-uniprot | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| ground-nodes | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| ground-predicates | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-proposals | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| check-biolink-coverage | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-pages | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-priority-dashboard | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-discussions-data | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| validate-history | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| validate-products | passed | True | traitmech:000064 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000064 | Twelve new excerpts match inspected originals or the native accession response. Graph, predicate, protein and unapplied-grounding checks pass. Two initially too-short snippets were corrected before application. One unchanged record-level missing snippet is retained. |
| Full repository QC | passed | True | traitmech:000064 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### RsaA, O-antigen and calcium-dependent association

graph: supported. Targets: traitmech:000064.

In s_layer_rsaa_assembly_and_attachment, edges0–2 connect slayer_rsaa, slayer_lps_association, slayer_o_antigen and slayer_calcium. Purified engineered N-terminal fragment binding, cryo-EM density, native MS and calcium removal/re-addition support this conditional association. The fragment is residues2–250 plus TEV-site residues; LPS was partially hydrolyzed. Predominant 20/21-mer complexes and the focused inner structural subunits are not native-cell lattice stoichiometry. EGTA prevents decoration in the tested cell-addition assay. No universal threshold or individual-site necessity is inferred.

### Lateral organization and the physical layer

graph: supported. Targets: traitmech:000064.

Edges3–5 connect RsaA and calcium to slayer_organization and its physical-layer output slayer_attached_lattice. Purified CB15N/NA1000 protein forms sheets under tested calcium/strontium conditions. C-terminal crystal contacts agree with the native stalk array. Reconstituted sheets have short-range order and flexibility; assembly contributes the array but does not by itself establish attachment. The GO organization class includes more than this represented assembly phase. Neither observed contacts nor ion positions establish a time-resolved assembly pathway or universal calcium requirement.

### Attachment, composition and morphological realization

graph: supported. Targets: traitmech:000064.

Edges6–8 link association to surface attachment, RsaA part-of the physical layer and that layer to slayer_trait. Native-cell tomography supports spatial organization. Exogenous N-terminal fragments produce three proximal density layers; full-length addition yields a partial outer lattice and irregular spirals, not full native restoration. The 2020 high-resolution native average reuses the 2017 stalk dataset and is not an independent imaging cohort. Component and trait edges are explicit compositional/morphological interpretations. LPS-guided movement, premature-assembly steric effects and gap filling remain proposals; no permeability, protection, fitness or host-response effects are added.

### Native protein reference and whole-protein semantic scope

grounding: supported. Targets: traitmech:000064.

P35828 is reviewed entry146/sequence4, native CB15 taxon190650, rsaA/CC_1007 and UP000001816. It is not independent sequencing of experimental stocks, TEV-site constructs or cleavage products. IPR001343 is a repeat; IPR011049 a C-terminal structural superfamily; the native Pfam cross-reference PF19198 describes the N-terminal domain. None exactly identifies the whole RsaA protein, so its reviewed label-only disposition is justified. Protein-specific disposition fields do not appear on the other six nodes.

### Chemical, process, component and effect semantics

grounding: supported. Targets: traitmech:000064.

CHEBI29108 identifies Ca2+ and CHEBI64637 the repetitive O-polysaccharide class, not the exact strain-specific chain structure. GO0045232 identifies S-layer organization and GO0030115 the physical component; the trait remains traitmech000064. An input binding partner need not be chemically consumed. Broad Biolink affects_likelihood_of and affects preserve experimental polarity in labels and notes, avoiding process-only RO regulation on a chemical input or physical-layer output. Ontology identity does not establish biological causality.

### Removal of a class-wide domain claim and deferred alternatives

scope: supported. Targets: traitmech:000064.

The former class-wide N-terminal assembly assertion is replaced by a representative RsaA branch. Sagmeister2024 distinguishes Lactobacillus assembly regions and C-terminal binding domains, with different positions in related lineages. Its detailed lattice combines crystal contacts, predictions and earlier experiments. Fragment ITC with commercial B.subtilis LTA and amylovorus-domain NMR with synthetic GroP fragments do not alone identify the native anchoring polymer or establish complete cellular assembly. P35829 current NCFM taxonomy and older ATCC4356 references are not equated. IPR004903 is a whole Lactobacillus family; IPR024968 is a partial domain. These alternatives inform the explicit gap and are not added as a second graph or native example. Selected Smit2001 access attempts did not yield an inspected original.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/nmicrobiol.2017.59; https://www2.mrc-lmb.cam.ac.uk/groups/JYL/PDF/s-layer-nmicrobiol201759.pdf | supports | Bharat2017 scientific text and main Figures1–4 inspected for native versus purified context, RsaA lattice structure and calcium-dependent reconstitution. Unlisted supplements and raw data not inspected.; Original author-hosted PDF; timing basis: HTTP retrieval completion |
| source-2 | doi:10.1073/pnas.2401686121; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11181022/fullTextXML | supports | Main scientific text inspected for measured recombinant-domain binding versus proposed lattice architecture and taxon-specific domain positions. Supports the explicit follow-up boundary, not a second native assembly graph. XML math markup and appendix not independently examined.; Original Europe PMC JATS XML; timing basis: HTTP retrieval completion |
| source-3 | doi:10.1016/j.cell.2019.12.006; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6978808/fullTextXML | supports | Main scientific text, Table1 and Key Resources inspected for calcium perturbation, purified fragment/LPS complexes, native-cell binding and partial reconstitution. The 2017 imaging cohort is reused; proposed dynamic assembly steps are not encoded.; Original Europe PMC JATS XML; timing basis: HTTP retrieval completion |
| source-4 | source:pmc-cloud:PMC11181022-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/PMC11181022.1.json | context_only | Article identity, retraction flag, stated article license and advertised figure MD5 values checked. Metadata is not experimental mechanism evidence.; Original official PMC Cloud metadata JSON; timing basis: HTTP retrieval completion |
| source-5 | source:pmc-cloud:PMC6978808-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/PMC6978808.1.json | context_only | Article identity, retraction flag, stated article license and advertised figure MD5 values checked. Metadata is not experimental mechanism evidence.; Original official PMC Cloud metadata JSON; timing basis: HTTP retrieval completion |
| source-6 | source:pmc:sagmeister2024-figure2-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig02.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-7 | source:pmc:sagmeister2024-figure4-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig04.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-8 | source:pmc:sagmeister2024-figure6-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig06.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-9 | source:pmc:sagmeister2024-figure7-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig07.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-10 | source:pmc:kugelgen2020-gr2-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/gr2.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-11 | source:pmc:kugelgen2020-gr4-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/gr4.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-12 | source:pmc:kugelgen2020-gr5-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/gr5.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-13 | source:pmc:kugelgen2020-figs3-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/figs3.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-14 | source:pmc:kugelgen2020-figs5-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/figs5.jpg | supports | This exact original figure visually inspected with its legend and main Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5 support RsaA association, calcium perturbation and structural limits. No raw-data reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval completion |
| source-15 | source:uniprot:Lacidophilus-slpA-lineage-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AslpA%29+AND+%28taxonomy_id%3A1579%29&amp;format=json&amp;size=25 | context_only | Native accession, sequence/entry version, taxon, strain-specific references and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM versus ATCC4356 comparison is context for a deferred extension, not an added example. Identity does not independently sequence experimental constructs.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-16 | source:uniprot:P35829-json; https://rest.uniprot.org/uniprotkb/P35829.json | context_only | Native accession, sequence/entry version, taxon, strain-specific references and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM versus ATCC4356 comparison is context for a deferred extension, not an added example. Identity does not independently sequence experimental constructs.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-17 | source:uniprot-proteomes:UP000001816-json; https://rest.uniprot.org/proteomes/UP000001816.json | context_only | Native accession, sequence/entry version, taxon, strain-specific references and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM versus ATCC4356 comparison is context for a deferred extension, not an added example. Identity does not independently sequence experimental constructs.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-18 | source:interpro:IPR001343-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001343/ | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-19 | source:interpro:IPR011049-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011049/ | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-20 | source:interpro:IPR004903-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004903/ | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-21 | source:interpro:IPR024968-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR024968/ | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-22 | source:ols4:CHEBI-29108-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_29108 | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-23 | source:quickgo:GO-0030115-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030115 | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-24 | source:ols4:CHEBI-28640-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_28640 | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-25 | source:uniprot-proteomes:UP000006381-json; https://rest.uniprot.org/proteomes/UP000006381.json | context_only | Native accession, sequence/entry version, taxon, strain-specific references and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM versus ATCC4356 comparison is context for a deferred extension, not an added example. Identity does not independently sequence experimental constructs.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-26 | source:ols4:CHEBI-64637-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_64637 | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-27 | source:quickgo:GO-0045232-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0045232 | context_only | Identifier, active status where supplied, name and definition scope inspected. Repeat/domain annotations are not whole-protein identities; organization is broader than the represented assembly event. SlpA-family, TAB-domain and LTA candidates are retained as inspected alternatives for future extension. Ontology identity is not experimental evidence.; Original native ontology API response; timing basis: HTTP retrieval completion |
| source-28 | source:uniprot:P35828-json; https://rest.uniprot.org/uniprotkb/P35828.json | context_only | Native accession, sequence/entry version, taxon, strain-specific references and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM versus ATCC4356 comparison is context for a deferred extension, not an added example. Identity does not independently sequence experimental constructs.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-29 | source:biolink:affects-documentation-html; https://biolink.github.io/biolink-model/affects/ | context_only | Reused inspected official predicate semantics, compared with the pinned Biolink model. Broad effects retain polarity in graph labels and avoid process-only RO regulation semantics.; Original official documentation HTML; timing basis: HTTP retrieval completion |
| source-30 | source:biolink:affects_likelihood_of-documentation-html; https://biolink.github.io/biolink-model/affects_likelihood_of/ | context_only | Reused inspected official predicate semantics, compared with the pinned Biolink model. Broad effects retain polarity in graph labels and avoid process-only RO regulation semantics.; Original official documentation HTML; timing basis: HTTP retrieval completion |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide completion is implied.
- This is a representative Caulobacter RsaA mechanism. Other bacterial and archaeal architectures remain an explicit follow-up; no universal domain position, calcium requirement or protective function is inferred.
- Only the specified original scientific text, tables and figures were inspected. Raw data, unlisted figures, videos, Sagmeister appendix/math markup and the Smit thesis were not independently analyzed. The two RsaA papers reuse a native imaging dataset.
- Purified engineered fragments, heterogeneous LPS preparations, partial reconstitution and native cells support different inferences. Native UniProt references do not independently sequence experimental stocks.
- Thirty selected source objects have verified hashes and receipts: 0 shared through Drive and 30 durable imports with publication pending. Two official predicate sources are reused with original acquisition times. Failed catalog/provenance attempts are retained; their corrections preserve original bytes.
- The initial private draft used an unsupported proteome field and two overly short snippets. Both issues were corrected before guarded application; the passing canary covers the corrected record.
- One unchanged record-level evidence item lacks a snippet. Existing definition, hierarchy, mapping status and legacy Geobacillus example remain outside this mechanism review.
- No paid deep-research job, author contact or access-control bypass was used. Full-text failures for a deferred alternative are not proof of global source absence. Passing validators does not establish review of the unselected corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T180841Z-s-layer-rsaa-causal-graph
kind: record
repository: culturebotai/TraitMech
title: RsaA S-layer assembly and O-antigen attachment
started_at: '2026-12-10T17:22:18Z'
finished_at: '2026-12-10T18:08:41Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; it is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: One representative bacterial mechanism distinguishes RsaA identity, calcium-dependent
  O-antigen association, lattice organization and the attached physical surface layer.
source:
  git_revision: fa5f9e587a80373be0c92c534607080d2869fcd5
  state: git_commit
  inputs:
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/s_layer.yaml
    sha256: fccbe775ee1ffd422005d2bfd90f5e52e7e65de78b983230852505299fa1be62
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: history/records/s_layer/2026-12-10T175319Z-codex-478fcf.yaml
    sha256: 6b3fdbe30f56eecf16703172f1282bf79dcb8c4e0036fb8c7d0b3c357876bc95
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/process-regulation-causal-sources-2026-12-10.json
    sha256: cde199267bb153d047524cc30c77aa140949a5de12af59f6f272bebb540d81f1
    role: context
  - path: research/s_layer-causal-curation-2026-12-10.md
    sha256: b46143b97ad8247dce77c8798dbdda5e48a6a0e394651658150884982791202f
    role: context
  - path: research/s_layer-causal-sources-2026-12-10.json
    sha256: ec243103e3a582ad16c3932d322464baa5413c7281b71c825859560941e947b6
    role: context
  - path: research/traits/morphology/s_layer-deep-research-falcon.md
    sha256: 56263bb29c78d81e81ffbeb24f4428294d8a49dadac09480007f61fb2abe3736
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All seven nodes and nine edges of the replacement graph, one native
    protein example, new CB15 canonical example and explicit diversity gap.
  selection: A generic microbial surface-structure sketch with an unsupported class-wide
    N-terminal assembly generalization.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000064
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other records and independent validation of unchanged definition, Geobacillus
      canonical example and record-level evidence
    reason: Outside this graph-focused observation.
targets:
- target_id: traitmech:000064
  path: data/traits/morphology/s_layer.yaml
  label: S-layer
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/s_layer.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just audit-uniprot --merge-existing --accession P35828
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000064
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: Twelve new excerpts match inspected originals or the native accession response.
    Graph, predicate, protein and unapplied-grounding checks pass. Two initially too-short
    snippets were corrected before application. One unchanged record-level missing
    snippet is retained.
  target_ids:
  - traitmech:000064
  command: uv run python .temp/causal-20261210/check_s_layer_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000064
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/nmicrobiol.2017.59
  locator: https://www2.mrc-lmb.cam.ac.uk/groups/JYL/PDF/s-layer-nmicrobiol201759.pdf
  accessed_at: '2026-12-10T17:23:38Z'
  support: supports
  summary: 'Bharat2017 scientific text and main Figures1–4 inspected for native versus
    purified context, RsaA lattice structure and calcium-dependent reconstitution.
    Unlisted supplements and raw data not inspected.; Original author-hosted PDF;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: 1c213c69b3b306f985a569b753e8ff433c298710a7a0d83fd7b2709be0d7126f
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.2401686121
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11181022/fullTextXML
  accessed_at: '2026-12-10T17:28:14Z'
  support: supports
  summary: 'Main scientific text inspected for measured recombinant-domain binding
    versus proposed lattice architecture and taxon-specific domain positions. Supports
    the explicit follow-up boundary, not a second native assembly graph. XML math
    markup and appendix not independently examined.; Original Europe PMC JATS XML;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: af0b688385cf3605a46ccb0a7e123ece81c5550080672f0c9a22184f6f925f30
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/j.cell.2019.12.006
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6978808/fullTextXML
  accessed_at: '2026-12-10T17:37:37Z'
  support: supports
  summary: 'Main scientific text, Table1 and Key Resources inspected for calcium perturbation,
    purified fragment/LPS complexes, native-cell binding and partial reconstitution.
    The 2017 imaging cohort is reused; proposed dynamic assembly steps are not encoded.;
    Original Europe PMC JATS XML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 62db261bf7ace276e9f3915a5fd9e7d505571d78a9e5315fdef8929fa857b3d3
- evidence_id: source-4
  kind: database
  reference: source:pmc-cloud:PMC11181022-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/PMC11181022.1.json
  accessed_at: '2026-12-10T17:30:42Z'
  support: context_only
  summary: 'Article identity, retraction flag, stated article license and advertised
    figure MD5 values checked. Metadata is not experimental mechanism evidence.; Original
    official PMC Cloud metadata JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: a8d765119dbd6a7b0a709d465120dbf438789b726a3f6e8e6d64b946453522c1
- evidence_id: source-5
  kind: database
  reference: source:pmc-cloud:PMC6978808-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/PMC6978808.1.json
  accessed_at: '2026-12-10T17:39:48Z'
  support: context_only
  summary: 'Article identity, retraction flag, stated article license and advertised
    figure MD5 values checked. Metadata is not experimental mechanism evidence.; Original
    official PMC Cloud metadata JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 477ebcd86a539c303e26a4e2a0532abd8617db454669b23a9d4ccbd9dfb99fd0
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:sagmeister2024-figure2-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig02.jpg
  accessed_at: '2026-12-10T17:31:52Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 0e0f0c078272f44ef4e4119106e90432189a4d3c605319d25c556cc480b54c6f
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:sagmeister2024-figure4-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig04.jpg
  accessed_at: '2026-12-10T17:32:08Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 6902081fc9b1a0875da14f82a8572ad505fa4b3f15f0e4e841ae5a915ebad3b5
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:sagmeister2024-figure6-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig06.jpg
  accessed_at: '2026-12-10T17:32:22Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 60e920b0daea6b3b33b8473d40a03fca8655de0e1169a7d7240a2d13e20ea777
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:sagmeister2024-figure7-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181022.1/pnas.2401686121fig07.jpg
  accessed_at: '2026-12-10T17:32:36Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 65f08e224bd5bd3b5060bc8aff1a41d47a6d15ddf45debe0b197fa3079aa82ba
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:kugelgen2020-gr2-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/gr2.jpg
  accessed_at: '2026-12-10T17:43:01Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 41780aac0ec00c84380f4165c266ce379342241be4d63203d176efd71bb35d8b
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:kugelgen2020-gr4-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/gr4.jpg
  accessed_at: '2026-12-10T17:43:17Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: dff62bdac8d6294457bdf3166826292aff65f7b9130d5ef2c545474ba7cc2aed
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:kugelgen2020-gr5-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/gr5.jpg
  accessed_at: '2026-12-10T17:43:32Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: b0bcf19afd3c3dc2672d35d448ecd3cdb3e5cb863f136b9ed97289db27449065
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:kugelgen2020-figs3-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/figs3.jpg
  accessed_at: '2026-12-10T17:43:46Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 37cd2fc76086fc1b02c0d28cafb0cb8ae839be10da669c242d812d3b9da0a4d7
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:kugelgen2020-figs5-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6978808.1/figs5.jpg
  accessed_at: '2026-12-10T17:44:00Z'
  support: supports
  summary: 'This exact original figure visually inspected with its legend and main
    Methods. Sagmeister Figures2/4/6/7 inform boundaries; vonKugelgen Figures2/4/5/S3/S5
    support RsaA association, calcium perturbation and structural limits. No raw-data
    reanalysis.; Original published PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 45dcddadcb5b8b1dfb1fdc4129559367d63e505a1fad4d3212daee15a8dc14ae
- evidence_id: source-15
  kind: database
  reference: source:uniprot:Lacidophilus-slpA-lineage-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AslpA%29+AND+%28taxonomy_id%3A1579%29&format=json&size=25
  accessed_at: '2026-12-10T17:34:32Z'
  support: context_only
  summary: 'Native accession, sequence/entry version, taxon, strain-specific references
    and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM
    versus ATCC4356 comparison is context for a deferred extension, not an added example.
    Identity does not independently sequence experimental constructs.; Original UniProt
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: f73a8a6ab8e7c8056afe5733f9c7ccfbccfadf1f2902123547c1fcce2f661349
- evidence_id: source-16
  kind: database
  reference: source:uniprot:P35829-json
  locator: https://rest.uniprot.org/uniprotkb/P35829.json
  accessed_at: '2026-12-10T17:39:27Z'
  support: context_only
  summary: 'Native accession, sequence/entry version, taxon, strain-specific references
    and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM
    versus ATCC4356 comparison is context for a deferred extension, not an added example.
    Identity does not independently sequence experimental constructs.; Original UniProt
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: f61b83d5d2bf11ec72b0f69aae5a557a317abbc9f70b2f226a92e33be1721130
- evidence_id: source-17
  kind: database
  reference: source:uniprot-proteomes:UP000001816-json
  locator: https://rest.uniprot.org/proteomes/UP000001816.json
  accessed_at: '2026-12-10T17:39:27Z'
  support: context_only
  summary: 'Native accession, sequence/entry version, taxon, strain-specific references
    and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM
    versus ATCC4356 comparison is context for a deferred extension, not an added example.
    Identity does not independently sequence experimental constructs.; Original UniProt
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: 38f6cb656012430167d7d61e6576436436d3950ee9c636c720204661b1218cfe
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR001343-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001343/
  accessed_at: '2026-12-10T17:39:27Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: e1804ef2b1ae6c516d1e98c1b6786acca377c6bd5cca1b6cc68822db6a02b460
- evidence_id: source-19
  kind: database
  reference: source:interpro:IPR011049-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011049/
  accessed_at: '2026-12-10T17:39:45Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 4932311829f4037776410868ae992174a3e84efc4e45f6d2215ca8e326962220
- evidence_id: source-20
  kind: database
  reference: source:interpro:IPR004903-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004903/
  accessed_at: '2026-12-10T17:39:45Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 6dcec469cc76d26b78d72509a457c9e351ef10da2d8d20bc2a8fc78e966d33a8
- evidence_id: source-21
  kind: database
  reference: source:interpro:IPR024968-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR024968/
  accessed_at: '2026-12-10T17:39:45Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 1c2fe67670c50a0ca9abf0c524c4cda22f149f4801b3c06091ed08c374fd9b36
- evidence_id: source-22
  kind: database
  reference: source:ols4:CHEBI-29108-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_29108
  accessed_at: '2026-12-10T17:39:58Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: e3aa0c69bf7149c7605a28f87bd46c6d296ca8d72f8542992e7ad1c5a4846e9e
- evidence_id: source-23
  kind: database
  reference: source:quickgo:GO-0030115-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030115
  accessed_at: '2026-12-10T17:37:19Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 6afd86320a08b726d03fda6ead941fb4afb36f06be2b7d2f940c35a190616249
- evidence_id: source-24
  kind: database
  reference: source:ols4:CHEBI-28640-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_28640
  accessed_at: '2026-12-10T17:47:13Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 0e2df01ba345899ea3b866b712b943ec1d9615e77c92717695fb746bcaadc7ed
- evidence_id: source-25
  kind: database
  reference: source:uniprot-proteomes:UP000006381-json
  locator: https://rest.uniprot.org/proteomes/UP000006381.json
  accessed_at: '2026-12-10T17:47:13Z'
  support: context_only
  summary: 'Native accession, sequence/entry version, taxon, strain-specific references
    and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM
    versus ATCC4356 comparison is context for a deferred extension, not an added example.
    Identity does not independently sequence experimental constructs.; Original UniProt
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: 334eab0140e77a078d6f87e52dba69327df31034a3304d9bdace368e5e8d080f
- evidence_id: source-26
  kind: database
  reference: source:ols4:CHEBI-64637-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_64637
  accessed_at: '2026-12-10T17:47:28Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: aa19e1e885c407705d4d03d05f812372becde8e00e1ac4d14cd0c0d4fe8c9745
- evidence_id: source-27
  kind: database
  reference: source:quickgo:GO-0045232-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0045232
  accessed_at: '2026-12-10T17:47:27Z'
  support: context_only
  summary: 'Identifier, active status where supplied, name and definition scope inspected.
    Repeat/domain annotations are not whole-protein identities; organization is broader
    than the represented assembly event. SlpA-family, TAB-domain and LTA candidates
    are retained as inspected alternatives for future extension. Ontology identity
    is not experimental evidence.; Original native ontology API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 573df94d03cca23a619ac1a3f38836a70368984baf26d9994dd067722a0f6e30
- evidence_id: source-28
  kind: database
  reference: source:uniprot:P35828-json
  locator: https://rest.uniprot.org/uniprotkb/P35828.json
  accessed_at: '2026-12-10T17:32:15Z'
  support: context_only
  summary: 'Native accession, sequence/entry version, taxon, strain-specific references
    and proteome identity inspected. RsaA is used as a native reference; the SlpA/NCFM
    versus ATCC4356 comparison is context for a deferred extension, not an added example.
    Identity does not independently sequence experimental constructs.; Original UniProt
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: 9d0034affaa4a030c1245bbdb42f1c1fd6272ca209766dec1e1739a9b76a6857
- evidence_id: source-29
  kind: database
  reference: source:biolink:affects-documentation-html
  locator: https://biolink.github.io/biolink-model/affects/
  accessed_at: '2026-12-10T16:51:21Z'
  support: context_only
  summary: 'Reused inspected official predicate semantics, compared with the pinned
    Biolink model. Broad effects retain polarity in graph labels and avoid process-only
    RO regulation semantics.; Original official documentation HTML; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 4d74310b0d2792b4cd50c1dda6175170bc163b8dd475e2fbfbcd1529760d15e2
- evidence_id: source-30
  kind: database
  reference: source:biolink:affects_likelihood_of-documentation-html
  locator: https://biolink.github.io/biolink-model/affects_likelihood_of/
  accessed_at: '2026-12-10T16:51:21Z'
  support: context_only
  summary: 'Reused inspected official predicate semantics, compared with the pinned
    Biolink model. Broad effects retain polarity in graph labels and avoid process-only
    RO regulation semantics.; Original official documentation HTML; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 58eee94a09db8b3106cc2950ab31f66dad390f70635c7150335f46b2d896e8da
assessments:
- assessment_id: association
  area: graph
  topic: RsaA, O-antigen and calcium-dependent association
  outcome: supported
  summary: In s_layer_rsaa_assembly_and_attachment, edges0–2 connect slayer_rsaa,
    slayer_lps_association, slayer_o_antigen and slayer_calcium. Purified engineered
    N-terminal fragment binding, cryo-EM density, native MS and calcium removal/re-addition
    support this conditional association. The fragment is residues2–250 plus TEV-site
    residues; LPS was partially hydrolyzed. Predominant 20/21-mer complexes and the
    focused inner structural subunits are not native-cell lattice stoichiometry. EGTA
    prevents decoration in the tested cell-addition assay. No universal threshold
    or individual-site necessity is inferred.
  target_ids:
  - traitmech:000064
  evidence_ids:
  - source-3
  - source-10
  - source-13
  - source-11
  - source-14
- assessment_id: organization
  area: graph
  topic: Lateral organization and the physical layer
  outcome: supported
  summary: Edges3–5 connect RsaA and calcium to slayer_organization and its physical-layer
    output slayer_attached_lattice. Purified CB15N/NA1000 protein forms sheets under
    tested calcium/strontium conditions. C-terminal crystal contacts agree with the
    native stalk array. Reconstituted sheets have short-range order and flexibility;
    assembly contributes the array but does not by itself establish attachment. The
    GO organization class includes more than this represented assembly phase. Neither
    observed contacts nor ion positions establish a time-resolved assembly pathway
    or universal calcium requirement.
  target_ids:
  - traitmech:000064
  evidence_ids:
  - source-1
  - source-27
  - source-23
- assessment_id: attachment-and-trait
  area: graph
  topic: Attachment, composition and morphological realization
  outcome: supported
  summary: Edges6–8 link association to surface attachment, RsaA part-of the physical
    layer and that layer to slayer_trait. Native-cell tomography supports spatial
    organization. Exogenous N-terminal fragments produce three proximal density layers;
    full-length addition yields a partial outer lattice and irregular spirals, not
    full native restoration. The 2020 high-resolution native average reuses the 2017
    stalk dataset and is not an independent imaging cohort. Component and trait edges
    are explicit compositional/morphological interpretations. LPS-guided movement,
    premature-assembly steric effects and gap filling remain proposals; no permeability,
    protection, fitness or host-response effects are added.
  target_ids:
  - traitmech:000064
  evidence_ids:
  - source-1
  - source-3
  - source-11
  - source-12
  - source-14
- assessment_id: identity
  area: grounding
  topic: Native protein reference and whole-protein semantic scope
  outcome: supported
  summary: P35828 is reviewed entry146/sequence4, native CB15 taxon190650, rsaA/CC_1007
    and UP000001816. It is not independent sequencing of experimental stocks, TEV-site
    constructs or cleavage products. IPR001343 is a repeat; IPR011049 a C-terminal
    structural superfamily; the native Pfam cross-reference PF19198 describes the
    N-terminal domain. None exactly identifies the whole RsaA protein, so its reviewed
    label-only disposition is justified. Protein-specific disposition fields do not
    appear on the other six nodes.
  target_ids:
  - traitmech:000064
  evidence_ids:
  - source-28
  - source-17
  - source-18
  - source-19
  - source-1
  - source-3
- assessment_id: chemical-and-predicate-scope
  area: grounding
  topic: Chemical, process, component and effect semantics
  outcome: supported
  summary: CHEBI29108 identifies Ca2+ and CHEBI64637 the repetitive O-polysaccharide
    class, not the exact strain-specific chain structure. GO0045232 identifies S-layer
    organization and GO0030115 the physical component; the trait remains traitmech000064.
    An input binding partner need not be chemically consumed. Broad Biolink affects_likelihood_of
    and affects preserve experimental polarity in labels and notes, avoiding process-only
    RO regulation on a chemical input or physical-layer output. Ontology identity
    does not establish biological causality.
  target_ids:
  - traitmech:000064
  evidence_ids:
  - source-22
  - source-26
  - source-27
  - source-23
  - source-29
  - source-30
- assessment_id: diversity-boundary
  area: scope
  topic: Removal of a class-wide domain claim and deferred alternatives
  outcome: supported
  summary: The former class-wide N-terminal assembly assertion is replaced by a representative
    RsaA branch. Sagmeister2024 distinguishes Lactobacillus assembly regions and C-terminal
    binding domains, with different positions in related lineages. Its detailed lattice
    combines crystal contacts, predictions and earlier experiments. Fragment ITC with
    commercial B.subtilis LTA and amylovorus-domain NMR with synthetic GroP fragments
    do not alone identify the native anchoring polymer or establish complete cellular
    assembly. P35829 current NCFM taxonomy and older ATCC4356 references are not equated.
    IPR004903 is a whole Lactobacillus family; IPR024968 is a partial domain. These
    alternatives inform the explicit gap and are not added as a second graph or native
    example. Selected Smit2001 access attempts did not yield an inspected original.
  target_ids:
  - traitmech:000064
  evidence_ids:
  - source-2
  - source-6
  - source-7
  - source-8
  - source-9
  - source-16
  - source-15
  - source-25
  - source-20
  - source-21
  - source-24
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide completion
  is implied.
- This is a representative Caulobacter RsaA mechanism. Other bacterial and archaeal
  architectures remain an explicit follow-up; no universal domain position, calcium
  requirement or protective function is inferred.
- Only the specified original scientific text, tables and figures were inspected.
  Raw data, unlisted figures, videos, Sagmeister appendix/math markup and the Smit
  thesis were not independently analyzed. The two RsaA papers reuse a native imaging
  dataset.
- Purified engineered fragments, heterogeneous LPS preparations, partial reconstitution
  and native cells support different inferences. Native UniProt references do not
  independently sequence experimental stocks.
- 'Thirty selected source objects have verified hashes and receipts: 0 shared through
  Drive and 30 durable imports with publication pending. Two official predicate sources
  are reused with original acquisition times. Failed catalog/provenance attempts are
  retained; their corrections preserve original bytes.'
- The initial private draft used an unsupported proteome field and two overly short
  snippets. Both issues were corrected before guarded application; the passing canary
  covers the corrected record.
- One unchanged record-level evidence item lacks a snippet. Existing definition, hierarchy,
  mapping status and legacy Geobacillus example remain outside this mechanism review.
- No paid deep-research job, author contact or access-control bypass was used. Full-text
  failures for a deferred alternative are not proof of global source absence. Passing
  validators does not establish review of the unselected corpus.
links:
- research/s_layer-causal-curation-2026-12-10.md
- research/s_layer-causal-sources-2026-12-10.json
- history/records/s_layer/2026-12-10T175319Z-codex-478fcf.yaml
tags:
- microbiology
- S-layer
- RsaA
- O-antigen
- causal-graphs
```
