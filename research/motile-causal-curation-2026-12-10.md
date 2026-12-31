# Motile: representative bacterial propulsion and motor control

Target: `METPO:1000702`, `data/traits/morphology/motile.yaml`.
The reviewed scope is the causal graph, its affected examples and an explicit
mechanism-scope discussion. The existing broad definition, ontology mapping
status and older species examples are not newly re-curated by this observation.
No paid research-provider job was launched.

## Graph changes and evidence

The former sketch combined ion gradients, an incompletely specified torque
chain, chemotaxis, twitching and gliding. Its switch-complex edge pointed toward
upstream chemotaxis signaling even though the description concerned motor
response. The revision separates propulsion from direction control and places
the switch's regulatory output on flagellar rotation. Chemotactic performance
is not treated as a prerequisite for motility.

The proton-driven swimming branch reuses the independently inspected sources
and identities documented in
`research/swimming-causal-curation-2026-12-10.md`: MG1655 MotA perturbations and
liquid tracking, KAF95 de-energization, AW405 filament imaging, and distinct
cross-species stator structures. PMF is a STATE with the repository's existing
proposal-backed METPO mapping. Native P09348, the MotA family and the stator
complex retain separate identities. No stator count or universal speed law is
encoded. The more detailed generic metabolic-energy, proton-channel/torque,
FliG electrostatic and CheA phosphorylation chains are not retained without
their own experimental scope and evidence review.

[Sarkar et al. 2010](https://doi.org/10.1073/pnas.1000935107) supplies the
switch-regulation branch. The Results, Methods, Table 1 and Figure 3 were
inspected. Binding experiments use a FliM1-34–CheY fusion and GST–FliN in
RP3098 lacking chromosomal flagellar-gene expression. Acetyl phosphate and
D57A controls address phosphorylation dependence; FliM residues distinguish
CheY capture from subsequent FliN interaction. Behavioral assays use DFB228
complemented with FliM variants. E10W and Q8W retain smooth liquid swimming
while showing exclusively CCW tethered rotation. Their soft-agar defect is
not proof that they cannot propel themselves. The native K-12 CheY accession
P0AE67 was refreshed to entry version 162, sequence version 2. It is not a
fusion or mutant sequence. The earlier canonical note claiming a strain-matched
CheY exemplar was replaced by the independently documented MG1655 propulsion
example, rather than forcing the experimental strains onto that taxon.

[Bertrand et al. 2010](https://doi.org/10.1128/JB.01390-09) supplies direct
genetic evidence for PilB-dependent extension. Methods identify PAO1 ATCC
15692. Results and Figure 2's caption distinguish in-frame deletion,
endogenous-locus complementation, sheared-surface pilin immunoblots, phage
sensitivity and subsurface twitching. The small zones in extension-defective
mutants represent colony growth. This evidence is not described as purified
ATP-hydrolysis kinetics or direct imaging of every extension event.
Live InterPro metadata independently verifies IPR013374 as the type IV-A
PilB family. A second guarded curation event replaces the inherited label-only
decision with that family identity. The related GspE superfamily and an
organism-specific accession are not used as substitutes.

[Talà et al. 2019](https://doi.org/10.1038/s41564-019-0378-9) supplies
direct imaging of pilus attachment, retraction and cell displacement. Results,
Methods and Figure 3 were inspected. Methods refer to Bertrand's strain
series; most dynamics were measured in flagellum-deficient derivatives, with
wild-type comparisons. PilT-deficient cells do not retract within the recorded
timescale. PilU-deficient cells can retract and displace along glass in liquid,
but behave differently between glass and agarose. The graph therefore does
not assert that PilU is universally dispensable. The authors' free-solution
condition still involves pili attached to a surface; it is not free swimming.
Contact-associated retraction is represented, but a molecular contact sensor,
catch-bond conformational mechanism or specific PilT–PilU interaction is not
inferred from the timing measurements.

[Nakane et al. 2013](https://doi.org/10.1073/pnas.1219753110) supplies the
F. johnsoniae UW101/ATCC 17061 gliding branch. Methods, Results, Figure 2 and
the relevant remaining figure captions were inspected. SprB immunolabeling
tracks adhesin motion; deletion and antiserum experiments support its
contribution to surface movement. SprB also moves in nontranslocating cells,
so its motion is not sufficient without mechanical substrate coupling. The
helical track and force-balance descriptions remain models consistent with
observations. CCCP arrest/washout and arsenate controls support energetic
dependence at the whole-cell level, not an isolated motor assay. This paper
does not resolve the individual motor components; the revised graph makes
no assertion that the paper did so. The PMF-to-process relation uses `enables`
under the maintained predicate contract; `powers` is reserved for machinery.

The contextual [O'Hara et al. 2024](https://doi.org/10.1128/msphere.00390-24)
surface-hydrophilicity study does not by itself establish the individual motor
steps. [Thunes et al. 2024](https://doi.org/10.1128/jb.00068-24) studies
F. columnare MS-FC-4 and its mutants, not UW101. Its SprB deletions severely
but incompletely impair gliding. Neither paper's introductory summary is
substituted for the selected original mechanistic experiments.

## Remaining scope and verification

The revised graph is a cross-experiment synthesis, not a reconstruction of all
steps in one organism. An open discussion preserves the need for sodium-driven
motors, archaella, other gliding systems, microbial eukaryotic propulsion and
finer enzymatic or structural steps. The existing mapping status is preserved;
agent curation does not confer new human review.

The isolated dry-run passed closed-schema validation, graph, predicate-domain,
snippet and protein-coverage checks after correcting the PMF-to-process
predicate. Twenty graph/protein evidence items were matched to acquired text
after whitespace/markup normalization. Figures were inspected as described
above; raw movies and measurements were not independently reanalyzed. Final
repository validation and the saved scientific review must record their actual
outcomes and the exact committed source revision.

The selected live UniProt audit exposed two stale annotation versions in other
uses of the same accessions: CheY in `physiology/chemotaxis.yaml` (161 to 162)
and PilT in `morphology/twitching_motility.yaml` (148 to 149). A narrow guarded
refresh changes only annotation version, retrieval date and curation history;
primary accession, source taxon, sequence version and proteome were verified
unchanged. Each record receives append-only history. These metadata repairs do
not constitute scientific completion of either record's causal graph. The
failed audit attempt is retained and the check is rerun after the repairs.

Live QuickGO confirms GO:0043107 is type IV pilus-dependent motility, consistent
with this representative twitching process. During adjacent-record triage,
`type_iv_pilus.yaml` was found to use GO:0071972 for pilus dynamics, although
the live term denotes peptidoglycan L,D-transpeptidase activity. Also,
`twitching_motility.yaml` labels its GO:0043107 node as pilus assembly.
These are separate grounding follow-ups; they are not silently corrected or
declared resolved by the motile-parent review.

## Source acquisition

CBORG Valency supplied primary-paper leads; CBORG Tavily and web search
identified sources that were checked against PMC originals. Sources and figure
images are preserved privately and registered through the literature CLI.
The manifest records hashes and per-source publication status. One successful
upload does not establish that all pending sources have reached Drive.

CLI diagnosis corrected two earlier acquisition mistakes: `list --id` already
returns JSON and does not accept `--json`; `get` needs access to managed transfer
state outside this worktree even for a local-cache hit. A hash-selected Sarkar
source retrieval succeeded with that access. Earlier generic failures are not
evidence that the shared catalog lacked a source, nor are they all established
transport failures. For Bertrand, the corrected catalog was empty and the
authorized `get` still failed; the verified PMC original was then acquired and
registered. Originals and derived readable text remain distinct, and restricted
full text is not committed to Git.
