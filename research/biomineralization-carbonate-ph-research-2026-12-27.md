# How intracellular pH affects the formation of calcite plates

The [biomineralization record](../data/traits/physiology/biomineralization.yaml) now includes two examples of microbes forming a mineral. A diatom builds a silica wall. The alga *Coccolithus braarudii* deposits calcite in plates called coccoliths. [Sviben and colleagues](https://doi.org/10.1038/ncomms11228) describe the mineral in these plates. The existing [coccolith production record](../data/traits/physiology/coccolith_production.yaml) provides the narrower phenotype.

## How much new calcite formed

[Taylor and colleagues](https://doi.org/10.1371/journal.pbio.1001085) studied PLY 182G under the name *Coccolithus pelagicus* ssp. *braarudii*. Internal plates survived removal of the external plates. They contributed to the initial optical signal (Figure S6). The slope of that signal estimates how fast new calcite accumulated in the field of view.

Figure S7 shows two ways the cells became more acidic. Lowering external pH caused a fall in intracellular pH during exposure. At constant external pH the ammonium pulse first raised intracellular pH. Removing ammonium then caused a fall. Either treatment could also affect other cellular processes.

Figure 6B compares slopes over three intervals. Relative to the initial 150 minutes, the rate during minutes 150–300 fell by 69% after low external pH and 67% after the ammonium pulse. That leaves about 31% and 33% of the original rates. The figure reports three replicates for low pH and four each for ammonium and control. During minutes 300–600 the rates returned close to baseline. Figure 6A shows the remaining deficit in accumulated calcite. The assay cannot isolate secretion or the pH inside the coccolith vesicle.

## How the cells handle protons

Native voltage recordings and pH imaging linked outward proton current to a reversible rise in cytoplasmic pH (Taylor et al., Figure 5A). A separate expression assay showed that Hv1 channels from two algae conduct current in HEK293 cells (Figure 4). The [protein example](https://www.uniprot.org/uniprotkb/A0A0D3IF35/entry) belongs to *Emiliania huxleyi* CCMP1516. [NCBI Gene 17255936](https://www.ncbi.nlm.nih.gov/gene/17255936) links it to the locus tested. The example supports channel function. Native calcification was measured in PLY 182G.

[Kottmeier and colleagues](https://doi.org/10.1073/pnas.2118009119) identify PLY182g as *C. braarudii*. They compared cells acclimated to three seawater conditions. The recordings all used pH 8.15. The group acclimated to pH 7.55 showed smaller mean outward currents than either comparison group (Figure 3B–C). The paper reports 52.9% with greatly reduced or undetectable current, while the caption gives a threshold for panel D and a sample of 18. The percentage does not yield an integer count out of 18. The graph uses the difference in mean currents. The transcript results do not assign the change to one channel isoform.

The two studies address different timescales. Neither directly traces the protons generated when bicarbonate supplies carbon for calcification. They leave the path out of the vesicle open. The [source manifest](biomineralization-carbonate-ph-sources-2026-12-27.json) gives the article locations and the [earlier assessment](coccolith_production-causal-research-2026-12-15.md) documents the protein and strain checks.
