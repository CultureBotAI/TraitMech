# Polyphosphate-granule mechanism curation — 2026-12-10

The revised representative graph links PA14 kinase-supported polyphosphate
synthesis to intracellular granule formation during nitrogen limitation. It
separates the polymer pathway's contribution to cell-cycle exit from the
unresolved contribution of granule architecture. Nine nodes and eight edges
replace the generic review-based sketch. Trait identity, definition, hierarchy,
mapping status, original source excerpts and historical events are preserved.

## Primary observations and scope

[Racki et al. 2017](https://doi.org/10.1073/pnas.1615575114) supplies the direct
PA14 experiments. Original main Methods, Results, Discussion, Tables 1–2 and
all six main figures were inspected. The original supplementary material and
raw data were not independently inspected. The existing Falcon research report
was used for discovery and checked against the original paper.

The nitrogen experiment shifts cells from 22 to 1 mM ammonium chloride.
Cryotomography and unfixed-cell TEM show discrete bodies; polyP- and PHA-pathway
mutants distinguish two inclusion types. Reported elemental enrichment supports
the assignment with the genetic controls, but phosphorus alone is not unique
chemical identification. Original supplementary spectroscopy was not inspected.

Table 1 distinguishes alternative kinase-retaining deletion combinations:
Ppk1 alone supports granules and wild-type-like cell-cycle exit; Ppk2A alone
supports granules with a slight exit defect. Retained Ppk2B/Ppk2C do not replace
these contributions under the tested starvation conditions. This does not mean
that both Ppk1 and Ppk2A are individually necessary, or that all PPK2 proteins
synthesize polymer. Overexpression and catalytic-mutant results in Table 2
concern a separate exponential-phase experiment; the uninspected supplementary
construct controls limit further interpretation.

Granule volume rises while the population completes cell-cycle exit. These
volume estimates assume geometries and do not directly measure polymer mass,
ATP flux or energy release. Fewer, larger bodies and a dilution comparison
support consolidation without directly imaging fusion or proving a liquid
phase. Cryotomography and fluorescence reporters locate bodies within the
nucleoid region. A spacing model does not identify a positioning motor, and a
reporter displaced from the actual origin cannot resolve direct DNA binding.

Cell length, origin and SSB-fork reporters, together with culturable-unit counts,
support a post-initiation completion defect when polymer synthesis is lost.
Alternative kinase-retaining strains support a pathway contribution. The
comparison does not isolate granule architecture from polymer chemistry,
enzymatic flux or other pathway effects. CFU is not a direct division-rate or
general long-term-survival measurement. The RelA/SpoT mutant still forms polyP;
no universal upstream stringent-response chain is asserted. Double-mutant
interactions and SOS expression do not directly identify molecular targets or
measure chromosome breaks. Individual cells and biological replicates remain
distinct. Apparent typography and numerical inconsistencies in the source are
not converted into new quantitative claims.

## Correction of the previous protein attribution

The original main Methods and Results/Discussion of
[Kawakoshi et al. 2012](https://doi.org/10.1093/dnares/dss020) were inspected.
Its evidence consists of genome sequencing, annotation and pathway predictions,
interpreted alongside earlier physiological studies. It explicitly leaves the
individual synthetic/degradative functions of its predicted PPK homologues
unresolved. Therefore the former claim that this source experimentally
established NM-1 F5XF46 as a granule-producing enzyme is removed.

The current [F5XF46 entry](https://rest.uniprot.org/uniprotkb/F5XF46.json)
matches MLP_47700, NM-1/taxon 1032480, unreviewed entry 71/sequence 1. Its native
identity was valid; the experimental attribution was overstated. Microlunatus
canonical context is retained with that distinction. Broad storage, PPX,
metal-binding and stress-survival claims are not transferred into the PA14
mechanism. Fe3+ is also no longer grouped as a divalent cation in this graph.

## Native protein and family identity

[A0A0H2ZJ53](https://rest.uniprot.org/uniprotkb/A0A0H2ZJ53.json) identifies PA14
Ppk1/PA14_69230, unreviewed entry 50/sequence 1.
[A0A0H2ZKF2](https://rest.uniprot.org/uniprotkb/A0A0H2ZKF2.json) identifies
PA14_01730, called Ppk2A by the paper, unreviewed entry 40/sequence 1. Both
belong to taxon 208963 and proteome UP000000653. Current reference identity
does not independently sequence the experimental stocks or constructs.

[IPR003414](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR003414/) and
[IPR022486](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR022486/) were
verified as full protein families and matched to the native entries. The
second identifies the PA0141-like PPK2 clade, not all PPK2 proteins; its
description of reverse phosphotransfer in another native example is not
treated as a PA14-specific measurement. Protein family nodes remain distinct
from taxon-paired accessions and enzyme-activity classes.

## Validation and provenance

Fourteen new excerpts are checked against the original article-derived text
or native protein fields. Short excerpts are accompanied by the experimental
context and limitations needed to assess each edge. Initial isolated checks
identified missing snippets in new evidence; these were corrected without
changing the scientific interpretation. One pre-existing missing excerpt in
the retained Greening/Lithgow record-level review citation remains explicit.

The source manifest records the two original articles, six original main-figure
images and seven native API responses. All original hashes and actual library receipts were verified: two sources
are shared and thirteen have durable local imports with Drive publication pending.
Pending publication is not described as shared. An initial article-validation check expected a different
Methods heading; its failure was retained, and the unchanged original was
subsequently verified against its actual title, DOI and Methods section.
Original articles and images remain outside public Git. Full validation,
regeneration and native self-review follow guarded application. This work is
curator self-review, not independent review or human approval. No paid
research, author contact or access-control bypass was used.
