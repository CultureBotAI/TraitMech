# Swimming motility: proton-driven bacterial flagellar propulsion

Target: `traitmech:000702`, `data/traits/morphology/swimming_motility.yaml`.
This curation supplies one representative bacterial mechanism. It does not
redefine swimming as flagellar propulsion or close the broader lineage-specific
evidence gap. No paid research-provider job was launched.

## Primary evidence and experimental boundaries

- [Boehm et al. 2010](https://doi.org/10.1016/j.cell.2010.01.018):
  MG1655-derived strains provide direct video tracking in liquid TB and a
  separate TB plus 10% Ficoll condition. Figure 2 was inspected visually.
  MotA G93 and S96 variants have different effects under these two conditions;
  they are not equivalent motility rescues. Figure 4's tethered-cell experiment
  separately identifies the loss of active rotation in the MotA-deficient
  background. Its passive and static categories have explicit assay caveats.
  The Extended Experimental Procedures identify the parental strain, imaging
  near the coverslip, track filtering and temperature variation. Near-boundary
  liquid motion is valid swimming evidence; it is not unrestricted 3-D tracking.
- [Deme et al. 2020](https://doi.org/10.1038/s41564-020-0788-8):
  the stator-architecture results establish MotA/MotB subunit membership in
  complexes from three named organisms. These structural preparations are
  distinct from the E. coli genetic experiments; the latter use strain W as
  genomic template, not K-12. Their soft-agar assay is not substituted for
  direct liquid swimming. The graph does not assert a stator subunit count.
- [Gabel and Berg 2003](https://doi.org/10.1073/pnas.1533395100):
  KAF95's sheared sticky filaments were tethered to glass and a bead. Azide or
  CCCP treatment slowed motor rotation. Methods, Results and Figure 2 were
  inspected. The slow motor serves as a proxy for proton motive force, so
  this is not direct simultaneous measurement of membrane voltage and proton
  flux. The graph encodes energetic dependence, not a universal linear
  speed-PMF law or an isolated-stator flux assay.
- [Darnton et al. 2007](https://doi.org/10.1128/JB.01501-06):
  Cy3-labeled AW405 cells were imaged at 500 frames/s in motility buffer with
  or without methylcellulose. Methods, the initial Results, Tables 1-2 and
  Figures 1-3 distinguish measured translation and bundle rotation from torque
  values estimated with hydrodynamic models. Figure 1 was inspected visually.
  This source connects rotating helical filaments to active liquid propulsion;
  it does not establish MG1655-specific quantitative parameters.

The experiments support compatible parts of a representative mechanism in
different systems. They are not presented as a single strain-matched experiment.
Chemotaxis, a speed threshold and a particular regulatory circuit are not
requirements for the trait.

## Identity and graph scope

The live reviewed UniProt entry P09348 is native K-12 MotA, taxon 83333,
proteome UP000000625, entry version 182, sequence version 1. Its primary
reference explicitly identifies the Boehm MG1655 experiment. The canonical
example uses the more specific MG1655 taxon 511145; the live taxonomy record
confirms its K-12 parent. Neither identifier was changed merely to force an
exact taxon match in a coverage report. P09348 is not a mutant allele sequence
or an accession for the complete stator complex.

InterPro IPR022522 is the proteobacterial MotA family. GO:0120101 identifies
the stator complex class, and GO:0071977 identifies bacterial flagellum-dependent
swimming. The retrieved GO stator definition retains A4B2 stoichiometry, which
differs from the inspected 2020 structures; that numerical claim is not adopted.
The graph's complex class also encompasses other ion specificities, while this
particular mechanism is explicitly proton driven. Proton motive force is a
STATE node; the protein subunit and complex remain separate.

Native grounding preflight found an existing reviewed mapping for the PMF STATE
node. The graph reuses its proposed METPO:1007500 identity from
`mappings/node_grounding.tsv` and `proposals/metpo_traitmech_v3/`.
This is inherited proposal provenance, not a newly minted or newly accepted
upstream identifier. A second guarded event and append-only history record
document the correction before final validation.

The scope-and-assays discussion remains unchanged. The examples-and-mechanisms
discussion records the new bacterial branch while remaining open for other
lineages and unresolved haloarchaeal taxon anchors. Sodium-driven motors,
archaella and microbial eukaryotic propulsion need their own evidence.

## Regulatory leads deliberately outside this graph

[Paul et al. 2010](https://doi.org/10.1016/j.molcel.2010.03.001) provides
YcgR interaction evidence involving FliG/FliM; its MotA experiment uses a
cytoplasmic fragment and a different assay from Boehm's full-length interaction
work. These experimental distinctions do not justify an exclusive YcgR target
claim. The present graph does not model the regulatory brake or infer that
YcgR is required for swimming.

## Acquisition and provenance

CBORG Valency supplied primary-paper leads. CBORG Tavily, web search, Europe
PMC, PMC, UniProt, InterPro and QuickGO supplied selected sources and identity
checks. The literature catalog/get path was attempted; failures were not
treated as proof that a source was unavailable elsewhere. Subsequent CLI
diagnosis found that the initial catalog command used an unsupported `--json`
flag. The corrected `list --id` form returns JSON without that flag; its successful
use on a registered motility source does not retroactively establish that the
initial lookups succeeded. The original PMC
HTML for the motor and propulsion studies was retrieved directly. The Boehm
publisher text and Paul manuscript text are explicitly provider-extracted
Markdown wrapped in JSON, not original HTML/XML. Some leading inline text is
missing in the publisher extraction; exact retained quotations, reference
links, experimental context and the relevant source figure were checked.

The older Blair/Berg MotA full-text ladder reported no accessible copy and an
unset Elsevier key. That lead was not used to infer uninspected assay details.
No author request was sent. Selected originals, derived extraction and inspected
figures remain in durable private staging and the literature library. The source
manifest records hashes and the distinction between durable local import and
pending Drive publication. Restricted full text is not included in Git.

Final scientific review must record the exact curated revision and actual
validation outcomes; this acquisition note alone does not confer completion.
