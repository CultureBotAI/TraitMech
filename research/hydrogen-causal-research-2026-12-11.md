# Huc-mediated dark hydrogen oxidation

Target: `traitmech:000131`, `data/traits/metabolism/dark_hydrogen_oxidation.yaml`.
This curation adds one bounded graph with nine nodes, eight edges and two native protein examples. The trait's identity, definition, hierarchy and PROPOSED status are preserved. Older definition-level and ecological-review claims were not comprehensively revalidated.

The graph distinguishes Huc's protein subunits and complex from its catalytic activity, hydrogen and quinone participants, and the subsequent ATP-producing process. The ATP edge is explicitly conditional on the published mixed-species reconstitution. Native physiological evidence and the reconstituted system are not interchangeable.

## Primary evidence and boundaries

[Grinter et al. 2023](https://doi.org/10.1038/s41586-023-05781-7) characterize purified M. smegmatis Huc through gas-consumption assays, electrochemistry, structure and spectroscopy. These support HucL/HucS membership, H2 oxidation, the NiFe center and three 3Fe-4S clusters, with native quinone-binding evidence. HucM supports oligomer architecture, but deletion retains lower-molecular-weight activity. Channel-mutant oxygen exclusion is simulated; long-range quinone transport is a structural model. Neither becomes an experimentally established causal edge. The complete main text and Methods, main figures1–4, Extended Data1–9, and complete supplementary text/all supplementary figures and tables were inspected. Other reporting material and videos were not comprehensively reviewed.

[Cordero et al. 2019](https://doi.org/10.1074/jbc.RA119.011076) provide native-cell H2/O2 measurements, hydrogenase/terminal-oxidase mutant comparisons and inhibitor responses. Main Figures2–4 support respiratory coupling through the quinone pool in the tested conditions. Residual activity after azide, possible metabolic compensation and co-substrate use prevent claims of universal exclusive bcc-aa3 transfer. Co-migration does not establish a resolved Huc/oxidase complex. The retained public PMC main-text/Methods derivative and all figure legends were read; the original PDF, separate supplement, reference section and native Figures1/5 were not comprehensively inspected.

[Soom et al. 2025](https://doi.org/10.1073/pnas.2506353122) directly measure Huc-dependent quinone-analogue reduction and ATP production with M. smegmatis Huc, E. coli bd-I and ATP synthase in artificial liposomes. No-Huc, uncoupler and ionophore controls support the conditional energetic chain, including open-vessel atmospheric-H2 experiments. Huc itself is not a proton pump. The native-cell ATP/H2 yield is calculated, not directly measured Huc-specific flux. All nine published article pages, the complete 13-page supplementary text, all six supplementary figures and TableS1 were inspected. A separately acquired bioRxiv preprint is retained privately and was not substituted for the published evidence.

## Identity decisions

Native UniProt entries A0QUM7 (HucL/hybC, MSMEG_2263) and A0QUM6 (HucS/hybA, MSMEG_2262) use the checked unreviewed experimental-structure route: protein-level evidence, experimental EM PDB7UTD and the primary Grinter DOI/PMID. Entry versions120/121 and sequence version1 are preserved. Native taxon246196 identifies the mc2 155 reference lineage; it does not certify the PRC1 stock, gylR/hhyS alterations or tagged construct. Resolved residue ranges differ from complete reference sequences.

GO:0044569, GO:0033748 and GO:0015986 provide active complex, activity and biological-process identities, with the represented branch restricted in descriptions. CHEBI:18276 identifies H2; CHEBI:36141 is a broader quinone class. Broader InterPro subunit families are not forced onto narrower Huc protein classes. CHEBI:24646 is too narrow for the generic corresponding-quinol product, so that product retains an explicit reviewed label-only decision. No exhaustive absence of another suitable ontology term is claimed.

## Provenance and validation

The companion manifest pins selected source objects, native responses, quote verification and actual library receipts. Originals remain in durable private staging and the local literature store. Pending receipts do not establish Drive publication. Public Git contains the curated interpretation and hashes, not raw licensed/full-text source files.

The guarded writer, per-record event and append-only repository history were used. The focused candidate passed schema, graph, predicate, snippet, native-identity and protein-coverage checks; ten short excerpts match retained source text. Maintained corpus checks, regeneration, exact source-commit QC and the final structured review are recorded separately. This note is acquisition/curation provenance, not independent scientific sign-off or completed corpus coverage.

Other hydrogenases and terminal acceptors, native electron-transfer organization, atomistic models, direct cellular energetic flux and a matched light-versus-dark growth experiment remain outside the certified branch. The demonstrated enzyme chemistry has no photochemical component; atmospheric H2 consumption does not establish autonomous H2-only growth.
