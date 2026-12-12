# Fermentation: representative energy and redox mechanisms

- Review: 20261212T002147Z-fermentation-parent-energy-and-redox-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T23:40:36Z
- Finished UTC: 2026-12-12T00:21:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate E. coli PFL/Pta/AckA energy conservation and MG1363 L-LDH NAD regeneration with explicit protein/activity/chemical identities and primary assay boundaries.

## Scope And Provenance

Two graphs totaling25 nodes and26 edges, two checked protein examples, five new record-evidence entries, one OPEN discussion, both histories and affected products.

Selection: Existing broad microbial fermentation parent, using26 verified original-source reuses. No new paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 87677a74c4f8092ef6998efdd5b2e5ba3cb5d5cc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1002005 | data/traits/metabolism/fermentation.yaml | maintained | Fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1002005 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1002005 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1002005 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | METPO:1002005 | Both rendered graphs and the search entry equal the maintained record; unrelated page changes are corpus timestamps only. |
| source-canary | passed | True | METPO:1002005 | All33 selected excerpt occurrences match original primary text after Unicode/whitespace normalization, with at most25 quoted words per source. No new or inherited snippet finding remains in the candidate. |
| native-identities | passed | True | METPO:1002005 | Twenty-one native identity objects support four activity identities, two protein families, two accession references and thirteen chemical species; these do not replace primary assay interpretation. |
| focused-uniprot | passed | True | METPO:1002005 | Both current reference-accession audits passed with zero findings. |

## Scientific And Domain Assessments

### Pyruvate cleavage in the representative energy branch

graph: supported. Targets: METPO:1002005.

K12 fractionation and product assays support pyruvate plus CoA conversion to formate and acetyl-CoA. Activation components and lyase are distinct; combined acetyl-product recovery is incomplete, and the auxiliary Pta is from C. kluyveri. This experiment does not authenticate exact P09373 construct equality or a complete purified E. coli pathway.

### Acetyl transfer, phosphoryl transfer and culture contribution

graph: supported. Targets: METPO:1002005.

Campos2010 separately supports recombinant E. coli Pta through phosphate-dependent CoA release in the acetyl-phosphate-forming direction. Fox1986 author abstract supports acetate kinase protein/activity assignment. Native reversible reaction identity supplies ATP-forming AckA chemistry; Schutze2020 supplies independent MG1655 culture context. ATP pools are not synthesis flux and residual growth/products preclude sole necessity.

### Separate lactococcal NAD regeneration

graph: supported. Targets: METPO:1002005.

Tagged MG1363 L-LDH assays support pyruvate/NADH turnover and the reverse NAD-dependent L-lactate reaction. Forward chemistry regenerates NAD and includes formal hydron balance without direct ATP generation. FBP dependence, failed attempted gene inactivation and culture oxygen wording prevent universal rate, necessity or oxygen claims.

### Source-defined proteins versus current references

graph: supported. Targets: METPO:1002005.

P09373 is a reviewed K12 PflB reference; historical preparation equality is not established. A2RKA4 is an unreviewed MG1363 ldh reference with checked strain/locus and primer termini, distinct from the complete tagged construct. Pta and AckA retain explicitly reviewed labels because no exact accession has been independently authenticated for those preparations.

### Family, activity, chemical and trait identities

grounding: supported. Targets: METPO:1002005.

PflB and L-LDH use separate taxon-agnostic InterPro families; their GO activity identities occupy function nodes. Native chemical forms resolve the four selected reactions without claiming actual intracellular speciation, transport or flux. The E. coli and Lactococcus modules remain separate graphs.

### Representative coverage with explicit remaining branches

graph: supported. Targets: METPO:1002005.

The two graphs support representative energy and redox mechanisms without a universal organism pathway. Older generic PFOR/FNOR, bifurcation and ion-gradient assertions remain OPEN for source and accession work. Preserved canonical examples and older ontology/overview context are not newly verified evidence for every fermentative lineage or complete ATP yield.

### Reuse integrity, source scope and exact-source validation

provenance: supported. Targets: METPO:1002005.

All26 originals and their immutable library object/metadata hashes and current receipts were checked. Earlier complete-source assessments and new selected-passage review remain distinct; Fox is abstract-only and Drive publication is pending. Both histories, maintained regeneration, focused accessions and commit-specific QC cover this change.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/j.1432-1033.1969.tb00775.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x | supports | Complete twelve-page primary PDF prose,Tables1-6 and Figures1-13 captions assessed. PDF pages2,7,11 visually assessed for assay methods,Figure6 product recovery,Figure7 cofactor/coupling dependence and Figure13 fractionation. Identity matches native Wiley DOI endpoint,title,authors,European Journal of Biochemistry11:316-327(1969). Raw fractionation data and independent protein identity/sequence reconstruction unassessed. |
| source-2 | doi:10.1111/j.1742-4658.2010.07617.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1742-4658.2010.07617.x | supports | Complete ten-page main PDF text, Table1 and Figures1-6 captions assessed. PDF pages4,5,9 visually assessed for Table1, Figure5 and assay methods; other figure pixels, raw enzyme data and independent sequence/structure reanalysis unassessed. |
| source-3 | doi:10.1016/S0021-9258(18)67045-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3020034%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json | supports | Native Europe PMC MED3020034 bibliographic JSON and complete author abstract assessed. Full Methods, Results, tables, figures, exact strains and kinetic assay conditions unavailable. This is abstract-only evidence; not a full-text paper or an independently reproduced experiment. |
| source-4 | doi:10.3389/fmicb.2020.00233; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML | supports | Native complete primary XML: main Introduction, Methods, Results, Discussion, Tables1-4 and figure captions read. Figure pixels, supplementary PDF, proteomic spreadsheet and raw data not yet assessed. Genetic culture/ATP evidence is distinct from purified enzyme chemistry. |
| source-5 | source:uniprot:P09373-json; https://rest.uniprot.org/uniprotkb/P09373.json | context_only | Current reviewed K12 PflB reference at entry219,sequence2,760residues,taxon83333,with InterProIPR005949 family cross-reference. Native metadata and catalytic annotation establish this reference; no exact equality to the historical Knappe preparation or a structural fragment is asserted. No organismal phenotype follows from a family hit alone. |
| source-6 | source:interpro:IPR005949-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005949/ | context_only | Native formate-acetyltransferase1 family identity. The model excludes more distant putative formate-acetyltransferase2; family membership is distinct from directly assayed catalysis and organismal phenotype. |
| source-7 | source:ols:GO0008861-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008861 | context_only | Active native formate C-acetyltransferase activity identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-8 | source:ols:GO0008959-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959 | context_only | Active native phosphate acetyltransferase activity identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-9 | source:ols:GO0008776-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776 | context_only | Active native acetate kinase activity identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-10 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361 | context_only | Active native pyruvate identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-11 | source:ols:CHEBI57287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57287 | context_only | Active native coenzyme A(4-) identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-12 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288 | context_only | Active native acetyl-CoA(4-) identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-13 | source:ols:CHEBI15740-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15740 | context_only | Active native formate identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-14 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474 | context_only | Active native hydrogenphosphate identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-15 | source:ols:CHEBI22191-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191 | context_only | Active native acetyl phosphate(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-16 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216 | context_only | Active native ADP(3-) identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-17 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Active native ATP(4-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-18 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active native acetate identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-19 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active native NADH(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-20 | source:ols:CHEBI57540-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540 | context_only | Active native NAD(1-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-21 | doi:10.1016/j.fob.2013.08.005; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3821033/fullTextXML | supports | All native main prose, Methods, Results, Discussion, Tables 1-5 and figure captions 1-6 were read. Figure pixels, raw data, complete expression constructs and cited prior studies remain unassessed. The paper supports a specific L-lactate branch, not complete coverage of D-lactate or heterolactic fermentation. |
| source-22 | source:uniprot:A2RKA4-json; https://rest.uniprot.org/uniprotkb/A2RKA4.json | context_only | Unreviewed 325-residue MG1363 ldh/llmg_1120 reference, entry124/sequence1, taxon416870, proteomeUP000000364, EMBL AM406671/CAL97714.1. Zhao2013 names the same strain/gene; translated complete forward-primer codons match MADKQRKK and the reverse-complement coding frame matches EFASAVKN at the reference termini. This supports reference mapping, not complete sequence equality of the C-terminal His-tagged construct. Automated function, FBP and pathway annotations are not independent experiments; the unrelated mouse-virulence suggestion and conserved-residue caution are not adopted as mechanism claims. Primary Zhao assays establish the selected role independently. |
| source-23 | source:interpro:IPR011304-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011304/ | context_only | Native InterPro family IPR011304, L-lactate dehydrogenase, distinguishes the NAD-dependent L-LDH family from broader LDH/MDH parent IPR001557 and overlapping domains. Both inspected lactococcal reference entries link this family. The family is a suitable taxon-agnostic protein identity; its descriptive pathway generalization is not proof of exclusive substrate use, anaerobic necessity or every member phenotype. |
| source-24 | source:ols:GO0004459-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004459 | context_only | Active L-lactate-specific NAD-dependent molecular function, Rhea23444/EC1.1.1.27. This reversible activity is separate from the LDH protein family; primary enzyme assays select the pyruvate-reducing direction. Neither activity identity nor formal hydron balance measures cellular pools or ATP formation. |
| source-25 | source:ols:CHEBI16651-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16651 | context_only | Active stereospecific (S)-lactate conjugate-base identity, C3H5O3 charge-1. This is the L-LDH reaction reference product, not D-lactate or an assertion that culture HPLC independently resolves every stereoisomer/protonation state. |
| source-26 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Active general hydrogen-nucleus identity with charge +1. Used for the assigned net reaction, without claiming measured proton flux or membrane translocation. |

## Limits And Additional Notes

- Representative E. coli energy and MG1363 redox mechanisms are separate graphs, not a universal single-organism pathway or complete cellular balance.
- PFL, Pta and AckA evidence uses distinct preparations and culture contexts; a current reference sequence does not establish exact historical construct equality.
- Fox1986 is author-abstract evidence only. Its full Methods, stock and quantitative kinetics remain unavailable. ATP-forming AckA direction uses checked reversible reaction chemistry and separate culture evidence.
- Cellular ATP pools are not ATP synthesis flux. Residual mutant growth/products preclude sole-pathway necessity; quantitative supplemental rescue data are unassessed.
- MG1363 LDH assay rates depend on conditions including FBP. Failed gene inactivation and inconsistent culture oxygen wording limit physiological conclusions; LDH does not directly make ATP.
- Older PFOR/FNOR, bifurcation and ion-gradient branches remain OPEN for separate source/accession work. The preserved ATCC824 canonical example and older definition/overview evidence are historical context, not newly authenticated full-source claims.
- All26 original objects and metadata hashes were verified from existing local registrations; publication receipts remain pending. No successful Drive sharing or new retrieval is claimed.
- Thirty-three excerpt occurrences match originals and remain within25 selected words per primary source. Private graph, predicate, snippet and protein-coverage checks have no findings.
- Author self-review is not independent scientific sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T002147Z-fermentation-parent-energy-and-redox-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Fermentation: representative energy and redox mechanisms'
started_at: '2026-12-11T23:40:36Z'
finished_at: '2026-12-12T00:21:47Z'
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
summary: Separate E. coli PFL/Pta/AckA energy conservation and MG1363 L-LDH NAD regeneration
  with explicit protein/activity/chemical identities and primary assay boundaries.
source:
  git_revision: 87677a74c4f8092ef6998efdd5b2e5ba3cb5d5cc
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
    sha256: cfe5bdc96b3fc3a2936bf993120a970200e7df674d2c8740ba52c6b09476bda2
    role: context
  - path: app/dashboard/priority.json
    sha256: e95b3a4d92d84054025a75bffe50447b8767582988c60437e600e57c1b2dafd5
    role: context
  - path: app/discussions/data.js
    sha256: 2d8d5061c4eacf87eb7518e309cf1f9691f86ccc2daaf9555e69fa6bcde6ed44
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 5ae59f70f8f7a71806db0bac3a07c9773cef674b2677a1736545ee5321b91e0c
    role: target
  - path: data/traits/metabolism/lactic_acid_fermentation.yaml
    sha256: 6e521c9ca0cb321bce1961b14e00b3858648828d9c7fa57287a6a3ecc875fcee
    role: context
  - path: data/traits/metabolism/mixed_acid_fermentation.yaml
    sha256: db01d31f9f5817aba8ad15ab533dd24be93d42c46cfc9c1852c2a40a5e8f5fb8
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/fermentation/2026-12-11T235630Z-codex-ae43b7.yaml
    sha256: 7fad028a3f666bf727e65fe0649167b564a0692f605a52d5bee79507727bd9f8
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: c0611f87b0901065776605f17295b0a6ae70c784ca85dc855ce8ff5bfc043ac4
    role: context
  - path: pages/traits/metabolism/fermentation.html
    sha256: 98e2769b04cbe6e2bc1bf04f24f08f71d9292dde9f8d09ee2ae306827cfc0a9c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: e5841c0b69bedc7771a3d0b226c159e58b02f8c452b49571c8d4470f00aa72ae
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: cb1a4310605e9e2262c0c40165a089e27115a610bc2bad87c3305f4d25f6f5ec
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c81f29d20dfb8b1ddee0525892749ab249c731306ec0eec6045d58822d4e5358
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d06368729a711b86ac5db767614bc9dccd24f53a459cabb190997b0d0a7de35d
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 7f5403bad3431e49376ed7d991fd5edf7ed90a09143f14b69d2a1424426658c0
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9391e0806ca13434b2cf078bf7ef220f2a18701fd67d8a63ae0c7cea162ab118
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7515183768bff94e050d932113fff0f195c83bf5c32a0bc7696363b4c3a81122
    role: context
  - path: research/fermentation-parent-causal-research-2026-12-11.md
    sha256: 0362b9003faeac0751a3d354fd2f3df11f40721562680251fe7020f842401a51
    role: context
  - path: research/fermentation-parent-causal-sources-2026-12-11.json
    sha256: b356db5fa922349aba7a373ea691929ab14c491926a19dc4a1701bd95f6b6cd7
    role: context
  - path: research/lactate-causal-research-2026-12-11.md
    sha256: ca1ef4ebbd9b4f7fc220af3701620b5c2e2fc17fe7747c1d08cedd385f401a9d
    role: context
  - path: research/lactate-causal-sources-2026-12-11.json
    sha256: eda359c738a661ea7c1f7d8a0385103fca816a621e67c8de1ff9093e7c2088e9
    role: context
  - path: research/mixedacid-causal-research-2026-12-11.md
    sha256: c45f6efe9554842c4b3028371aae55eb7a221e15a355897c6d752a22493d9c8f
    role: context
  - path: research/mixedacid-causal-sources-2026-12-11.json
    sha256: aa79f5a2e2c7aeaf2411b566bcee6bacc97b002610409687ef9cd117b064bee6
    role: context
  - path: research/traits/metabolism/fermentation-deep-research-falcon.md
    sha256: cbf638cd27d06bb37a9840734514a65265dd56510d69806804ec4543095051fb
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
- target_id: METPO:1002005
  path: data/traits/metabolism/fermentation.yaml
  ownership_note: Scoped maintained trait change through the guarded writer, both
    history layers and generated products; no schema or ontology ownership is asserted.
  label: Fermentation
  kind: maintained
scope:
  description: Two graphs totaling25 nodes and26 edges, two checked protein examples,
    five new record-evidence entries, one OPEN discussion, both histories and affected
    products.
  selection: Existing broad microbial fermentation parent, using26 verified original-source
    reuses. No new paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1002005
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, canonical examples, older overview evidence, REVIEWED
      status and earlier history
    reason: Preserved historical context; the prior ATCC824 canonical sequence claim
      is not newly authenticated.
  - target: Additional fermentative lineages, PFOR/FNOR, bifurcation, ion gradients
      and complete cellular energy/redox balances
    reason: Explicit OPEN boundaries beyond the selected representative modules; removed
      older graph assertions do not establish biological absence.
  - target: Fox1986 full text; unassessed figure pixels, supplementary data, raw experiments
      and complete construct alignments
    reason: Source-specific limits remain recorded; no new independent experimental
      reconstruction is claimed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just audit-uniprot --merge-existing --accession A2RKA4 --accession P09373
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1002005
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1002005
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - METPO:1002005
  command: uv run --offline python .temp/causal-20261210/inspect_fermentation_parent_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and the search entry equal the maintained record;
    unrelated page changes are corpus timestamps only.
  target_ids:
  - METPO:1002005
  command: uv run --offline python .temp/causal-20261210/verify_fermentation_parent_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All33 selected excerpt occurrences match original primary text after Unicode/whitespace
    normalization, with at most25 quoted words per source. No new or inherited snippet
    finding remains in the candidate.
  target_ids:
  - METPO:1002005
  command: uv run --offline python .temp/causal-20261210/check_fermentation_parent_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Twenty-one native identity objects support four activity identities, two
    protein families, two accession references and thirteen chemical species; these
    do not replace primary assay interpretation.
  target_ids:
  - METPO:1002005
  command: uv run --offline python .temp/causal-20261210/check_fermentation_parent_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both current reference-accession audits passed with zero findings.
  target_ids:
  - METPO:1002005
  command: uv run --offline python .temp/causal-20261210/run_fermentation_parent_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1969.tb00775.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x
  accessed_at: '2026-12-11T21:27:07.054231Z'
  support: supports
  summary: Complete twelve-page primary PDF prose,Tables1-6 and Figures1-13 captions
    assessed. PDF pages2,7,11 visually assessed for assay methods,Figure6 product
    recovery,Figure7 cofactor/coupling dependence and Figure13 fractionation. Identity
    matches native Wiley DOI endpoint,title,authors,European Journal of Biochemistry11:316-327(1969).
    Raw fractionation data and independent protein identity/sequence reconstruction
    unassessed.
  snapshot_sha256: 05e141d991f8aee7ce5d2bbff2145e1ac72a0e839a69cd0a2523587ad7e28c72
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.1742-4658.2010.07617.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1742-4658.2010.07617.x
  accessed_at: '2026-12-11T21:22:06.264929Z'
  support: supports
  summary: Complete ten-page main PDF text, Table1 and Figures1-6 captions assessed.
    PDF pages4,5,9 visually assessed for Table1, Figure5 and assay methods; other
    figure pixels, raw enzyme data and independent sequence/structure reanalysis unassessed.
  snapshot_sha256: 85a4e74d719d9dbc3806f08b2e03273c63fc420347646945a27c38c3a45cbd3e
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/S0021-9258(18)67045-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3020034%20AND%20SRC%3AMED&resultType=core&format=json
  accessed_at: '2026-12-11T21:27:07.055190Z'
  support: supports
  summary: Native Europe PMC MED3020034 bibliographic JSON and complete author abstract
    assessed. Full Methods, Results, tables, figures, exact strains and kinetic assay
    conditions unavailable. This is abstract-only evidence; not a full-text paper
    or an independently reproduced experiment.
  snapshot_sha256: 386840e086658e6c69ecc8f567623955006013426658047a54ade338854b3912
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.3389/fmicb.2020.00233
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  accessed_at: '2026-12-11T21:21:07.270316Z'
  support: supports
  summary: 'Native complete primary XML: main Introduction, Methods, Results, Discussion,
    Tables1-4 and figure captions read. Figure pixels, supplementary PDF, proteomic
    spreadsheet and raw data not yet assessed. Genetic culture/ATP evidence is distinct
    from purified enzyme chemistry.'
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P09373-json
  locator: https://rest.uniprot.org/uniprotkb/P09373.json
  accessed_at: '2026-12-11T21:30:10.925329Z'
  support: context_only
  summary: Current reviewed K12 PflB reference at entry219,sequence2,760residues,taxon83333,with
    InterProIPR005949 family cross-reference. Native metadata and catalytic annotation
    establish this reference; no exact equality to the historical Knappe preparation
    or a structural fragment is asserted. No organismal phenotype follows from a family
    hit alone.
  snapshot_sha256: 5079cadedae0f4879c59e9317e9ad69fd14bdd2598915bc2e7f80c312796fb63
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR005949-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005949/
  accessed_at: '2026-12-11T21:30:10.928358Z'
  support: context_only
  summary: Native formate-acetyltransferase1 family identity. The model excludes more
    distant putative formate-acetyltransferase2; family membership is distinct from
    directly assayed catalysis and organismal phenotype.
  snapshot_sha256: 84554bc7d4308c006720c108aed493cc0ec0488c4e786bac9d964be572a10acc
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0008861-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008861
  accessed_at: '2026-12-11T21:30:10.929935Z'
  support: context_only
  summary: Active native formate C-acetyltransferase activity identity,definition
    and reference chemical form inspected. Activity is distinct from protein identity;
    chemical charge and stereochemistry do not establish exact assay speciation,flux
    or whole-cell phenotype.
  snapshot_sha256: 39b882155db35b7e6ef9c741d5b41c6546edf360253db71af2a3cca359246609
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0008959-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959
  accessed_at: '2026-12-11T20:59:25.185454Z'
  support: context_only
  summary: Active native phosphate acetyltransferase activity identity and definition
    re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class
    definitions do not establish exact assay protonation, catalytic flux or whole-cell
    phenotype.
  snapshot_sha256: f6f78148fa62d0f2bebcacef4584c378ca63b53d13046bea6bd63cc7908d4a12
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0008776-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776
  accessed_at: '2026-12-11T20:59:25.183773Z'
  support: context_only
  summary: Active native acetate kinase activity identity and definition re-inspected
    for the mixed-acid graph. Standard chemical forms and enzyme-class definitions
    do not establish exact assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5b76d72ed893ecbf97a79f2f4ba3f01381fab380d81827bfc34582e423af2e79
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361
  accessed_at: '2026-12-11T20:59:25.190880Z'
  support: context_only
  summary: Active native pyruvate identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI57287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57287
  accessed_at: '2026-12-11T21:30:10.935367Z'
  support: context_only
  summary: Active native coenzyme A(4-) identity,definition and reference chemical
    form inspected. Activity is distinct from protein identity; chemical charge and
    stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: 781e554ec3adfab8f3a7ba615f582ae8b066bbcb27a09f3fea4bfcf82d7d0dee
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288
  accessed_at: '2026-12-11T21:30:10.936696Z'
  support: context_only
  summary: Active native acetyl-CoA(4-) identity,definition and reference chemical
    form inspected. Activity is distinct from protein identity; chemical charge and
    stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI15740-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15740
  accessed_at: '2026-12-11T21:30:10.931394Z'
  support: context_only
  summary: Active native formate identity,definition and reference chemical form inspected.
    Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: c96bd2d67b79b7bb418b3b019964c58f301aa9399000636a7b2bd5c941273703
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474
  accessed_at: '2026-12-11T21:30:10.939806Z'
  support: context_only
  summary: Active native hydrogenphosphate identity,definition and reference chemical
    form inspected. Activity is distinct from protein identity; chemical charge and
    stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI22191-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191
  accessed_at: '2026-12-11T20:59:25.187568Z'
  support: context_only
  summary: Active native acetyl phosphate(2-) identity and definition re-inspected
    for the mixed-acid graph. Standard chemical forms and enzyme-class definitions
    do not establish exact assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5721c531ea36977f69f5a409d59b6dec1a08a26e1aafa0816532916b31f5b75b
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216
  accessed_at: '2026-12-11T21:30:10.938363Z'
  support: context_only
  summary: Active native ADP(3-) identity,definition and reference chemical form inspected.
    Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-11T20:59:25.198482Z'
  support: context_only
  summary: Active native ATP(4-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T20:59:25.186445Z'
  support: context_only
  summary: Active native acetate identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-11T20:59:25.191964Z'
  support: context_only
  summary: Active native NADH(2-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI57540-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540
  accessed_at: '2026-12-11T20:59:25.193020Z'
  support: context_only
  summary: Active native NAD(1-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5a66b395c6a736017de3014d8bee86815110d2aa044d4e4d9df0a2683a3cf9c0
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.1016/j.fob.2013.08.005
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3821033/fullTextXML
  accessed_at: '2026-12-11T22:16:29.560999Z'
  support: supports
  summary: All native main prose, Methods, Results, Discussion, Tables 1-5 and figure
    captions 1-6 were read. Figure pixels, raw data, complete expression constructs
    and cited prior studies remain unassessed. The paper supports a specific L-lactate
    branch, not complete coverage of D-lactate or heterolactic fermentation.
  snapshot_sha256: f2d69ebc21d0e2cbef71d4380146b4d1f6838e50ab39f9e06775be9c3c566174
- evidence_id: source-22
  kind: database
  reference: source:uniprot:A2RKA4-json
  locator: https://rest.uniprot.org/uniprotkb/A2RKA4.json
  accessed_at: '2026-12-11T22:53:37.638724Z'
  support: context_only
  summary: Unreviewed 325-residue MG1363 ldh/llmg_1120 reference, entry124/sequence1,
    taxon416870, proteomeUP000000364, EMBL AM406671/CAL97714.1. Zhao2013 names the
    same strain/gene; translated complete forward-primer codons match MADKQRKK and
    the reverse-complement coding frame matches EFASAVKN at the reference termini.
    This supports reference mapping, not complete sequence equality of the C-terminal
    His-tagged construct. Automated function, FBP and pathway annotations are not
    independent experiments; the unrelated mouse-virulence suggestion and conserved-residue
    caution are not adopted as mechanism claims. Primary Zhao assays establish the
    selected role independently.
  snapshot_sha256: 308690b1202a355a7cf23a87aa0bc1c3448d1c668a429cb5fa4a87925627ec4d
- evidence_id: source-23
  kind: database
  reference: source:interpro:IPR011304-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011304/
  accessed_at: '2026-12-11T22:53:37.642716Z'
  support: context_only
  summary: Native InterPro family IPR011304, L-lactate dehydrogenase, distinguishes
    the NAD-dependent L-LDH family from broader LDH/MDH parent IPR001557 and overlapping
    domains. Both inspected lactococcal reference entries link this family. The family
    is a suitable taxon-agnostic protein identity; its descriptive pathway generalization
    is not proof of exclusive substrate use, anaerobic necessity or every member phenotype.
  snapshot_sha256: 78bb5424a29fc6e2a1433fcf07647740fcfc840ad212c527f470129803f72a17
- evidence_id: source-24
  kind: database
  reference: source:ols:GO0004459-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004459
  accessed_at: '2026-12-11T22:53:37.639850Z'
  support: context_only
  summary: Active L-lactate-specific NAD-dependent molecular function, Rhea23444/EC1.1.1.27.
    This reversible activity is separate from the LDH protein family; primary enzyme
    assays select the pyruvate-reducing direction. Neither activity identity nor formal
    hydron balance measures cellular pools or ATP formation.
  snapshot_sha256: 564c07183c418cf607dd6195664488663daeef2bfbd5535633752d3aaf12ae3a
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI16651-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16651
  accessed_at: '2026-12-11T22:53:37.640459Z'
  support: context_only
  summary: Active stereospecific (S)-lactate conjugate-base identity, C3H5O3 charge-1.
    This is the L-LDH reaction reference product, not D-lactate or an assertion that
    culture HPLC independently resolves every stereoisomer/protonation state.
  snapshot_sha256: dd8c8a5ee1e3be9ade047661f5333752d9270ca62a34364fb7029f71b5bc1f85
- evidence_id: source-26
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-11T21:55:33.560181Z'
  support: context_only
  summary: Active general hydrogen-nucleus identity with charge +1. Used for the assigned
    net reaction, without claiming measured proton flux or membrane translocation.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
assessments:
- assessment_id: pfl-entry
  area: graph
  topic: Pyruvate cleavage in the representative energy branch
  outcome: supported
  summary: K12 fractionation and product assays support pyruvate plus CoA conversion
    to formate and acetyl-CoA. Activation components and lyase are distinct; combined
    acetyl-product recovery is incomplete, and the auxiliary Pta is from C. kluyveri.
    This experiment does not authenticate exact P09373 construct equality or a complete
    purified E. coli pathway.
  target_ids:
  - METPO:1002005
  evidence_ids:
  - source-1
  - source-5
  - source-7
- assessment_id: pta-acka
  area: graph
  topic: Acetyl transfer, phosphoryl transfer and culture contribution
  outcome: supported
  summary: Campos2010 separately supports recombinant E. coli Pta through phosphate-dependent
    CoA release in the acetyl-phosphate-forming direction. Fox1986 author abstract
    supports acetate kinase protein/activity assignment. Native reversible reaction
    identity supplies ATP-forming AckA chemistry; Schutze2020 supplies independent
    MG1655 culture context. ATP pools are not synthesis flux and residual growth/products
    preclude sole necessity.
  target_ids:
  - METPO:1002005
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-8
  - source-9
- assessment_id: ldh-redox
  area: graph
  topic: Separate lactococcal NAD regeneration
  outcome: supported
  summary: Tagged MG1363 L-LDH assays support pyruvate/NADH turnover and the reverse
    NAD-dependent L-lactate reaction. Forward chemistry regenerates NAD and includes
    formal hydron balance without direct ATP generation. FBP dependence, failed attempted
    gene inactivation and culture oxygen wording prevent universal rate, necessity
    or oxygen claims.
  target_ids:
  - METPO:1002005
  evidence_ids:
  - source-21
  - source-24
- assessment_id: protein-references
  area: graph
  topic: Source-defined proteins versus current references
  outcome: supported
  summary: P09373 is a reviewed K12 PflB reference; historical preparation equality
    is not established. A2RKA4 is an unreviewed MG1363 ldh reference with checked
    strain/locus and primer termini, distinct from the complete tagged construct.
    Pta and AckA retain explicitly reviewed labels because no exact accession has
    been independently authenticated for those preparations.
  target_ids:
  - METPO:1002005
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-21
  - source-5
  - source-22
- assessment_id: grounding
  area: grounding
  topic: Family, activity, chemical and trait identities
  outcome: supported
  summary: PflB and L-LDH use separate taxon-agnostic InterPro families; their GO
    activity identities occupy function nodes. Native chemical forms resolve the four
    selected reactions without claiming actual intracellular speciation, transport
    or flux. The E. coli and Lactococcus modules remain separate graphs.
  target_ids:
  - METPO:1002005
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
  - source-22
  - source-23
  - source-24
  - source-25
  - source-26
- assessment_id: bounded-completeness
  area: graph
  topic: Representative coverage with explicit remaining branches
  outcome: supported
  summary: The two graphs support representative energy and redox mechanisms without
    a universal organism pathway. Older generic PFOR/FNOR, bifurcation and ion-gradient
    assertions remain OPEN for source and accession work. Preserved canonical examples
    and older ontology/overview context are not newly verified evidence for every
    fermentative lineage or complete ATP yield.
  target_ids:
  - METPO:1002005
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-21
- assessment_id: provenance-and-products
  area: provenance
  topic: Reuse integrity, source scope and exact-source validation
  outcome: supported
  summary: All26 originals and their immutable library object/metadata hashes and
    current receipts were checked. Earlier complete-source assessments and new selected-passage
    review remain distinct; Fox is abstract-only and Drive publication is pending.
    Both histories, maintained regeneration, focused accessions and commit-specific
    QC cover this change.
  target_ids:
  - METPO:1002005
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-21
findings: []
actions: []
links:
- research/fermentation-parent-causal-research-2026-12-11.md
- research/fermentation-parent-causal-sources-2026-12-11.json
- history/records/fermentation/2026-12-11T235630Z-codex-ae43b7.yaml
limitations:
- Representative E. coli energy and MG1363 redox mechanisms are separate graphs, not
  a universal single-organism pathway or complete cellular balance.
- PFL, Pta and AckA evidence uses distinct preparations and culture contexts; a current
  reference sequence does not establish exact historical construct equality.
- Fox1986 is author-abstract evidence only. Its full Methods, stock and quantitative
  kinetics remain unavailable. ATP-forming AckA direction uses checked reversible
  reaction chemistry and separate culture evidence.
- Cellular ATP pools are not ATP synthesis flux. Residual mutant growth/products preclude
  sole-pathway necessity; quantitative supplemental rescue data are unassessed.
- MG1363 LDH assay rates depend on conditions including FBP. Failed gene inactivation
  and inconsistent culture oxygen wording limit physiological conclusions; LDH does
  not directly make ATP.
- Older PFOR/FNOR, bifurcation and ion-gradient branches remain OPEN for separate
  source/accession work. The preserved ATCC824 canonical example and older definition/overview
  evidence are historical context, not newly authenticated full-source claims.
- All26 original objects and metadata hashes were verified from existing local registrations;
  publication receipts remain pending. No successful Drive sharing or new retrieval
  is claimed.
- Thirty-three excerpt occurrences match originals and remain within25 selected words
  per primary source. Private graph, predicate, snippet and protein-coverage checks
  have no findings.
- Author self-review is not independent scientific sign-off.
tags:
- microbiology
- fermentation
- energy-conservation
- redox
- primary-evidence
```
