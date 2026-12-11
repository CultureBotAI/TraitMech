# Methanol oxidation: a bounded AM1 XoxF/XoxG mechanism

This curation represents the lanthanum-supported XoxF route characterized in
Methylorubrum extorquens AM1. It distinguishes the enzyme from its activity,
substrate, product, electron acceptor and cofactors. It does not reconstruct
the complete respiratory chain, carbon assimilation or every methanol-oxidizing
lineage. No paid research call was used.

## Primary evidence and its limits

[Good et al. 2019](https://doi.org/10.1038/s41598-019-41043-1) combines purified
XoxF1 assays with strain physiology. Fae dependence and cellular formaldehyde
measurements support formaldehyde production during AM1 methanol growth. This is
convergent physiological evidence, not a product-resolved native flux experiment.
Purified XoxF1 can oxidize formaldehyde in vitro, so substrate activity alone does
not establish the predominant in vivo product. Dye-linked assays use artificial
electron acceptors. The methanol-sensitivity experiments include succinate and
must not be described as sole-methanol growth. The published main PDF and its
five-page supplementary PDF were inspected, including their figures and tables;
the transcriptomic data CSV was not selected for this mechanism.

[Good et al. 2020](https://doi.org/10.1074/jbc.RA120.013227) provides structures,
metal measurements, enzyme assays and a D320A substitution. The evidence supports
La/PQQ association with XoxF1 and a catalytic role for the La-coordinating residue.
The double-xoxF mutant retains residual growth and other enzymes; XoxF1 is not
universally necessary for AM1 methanol growth. Complementation without added La
also involves regulation of MxaFI and cannot establish D320A catalysis. The
enzyme preparations have additional gel bands. Partial metal loading and small
low-La activity preclude absolute metal-exclusion claims. Main text, Methods,
all five main figures and the strain/plasmid table were inspected from the
published article. The separate supplement was not obtained. A separately
retrieved bioRxiv preprint remains unselected and was not relabelled as published.

[Featherston et al. 2019](https://doi.org/10.1002/cbic.201900184) establishes
methanol-linked electron transfer with XoxF and XoxG, using equine cytochrome c
as the final assay readout. Little reduction occurs before XoxG addition. This
supports XoxG's acceptor role without proving its complete native downstream
chain or gene necessity. XoxJ-mediated cofactor insertion and native XoxG-to-cH
transfer remain proposed. Conflicting dye-assay pH descriptions discourage
intrinsic rate comparisons across metals. The licensed published PDF was read,
including all main figures and tables. Separate supplementary material remained
unavailable after the PMC link returned HTML and the publisher link returned 403.
Consequently, supplementary construct sequences, mass spectra and crystallographic
statistics are not claimed independently inspected.

## Identity and ontology decisions

Native UniProt identifies XoxF1 as reviewed C5B120, entry102/sequence1,
taxon272630. This reference is not an exact genome certification of the rifamycin
resistant experimental stock. XoxG uses P71510, an unreviewed species-level entry
(taxon408, entry88/sequence1), through the repository's experimental-structure
route: native protein-level evidence, X-ray PDB6ONQ and the same primary DOI/PMID
are linked in the entry. Its residue27 matches the reported mature N-terminus.
The genome entry C5B121 has a shorter annotated start and is not silently equated
to the experimental precursor. A full precursor cross-reference does not mean
every residue was resolved in the crystal.

GO:0052933 represents the broader cytochrome-c(L)-dependent alcohol oxidation
activity; methanol/formaldehyde specifies this branch. The record's pre-existing
GO:0015946 equivalent is unsuitable: its native definition describes conversion
to methyl-Coenzyme M. TraitRecord.xrefs permits only true equivalences, so that
cross-reference was removed with an explicit mapping note.

The inspected InterPro candidates describe broader sequence families; XoxF and
XoxG retain explicit reviewed label-only decisions. This does not assert that no
suitable term exists elsewhere. ChEBI identities distinguish methanol,
formaldehyde, La(III) and the UniProt-linked PQQ trianion; the latter is not a
direct experimental assignment of every bound protonation state.

The maintained edit uses the guarded writer, a per-record curation event and
append-only repository history. It preserves the trait definition, hierarchy and
PROPOSED status. Alternative routes and downstream steps remain OPEN.

## Acquisition provenance

Discovery used CBORG Valency/Tavily and web search. Context7 supplied no exact OLS
documentation match; the official OLS API documentation was used instead. Shared
literature catalog/get attempts preceded selected acquisition. Some catalog reads
timed out; this is not evidence of catalog absence. The literature CLI's completed
main-source imports returned exit2: locally durable objects with Drive publication
pending. Licensed full text remains private. Original-source hashes, inspected roles, exact-excerpt verification hashes and
completed registration receipts are recorded in the companion source manifest.
Source verification, schema validity and final exact-commit review are distinct
checks; this note alone is not a completion certificate.
