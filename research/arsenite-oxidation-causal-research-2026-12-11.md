# Arsenite oxidation: an NT-26 AioAB mechanism

Target: `data/traits/metabolism/arsenite_oxidation.yaml` (`traitmech:000189`).
This is a bounded scientific curation by Codex, using the research-causal-graphs,
LBNL literature-access and shared-literature workflows. Valency and Tavily supplied
discovery/context; primary publisher text, an original JATS deposit, original
supplement/figures and native database responses supplied the checked evidence.
No paid research or author contact was used.

The seven-node, six-edge graph represents AioA/AioB-catalyzed As(III) oxidation,
coupled to cytochrome c552 reduction, and its relationship to the NT-26 phenotype.
It preserves the definition, parent and PROPOSED mapping status. It does not
represent every arsenite-oxidation pathway.

## Primary evidence and experimental scope

[Poddar et al. (2023)](https://doi.org/10.1107/S2059798323002103) provide purified
recombinant-component kinetics and a 2.25 Å structure. The main scientific text,
Methods, tables and captions were read, and all three original figures inspected.
Cytochrome reduction is the kinetic readout; it is not direct arsenic speciation.
The structural interface supports an electron-transfer interpretation, while the
residue-specific HARLEM route remains a prediction. Chain L is excluded as a
nonfunctional packing arrangement. Triplicate measurements do not establish
independent biological preparations.

The original 12-page supplement was recovered from the Europe PMC package after
publisher downloads failed. All extracted text was read, with actual pages 2, 3,
10, 11 and 12 inspected. Table S4 matches the complete stated native intervals:
Q6VAL8 residues 2–845; Q6VAL9 residues 41–175 plus a 27-residue N-terminal segment;
Q2TV05 residues 21–127 plus MD and LEHHHHHH flanks. These are recombinant constructs,
not proof that every residue is resolved or that experimental stocks were sequenced.

[Santini and vanden Hoven (2004)](https://doi.org/10.1128/JB.186.6.1614-1619.2004)
provide complementary native-enzyme and genetic evidence. The retained primary
publisher extraction covers the abstract, Methods and selected Results/Discussion
(page lines 75–177). The single-crossover aroA insertion was made in a spontaneous
rifampin-resistant NT-26 background. Complementation and polarity controls were
not established in that bounded text; no strict subunit-necessity edge is inferred.
Its printed AroA length and N-terminal sequence differ from the current reference
and 2023 construct table. The examples use the explicitly accession-matched 2023
material. Actual 2004 figures were not inspected.

[Santini et al. (2000)](https://doi.org/10.1128/AEM.66.1.92-97.2000) support the
unmodified NT-26 phenotype through growth, arsenite loss, arsenate accumulation
and periplasmic enzyme measurements. The bounded publisher extraction covers
lines 75–212, including relevant Methods, growth Results, Table 1 and captions.
Minimal-medium experiments used 5 mM arsenite, inorganic carbon, oxygen, 28 °C and
initial pH about 8. Direct cell counts address low optical density. Four growth
experiments and no-arsenite controls are described, but the original growth figure
could not be downloaded and was not viewed. The canonical example is strain-qualified;
neither the mutant nor recombinant E. coli is substituted for it.

## Identity and retained boundaries

Native UniProt records identify the three exact proteins as unreviewed entries
from Pseudorhizobium banfieldiae, taxon 1125847, with NT-26 source comments. Each
has protein-level evidence and an experimental PDB:8ED4 link to the same primary
DOI/PMID. They use the repository's checked experimental-structure route, not
invented proteome membership. Entry/sequence versions and raw response hashes
are retained in the companion manifest.

InterPro IPR014066 and IPR014067 include both Aio and iodate-reductase Idr subunits;
IPR002327 includes broader class IA/IB cytochromes. They were inspected but rejected
as exact groundings for the narrower protein nodes. CHEBI:29866 is arsenite(3−)
and CHEBI:18231 is neutral arsenic acid; neither exactly denotes the measured
oxidation-state pools. The graph therefore retains explicit label-only identities.

The graph excludes unreviewed Arx pathways, Arr/ArsC reduction, exclusive cytochrome
dependence, terminal oxidase identity, ATP yield and universal detoxification
benefit. Existing 2020 review and 2024 isolate evidence remains unchanged and was
not re-audited for this graph. The original ontology gap remains open.

The companion JSON records each selected source's hash, actual acquisition time
(null where not captured), bounded inspection scope and observed library state.
The older web extractions are tool-rendered primary text, not original HTML or
complete-paper downloads. A rejected reCAPTCHA response supplies no scientific
evidence. Pending publication means a verified local import, not a shared Drive
copy. Source integrity and structural checks do not replace the final scientific
review or repository QC.
