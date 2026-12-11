# Arsenate respiration: an ANA-3 ArrAB mechanism

Target: `data/traits/metabolism/arsenate_respiration.yaml` (`traitmech:000195`).
This curation uses the research-causal-graphs, LBNL literature-access and
shared-literature workflows. Valency and web search identified primary studies;
original PMC articles and figures, native database responses and explicitly
labelled Tavily text supplied the inspected material. Context7 supplied parser
documentation. No paid research or author contact was used.

The six-node, six-edge graph separates ArrA and ArrB, adds arsenate input and
connects the represented reduction reaction to an ANA-3 respiratory phenotype.
It preserves the definition, hierarchy, synonyms and PROPOSED mapping status.
Graph size is not used as a measure of scientific completeness.

## Primary evidence and limits

[Saltikov and Newman (2003)](https://doi.org/10.1073/pnas.1834303100)
provide in-frame arrA/arrB deletions, cognate complementation and vector-only
controls. The original main text, Methods, table and captions were read, and
actual Figure 2 inspected. Loss and rescue of anaerobic growth support a
condition-specific causal requirement. Rescue kinetics differ, particularly for
ArrB; the graph does not claim quantitative identity to wild type. Triplicate
samples do not establish independent biological cultures. Predicted Tat export
and membrane electron-transfer partners are not encoded as demonstrated steps.

[Malasarn et al. (2008)](https://doi.org/10.1128/JB.01110-07) provide native
fractionation and recombinant-enzyme characterization. All main scientific text,
tables and captions were read, with actual Figures 4 and 6 inspected. Fractionation
controls support periplasmic localization with imperfect compartment purity.
Recombinant C43 E. coli expresses truncated ArrA and full-length ArrB; fusion-tag
handling differs between component comparisons and final enzyme preparations.
The paper reports construct sequencing and partial mass-spectrometric coverage,
not complete deposited experimental-stock sequences.

Coexpressed ArrAB produces much greater activity than individual or subsequently
mixed components. Figure 6 contains small positive individual-subunit bars despite
the main text's no-activity wording. No absolute-zero threshold or isolated-subunit
sufficiency is inferred. Methyl-viologen absorbance is an indirect catalytic assay,
distinct from direct arsenic speciation. Other original figures and the supplementary
alignment were not inspected.

[Saltikov et al. (2003)](https://doi.org/10.1128/AEM.69.5.2800-2809.2003)
provide the unmodified ANA-3 phenotype. All main scientific text, tables and
captions and actual Figures 2, 4 and 5 were inspected. Anaerobic growth at 30 °C
with lactate and arsenate was accompanied by cell counts and HPLC arsenic,
lactate and acetate measurements. Omission controls are described but not shown.
Whole-cell coupling does not make ArrAB a direct lactate-oxidizing enzyme.
The explicitly polar arsB/arsC mutant distinguishes detoxification from respiration;
it is not a clean single-gene ArsC knockout. Conflicting generation-time and
cell-density wording within this paper is retained as a limitation rather than
converted into a quantitative graph claim.

[Glasser et al. (2018)](https://doi.org/10.1073/pnas.1807984115) was read as
CBORG Tavily-rendered PMC text, including Results, Discussion, tables and captions.
It revises earlier kinetic conditions and phosphate effects. The 2008 constants,
substrate exclusivity and phosphate non-inhibition are therefore not adopted.
Actual 2018 figures and detailed supplementary Methods remain uninspected, and
no new graph edge relies solely on this extraction. Proposed catalytic intermediates,
off-pathway EPR states, environmental-rate extrapolations and predicted CymA contacts
are outside the graph. The extraction is not represented as original HTML.

## Identity corrections and provenance

Native OLS identifies the former `GO:0030631` as pyrrolysine incorporation.
The corrected generic molecular-function identity is `GO:0030611`, arsenate
reductase activity. Its reversible equation is written in the opposite convention;
the graph's physiological direction comes from experiments. InterPro `IPR053686`
and `IPR053684` identify the separate ArrA and ArrB families, not the entire complex.
Their machine-generated descriptive prose was not used as mechanism evidence.

Reviewed UniProt `Q7WTU0` and `Q7WTT9` are exact ANA-3 references, with current
entry versions 149 and 142 and sequence version 1. Native literature links,
strain identity and subunit scope were checked without claiming experimental-stock
sequencing. Arsenic nodes denote measured oxidation-state pools; neutral arsenic
acid and fully deprotonated arsenite are not exact pool groundings.

The companion manifest records selected source hashes, acquisition times, read
scope and actual library states. Rejected responses and failed download routes
are not scientific evidence. Pending publication means a durable local import,
not a verified Drive copy. Native transport, ATP yield and unreviewed organismal
variants remain explicit scope limits; the ontology gap remains open.
