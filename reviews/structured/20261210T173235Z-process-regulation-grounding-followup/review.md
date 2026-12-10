# Process-regulation grounding follow-up for microbial causal graphs

- Review: 20261210T173235Z-process-regulation-grounding-followup
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T16:55:05Z
- Finished UTC: 2026-12-10T17:32:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

A bounded correction replaces process-only regulation identifiers on thirty-five nonprocess-endpoint edges while preserving the biological claims and their prior evidence.

## Scope And Provenance

Thirty-five selected predicate identifiers in sixteen records, their endpoint types, preserved claim content and new curation provenance. Other fields are checked for preservation rather than scientifically re-adjudicated.

Selection: All RO0002211/2212/2213 edges with a nonprocess subject or object in the twenty-six-record reviewed cohort at discovery time.
Coverage: full; 16 reviewed / 16 in the declared population.
Source: git_commit at Git base 5acd38840daaefa3a37a582df1bfead55d3efbd2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000702 | data/traits/morphology/motile.yaml | maintained | motile |
| traitmech:000086 | data/traits/physiology/chemotaxis.yaml | maintained | chemotaxis |
| traitmech:000062 | data/traits/morphology/swarming_motility.yaml | maintained | swarming motility |
| traitmech:000589 | data/traits/physiology/aerotaxis.yaml | maintained | aerotaxis |
| traitmech:000588 | data/traits/physiology/phototaxis.yaml | maintained | phototaxis |
| traitmech:000176 | data/traits/physiology/magnetotaxis.yaml | maintained | magnetotaxis |
| METPO:1000704 | data/traits/morphology/flagellated.yaml | maintained | flagellated |
| traitmech:000591 | data/traits/physiology/ph_taxis.yaml | maintained | pH taxis |
| traitmech:000580 | data/traits/physiology/thermotaxis.yaml | maintained | thermotaxis |
| traitmech:000592 | data/traits/physiology/osmotaxis.yaml | maintained | osmotaxis |
| traitmech:000590 | data/traits/physiology/energy_taxis.yaml | maintained | energy taxis |
| traitmech:000068 | data/traits/morphology/polyphosphate_granule.yaml | maintained | polyphosphate granule |
| traitmech:000070 | data/traits/morphology/gas_vesicle.yaml | maintained | gas vesicle |
| traitmech:000528 | data/traits/physiology/cellular_buoyancy.yaml | maintained | cellular buoyancy |
| traitmech:000673 | data/traits/morphology/cyanophycin_granule.yaml | maintained | cyanophycin granule |
| traitmech:000527 | data/traits/morphology/ferrosome.yaml | maintained | ferrosome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| audit-graphs | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| audit-graph-protein-taxa | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| audit-predicate-domains | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| audit-snippets | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| ground-nodes | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| ground-predicates | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| audit-proposals | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| check-biolink-coverage | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| gen-pages | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| gen-priority-dashboard | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| gen-discussions-data | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| validate-history | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| validate-products | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Maintained command passed; corpus diagnostics do not establish scientific completion. |
| Bounded correction and both-end process-type canary | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Thirty-five identifiers changed in sixteen staged records. All other biological content is preserved apart from one appended event per target. Chosen Biolink identifiers resolve, protein coverage passes and remaining RO regulation edges in the reviewed cohort have process types at both ends. |
| Full repository QC | passed | True | METPO:1000702, traitmech:000086, traitmech:000062, traitmech:000589, traitmech:000588, traitmech:000176, METPO:1000704, traitmech:000591, traitmech:000580, traitmech:000592, traitmech:000590, traitmech:000068, traitmech:000070, traitmech:000528, traitmech:000673, traitmech:000527 | Full QC passed on the committed correction and regenerated products. |

## Scientific And Domain Assessments

### Predicate semantics in the selected graph edges

grounding: supported. Targets: METPO:1000702.

1 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

motile_energy_dependent_locomotion: flagellar_c_ring --regulates--&gt; flagellar_rotation; RO:0002211 to biolink:regulates. The switch complex is an evolved control mechanism for rotation direction; it is not a process.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000086.

3 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

chemotaxis_gradient_response: attractant_increase --inhibits--&gt; chey_phosphorylation; RO:0002212 to biolink:affects. The intervention lowers activity in the existing coupled phosphorylation system.
chemotaxis_gradient_response: chey_phosphorylation_state --promotes--&gt; clockwise_switching; RO:0002213 to biolink:affects_likelihood_of. CheY phosphorylation changes the propensity for a subsequent clockwise switching event.
chemotaxis_gradient_response: chemical_gradient --modulates--&gt; run_tumble_dynamics; RO:0002211 to biolink:affects. The gradient changes persistence and timing in ongoing run-and-tumble behavior.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000062.

3 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

swarming_hyperflagellation_surfactant: rhamnolipid_preparation --modulates--&gt; swarm_patterning; RO:0002211 to biolink:affects. The preparation changes the organization of the represented swarming process.
swarming_hyperflagellation_surfactant: rhamnolipid_preparation --inhibits--&gt; swarm_expansion; RO:0002212 to biolink:affects. Externally supplied preparations reduce the extent of ongoing colony expansion in the stated assays.
swarming_hyperflagellation_surfactant: surface_formulation --modulates--&gt; swarm_expansion; RO:0002211 to biolink:affects. The physical assay context changes the represented expansion behavior.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000589.

4 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

aerotaxis_aer_redox_tsr_motor_response: aer_fad_state --modulates--&gt; phosphotransfer; RO:0002211 to biolink:affects. The bound cofactor redox state changes activity of the existing coupled signaling preparation.
aerotaxis_aer_redox_tsr_motor_response: phosphotransfer --promotes--&gt; chey_phosphorylation_state; RO:0002213 to biolink:affects. Phosphotransfer changes the phosphorylation state of the CheY pool; no biological process is inferred for a state node.
aerotaxis_aer_redox_tsr_motor_response: chey_phosphorylation_state --promotes--&gt; clockwise_switching; RO:0002213 to biolink:affects_likelihood_of. Phosphorylated CheY changes the propensity for subsequent motor switching.
aerotaxis_aer_redox_tsr_motor_response: oxygen_conditions --modulates--&gt; run_tumble; RO:0002211 to biolink:affects. Temporal oxygen changes alter the balance of ongoing smooth runs and reorientations.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000588.

5 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

phototaxis_tax1_phosphotransfer_orientation: phosphotransfer --promotes--&gt; pixg_phosphorylation; RO:0002213 to biolink:affects. The assay changes the phosphorylation state of the supplied PixG protein pool.
phototaxis_tax1_phosphotransfer_orientation: phosphotransfer --promotes--&gt; pixh_phosphorylation; RO:0002213 to biolink:affects. The assay changes the transient phosphorylation state of the supplied PixH protein pool.
phototaxis_tax1_phosphotransfer_orientation: pixh --modulates--&gt; pixg_phosphorylation; RO:0002211 to biolink:affects. PixH changes labeled PixG output; the broader relation does not choose among unresolved molecular mechanisms.
phototaxis_tax1_phosphotransfer_orientation: pixh_abundance --modulates--&gt; oriented_migration; RO:0002211 to biolink:affects. The dosage perturbation changes direction of an existing motile behavior.
phototaxis_tax1_phosphotransfer_orientation: directional_light --modulates--&gt; oriented_migration; RO:0002211 to biolink:affects. Directional illumination changes orientation of motile-cell migration.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000176.

1 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

magnetotaxis_magnetoskeleton_field_alignment: magnetic_field --modulates--&gt; field_guided_swimming; RO:0002211 to biolink:affects. The applied field changes the direction distribution of existing swimming trajectories.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: METPO:1000704.

1 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

flagellated_cap_assembly_and_filament_retention: external_mechanical_shear --modulates--&gt; cell_attached_filament_retention; RO:0002211 to biolink:affects. Mechanical challenge changes persistence of previously assembled cell-attached filaments.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000591.

2 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

ph_taxis_bacillus_receptor_contributions: ph_taxis_acid_gradient --modulates--&gt; ph_taxis_acid_migration; RO:0002211 to biolink:affects. The lower-pH gradient supplies direction to existing cellular migration.
ph_taxis_bacillus_receptor_contributions: ph_taxis_base_gradient --modulates--&gt; ph_taxis_base_migration; RO:0002211 to biolink:affects. The higher-pH gradient supplies direction to existing cellular migration.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000580.

3 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

thermotaxis_receptor_pathway_motor_response: thermotaxis_temperature_change --modulates--&gt; thermotaxis_pathway_response; RO:0002211 to biolink:affects. Temperature perturbation changes output of the existing signaling pathway.
thermotaxis_receptor_pathway_motor_response: thermotaxis_ligand_adaptation --modulates--&gt; thermotaxis_pathway_response; RO:0002211 to biolink:affects. Prior ligand exposure changes magnitude and direction of the represented thermal pathway response.
thermotaxis_receptor_pathway_motor_response: thermotaxis_thermal_gradient --modulates--&gt; thermotaxis_migration_process; RO:0002211 to biolink:affects. The spatial thermal gradient changes the direction of active cellular migration.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000592.

2 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

osmotaxis_ecoli_mild_upshift_pathway: osmotaxis_mild_upshift --modulates--&gt; osmotaxis_pathway_response; RO:0002211 to biolink:affects. The uniform upshift changes output of the existing receptor-dependent behavioral pathway.
osmotaxis_ecoli_mild_upshift_pathway: osmotaxis_spatial_gradient --modulates--&gt; osmotaxis_migration; RO:0002211 to biolink:affects. The solute gradient changes spatial distribution during active migration.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000590.

3 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

energy_taxis_sp7_transport_tlp1_modulation: energy_taxis_energy_conditions --modulates--&gt; energy_taxis_electron_transport; RO:0002211 to biolink:affects. Donor, acceptor and redox conditions perturb the existing respiratory context.
energy_taxis_sp7_transport_tlp1_modulation: energy_taxis_aeration --modulates--&gt; energy_taxis_cdigmp; RO:0002211 to biolink:affects. Aeration changes abundance of the existing intracellular second-messenger pool.
energy_taxis_sp7_transport_tlp1_modulation: energy_taxis_aeration --modulates--&gt; energy_taxis_migration; RO:0002211 to biolink:affects. An oxygen diffusion gradient supplies direction to active cellular migration.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000068.

1 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

polyphosphate_granule_storage: polyphosphate_nitrogen_limitation --promotes--&gt; polyphosphate_biogenesis; RO:0002213 to biolink:affects_likelihood_of. The nitrogen downshift changes occurrence of subsequent de novo granule biogenesis.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000070.

2 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

gas_vesicle_buoyancy: gvpc_protein --inhibits--&gt; gas_vesicle_collapse; RO:0002212 to biolink:affects_likelihood_of. Bound GvpC shifts the pressure threshold for a subsequent collapse event; it does not reverse collapse.
gas_vesicle_buoyancy: hydrostatic_pressure --promotes--&gt; gas_vesicle_collapse; RO:0002213 to biolink:affects_likelihood_of. Applied pressure changes occurrence of collapse in the preparation-specific assay.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000528.

1 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

gas_vesicles_confer_cellular_buoyancy: buoyancy_low_aeration --promotes--&gt; buoyancy_biogenesis; RO:0002213 to biolink:affects_likelihood_of. Reduced aeration changes the expression context associated with subsequent native vesicle formation; this retains the existing reporter-based limitation.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000673.

2 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

cyanophycin_synthesis_and_storage: cyanophycin_oligomer_primers --promotes--&gt; cyanophycin_synthesis; RO:0002213 to biolink:affects. Primers change rate and lag of the represented enzyme reaction, without asserting an absolute requirement.
cyanophycin_synthesis_and_storage: cyanophycin_nitrate_resupply --promotes--&gt; cyanophycin_granule_biogenesis; RO:0002213 to biolink:affects_likelihood_of. Nitrate resupply changes occurrence of subsequent transient granule accumulation.

### Predicate semantics in the selected graph edges

grounding: supported. Targets: traitmech:000527.

1 predicate identifiers now match the represented endpoint semantics. Original nodes, directional labels, descriptions, evidence and scope remain unchanged. Broader identifiers do not independently encode every polarity qualifier.

ferrosome_iron_storage: ferrosome_iron_resupply --promotes--&gt; ferrosome_formation; RO:0002213 to biolink:affects_likelihood_of. The iron-resupply intervention precedes subsequent inclusion formation; the original conditional time-course scope is retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| prior-1 | reviews/structured/20261210T102813Z-motile-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-2 | reviews/structured/20261210T110907Z-chemotaxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-3 | reviews/structured/20261210T114320Z-swarming-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-4 | reviews/structured/20261210T120413Z-aerotaxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-5 | reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-6 | reviews/structured/20261210T124709Z-magnetotaxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-7 | reviews/structured/20261210T131008Z-flagellated-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-8 | reviews/structured/20261210T133026Z-ph-taxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-9 | reviews/structured/20261210T133026Z-thermotaxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-10 | reviews/structured/20261210T135207Z-osmotaxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-11 | reviews/structured/20261210T143111Z-energy-taxis-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-12 | reviews/structured/20261210T144911Z-polyphosphate-granule-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-13 | reviews/structured/20261210T150732Z-gas-vesicle-and-buoyancy-causal-graphs/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-14 | reviews/structured/20261210T152536Z-cyanophycin-granule-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| prior-15 | reviews/structured/20261210T160248Z-ferrosome-causal-graph/review.yaml; source.inputs, scope, assessments and limitations | context_only | Immutable prior scientific review of the pre-correction content; not an independent re-review of the underlying experiments. |
| ontology-1 | source:ols4:RO-0002211-property-json; https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002211 | supports | Predicate semantics, not experimental biology. RO0002304 is inspected but not selected as a replacement. |
| ontology-2 | source:ols4:RO-0002212-property-json; https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002212 | supports | Predicate semantics, not experimental biology. RO0002304 is inspected but not selected as a replacement. |
| ontology-3 | source:ols4:RO-0002213-property-json; https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002213 | supports | Predicate semantics, not experimental biology. RO0002304 is inspected but not selected as a replacement. |
| ontology-4 | source:ols4:RO-0002304-property-json; https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002304 | context_only | Predicate semantics, not experimental biology. RO0002304 is inspected but not selected as a replacement. |
| ontology-5 | source:biolink:affects-documentation-html; https://biolink.github.io/biolink-model/affects/ | supports | Original definition, domain/range, notes and LinkML source compared with repository-pinned Biolink4.4.0. |
| ontology-6 | source:biolink:affects_likelihood_of-documentation-html; https://biolink.github.io/biolink-model/affects_likelihood_of/ | supports | Original definition, domain/range, notes and LinkML source compared with repository-pinned Biolink4.4.0. |
| ontology-7 | source:biolink:regulates-documentation-html; https://biolink.github.io/biolink-model/regulates/ | supports | Original definition, domain/range, notes and LinkML source compared with repository-pinned Biolink4.4.0. |

## Limits And Additional Notes

- This is representation and provenance self-review, not a new independent primary-evidence assessment. The scientific-review flag is false; prior scientific observations remain historical and immutable.
- Biolink affects and affects_likelihood_of are broader than the positive or negative human-readable labels. Polarity and conditional direction remain in labels, descriptions and evidence; the predicate identifier alone is insufficient to reconstruct every qualifier.
- The phosphorylation-pool, conditional iron-resupply and transcriptional-reporter claims retain their existing limitations. No molecular mediator, native occupancy, universal threshold or necessity claim is added.
- The maintained mapping permits all endpoint types for these RO regulation terms. The additional both-end canary covers the reviewed cohort; other corpus records still need their own scientific and semantic review.
- Seven original ontology/documentation source objects have verified hashes and receipts: 0 shared and 7 durable imports with publication pending. Three initial documentation imports failed without durable receipts; their preserved retries succeeded as imports.
- Passing mechanical checks and this bounded correction do not establish completion of the user’s corpus-wide curation goal.
- The first repository history inherited the scaffolder default actor name. A second append-only history explicitly corrects attribution to codex; the original history remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T173235Z-process-regulation-grounding-followup
kind: batch
repository: culturebotai/TraitMech
title: Process-regulation grounding follow-up for microbial causal graphs
started_at: '2026-12-10T16:55:05Z'
finished_at: '2026-12-10T17:32:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the ontology representation and preservation
    of prior claims. This is not independent review or human approval.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: A bounded correction replaces process-only regulation identifiers on thirty-five
  nonprocess-endpoint edges while preserving the biological claims and their prior
  evidence.
source:
  git_revision: 5acd38840daaefa3a37a582df1bfead55d3efbd2
  state: git_commit
  inputs:
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/cyanophycin_granule.yaml
    sha256: f119e1984d6fb2ee11fe903f91a55c0271443fcaa8c66e20f33e88fac4759228
    role: target
  - path: data/traits/morphology/ferrosome.yaml
    sha256: 38df60cd2bff0f4ed15b9b79dad711b592972e3849d14756d36625aafc4de382
    role: target
  - path: data/traits/morphology/flagellated.yaml
    sha256: 1d477c83c4e7ba6a9c853b54cad635fe00360d24642795ad81d011dd162201c5
    role: target
  - path: data/traits/morphology/gas_vesicle.yaml
    sha256: f91763f8e77591cfdb022ec71b2d17d03a5a9b7ef26037283602b7aa49c5a2ff
    role: target
  - path: data/traits/morphology/motile.yaml
    sha256: 30a0170e8c345d8cff5af44132079765d6b1315a8529a0c8113ce6b996b14c0a
    role: target
  - path: data/traits/morphology/polyphosphate_granule.yaml
    sha256: 78286de66711e6964f33bc36fcf36060d7debad348afbc81828977a458755fbb
    role: target
  - path: data/traits/morphology/swarming_motility.yaml
    sha256: 12b9cafca8fe01b0ed6e9409e4607c221da6410eda11cf38f96ed9990ba22ab1
    role: target
  - path: data/traits/physiology/aerotaxis.yaml
    sha256: 7e8f80f993d3c3d5d1e17d1b0c119c0f3bdfca9e193993dc3d42c25632003a30
    role: target
  - path: data/traits/physiology/cellular_buoyancy.yaml
    sha256: 3f6869bd08f09b0d1fc18143c0caa21565f616124dfe278a7cebb6e1500408b3
    role: target
  - path: data/traits/physiology/chemotaxis.yaml
    sha256: 798b1ea83df7fa07070163e7022bfc0dd20858fbd81cce04394b01f2442a8d77
    role: target
  - path: data/traits/physiology/energy_taxis.yaml
    sha256: d9e27ea969c80eb29ae0a297db18ccfdaf92e5dd8371700055b8c62a967b65be
    role: target
  - path: data/traits/physiology/magnetotaxis.yaml
    sha256: 7a05fc649fb2c983adede65fd10f0f9e6f07d51e7c1c75dd8e851efee07d684e
    role: target
  - path: data/traits/physiology/osmotaxis.yaml
    sha256: 31043624b35e0016e931d452981ebea21116a3a2223f8bb7ac25966c28c88100
    role: target
  - path: data/traits/physiology/ph_taxis.yaml
    sha256: dc08e0fcf17f3d2d8263493aa9180f30cb0da23249248dc9058e4e0db43cd9e4
    role: target
  - path: data/traits/physiology/phototaxis.yaml
    sha256: 84c948f9ac1cb28fe433148d24462b6e44f51b7c864bf96b431cd48271bd1f18
    role: target
  - path: data/traits/physiology/thermotaxis.yaml
    sha256: 98a2022c3a443b50652c92098e98ce042ef42f6e70b41f4f2ae3dfa3ceede62a
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: history/other/process-regulation-causal-grounding/2026-12-10T171849Z-claude-code-dcb171.yaml
    sha256: 6ba3552c5177f75319885dc1220b10021c0b798d32c91a20873f3123a6ce9656
    role: context
  - path: history/other/process-regulation-causal-grounding/2026-12-10T171913Z-codex-59f2e3.yaml
    sha256: 30845fb911a3aeb2f3eacb26fa72ea777380be28573e908a1ecc78251d779b7f
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/process-regulation-causal-curation-2026-12-10.md
    sha256: 38a7b7c56113a2476355c2fd275a1870bc746999a932a7e0c7f143a6cf45d841
    role: context
  - path: research/process-regulation-causal-decisions-2026-12-10.json
    sha256: 49bb621b758fd2d4c7dfc18de955cdb3e19e45cdd07eab874651fd2d4735b2ef
    role: context
  - path: research/process-regulation-causal-sources-2026-12-10.json
    sha256: cde199267bb153d047524cc30c77aa140949a5de12af59f6f272bebb540d81f1
    role: context
  - path: reviews/structured/20261210T102813Z-motile-causal-graph/review.yaml
    sha256: a2c596aef5833ec82f1ece2b4605be066063603ca03e627caa961689fe363d7a
    role: context
  - path: reviews/structured/20261210T110907Z-chemotaxis-causal-graph/review.yaml
    sha256: e8c8e6a20a715bdba941b7c743ae98ae8355bc0e2599941a4e06ccfdef4e10a4
    role: context
  - path: reviews/structured/20261210T114320Z-swarming-causal-graph/review.yaml
    sha256: b2ca69c2424cae897235980df3157a0a1c3f1586e6cf43efd1bac01b51be9501
    role: context
  - path: reviews/structured/20261210T120413Z-aerotaxis-causal-graph/review.yaml
    sha256: 4864827ad7b540d015c6a0c16087acbe8d86f6fbadc98935ad3145f0fa8c2608
    role: context
  - path: reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml
    sha256: 6bc3c806e29b12db7b0fbef34e1f69f3d36d4938795614d0da077dbe99be094e
    role: context
  - path: reviews/structured/20261210T124709Z-magnetotaxis-causal-graph/review.yaml
    sha256: f26aec79602a36da46d8cff237ddf20c192fb0c45b570691b9320e71f29d9d7e
    role: context
  - path: reviews/structured/20261210T131008Z-flagellated-causal-graph/review.yaml
    sha256: 1e8964d2146d8fcab76c036c2cf5a3ae7465468516cb42f8321dc06110dc9d2f
    role: context
  - path: reviews/structured/20261210T133026Z-ph-taxis-causal-graph/review.yaml
    sha256: b64f720f4c16d643af5b78722668d3df442aead076dc8d16a8e1edbfa9f17396
    role: context
  - path: reviews/structured/20261210T133026Z-thermotaxis-causal-graph/review.yaml
    sha256: b3ef3815b58a8fb8d2f50d60f6a5d7f154d8ba36df889dbeae3215fac57529bc
    role: context
  - path: reviews/structured/20261210T135207Z-osmotaxis-causal-graph/review.yaml
    sha256: 296e5615fabeb35e31b78c59abfa8bf2e7b35d132084176958a888b1e3d67b8f
    role: context
  - path: reviews/structured/20261210T143111Z-energy-taxis-causal-graph/review.yaml
    sha256: 2cff73c934f160929dab27e7dc87a5ee7c7512ac9a0cbef32f29da41a5d3f35c
    role: context
  - path: reviews/structured/20261210T144911Z-polyphosphate-granule-causal-graph/review.yaml
    sha256: 355c1bd5b84ed2bc044c9e0161df278664eac44d7bb37e26f7b63235c93e3372
    role: context
  - path: reviews/structured/20261210T150732Z-gas-vesicle-and-buoyancy-causal-graphs/review.yaml
    sha256: a69ce31c5a29bd33a6f7994bc4c07d3fcccf697048f6911c1cda6409414f7675
    role: context
  - path: reviews/structured/20261210T152536Z-cyanophycin-granule-causal-graph/review.yaml
    sha256: e1b533f088664876c7c43e4ca5034273ddad41c0d8718bcf16cd0a977503a9f2
    role: context
  - path: reviews/structured/20261210T160248Z-ferrosome-causal-graph/review.yaml
    sha256: b18f7d3a1246cd9482f5bdaa73f267d3796f063651284111a733bb34ff7462d0
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: Thirty-five selected predicate identifiers in sixteen records, their
    endpoint types, preserved claim content and new curation provenance. Other fields
    are checked for preservation rather than scientifically re-adjudicated.
  selection: All RO0002211/2212/2213 edges with a nonprocess subject or object in
    the twenty-six-record reviewed cohort at discovery time.
  coverage: full
  population_size: 16
  reviewed_target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Primary experimental re-review and unselected corpus records
    reason: Outside this ontology representation follow-up; prior scientific reviews
      retain their own historical scope and limitations.
targets:
- target_id: METPO:1000702
  path: data/traits/morphology/motile.yaml
  label: motile
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000086
  path: data/traits/physiology/chemotaxis.yaml
  label: chemotaxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000062
  path: data/traits/morphology/swarming_motility.yaml
  label: swarming motility
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000589
  path: data/traits/physiology/aerotaxis.yaml
  label: aerotaxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000588
  path: data/traits/physiology/phototaxis.yaml
  label: phototaxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000176
  path: data/traits/physiology/magnetotaxis.yaml
  label: magnetotaxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: METPO:1000704
  path: data/traits/morphology/flagellated.yaml
  label: flagellated
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000591
  path: data/traits/physiology/ph_taxis.yaml
  label: pH taxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000580
  path: data/traits/physiology/thermotaxis.yaml
  label: thermotaxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000592
  path: data/traits/physiology/osmotaxis.yaml
  label: osmotaxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000590
  path: data/traits/physiology/energy_taxis.yaml
  label: energy taxis
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000068
  path: data/traits/morphology/polyphosphate_granule.yaml
  label: polyphosphate granule
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000070
  path: data/traits/morphology/gas_vesicle.yaml
  label: gas vesicle
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000528
  path: data/traits/physiology/cellular_buoyancy.yaml
  label: cellular buoyancy
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000673
  path: data/traits/morphology/cyanophycin_granule.yaml
  label: cyanophycin granule
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
- target_id: traitmech:000527
  path: data/traits/morphology/ferrosome.yaml
  label: ferrosome
  kind: maintained
  ownership_note: The maintained TraitRecord owns the causal graph; generated pages
    are derived products.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    completion.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: semantic-canary
  name: Bounded correction and both-end process-type canary
  status: passed
  required: true
  summary: Thirty-five identifiers changed in sixteen staged records. All other biological
    content is preserved apart from one appended event per target. Chosen Biolink
    identifiers resolve, protein coverage passes and remaining RO regulation edges
    in the reviewed cohort have process types at both ends.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: uv run python .temp/causal-20261210/check_regulation_followup.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed correction and regenerated products.
  target_ids:
  - METPO:1000702
  - traitmech:000086
  - traitmech:000062
  - traitmech:000589
  - traitmech:000588
  - traitmech:000176
  - METPO:1000704
  - traitmech:000591
  - traitmech:000580
  - traitmech:000592
  - traitmech:000590
  - traitmech:000068
  - traitmech:000070
  - traitmech:000528
  - traitmech:000673
  - traitmech:000527
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: prior-1
  kind: prior_review
  reference: reviews/structured/20261210T102813Z-motile-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:33Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: a2c596aef5833ec82f1ece2b4605be066063603ca03e627caa961689fe363d7a
- evidence_id: prior-2
  kind: prior_review
  reference: reviews/structured/20261210T110907Z-chemotaxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:33Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: e8c8e6a20a715bdba941b7c743ae98ae8355bc0e2599941a4e06ccfdef4e10a4
- evidence_id: prior-3
  kind: prior_review
  reference: reviews/structured/20261210T114320Z-swarming-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:33Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: b2ca69c2424cae897235980df3157a0a1c3f1586e6cf43efd1bac01b51be9501
- evidence_id: prior-4
  kind: prior_review
  reference: reviews/structured/20261210T120413Z-aerotaxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:33Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: 4864827ad7b540d015c6a0c16087acbe8d86f6fbadc98935ad3145f0fa8c2608
- evidence_id: prior-5
  kind: prior_review
  reference: reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: 6bc3c806e29b12db7b0fbef34e1f69f3d36d4938795614d0da077dbe99be094e
- evidence_id: prior-6
  kind: prior_review
  reference: reviews/structured/20261210T124709Z-magnetotaxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: f26aec79602a36da46d8cff237ddf20c192fb0c45b570691b9320e71f29d9d7e
- evidence_id: prior-7
  kind: prior_review
  reference: reviews/structured/20261210T131008Z-flagellated-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: 1e8964d2146d8fcab76c036c2cf5a3ae7465468516cb42f8321dc06110dc9d2f
- evidence_id: prior-8
  kind: prior_review
  reference: reviews/structured/20261210T133026Z-ph-taxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: b64f720f4c16d643af5b78722668d3df442aead076dc8d16a8e1edbfa9f17396
- evidence_id: prior-9
  kind: prior_review
  reference: reviews/structured/20261210T133026Z-thermotaxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: b3ef3815b58a8fb8d2f50d60f6a5d7f154d8ba36df889dbeae3215fac57529bc
- evidence_id: prior-10
  kind: prior_review
  reference: reviews/structured/20261210T135207Z-osmotaxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: 296e5615fabeb35e31b78c59abfa8bf2e7b35d132084176958a888b1e3d67b8f
- evidence_id: prior-11
  kind: prior_review
  reference: reviews/structured/20261210T143111Z-energy-taxis-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: 2cff73c934f160929dab27e7dc87a5ee7c7512ac9a0cbef32f29da41a5d3f35c
- evidence_id: prior-12
  kind: prior_review
  reference: reviews/structured/20261210T144911Z-polyphosphate-granule-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: 355c1bd5b84ed2bc044c9e0161df278664eac44d7bb37e26f7b63235c93e3372
- evidence_id: prior-13
  kind: prior_review
  reference: reviews/structured/20261210T150732Z-gas-vesicle-and-buoyancy-causal-graphs/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: a69ce31c5a29bd33a6f7994bc4c07d3fcccf697048f6911c1cda6409414f7675
- evidence_id: prior-14
  kind: prior_review
  reference: reviews/structured/20261210T152536Z-cyanophycin-granule-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: e1b533f088664876c7c43e4ca5034273ddad41c0d8718bcf16cd0a977503a9f2
- evidence_id: prior-15
  kind: prior_review
  reference: reviews/structured/20261210T160248Z-ferrosome-causal-graph/review.yaml
  locator: source.inputs, scope, assessments and limitations
  accessed_at: '2026-12-10T17:32:34Z'
  support: context_only
  summary: Immutable prior scientific review of the pre-correction content; not an
    independent re-review of the underlying experiments.
  snapshot_sha256: b18f7d3a1246cd9482f5bdaa73f267d3796f063651284111a733bb34ff7462d0
- evidence_id: ontology-1
  kind: authority
  reference: source:ols4:RO-0002211-property-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002211
  accessed_at: '2026-12-10T16:41:49Z'
  support: supports
  summary: Predicate semantics, not experimental biology. RO0002304 is inspected but
    not selected as a replacement.
  snapshot_sha256: f371d708dd4e461eb200213ecda20ec34c0e8522340e346702b19b0bcc521bac
- evidence_id: ontology-2
  kind: authority
  reference: source:ols4:RO-0002212-property-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002212
  accessed_at: '2026-12-10T16:41:49Z'
  support: supports
  summary: Predicate semantics, not experimental biology. RO0002304 is inspected but
    not selected as a replacement.
  snapshot_sha256: 69a69b7609f375bc1ed3da8f6c12ecab9243e503df20b9730555efd7bfed1a54
- evidence_id: ontology-3
  kind: authority
  reference: source:ols4:RO-0002213-property-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002213
  accessed_at: '2026-12-10T16:41:49Z'
  support: supports
  summary: Predicate semantics, not experimental biology. RO0002304 is inspected but
    not selected as a replacement.
  snapshot_sha256: 1d7dfad2f0ccd443b774cdb448d0179d6047cb14f839a3d98ebecb99416a070e
- evidence_id: ontology-4
  kind: authority
  reference: source:ols4:RO-0002304-property-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ro/properties/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FRO_0002304
  accessed_at: '2026-12-10T16:45:20Z'
  support: context_only
  summary: Predicate semantics, not experimental biology. RO0002304 is inspected but
    not selected as a replacement.
  snapshot_sha256: db439ce897bc2774684cbf48be72613c4850240c6c67ca6e90e9a6e0442b54c4
- evidence_id: ontology-5
  kind: authority
  reference: source:biolink:affects-documentation-html
  locator: https://biolink.github.io/biolink-model/affects/
  accessed_at: '2026-12-10T16:51:21Z'
  support: supports
  summary: Original definition, domain/range, notes and LinkML source compared with
    repository-pinned Biolink4.4.0.
  snapshot_sha256: 4d74310b0d2792b4cd50c1dda6175170bc163b8dd475e2fbfbcd1529760d15e2
- evidence_id: ontology-6
  kind: authority
  reference: source:biolink:affects_likelihood_of-documentation-html
  locator: https://biolink.github.io/biolink-model/affects_likelihood_of/
  accessed_at: '2026-12-10T16:51:21Z'
  support: supports
  summary: Original definition, domain/range, notes and LinkML source compared with
    repository-pinned Biolink4.4.0.
  snapshot_sha256: 58eee94a09db8b3106cc2950ab31f66dad390f70635c7150335f46b2d896e8da
- evidence_id: ontology-7
  kind: authority
  reference: source:biolink:regulates-documentation-html
  locator: https://biolink.github.io/biolink-model/regulates/
  accessed_at: '2026-12-10T16:51:21Z'
  support: supports
  summary: Original definition, domain/range, notes and LinkML source compared with
    repository-pinned Biolink4.4.0.
  snapshot_sha256: f70adb072d2de913fec1f3b064fb21c81965d0d8192538c7f906cda6d54f1e85
assessments:
- assessment_id: motile
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 1 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'motile_energy_dependent_locomotion: flagellar_c_ring --regulates--> flagellar_rotation;
    RO:0002211 to biolink:regulates. The switch complex is an evolved control mechanism
    for rotation direction; it is not a process.'
  target_ids:
  - METPO:1000702
  evidence_ids:
  - prior-1
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: chemotaxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 3 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'chemotaxis_gradient_response: attractant_increase --inhibits--> chey_phosphorylation;
    RO:0002212 to biolink:affects. The intervention lowers activity in the existing
    coupled phosphorylation system.

    chemotaxis_gradient_response: chey_phosphorylation_state --promotes--> clockwise_switching;
    RO:0002213 to biolink:affects_likelihood_of. CheY phosphorylation changes the
    propensity for a subsequent clockwise switching event.

    chemotaxis_gradient_response: chemical_gradient --modulates--> run_tumble_dynamics;
    RO:0002211 to biolink:affects. The gradient changes persistence and timing in
    ongoing run-and-tumble behavior.'
  target_ids:
  - traitmech:000086
  evidence_ids:
  - prior-2
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: swarming_motility
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 3 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'swarming_hyperflagellation_surfactant: rhamnolipid_preparation --modulates-->
    swarm_patterning; RO:0002211 to biolink:affects. The preparation changes the organization
    of the represented swarming process.

    swarming_hyperflagellation_surfactant: rhamnolipid_preparation --inhibits--> swarm_expansion;
    RO:0002212 to biolink:affects. Externally supplied preparations reduce the extent
    of ongoing colony expansion in the stated assays.

    swarming_hyperflagellation_surfactant: surface_formulation --modulates--> swarm_expansion;
    RO:0002211 to biolink:affects. The physical assay context changes the represented
    expansion behavior.'
  target_ids:
  - traitmech:000062
  evidence_ids:
  - prior-3
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: aerotaxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 4 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'aerotaxis_aer_redox_tsr_motor_response: aer_fad_state --modulates--> phosphotransfer;
    RO:0002211 to biolink:affects. The bound cofactor redox state changes activity
    of the existing coupled signaling preparation.

    aerotaxis_aer_redox_tsr_motor_response: phosphotransfer --promotes--> chey_phosphorylation_state;
    RO:0002213 to biolink:affects. Phosphotransfer changes the phosphorylation state
    of the CheY pool; no biological process is inferred for a state node.

    aerotaxis_aer_redox_tsr_motor_response: chey_phosphorylation_state --promotes-->
    clockwise_switching; RO:0002213 to biolink:affects_likelihood_of. Phosphorylated
    CheY changes the propensity for subsequent motor switching.

    aerotaxis_aer_redox_tsr_motor_response: oxygen_conditions --modulates--> run_tumble;
    RO:0002211 to biolink:affects. Temporal oxygen changes alter the balance of ongoing
    smooth runs and reorientations.'
  target_ids:
  - traitmech:000589
  evidence_ids:
  - prior-4
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: phototaxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 5 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'phototaxis_tax1_phosphotransfer_orientation: phosphotransfer --promotes-->
    pixg_phosphorylation; RO:0002213 to biolink:affects. The assay changes the phosphorylation
    state of the supplied PixG protein pool.

    phototaxis_tax1_phosphotransfer_orientation: phosphotransfer --promotes--> pixh_phosphorylation;
    RO:0002213 to biolink:affects. The assay changes the transient phosphorylation
    state of the supplied PixH protein pool.

    phototaxis_tax1_phosphotransfer_orientation: pixh --modulates--> pixg_phosphorylation;
    RO:0002211 to biolink:affects. PixH changes labeled PixG output; the broader relation
    does not choose among unresolved molecular mechanisms.

    phototaxis_tax1_phosphotransfer_orientation: pixh_abundance --modulates--> oriented_migration;
    RO:0002211 to biolink:affects. The dosage perturbation changes direction of an
    existing motile behavior.

    phototaxis_tax1_phosphotransfer_orientation: directional_light --modulates-->
    oriented_migration; RO:0002211 to biolink:affects. Directional illumination changes
    orientation of motile-cell migration.'
  target_ids:
  - traitmech:000588
  evidence_ids:
  - prior-5
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: magnetotaxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 1 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'magnetotaxis_magnetoskeleton_field_alignment: magnetic_field --modulates-->
    field_guided_swimming; RO:0002211 to biolink:affects. The applied field changes
    the direction distribution of existing swimming trajectories.'
  target_ids:
  - traitmech:000176
  evidence_ids:
  - prior-6
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: flagellated
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 1 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'flagellated_cap_assembly_and_filament_retention: external_mechanical_shear
    --modulates--> cell_attached_filament_retention; RO:0002211 to biolink:affects.
    Mechanical challenge changes persistence of previously assembled cell-attached
    filaments.'
  target_ids:
  - METPO:1000704
  evidence_ids:
  - prior-7
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: ph_taxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 2 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'ph_taxis_bacillus_receptor_contributions: ph_taxis_acid_gradient --modulates-->
    ph_taxis_acid_migration; RO:0002211 to biolink:affects. The lower-pH gradient
    supplies direction to existing cellular migration.

    ph_taxis_bacillus_receptor_contributions: ph_taxis_base_gradient --modulates-->
    ph_taxis_base_migration; RO:0002211 to biolink:affects. The higher-pH gradient
    supplies direction to existing cellular migration.'
  target_ids:
  - traitmech:000591
  evidence_ids:
  - prior-8
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: thermotaxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 3 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'thermotaxis_receptor_pathway_motor_response: thermotaxis_temperature_change
    --modulates--> thermotaxis_pathway_response; RO:0002211 to biolink:affects. Temperature
    perturbation changes output of the existing signaling pathway.

    thermotaxis_receptor_pathway_motor_response: thermotaxis_ligand_adaptation --modulates-->
    thermotaxis_pathway_response; RO:0002211 to biolink:affects. Prior ligand exposure
    changes magnitude and direction of the represented thermal pathway response.

    thermotaxis_receptor_pathway_motor_response: thermotaxis_thermal_gradient --modulates-->
    thermotaxis_migration_process; RO:0002211 to biolink:affects. The spatial thermal
    gradient changes the direction of active cellular migration.'
  target_ids:
  - traitmech:000580
  evidence_ids:
  - prior-9
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: osmotaxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 2 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'osmotaxis_ecoli_mild_upshift_pathway: osmotaxis_mild_upshift --modulates-->
    osmotaxis_pathway_response; RO:0002211 to biolink:affects. The uniform upshift
    changes output of the existing receptor-dependent behavioral pathway.

    osmotaxis_ecoli_mild_upshift_pathway: osmotaxis_spatial_gradient --modulates-->
    osmotaxis_migration; RO:0002211 to biolink:affects. The solute gradient changes
    spatial distribution during active migration.'
  target_ids:
  - traitmech:000592
  evidence_ids:
  - prior-10
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: energy_taxis
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 3 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'energy_taxis_sp7_transport_tlp1_modulation: energy_taxis_energy_conditions
    --modulates--> energy_taxis_electron_transport; RO:0002211 to biolink:affects.
    Donor, acceptor and redox conditions perturb the existing respiratory context.

    energy_taxis_sp7_transport_tlp1_modulation: energy_taxis_aeration --modulates-->
    energy_taxis_cdigmp; RO:0002211 to biolink:affects. Aeration changes abundance
    of the existing intracellular second-messenger pool.

    energy_taxis_sp7_transport_tlp1_modulation: energy_taxis_aeration --modulates-->
    energy_taxis_migration; RO:0002211 to biolink:affects. An oxygen diffusion gradient
    supplies direction to active cellular migration.'
  target_ids:
  - traitmech:000590
  evidence_ids:
  - prior-11
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: polyphosphate_granule
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 1 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'polyphosphate_granule_storage: polyphosphate_nitrogen_limitation --promotes-->
    polyphosphate_biogenesis; RO:0002213 to biolink:affects_likelihood_of. The nitrogen
    downshift changes occurrence of subsequent de novo granule biogenesis.'
  target_ids:
  - traitmech:000068
  evidence_ids:
  - prior-12
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: gas_vesicle
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 2 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'gas_vesicle_buoyancy: gvpc_protein --inhibits--> gas_vesicle_collapse;
    RO:0002212 to biolink:affects_likelihood_of. Bound GvpC shifts the pressure threshold
    for a subsequent collapse event; it does not reverse collapse.

    gas_vesicle_buoyancy: hydrostatic_pressure --promotes--> gas_vesicle_collapse;
    RO:0002213 to biolink:affects_likelihood_of. Applied pressure changes occurrence
    of collapse in the preparation-specific assay.'
  target_ids:
  - traitmech:000070
  evidence_ids:
  - prior-13
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: cellular_buoyancy
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 1 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'gas_vesicles_confer_cellular_buoyancy: buoyancy_low_aeration --promotes-->
    buoyancy_biogenesis; RO:0002213 to biolink:affects_likelihood_of. Reduced aeration
    changes the expression context associated with subsequent native vesicle formation;
    this retains the existing reporter-based limitation.'
  target_ids:
  - traitmech:000528
  evidence_ids:
  - prior-13
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: cyanophycin_granule
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 2 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'cyanophycin_synthesis_and_storage: cyanophycin_oligomer_primers --promotes-->
    cyanophycin_synthesis; RO:0002213 to biolink:affects. Primers change rate and
    lag of the represented enzyme reaction, without asserting an absolute requirement.

    cyanophycin_synthesis_and_storage: cyanophycin_nitrate_resupply --promotes-->
    cyanophycin_granule_biogenesis; RO:0002213 to biolink:affects_likelihood_of. Nitrate
    resupply changes occurrence of subsequent transient granule accumulation.'
  target_ids:
  - traitmech:000673
  evidence_ids:
  - prior-14
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
- assessment_id: ferrosome
  area: grounding
  topic: Predicate semantics in the selected graph edges
  outcome: supported
  summary: 1 predicate identifiers now match the represented endpoint semantics. Original
    nodes, directional labels, descriptions, evidence and scope remain unchanged.
    Broader identifiers do not independently encode every polarity qualifier.
  details: 'ferrosome_iron_storage: ferrosome_iron_resupply --promotes--> ferrosome_formation;
    RO:0002213 to biolink:affects_likelihood_of. The iron-resupply intervention precedes
    subsequent inclusion formation; the original conditional time-course scope is
    retained.'
  target_ids:
  - traitmech:000527
  evidence_ids:
  - prior-15
  - ontology-1
  - ontology-2
  - ontology-3
  - ontology-4
  - ontology-5
  - ontology-6
  - ontology-7
findings: []
actions: []
limitations:
- This is representation and provenance self-review, not a new independent primary-evidence
  assessment. The scientific-review flag is false; prior scientific observations remain
  historical and immutable.
- Biolink affects and affects_likelihood_of are broader than the positive or negative
  human-readable labels. Polarity and conditional direction remain in labels, descriptions
  and evidence; the predicate identifier alone is insufficient to reconstruct every
  qualifier.
- The phosphorylation-pool, conditional iron-resupply and transcriptional-reporter
  claims retain their existing limitations. No molecular mediator, native occupancy,
  universal threshold or necessity claim is added.
- The maintained mapping permits all endpoint types for these RO regulation terms.
  The additional both-end canary covers the reviewed cohort; other corpus records
  still need their own scientific and semantic review.
- 'Seven original ontology/documentation source objects have verified hashes and receipts:
  0 shared and 7 durable imports with publication pending. Three initial documentation
  imports failed without durable receipts; their preserved retries succeeded as imports.'
- Passing mechanical checks and this bounded correction do not establish completion
  of the user’s corpus-wide curation goal.
- The first repository history inherited the scaffolder default actor name. A second
  append-only history explicitly corrects attribution to codex; the original history
  remains unchanged.
links:
- research/process-regulation-causal-curation-2026-12-10.md
- research/process-regulation-causal-sources-2026-12-10.json
- research/process-regulation-causal-decisions-2026-12-10.json
- history/other/process-regulation-causal-grounding/2026-12-10T171849Z-claude-code-dcb171.yaml
- history/other/process-regulation-causal-grounding/2026-12-10T171913Z-codex-59f2e3.yaml
- reviews/structured/20261210T102813Z-motile-causal-graph/review.yaml
- reviews/structured/20261210T110907Z-chemotaxis-causal-graph/review.yaml
- reviews/structured/20261210T114320Z-swarming-causal-graph/review.yaml
- reviews/structured/20261210T120413Z-aerotaxis-causal-graph/review.yaml
- reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml
- reviews/structured/20261210T124709Z-magnetotaxis-causal-graph/review.yaml
- reviews/structured/20261210T131008Z-flagellated-causal-graph/review.yaml
- reviews/structured/20261210T133026Z-ph-taxis-causal-graph/review.yaml
- reviews/structured/20261210T133026Z-thermotaxis-causal-graph/review.yaml
- reviews/structured/20261210T135207Z-osmotaxis-causal-graph/review.yaml
- reviews/structured/20261210T143111Z-energy-taxis-causal-graph/review.yaml
- reviews/structured/20261210T144911Z-polyphosphate-granule-causal-graph/review.yaml
- reviews/structured/20261210T150732Z-gas-vesicle-and-buoyancy-causal-graphs/review.yaml
- reviews/structured/20261210T152536Z-cyanophycin-granule-causal-graph/review.yaml
- reviews/structured/20261210T160248Z-ferrosome-causal-graph/review.yaml
tags:
- microbiology
- causal-graphs
- predicate-grounding
- ontology-followup
```
