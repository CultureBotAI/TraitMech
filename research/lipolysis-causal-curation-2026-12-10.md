# Lipolysis: extracellular LipA hydrolysis

Target: `traitmech:000190`, `data/traits/metabolism/lipolysis.yaml`.
This is a bounded mechanistic curation, not a claim that all lipid utilization
pathways or all microbial lipases have been reviewed. No paid research-provider
job was launched.

## Primary evidence and scope

- [Lesuisse et al. 1993](https://doi.org/10.1111/j.1432-1033.1993.tb18127.x):
  purified extracellular LipA from the B. subtilis 168 derivative BCL1051.
  Methods distinguish synthetic-ester activity measurements from triacylglycerol
  hydrolysis. Table 2 and Figure 7 establish substrate cleavage and partial
  glyceride products. The figure and its accompanying results were checked
  visually against the original PDF, including positional selectivity. These
  experiments do not establish complete conversion to free glycerol or cellular
  uptake. The graph represents the aggregate product mixture, not one balanced
  elementary reaction.
- [Eggert et al. 2001](https://doi.org/10.1016/S0014-5793(01)02665-5):
  Methods, Results 3.1 and Figure 1 identify wild-type strain 168 and show native
  extracellular LipA under the tested rich and glucose minimal conditions.
  Its supernatant activity assay uses p-nitrophenyl palmitate, so it is combined
  with purified-enzyme triacylglycerol evidence rather than presented as a
  whole-cell triolein growth experiment.
- [van Pouderoyen et al. 2001](https://doi.org/10.1006/jmbi.2001.4659):
  the catalytic-triad section on p. 217 supports the structural interpretation
  of LipA. Mature-protein residue numbering differs from precursor numbering.
  Earlier mutational results cited by that paper are not represented as newly
  inspected primary experiments.

## Identity and representation

The live reviewed UniProt entry **P37957** is LipA/EstA from strain 168,
NCBITaxon:224308, proteome UP000001570, entry version 161, sequence version 2.
Its original lip-gene and primary-reference links match the selected enzyme.
GO:0004806 grounds the generic enzyme function; the organism-specific accession
is a protein example. Verified ChEBI labels identify substrate/product classes.
The narrow extracellular process remains label-only because broader lipid
catabolism terms include other chemistry.

The definition is refined to allow partial glycerides as products. Requiring
every lipolytic enzyme to finish all three ester cleavages would misrepresent
the representative primary experiment. The pre-existing discussion stays open
for the requested downstream completion and uptake evidence. No transport,
glycerol-release, or growth edge is inferred.

The existing [Chandra et al. 2020 review](https://doi.org/10.1186/s12934-020-01428-8)
was also checked in full text. Its introduction explicitly includes partial
glycerides and glycerol among lipase-hydrolysis products. This corroborates the
broad definition; it does not replace the primary LipA product experiments.

Yarrowia Lip2 was investigated as an alternative lead. Q9P8F7 is deleted;
E0A7J0 is an unreviewed U6-strain record without a proteome cross-reference,
and CLIB122 F2Z685 is not a demonstrated substitute for the W29 clone used in
the inspected 2000 study. None is used as the LipA graph's protein example.

## Acquisition and provenance

CBORG Valency supplied discovery leads; Tavily extraction and web search
located primary sources. The repository's legal full-text ladder retrieved the
1993 PDF through LBNL Wiley TDM. The other PDFs came from the authors'
institutional repository. Originals, extracted text and inspected figure-page
images remain in private durable staging, not Git. Selected files were
registered with the literature CLI; receipt status in the accompanying
[source manifest](lipolysis-causal-sources-2026-12-10.json) distinguishes durable
local import from pending Drive publication.

Final validation and the exact reviewed revision must be recorded in the
structured review; this acquisition note alone does not confer scientific completion.
