# PA14 swarming: distinguish production, wetting and pattern control

Target: `traitmech:000062`, `data/traits/morphology/swarming_motility.yaml`.
The revised graph is a representative PA14 mechanism. It replaces an
unqualified hyperflagellation/surfactant sketch with conditional contributions
from precursor synthesis, surface activity, flagellin and extracellular
responses. The definition, mapping status, record-level citations and prior
Proteus example are preserved. The prior Falcon report supplied discovery
leads; no paid research call was made.

[Zhu and Rock 2008](https://doi.org/10.1128/JB.00080-08) supplies biochemical
support for the RhlA branch. Relevant Methods, strain/plasmid table, Results,
Discussion and original Figure 4 were inspected. PA14 rhlA was cloned into
E. coli; purified N-terminal His-tagged RhlA produced HAA in a coupled assay
that generated hydroxyacyl-ACP substrates. Component controls distinguish
enzyme and substrate requirements. C10-ACP had greater activity than the
tested C8/C12 substrates; the tested CoA analogue did not produce detectable
HAA. Product identity combines chromatography, hydrolysis, MS and GC evidence.
This supports precursor chemistry, not directly measured flux or secretion
in a swarming colony. Ancillary in vivo routes are not globally excluded.
The introductory rhlA/rhlB wording contains an apparent typo and is not used
as evidence. RhlG is not inserted into the graph: the tested deletion series
retained rhamnolipid production.

[Caiazza et al. 2005](https://doi.org/10.1128/JB.187.21.7351-7361.2005)
supplies the PA14 colony and response evidence. Relevant Methods, strain
table, Results, Discussion and original Figures 4-5 were inspected. Controlled
M8 agar preparation matters. The rhlB/rhlC mutants expand with altered
patterns, whereas rhlA lacks both the tested surface activity and expansion.
Anthrone TLC cannot detect sugarless HAAs; drop collapse measures surface
activity, and chemical interpretation uses pathway genetics and separate
biochemistry. Rhamnolipid-containing spent media and extracted mixtures can
inhibit WT expansion. Their concentrations and composition are explicit;
they are not pure, universal inhibitory ligands. SadB loss changes avoidance
and inhibition, and complementation restores the tested phenotype. Retained
surfactant production was reported with supporting data not shown. These
experiments support a response-associated role, not direct SadB binding or a
resolved receptor pathway. Proposed spatial rhamnolipid gradients were not
directly quantified. Patterning changes where a moving colony spreads, and
is distinct from a requirement for movement itself.

[Morin and Deziel 2021](https://doi.org/10.3390/biom11101468) bounds the
surface-condition claims. Relevant Methods, strain table, Results/Discussion,
Conclusions and original Figures 2-3 were inspected. PA14 variants were tested
on M9DCAA with 0.5% agar, 0.5% carrageenan or 0.1% gellan gum under stated
drying, inoculum and incubation conditions. A surfactant-deficient rhlA mutant
spreads on alternative gels despite its agar defect; fliC deletion prevents
movement on all three tested formulations. These are not mechanically matched
substrates. The authors leave classification of the alternative spreading
phenotype uncertain, so it is not automatically called canonical swarming.
Drop spreading is not a quantitative surface-tension measurement. Quorum
regulation, hyperflagellation and other bacterial lineages require separately
curated primary mechanisms rather than being assumed universal.

The graph leaves RhlB/RhlC chemistry, export, complete mixture composition
and molecular sensing outside its represented mechanism. The chemical
preparation node is deliberately a mixture; the HAA node is a precursor
class. Neither receives an exact chemical identifier that would imply one
purified stereochemical species. Separate contributing edges do not imply
that isolated flagellin or wetting alone is sufficient for swarming.

Live UniProt identifies native UCBPP-PA14 RhlA A0A0H2ZE72 (entry 37, sequence 1)
and FliC A0A0H2Z7X1 (entry 45, sequence 1), taxon 208963 and proteome
UP000000653. Both entries are unreviewed. The RhlA submission name uses the older chain-A
terminology; its catalytic role comes from the primary assay, not that label.
These are not the His-tagged enzyme
or deletion alleles. Native identity is separated from primary functional
evidence. Live InterPro IPR000073 and IPR001029 describe domains, not exact
whole-protein identities. The protein nodes retain explicit reviewed
label-only scope. A PA14 canonical example supports the native examples;
the older Proteus example is unchanged context.

Catalog checks and literature get preceded public PMC fallback. Valency,
CBORG Tavily and web lookup established discovery and identity. All selected
originals are registered through the literature CLI, with hashes, rights and
actual publication statuses in the manifest. Pending publication is not
described as shared. A missing MIME argument and an unsupported structured
page-size parameter caused initial registration failures; corrected requests
preserve those attempts and record the original size in the request summary.
Original source payloads stay private. HTML-derived text is a reading aid.

The private mutator defaults to dry run and uses the guarded writer and a
curation event on application. Sixteen graph/protein excerpts match the
acquired sources after correcting three initially nonverbatim phrases.
Isolated schema, graph structure, predicate and protein/taxon checks pass.
The unchanged record-level Harshey citation at evidence[1] still lacks an
excerpt; its exact existing baseline finding remains explicit. No new graph
or protein excerpt finding is accepted. Maintained regeneration, repository
history and full QC belong to the final review after application. Raw
experimental datasets were not reanalyzed. Curator self-review does not
constitute independent review or human sign-off.
