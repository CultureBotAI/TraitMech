# Carboxysome assembly and conditional carbon assimilation — 2026-12-10

The revised graph has eleven nodes and twelve edges. It connects CcmN-mediated
cargo–shell coupling, organelle assembly and conditional carbon assimilation in
the represented beta-carboxysome system. The definition, hierarchy, mapping
status and historical record-level evidence are retained. Distinct native,
heterologous and computational systems remain explicit.

## Assembly evidence

[Kinney et al. 2012](https://doi.org/10.1074/jbc.M112.355305) examines native
*Synechococcus elongatus* PCC7942 from the Pasteur collection. CcmN deletion or
removal of its terminal eighteen residues replaces normal carboxysomes with
irregular aggregates. Full-length YFP complementation restores morphology;
the main Results also reports ambient-carbon-dioxide growth rescue. The growth
supplement itself was not independently inspected. The fusion promoter differs
from the native ccmN promoter.

Coexpression and affinity isolation distinguish CcmN association with CcmM
from its terminal-peptide-dependent association with CcmK2. This supports a
coupling interpretation without determining atomic contacts, binding constants
or a unique assembly order. CcmM and Rubisco subunits copurify; the expected
carbonic-anhydrase band was not observed in that experiment. No direct CcmN
activation of carbonic anhydrase is asserted. Poor expression of the isolated
terminal-peptide fusion does not establish peptide sufficiency.

## Shell function and assay limits

[Faulkner et al. 2020](https://doi.org/10.1038/s41598-020-74536-5) combines
simulations of selected CcmK2 structures with a native PCC7942 S39A perturbation.
The principal pore model is a terminally truncated PCC6803 structure; it is
distinct from the native mutant system. Simulations support an anion-transport
interpretation within a constrained pore region. They do not measure absolute
whole-shell permeability or exclude alternate interface routes. RuBP docking
is distinct from a complete transit calculation.

Native S39A growth is impaired under the represented air/bicarbonate conditions
and rescued by elevated carbon dioxide. The study does not isolate transport
from assembly, retention, enzyme abundance or other cellular effects. The
radiometric assay permeabilizes cells before adding RuBP; its apparent kinetic
constants are not direct binding affinities or native uptake measurements.
The graph therefore represents metabolite exchange as a bounded mechanistic
interpretation contributing to carbon fixation.

[Huang et al. 2022](https://doi.org/10.1021/acs.biomac.2c00781) studies
heterologous alpha-carboxysome shells with a pH reporter, with or without
carbonic anhydrase. These shells lack Rubisco and cognate uptake machinery.
Reported bicarbonate and carbon-dioxide concentrations are inferred from pH
and equilibrium assumptions, rather than independently measured chemical
concentrations. The original Figure 4 time axis and main Methods use
inconsistent time ranges/units; no numerical permeability rate is adopted.
These observations do not establish a universal native pH gradient.

[Sarkar et al. 2024](https://doi.org/10.1073/pnas.2402277121) simulates a
minimal synthetic beta-shell, including gas passage at subunit interfaces.
The model lacks native cargo and some shell components and uses elevated
metabolite concentrations to accelerate sampling. A separate Brownian model
uses algal Rubisco and active-site proximity as a reaction proxy. Neither
model measures catalytic turnover or native permeability. Consequently the
record does not assert universal exclusion of carbon dioxide or oxygen,
nor a measured fixation-to-escape ratio.

## Native references and semantic scope

Current reviewed [P46204](https://rest.uniprot.org/uniprotkb/P46204.json)
(entry 100/sequence 1), [Q03513](https://rest.uniprot.org/uniprotkb/Q03513.json)
(131/1) and [Q03511](https://rest.uniprot.org/uniprotkb/Q03511.json) (112/1)
identify PCC7942 CcmN, CcmM and CcmK2 respectively. All identify taxon 1140
and reference proteome UP000889800. Kinney explicitly names these accessions;
current reference entries do not independently sequence the experimental
stocks or identify fluorescent/affinity-tagged constructs as native proteins.

[IPR046380](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR046380/) is the
full CcmK family, broader than CcmK2 and narrower than all microcompartment
shell proteins. [IPR017156](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR017156/)
identifies the full CcmM family. The LpxA-like homologous superfamily
IPR011004 identifies a broader fold, so CcmN retains a justified reviewed
label-only whole-protein identity. Database functional descriptions do not
substitute for primary mechanistic evidence.

## Provenance and validation

The main Methods, Results and Discussion of all four articles were inspected,
including Sarkar Table 1. Nine original figures were visually inspected:
Kinney 1/4/5/6, Faulkner 8, Huang 4/5 and Sarkar 3/6. Other supplements,
coordinates, trajectories, raw measurements and experimental stocks were not
independently analyzed. The older Falcon report supplied leads only.

Nineteen selected originals have matching acquisition, library-object and
receipt hashes: four article originals, nine figure images, three UniProt
responses and three InterPro responses. One article is shared through Drive;
eighteen objects are durable local imports with publication pending. Original
rights are retained, including the noncommercial/no-derivatives license on
Sarkar. The tracked manifest records metadata and hashes rather than copying
article or figure originals into the repository.

An additional Cameron 2013 lead could not be acquired: catalog/get attempts
failed, and a public publisher PDF resolved through the maintained access tool
returned HTTP 403. It supplies no new graph claim. Empty local lookups do not
prove global absence, and no access control was bypassed.

Twenty new graph/protein/record excerpts are exact-verified. The first canary
flagged one short excerpt, corrected from the same original text. Final
isolated graph, predicate, protein and unapplied-grounding checks pass. An
unchanged old record-level review citation still lacks an excerpt. Guarded
application, append-only history, maintained regeneration, full QC and native
self-review remain required before completion. No paid research or author
contact was used. This is curator self-review, not independent review or
human sign-off.
