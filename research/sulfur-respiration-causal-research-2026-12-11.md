# Primary mechanisms for bacterial sulfur respiration

This curation adds experimentally scoped graphs to `traitmech:000124`
(respiration of sulfur compounds), `traitmech:000125` (sulfur respiration),
and `traitmech:000126` (thiosulfate respiration). Their definitions, hierarchy
and `PROPOSED` status are preserved. This is an author self-review, with no
independent or human scientific sign-off. Exact-commit QC and a native
structured review follow the source change.

The shared branch uses *Shewanella oneidensis* MR-1 deletion and chromosomal
rescue experiments from [Burns and DiChristina 2009](https://doi.org/10.1128/AEM.00888-09).
Thiosulfate depletion and cell counts support native respiratory physiology;
elemental-sulfur plates provide growth and clearing phenotypes. Downstream
transcripts remain detectable in the deletion mutant. These results support
a locus contribution, while purified catalysis, the soluble sulfur intermediate,
direct attack on insoluble sulfur and a complete sulfide balance remain open.
The tetrathionate experiments also show that subsequent thiosulfate use depends
on the electron donor. Microscopy subsampling is distinguished from the two
independent incubations.

The thiosulfate record has a separate *Salmonella* PhsABC branch from
[Stoffels et al. 2012](https://doi.org/10.1128/JB.06014-11). Quinone mutants and
inhibitor controls support principal menaquinol use and PMF-dependent forward
electron transfer, with residual activity retained. Sulfide is measured in an
Asr-deficient strain; recombinant *E. coli* is a distinct assay context. The
graph does not infer an ATP yield, exact proton stoichiometry, forward sulfite
mass balance or automatic transfer of this mechanism to MR-1. The shared
substrate node does not imply coexistence of the two systems.

The historical MR-1 `psrA` name requires special care. A current UniProt
gene-name search returns an unrelated TetR-type regulator, Q8EE94/SO_2493.
The sulfur-reductase reference is Q8EA47/SO_4062, currently named `phsA`.
All six published RT-PCR primers match the expected loci and orientations
uniquely in native genome AE014299.2. The complete SO_4062 translation matches
AAN57036.1 and Q8EA47. This establishes a qualified reference identity, not the
sequence of every experimental stock. Q8EA47 remains explicitly unreviewed;
reviewed LT2 PhsA P37600 illustrates one component of the separate complex.

NCBIfam NF012032 identifies the large-subunit family and does not identify the
whole PhsABC assembly. The thiosulfate dianion is CHEBI:16094. A sulfur atom
and cyclooctasulfur are not substituted for an unspecified bulk elemental-sulfur
reagent. PMF uses the existing repository proposal METPO:1007500; upstream
acceptance is not certified by this curation.

The Stoffels main article and four native figures were inspected. Burns main
text, tables and captions were inspected through retained web extracts; native
figure downloads failed, and supplements and raw data were not assessed.
A challenge page returned by an acquisition command was rejected as evidence.
Heinzinger and Dietrich papers remain partially assessed leads and do not
support new graph assertions. Native source files stay outside Git. The source
manifest records exact hashes and library receipts; a pending receipt means
local durability without verified Drive publication.

The existing discussions now distinguish these supported branches from the
remaining questions about products, energy conservation, extracellular sulfur
cycling and other taxa or sulfur substrates. Protected records remain untouched.
