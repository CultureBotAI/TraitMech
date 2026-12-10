# Thermotaxis causal-graph curation — 2026-12-10

The representative E. coli graph connects contributions from Tar and Tsr,
temperature changes and prior ligand adaptation to pathway output, motor
switching and temperature-guided migration. Nine nodes and eight edges replace
the earlier abstract-led Tar-only sketch. The motor-to-migration connection is
explicitly a mechanism inference across complementary experiments, not a
same-cell mediation test. Definition, hierarchy, proposed mapping status, prior
record evidence and the existing AW405-qualified canonical example are retained.

## Primary experimental basis

[Paulick et al. 2017](https://doi.org/10.7554/eLife.26607) was read in original
Europe PMC JATS: main Results, Discussion, experimental Methods, strain/plasmid
tables and model. Original Figures 1–3 and supplements 1-1, 1-2 and 3-1 were
visually inspected. Those six images match official PMC inventory MD5 values.
Raw data and source code were not independently reanalyzed. Original article
identity and CC BY 4.0 license were verified.

The CheY-YFP/CheZ-CFP FRET interaction is a proxy for pathway kinase activity.
VS223, called wild type in the paper, is an engineered cheY-cheZ/flgM deletion
reporter. Receptorless VS181 carrying plasmid Tar or Tsr, AW405 GFP behavioral
cells and MG1655 growth cultures are separate experimental backgrounds. Direct
temperature effects on fluorescent proteins change the baseline; a cheA deletion
control distinguishes this from the transient signaling response. The graph does
not encode the ratio baseline as signaling or every phosphotransfer reaction as
directly measured.

Temperature-step responses use 3-degree changes over 21–42 degrees C, with
adaptation under buffer flow and normalization to saturating ligand responses.
Buffer-adapted cells remain warm-seeking, though the response weakens. Combined
MeAsp and serine at approximately matched receptor stimulation can suppress or
invert the response. Asymmetric stimulation produces temperature crossover in
mixed-receptor cells, and serine permits intermediate accumulation in the
microfluidic assay. Sole-receptor strains can invert with ligand concentration
without the same temperature crossover at fixed ligand concentration. These are
conditional responses, not universal receptor directionality or an optimal
temperature assigned to the species.

Methylation mobility profiles show condition-associated shifts. They do not
independently establish each methylation-site rate, direct thermal ligand
binding, or exclusive mediation of ligand exposure through methylation. The
saturation/imperfect-adaptation model uses simplifying receptor assumptions;
its mechanism is not encoded as demonstrated molecular kinetics. Growth-phase
perturbation does not isolate receptor ratio from every other cellular change.

Microfluidic behavior is measured at a downstream observation plane with
empirical motile-track filtering and brief individual exposure; the collection
window is not each cell's exposure duration. The reported TMC formula has a sign
inconsistency relative to the coordinate description and legend. Qualitative
distributions are used without recalculating or copying that coefficient. A
supplementary gradient caption and growth-delay descriptions also differ across
source sections. Growth optimization remains interpretation rather than a causal
edge in the graph. No universal quantitative threshold is inferred.

[Paster and Ryu 2008](https://doi.org/10.1073/pnas.0709903105) was read in original
PMC HTML: all main Results, Discussion and Methods, with original Figures 2–4
visually inspected. It was initially saved with an XML extension; bytes were
preserved and copied to HTML after title/DOI validation. PMC cloud metadata
returned 404; selected figures were obtained from the original HTML links.
Copyright remains with the original source; no open license was invented.

The output is tethered-cell motor CCW bias under infrared thermal impulses,
not spatial migration. Repeated cycles within a cell are not independent
biological replicates. A CheY** bypass strain near half CCW bias lacks the pulse
response, supporting upstream signaling within this assay; it does not exclude
all direct temperature effects on motors. Combined ligand exposure and high
ambient temperature can invert responses, including paired measurements within
individual cells. Native strain names KF84/HCB902 do not establish full genotypes
or exact reference-protein alleles.

The paper's response classification excludes ambiguous or nonresponding cells;
the main Methods do not provide a quantitative cutoff despite the Results
cross-reference. Swimming ramps and pulse-amplitude effects described as data
not shown are not treated as inspected data. A reported time-constant unit is
inconsistent and is not propagated. Orthokinesis and spatial accumulation are
theoretical discussion rather than a direct migration assay here. Paulick's
residual-chemical explanation of earlier results remains a hypothesis, not a
proven correction of Paster's observations.

The graph's pathway-to-motor edge uses Paster's bypass experiment. Its
motor-to-migration edge cites both Paster's motor observation and Paulick's
separate gradient behavior. This makes the mechanistic inference and assay
boundary explicit rather than presenting tethering as proof of spatial movement.
Earlier abstract-based deamidation and modification-site edges are outside this
reassessment, not declared false. Original-study inspection is needed before
restoring a detailed molecular adaptation chain.

## Protein identity and semantic grounding

Reviewed K-12 reference proteins Tar P07017 (553 residues, entry209/sequence2)
and Tsr P02942 (551 residues, entry210/sequence2) have taxon83333 and
proteomeUP000000625. Their original UniProt responses were inspected; Tsr was
reused from earlier registered evidence after hash verification. Exact identity
to each RP437 derivative, AW405 cell, plasmid receptor or modification-site
construct is not asserted. The canonical example still describes AW405 behavior,
not the engineered FRET strain. Exact-taxonomy audit matches do not establish
experimental allele equality.

Both named receptor nodes remain reviewed label-only. The inspected whole-family
IPR004090 includes Tar, Tsr, Trg, Tap and related receptors, while shared HAMP,
signaling and ligand-binding domains are not whole named proteins. No claim is
made that every possible narrower identifier is absent. Existing GO:0043052
grounding is retained on the thermotaxis process, distinct from the trait.

## Validation and provenance

Eleven graph/protein excerpts match normalized preserved primary text. The
private canary passes graph, predicate, snippet and protein/taxon checks. Final
guarded application, maintained regeneration, full repository QC and native
source-specific review remain required. Source registration is recorded in the
fifteen-object manifest with verified hashes and actual receipts; all selected
objects currently have durable local imports with Drive publication pending.
Pending objects are not called shared. This is curator self-review, not
independent review, human approval or completion of the wider corpus.
