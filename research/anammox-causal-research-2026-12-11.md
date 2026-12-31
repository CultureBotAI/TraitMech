# A bounded Kuenenia anammox mechanism

Target: `data/traits/metabolism/anaerobic_ammonium_oxidation.yaml`
(`traitmech:000188`). This curation preserves the definition, hierarchy and
PROPOSED mapping status. It adds a representative mechanism and a species-level
enrichment example; it does not identify a deposited experimental strain.

The graph separates four protein families, three catalytic activities, five
chemicals and the organismal trait. HZS subunits contribute within the intact
complex. Hdh is distinct from the HOX auxiliary in the earlier coupled assay.
Nitrite-to-NO conversion remains an activity-level step without assigning a
required NirS carrier. GO's HZS reaction convention is reversed relative to the
represented experimental direction; its activity identity is retained.

## Evidence and access boundaries

| Source | Inspected material | Boundary |
| --- | --- | --- |
| [Kartal 2011](https://doi.org/10.1038/nature10453) | Public article-text extraction including Methods and captions | A derivative, not an original PDF; original figure images and separate supplement unavailable. No quantitative inference from damaged units. |
| [Maalcke 2016](https://doi.org/10.1074/jbc.M116.735530) | Complete accepted-manuscript text, Methods, legends and tables | Main plotted figures and the supplementary alignment are absent. Enzyme-quantity and purification-yield inconsistencies are retained as limits. |
| [Dietl 2015](https://doi.org/10.1038/nature15517) | Published PDF, all thirteen pages visually inspected, including main and Extended Data figures/tables | Separate Supplementary Text unavailable. Proposed internal chemistry is distinguished from structural observations. |

All four source-named proteins match native UniProt references at taxon174633.
Family groundings use InterPro; activities and chemicals use separately inspected
GO/ChEBI records. The Hdh reference retains its alternative-start caution. These
matches do not establish exact experimental-stock sequences. Broad homolog
annotations are not transferred into mechanistic assertions.

The OPEN mechanism discussion now names the remaining carrier, native electron
transfer, energy coupling, stock-identity and lineage-specific questions. The
exact trait-ontology mapping gap also remains OPEN. No universal NirS requirement,
single-subunit sufficiency, complete physiological donor chain, direct proton
pump, ATP yield or demonstrated hydroxylamine tunnel is asserted.

## Provenance and validation

The companion [source manifest](anammox-causal-sources-2026-12-11.json) retains
source forms, URLs, object hashes, native reference versions and actual local
library receipts. Pending publication means durable local import, not a verified
Drive copy. Full source files remain in private acquisition/library storage.

The maintained record uses the guarded writer and a per-record curation event,
with append-only repository history. Maintained regeneration and validation are
recorded in the later exact-commit structured review; this note itself is not a
passing QC result or independent scientific sign-off.
