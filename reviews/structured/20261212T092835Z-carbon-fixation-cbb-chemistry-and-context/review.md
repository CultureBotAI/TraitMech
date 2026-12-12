# Microbial carbon fixation and CBB: chemistry and organism context

- Review: 20261212T092835Z-carbon-fixation-cbb-chemistry-and-context
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T09:00:34Z
- Finished UTC: 2026-12-12T09:28:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Resolve the selected assimilation routes and CBB mechanism with typed reaction participants, conditional regulation and compartment-specific physiology. Remove a historical pathway count and a generic CA mapping that would reintroduce an unsupported grounding. Preserve separate trait identities and experimental scopes.

## Scope And Provenance

All 48 nodes and 57 edges in the selected graphs, two current protein references, canonical examples, record evidence, identity changes and preserved fields, mapping correction, provenance and generated products.

Selection: The carbon-fixation parent and CBB child are a coupled mechanism change but remain distinct concepts; both targets reviewed without sampling or lumping.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 3449a6a6ebb8b46c2ab3d891c28045370d6d3300.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000019 | data/traits/metabolism/carbon_fixation.yaml | maintained | carbon fixation |
| traitmech:000020 | data/traits/metabolism/calvin_benson_bassham_cycle.yaml | maintained | Calvin-Benson-Bassham cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000019, traitmech:000020 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000019, traitmech:000020 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000019, traitmech:000020 | Declared public inputs match exact committed regular-file blobs. |
| derived-products | passed | True | traitmech:000019, traitmech:000020 | Both rendered graphs, search entries and parent definition in the two listing pages match maintained records; unrelated protein uses are preserved. |
| source-canary | passed | True | traitmech:000019, traitmech:000020 | All 64 excerpts match retained source representations with case-sensitive normalization; graph, predicate, snippet and anchor audits have zero findings. |
| native-identities | passed | True | traitmech:000019, traitmech:000020 | Actual graph reaction participants balance atoms and charge using native chemical identities; no complete CBB balance or assay speciation is claimed. |
| focused-uniprot | passed | True | traitmech:000019, traitmech:000020 | Both P42721 reference uses pass with zero findings; current sequence identity does not authenticate historical stocks. |

## Scientific And Domain Assessments

### Reference carboxylation chemistry

graph: supported. Targets: traitmech:000019, traitmech:000020.

The child graph rubisco_carboxylation inputs CO2, RuBP and water and outputs two phosphoglycerates plus two reference protons. Native ChEBI identities distinguish RuBP57870 from PGA58272. The actual candidate graph balances atoms and charge; the parent shows only its carbon-input summary.

### Reduction, regeneration and energy

graph: supported. Targets: traitmech:000020.

triose_reduction and rubp_regeneration belong to the CBB pathway; ATP and NADPH inputs are pathway requirements. The reviewed nine ATP/six NADPH per net triose are not assigned to a single RuBisCO event. Plant-centered GO prose errors are excluded from chemical identities.

### Assimilation routes and G11 evidence

graph: supported. Targets: traitmech:000019.

The parent compares selected rTCA, HP/HB, 3HP, DC/HB, WLP and reductive-glycine routes. G11 growth, omics and 13C-formate labeling support its glycine-reductase variant; rTCA AclAB and Sulfolobales NADPH links retain secondary variant scope. This is not an exhaustive route count or a CO2-only tracer experiment.

### Conditional promoter control

graph: supported. Targets: traitmech:000020.

cbbr positively regulates native cbb promoter output, which contributes to RuBisCO activity. H16 deletion/complementation and promoter reporters are distinct from direct native RNA or whole-cycle flux. Engineered consensus promoters can bypass CbbR; transcription is not modeled as a chemical CBB step.

### Separate genetic and growth studies

graph: supported. Targets: traitmech:000020.

The cbb_pathway-to-h16_autotrophic_growth edge uses paired large/small-subunit gene deletions and partial rescue. The supplement identifies C5 derivatives; OD is a fixation proxy. The gas regime, stock nomenclature and ATCC discrepancy prevent conflation with the 1999 H16 experiment or current P42721 reference.

### Shell, CA activity and allostery

graph: supported. Targets: traitmech:000020.

CsoS4 proteins contribute to an inferred shell diffusion barrier and ambient-CO2 growth in H. neapolitanus. CO2 rescue is environmental and leakage is not directly measured permeability. RuBP activation refers to recombinant Cyanobium CA and is absent in the tested H. neapolitanus construct. Ectopic cytoplasmic CA retains separate secondary, CCM-dependent context.

### Entity scope and mapping ownership

grounding: supported. Targets: traitmech:000019, traitmech:000020.

RuBisCO and CA proteins are distinct from their catalytic functions. IPR033966 contains noncarboxylating relatives; IPR001765 does not cover the whole cross-family enzyme class. The generic CA mapping row is removed so regeneration preserves the reviewed label-only choice. The contextual cytoplasmic function cross-references GO0004089 without collapsing its location-dependent effect into the carboxysomal reaction.

### Current component versus tested preparations

grounding: supported. Targets: traitmech:000019, traitmech:000020.

P42721 entry155 sequence3 supplies one plasmid large-chain example in each graph. It does not identify an entire active enzyme, prove equal individual-subunit flux, or authenticate the separate historical H16 and C5-derived stocks. H. neapolitanus compartment membership is not transferred to the H16 reference.

### Distinct concepts and historical count

identity: supported. Targets: traitmech:000019, traitmech:000020.

Only the dated fixed six-pathway sentence is removed from the parent definition. The child definition, identifiers, hierarchy, synonyms, status, graph IDs and pinned WP5019 context are preserved. New source-scoped examples and OPEN discussions replace unsupported generalizations without merging the traits.

### Evidence scope and retained validation

provenance: supported. Targets: traitmech:000019, traitmech:000020.

All 29 source originals, immutable library objects and pending receipts were checked; 64 excerpt occurrences match. Guarded writes, two history records, maintained regeneration and exact-source QC are complete. Publication through Drive and independent scientific sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-2 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-3 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-4 | source:ols:GO0030634-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0030634 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-5 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-6 | source:ols:CHEBI17513-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17513 | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-7 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native reference chemical or pathway identity, rechecked against the original, library object, record and pending receipt. No exact assay speciation, complete electron-carrier chemistry or growth phenotype follows from this database identity. |
| source-8 | doi:10.1186/s12934-020-01494-y; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7733298/fullTextXML | supports | Primary RuBisCO-pair deletion/complementation and growth evidence; OD is a fixation proxy, not direct flux. |
| source-9 | source:springer:s12934-020-01494-y-supplement1-docx; https://static-content.springer.com/esm/art%3A10.1186%2Fs12934-020-01494-y/MediaObjects/12934_2020_1494_MOESM1_ESM.docx | supports | Native construct tables and inspected growth-figure pixels; C5 lineage and control limitations retained. |
| source-10 | source:web:berg2011-pmc-text-json; https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/ | supports | Historical pathway review and CBB chemistry; no timeless pathway count or universal enzyme architecture. |
| source-11 | doi:10.1038/s41467-020-18906-7; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7547702/fullTextXML | supports | G11 serial-transfer growth, omics and formate-labeling support a reductive-glycine assimilation variant. |
| source-12 | source:web:dangel2015-cbbr-text-json; https://journals.asm.org/doi/full/10.1128/jb.00442-15 | supports | Secondary regulatory context; promoter binding, transcription and growth are distinct outcomes. |
| source-13 | doi:10.1128/aem.01557-23; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10880623/fullTextXML | supports | Secondary DIC chemistry and pathway context; genome predictions are distinct from physiological proof. |
| source-14 | doi:10.1126/sciadv.adk7283; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11086599/fullTextXML | supports | Recombinant CsoSCA allostery and isotope exchange; modeled pH effects do not establish improved growth. |
| source-15 | doi:10.1371/journal.pone.0007521; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2760150/fullTextXML | supports | H. neapolitanus shell deletion, CO2-dependent growth and isolated-particle kinetics; leakage is an inference. |
| source-16 | source:web:jeffke1999-cbbr-text-json; https://journals.asm.org/doi/full/10.1128/jb.181.14.4374-4380.1999 | supports | H16 cbbR deletion/complementation, promoter reporters and whole-cell radiometric carboxylase activity. |
| source-17 | source:uniprot:P42721-json; https://rest.uniprot.org/uniprotkb/P42721.json | context_only | Current H16 plasmid large-subunit reference, not complete complex or historical-stock authentication. |
| source-18 | source:interpro:IPR033966-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/ | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-19 | source:interpro:IPR001765-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001765/ | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-20 | source:ols:GO0015977-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015977 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-21 | source:ols:GO0019253-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-22 | source:ols:GO0016984-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-23 | source:ols:GO0004089-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004089 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-24 | source:ols:GO0031470-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0031470 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-25 | source:ols:CHEBI17544-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17544 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-26 | source:ols:CHEBI17794-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17794 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-27 | source:ols:CHEBI57870-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57870 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-28 | source:ols:CHEBI58272-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58272 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |
| source-29 | source:ols:CHEBI16474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474 | context_only | Native term or family scope, reference identity and type; not independent phenotype or flux evidence. |

## Limits And Additional Notes

- Two distinct traits are retained. The carbon-fixation definition loses only its dated fixed pathway count; the CBB definition, identities, hierarchy, mapping status, synonyms, graph IDs and pinned WP5019 context remain unchanged. Legacy synonym citations were preserved rather than newly authenticated.
- This is a composite microbial mechanism. H16 regulation, C5-derived growth constructs, G11 physiology, H. neapolitanus shell effects and recombinant Cyanobium allostery do not describe one organism or interchangeable preparations.
- P42721 entry 155, sequence 3, is a current plasmid large-subunit reference. It does not establish the exact historical stock, complete enzyme assembly or equal single-subunit flux. The 2020 supplement and main text differ in strain nomenclature and ATCC numbers.
- Native GO/ChEBI responses establish active term identities and reference chemistry. RuBisCO carboxylation and bicarbonate dehydration balance atoms and charge; no complete CBB or whole-cell balance, assay-dominant speciation or universal energy yield is asserted. Incorrect intermediate names in the plant-centered GO pathway prose are not copied into the chemistry.
- IPR033966 includes noncarboxylating relatives and component families; IPR001765 covers a restricted family including other hydrolase functions. They are not exact groundings for the functional enzyme nodes. Generic enzyme and regulator identities remain reviewed label-only where an exact term is unsupported.
- Main narratives, captions and recorded tables were read; only the selected H16 supplement figure images were visually inspected. Other figure pixels, raw data, historical sequence reads, most supplements and most separately cited methods were not independently checked.
- Carboxysome leakage is an experimentally supported interpretation, not a direct in vivo permeability measurement. RuBP activation is construct- and taxon-specific; modeled pH changes do not establish increased native fixation or growth. Ectopic cytoplasmic CA effects retain secondary, CCM-dependent scope.
- All 29 selected originals, immutable library objects, records and pending receipts were checked. Successful Drive publication is not claimed. Generic get failures do not establish remote absence; unknown provider retrieval times remain separate from library import times.
- This is author self-review, not independent scientific sign-off. Existing provider research is discovery material only. No paid calls or delegation were used; retained CBORG budget failures were not retried or escalated. The protected spore-germination record remains excluded.
- The ectopic cytoplasmic CA activity remains a distinct reviewed-label node with GO0004089 as contextual cross-reference. That broad reaction class does not encode the compartment-specific physiological effect; merging it with the carboxysomal activity would conflate their source contexts.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T092835Z-carbon-fixation-cbb-chemistry-and-context
kind: batch
repository: culturebotai/TraitMech
title: 'Microbial carbon fixation and CBB: chemistry and organism context'
started_at: '2026-12-12T09:00:34Z'
finished_at: '2026-12-12T09:28:35Z'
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
summary: Resolve the selected assimilation routes and CBB mechanism with typed reaction
  participants, conditional regulation and compartment-specific physiology. Remove
  a historical pathway count and a generic CA mapping that would reintroduce an unsupported
  grounding. Preserve separate trait identities and experimental scopes.
source:
  git_revision: 3449a6a6ebb8b46c2ab3d891c28045370d6d3300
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
    sha256: 1d69020ef1b033632cfe7bfa506a20ca006621cb7d78edfa01a566f25e239b86
    role: context
  - path: app/dashboard/priority.json
    sha256: 4171e2d647bb4670cbdd2cc6e34c2f2594f5a1d14c2fc99e341aa24b20f5fa82
    role: context
  - path: app/discussions/data.js
    sha256: ad57ff823bbcfca0549f39263bd2ac5fc48eb44c38ac38b39a06397eedb88402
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
  - path: data/traits/metabolism/calvin_benson_bassham_cycle.yaml
    sha256: 7a3b165d2dd73147fc4c1e486067c35764f7542ba3f1a1d1e71498ccc78904b6
    role: target
  - path: data/traits/metabolism/carbon_fixation.yaml
    sha256: 4e08f462ab68dd7144bd702221ed40513cf8ff7879e2d7e32e358715578bbbb9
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
  - path: history/records/calvin_benson_bassham_cycle/2026-12-12T090510Z-codex-07e617.yaml
    sha256: 5cc2b4fdff9fea285da83a7e34f17cc3c13d7b2c264627a838cc791553e8addb
    role: context
  - path: history/records/carbon_fixation/2026-12-12T090508Z-codex-4b8133.yaml
    sha256: 951872b50a283ded20390a6b598f5d939e9967ed2ebf11fa60b8f2c24d268292
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 85265dba4e43f83c1754b05e6fced94d23c4c67a86cdd768f7123633deceb070
    role: context
  - path: pages/category/metabolism.html
    sha256: 59d21e579f6b785658fdca66117bbbd431d39995467820ddc3cd80201f6a905f
    role: context
  - path: pages/data/traits.json
    sha256: 54d124046d5d92a46786dcc3ff08604b5f1c9ad27b6c51c33d4305155cc7fd17
    role: context
  - path: pages/traits/metabolism/calvin_benson_bassham_cycle.html
    sha256: 2a745b2714c91f591113f181f74189cff5802f0d26c0fe144202c1eb4cfe8de5
    role: context
  - path: pages/traits/metabolism/carbon_fixation.html
    sha256: dd4354b6fdaf059cbb13b922b4ea8210b7e46ec22224725104e5b3fef57a2011
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: b3b447d7e5b2cdb70f4b83bcdd445d7cf3128bcb2f9ad1dc0b6dcc7d83534521
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 7c907f2aa69415037da5407fa61283e3054be3b28c85848efba8edad783aa846
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2f3e096d41ab92524b2d9f82c6807eb6c32ef7e5b26e4811e6c973fa3e0ef5cc
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e4c8da58eed47b965677c6e29a8712e1d8b25a3fb62f17bd2c8d6f3d7a83be32
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6a8ebe5c4ef86969aa32567b4241b50058ce69a362eeff514275236f8e0944e3
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1f1220eea5b4e11327f9501238d6cfbbb3001121d803296e5e8e3fcff505a44e
    role: context
  - path: research/carbon-fixation-cbb-causal-research-2026-12-12.md
    sha256: abb73b62a2b631ae66b6417d0d5cd35c1511627eb2a0312a7387719340f71efe
    role: context
  - path: research/carbon-fixation-cbb-causal-sources-2026-12-12.json
    sha256: 09214c0951e7955473da48158bd004f55968717a15474aa51259288497bc1ec9
    role: context
  - path: research/traits/metabolism/calvin_benson_bassham_cycle-deep-research-falcon.md
    sha256: a897121e4afd41bcf86e736a883a553102b24e49ab443c7d888d68a2f3c4686b
    role: context
  - path: research/traits/metabolism/carbon_fixation-deep-research-falcon.md
    sha256: 8342c5b0fd79ba3376826555388ba98f9bbf2139b3865369289fed9fc000e1a4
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
- target_id: traitmech:000019
  path: data/traits/metabolism/carbon_fixation.yaml
  label: carbon fixation
  kind: maintained
  ownership_note: Authorized microbiology causal-graph curation; inspect existing
    multi-pathway scope and separate enzyme identity, reaction chemistry and physiological
    evidence before guarded edits.
- target_id: traitmech:000020
  path: data/traits/metabolism/calvin_benson_bassham_cycle.yaml
  label: Calvin-Benson-Bassham cycle
  kind: maintained
  ownership_note: Authorized microbiology causal-graph curation; inspect existing
    multi-pathway scope and separate enzyme identity, reaction chemistry and physiological
    evidence before guarded edits.
scope:
  description: All 48 nodes and 57 edges in the selected graphs, two current protein
    references, canonical examples, record evidence, identity changes and preserved
    fields, mapping correction, provenance and generated products.
  selection: The carbon-fixation parent and CBB child are a coupled mechanism change
    but remain distinct concepts; both targets reviewed without sampling or lumping.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - traitmech:000019
  - traitmech:000020
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Four existing generic CA groundings in sibling physiology records
    reason: The mapping owner is corrected here; those complete records remain queued
      for separate source-based reviews.
  - target: Complete pathway inventory and organism-wide carbon or energy balances
    reason: Selected routes and reference reactions only; these graphs do not establish
      exhaustive mechanisms, exact physiological ionization or energy yield.
  - target: Historical stock authentication, most figure pixels, supplements and raw
      data
    reason: Only representations and inspection scopes recorded in the source manifest
      are covered. Legacy synonym citations are preserved without renewed authentication.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public inputs match exact committed regular-file blobs.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: uv run --offline python .temp/causal-20261210/inspect_carbon_cbb_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs, search entries and parent definition in the two listing
    pages match maintained records; unrelated protein uses are preserved.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: uv run --offline python .temp/causal-20261210/verify_carbon_cbb_products_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 64 excerpts match retained source representations with case-sensitive
    normalization; graph, predicate, snippet and anchor audits have zero findings.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: uv run --offline python .temp/causal-20261210/check_carbon_cbb_candidates.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Actual graph reaction participants balance atoms and charge using native
    chemical identities; no complete CBB balance or assay speciation is claimed.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: uv run --offline python .temp/causal-20261210/check_carbon_cbb_candidates.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both P42721 reference uses pass with zero findings; current sequence identity
    does not authenticate historical stocks.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  command: uv run --offline python .temp/causal-20261210/run_carbon_cbb_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T20:59:25.188808Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-2
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288
  accessed_at: '2026-12-11T21:30:10.936696Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-11T20:59:25.198482Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0030634-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0030634
  accessed_at: '2026-12-12T07:11:26.843349Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: b1e9c5a4cabd2b28c76bec21a23ceee3e36f2fb5fb1df60a151b4af144e06639
- evidence_id: source-5
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-11T21:55:33.560181Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-6
  kind: database
  reference: source:ols:CHEBI17513-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17513
  accessed_at: '2026-12-11T21:55:33.560772Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: c9ae3f694b5ff67200210d85191823cc4455682cdf5b75a2853ea8588ae55306
- evidence_id: source-7
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T04:12:51.478708Z'
  support: context_only
  summary: Native reference chemical or pathway identity, rechecked against the original,
    library object, record and pending receipt. No exact assay speciation, complete
    electron-carrier chemistry or growth phenotype follows from this database identity.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1186/s12934-020-01494-y
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7733298/fullTextXML
  accessed_at: '2026-12-12T07:46:06.856974Z'
  support: supports
  summary: Primary RuBisCO-pair deletion/complementation and growth evidence; OD is
    a fixation proxy, not direct flux.
  snapshot_sha256: d3a30225d87ae1aa30c8e46cb8cc6b0551b1f3a290eaf9bd89e9da7fbfec9483
- evidence_id: source-9
  kind: primary_source
  reference: source:springer:s12934-020-01494-y-supplement1-docx
  locator: https://static-content.springer.com/esm/art%3A10.1186%2Fs12934-020-01494-y/MediaObjects/12934_2020_1494_MOESM1_ESM.docx
  accessed_at: '2026-12-12T07:43:43.048634Z'
  support: supports
  summary: Native construct tables and inspected growth-figure pixels; C5 lineage
    and control limitations retained.
  snapshot_sha256: 6bf83620d8563065f1d98a4063b2d42784adc81c4349f848290f36d07b06801d
- evidence_id: source-10
  kind: authority
  reference: source:web:berg2011-pmc-text-json
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/
  accessed_at: '2026-12-12T07:52:30.924188Z'
  support: supports
  summary: Historical pathway review and CBB chemistry; no timeless pathway count
    or universal enzyme architecture.
  snapshot_sha256: 9a39411e41c3648408867077381ef1f6cf6c583983bced1399d17b273471cce8
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1038/s41467-020-18906-7
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7547702/fullTextXML
  accessed_at: '2026-12-12T08:06:17.420848Z'
  support: supports
  summary: G11 serial-transfer growth, omics and formate-labeling support a reductive-glycine
    assimilation variant.
  snapshot_sha256: 4cdd56c8f0d1b60a50b4efa73a3129c90873f66f078cfa23365414ffdefc0f39
- evidence_id: source-12
  kind: authority
  reference: source:web:dangel2015-cbbr-text-json
  locator: https://journals.asm.org/doi/full/10.1128/jb.00442-15
  accessed_at: '2026-12-12T08:06:17.958726Z'
  support: supports
  summary: Secondary regulatory context; promoter binding, transcription and growth
    are distinct outcomes.
  snapshot_sha256: c8bda89caf156511ce83df98a06f6e6aa88f86efc837240b8fc6da1f0a27ed88
- evidence_id: source-13
  kind: authority
  reference: doi:10.1128/aem.01557-23
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10880623/fullTextXML
  accessed_at: '2026-12-12T07:59:57.986736Z'
  support: supports
  summary: Secondary DIC chemistry and pathway context; genome predictions are distinct
    from physiological proof.
  snapshot_sha256: d782ddfee1ab3ef5610048dc0612104d6536e8857111109f3851f9c221d71eb7
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1126/sciadv.adk7283
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11086599/fullTextXML
  accessed_at: '2026-12-12T07:56:59.346796Z'
  support: supports
  summary: Recombinant CsoSCA allostery and isotope exchange; modeled pH effects do
    not establish improved growth.
  snapshot_sha256: be0e352033ff3b5f12f30210bbce81a46bc523ecacd2ee947c29a2d449b6cbf9
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1371/journal.pone.0007521
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2760150/fullTextXML
  accessed_at: '2026-12-12T07:58:11.194451Z'
  support: supports
  summary: H. neapolitanus shell deletion, CO2-dependent growth and isolated-particle
    kinetics; leakage is an inference.
  snapshot_sha256: 80b4599f8bdd993e3adf985088278c63cc813d96fd906d7ab1afac795ff3b412
- evidence_id: source-16
  kind: primary_source
  reference: source:web:jeffke1999-cbbr-text-json
  locator: https://journals.asm.org/doi/full/10.1128/jb.181.14.4374-4380.1999
  accessed_at: '2026-12-12T08:10:50.777502Z'
  support: supports
  summary: H16 cbbR deletion/complementation, promoter reporters and whole-cell radiometric
    carboxylase activity.
  snapshot_sha256: c1c3a33bc5af28446f78b4e38f858da2daba3e9d74c14c19373fde87c58cc466
- evidence_id: source-17
  kind: database
  reference: source:uniprot:P42721-json
  locator: https://rest.uniprot.org/uniprotkb/P42721.json
  accessed_at: '2026-12-12T07:54:05.790070Z'
  support: context_only
  summary: Current H16 plasmid large-subunit reference, not complete complex or historical-stock
    authentication.
  snapshot_sha256: 766b02bf67f96deeceb51b98813d44eb89f94a0fd769684ff7cfa28fe5e44701
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR033966-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/
  accessed_at: '2026-12-12T08:11:17.713528Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 8a6e252b1097e8d8398a92be9f9dd218f767a6126b9038291d9c01796afa125f
- evidence_id: source-19
  kind: database
  reference: source:interpro:IPR001765-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001765/
  accessed_at: '2026-12-12T08:11:17.713528Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: b540f0e74ec932736a49954a3d9a2b28df069c5e920bf8da05cb23971c05fa02
- evidence_id: source-20
  kind: database
  reference: source:ols:GO0015977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015977
  accessed_at: '2026-12-12T08:11:17.713528Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 9f901a7b0863089d148d9c39392f1e8eb7465d07887077199b88d5f00f5b861a
- evidence_id: source-21
  kind: database
  reference: source:ols:GO0019253-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253
  accessed_at: '2026-12-12T08:11:17.713528Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 1ef3f1183d70f87e6b981b47bdc7534b94c0a2842669e11315e96a8f0282fd71
- evidence_id: source-22
  kind: database
  reference: source:ols:GO0016984-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984
  accessed_at: '2026-12-12T08:11:17.713528Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 5552e88a1d39b1d85cfe6a186d4de3adc9b95ec697c9e018e67e77c0b43b1c9b
- evidence_id: source-23
  kind: database
  reference: source:ols:GO0004089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004089
  accessed_at: '2026-12-12T08:53:30.925084Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: ac7d67adcdefc7cc3121c891d0aab592977706e55222f6bfa4febab6c7f9a59f
- evidence_id: source-24
  kind: database
  reference: source:ols:GO0031470-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0031470
  accessed_at: '2026-12-12T08:53:30.925084Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 3cba0bd28ecc849e6f3b4cd79e3259eb770927b889bf429fcb87834543ec0e81
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI17544-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17544
  accessed_at: '2026-12-12T08:53:30.925084Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 331d299a1bd79a90bfb81c1e2e4396df91865b51c27cfdf00a947f6469195f9f
- evidence_id: source-26
  kind: database
  reference: source:ols:CHEBI17794-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17794
  accessed_at: '2026-12-12T08:53:30.925084Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 1bd34020423cf2b6bf93c91c2df9cf31d4c42b85c717045d7ba88acb0a806c61
- evidence_id: source-27
  kind: database
  reference: source:ols:CHEBI57870-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57870
  accessed_at: '2026-12-12T08:53:30.925084Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: 9aebddfa6d88efb04b415f7b7a00a602a7e4a08c4ecf2dfd7bddfc7377ad44b3
- evidence_id: source-28
  kind: database
  reference: source:ols:CHEBI58272-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58272
  accessed_at: '2026-12-12T08:53:30.925084Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: bbb13544e2a0d9ce299e65d90afed8dfbc5dbbdc33455a035ef745c56dc52807
- evidence_id: source-29
  kind: database
  reference: source:ols:CHEBI16474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474
  accessed_at: '2026-12-12T08:53:30.925084Z'
  support: context_only
  summary: Native term or family scope, reference identity and type; not independent
    phenotype or flux evidence.
  snapshot_sha256: a1839034f4cd55fb350860ea336b97884d8b7f9cd7cce8f3630a6ce0425ee22c
assessments:
- assessment_id: cbb-carboxylation
  area: graph
  topic: Reference carboxylation chemistry
  outcome: supported
  summary: The child graph rubisco_carboxylation inputs CO2, RuBP and water and outputs
    two phosphoglycerates plus two reference protons. Native ChEBI identities distinguish
    RuBP57870 from PGA58272. The actual candidate graph balances atoms and charge;
    the parent shows only its carbon-input summary.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  evidence_ids:
  - source-10
  - source-22
  - source-27
  - source-28
  - source-7
  - source-5
- assessment_id: cbb-phases
  area: graph
  topic: Reduction, regeneration and energy
  outcome: supported
  summary: triose_reduction and rubp_regeneration belong to the CBB pathway; ATP and
    NADPH inputs are pathway requirements. The reviewed nine ATP/six NADPH per net
    triose are not assigned to a single RuBisCO event. Plant-centered GO prose errors
    are excluded from chemical identities.
  target_ids:
  - traitmech:000020
  evidence_ids:
  - source-10
  - source-21
  - source-3
  - source-29
- assessment_id: selected-routes
  area: graph
  topic: Assimilation routes and G11 evidence
  outcome: supported
  summary: The parent compares selected rTCA, HP/HB, 3HP, DC/HB, WLP and reductive-glycine
    routes. G11 growth, omics and 13C-formate labeling support its glycine-reductase
    variant; rTCA AclAB and Sulfolobales NADPH links retain secondary variant scope.
    This is not an exhaustive route count or a CO2-only tracer experiment.
  target_ids:
  - traitmech:000019
  evidence_ids:
  - source-11
  - source-10
  - source-13
  - source-4
- assessment_id: cbbr-regulation
  area: graph
  topic: Conditional promoter control
  outcome: supported
  summary: cbbr positively regulates native cbb promoter output, which contributes
    to RuBisCO activity. H16 deletion/complementation and promoter reporters are distinct
    from direct native RNA or whole-cycle flux. Engineered consensus promoters can
    bypass CbbR; transcription is not modeled as a chemical CBB step.
  target_ids:
  - traitmech:000020
  evidence_ids:
  - source-16
  - source-12
  - source-17
- assessment_id: growth-constructs
  area: graph
  topic: Separate genetic and growth studies
  outcome: supported
  summary: The cbb_pathway-to-h16_autotrophic_growth edge uses paired large/small-subunit
    gene deletions and partial rescue. The supplement identifies C5 derivatives; OD
    is a fixation proxy. The gas regime, stock nomenclature and ATCC discrepancy prevent
    conflation with the 1999 H16 experiment or current P42721 reference.
  target_ids:
  - traitmech:000020
  evidence_ids:
  - source-8
  - source-9
  - source-16
  - source-17
- assessment_id: compartment-effects
  area: graph
  topic: Shell, CA activity and allostery
  outcome: supported
  summary: CsoS4 proteins contribute to an inferred shell diffusion barrier and ambient-CO2
    growth in H. neapolitanus. CO2 rescue is environmental and leakage is not directly
    measured permeability. RuBP activation refers to recombinant Cyanobium CA and
    is absent in the tested H. neapolitanus construct. Ectopic cytoplasmic CA retains
    separate secondary, CCM-dependent context.
  target_ids:
  - traitmech:000020
  evidence_ids:
  - source-15
  - source-14
  - source-13
  - source-24
  - source-23
- assessment_id: function-grounding
  area: grounding
  topic: Entity scope and mapping ownership
  outcome: supported
  summary: RuBisCO and CA proteins are distinct from their catalytic functions. IPR033966
    contains noncarboxylating relatives; IPR001765 does not cover the whole cross-family
    enzyme class. The generic CA mapping row is removed so regeneration preserves
    the reviewed label-only choice. The contextual cytoplasmic function cross-references
    GO0004089 without collapsing its location-dependent effect into the carboxysomal
    reaction.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  evidence_ids:
  - source-18
  - source-19
  - source-23
  - source-17
- assessment_id: reference-protein
  area: grounding
  topic: Current component versus tested preparations
  outcome: supported
  summary: P42721 entry155 sequence3 supplies one plasmid large-chain example in each
    graph. It does not identify an entire active enzyme, prove equal individual-subunit
    flux, or authenticate the separate historical H16 and C5-derived stocks. H. neapolitanus
    compartment membership is not transferred to the H16 reference.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  evidence_ids:
  - source-17
  - source-16
  - source-8
  - source-9
  - source-15
- assessment_id: identity-and-links
  area: identity
  topic: Distinct concepts and historical count
  outcome: supported
  summary: Only the dated fixed six-pathway sentence is removed from the parent definition.
    The child definition, identifiers, hierarchy, synonyms, status, graph IDs and
    pinned WP5019 context are preserved. New source-scoped examples and OPEN discussions
    replace unsupported generalizations without merging the traits.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  evidence_ids:
  - source-10
  - source-11
  - source-13
  - source-20
  - source-4
- assessment_id: source-provenance
  area: provenance
  topic: Evidence scope and retained validation
  outcome: supported
  summary: All 29 source originals, immutable library objects and pending receipts
    were checked; 64 excerpt occurrences match. Guarded writes, two history records,
    maintained regeneration and exact-source QC are complete. Publication through
    Drive and independent scientific sign-off are not claimed.
  target_ids:
  - traitmech:000019
  - traitmech:000020
  evidence_ids:
  - source-8
  - source-9
  - source-16
  - source-11
  - source-10
  - source-13
  - source-12
  - source-15
  - source-14
findings: []
actions: []
links:
- research/carbon-fixation-cbb-causal-research-2026-12-12.md
- research/carbon-fixation-cbb-causal-sources-2026-12-12.json
- history/records/carbon_fixation/2026-12-12T090508Z-codex-4b8133.yaml
- history/records/calvin_benson_bassham_cycle/2026-12-12T090510Z-codex-07e617.yaml
limitations:
- Two distinct traits are retained. The carbon-fixation definition loses only its
  dated fixed pathway count; the CBB definition, identities, hierarchy, mapping status,
  synonyms, graph IDs and pinned WP5019 context remain unchanged. Legacy synonym citations
  were preserved rather than newly authenticated.
- This is a composite microbial mechanism. H16 regulation, C5-derived growth constructs,
  G11 physiology, H. neapolitanus shell effects and recombinant Cyanobium allostery
  do not describe one organism or interchangeable preparations.
- P42721 entry 155, sequence 3, is a current plasmid large-subunit reference. It does
  not establish the exact historical stock, complete enzyme assembly or equal single-subunit
  flux. The 2020 supplement and main text differ in strain nomenclature and ATCC numbers.
- Native GO/ChEBI responses establish active term identities and reference chemistry.
  RuBisCO carboxylation and bicarbonate dehydration balance atoms and charge; no complete
  CBB or whole-cell balance, assay-dominant speciation or universal energy yield is
  asserted. Incorrect intermediate names in the plant-centered GO pathway prose are
  not copied into the chemistry.
- IPR033966 includes noncarboxylating relatives and component families; IPR001765
  covers a restricted family including other hydrolase functions. They are not exact
  groundings for the functional enzyme nodes. Generic enzyme and regulator identities
  remain reviewed label-only where an exact term is unsupported.
- Main narratives, captions and recorded tables were read; only the selected H16 supplement
  figure images were visually inspected. Other figure pixels, raw data, historical
  sequence reads, most supplements and most separately cited methods were not independently
  checked.
- Carboxysome leakage is an experimentally supported interpretation, not a direct
  in vivo permeability measurement. RuBP activation is construct- and taxon-specific;
  modeled pH changes do not establish increased native fixation or growth. Ectopic
  cytoplasmic CA effects retain secondary, CCM-dependent scope.
- All 29 selected originals, immutable library objects, records and pending receipts
  were checked. Successful Drive publication is not claimed. Generic get failures
  do not establish remote absence; unknown provider retrieval times remain separate
  from library import times.
- This is author self-review, not independent scientific sign-off. Existing provider
  research is discovery material only. No paid calls or delegation were used; retained
  CBORG budget failures were not retried or escalated. The protected spore-germination
  record remains excluded.
- The ectopic cytoplasmic CA activity remains a distinct reviewed-label node with
  GO0004089 as contextual cross-reference. That broad reaction class does not encode
  the compartment-specific physiological effect; merging it with the carboxysomal
  activity would conflate their source contexts.
tags:
- microbiology
- carbon-fixation
- calvin-cycle
- primary-evidence
- reaction-chemistry
```
