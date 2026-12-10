# Nitrification and comammox causal curation

Scope: `METPO:1005001` (nitrification) and `traitmech:000187`
(complete ammonia oxidation). This is literature curation by Codex, not a paid
deep-research provider result or human scientific sign-off.

The initial inventory contained 1,130 records, including 361 without graphs
(260 CLASS records). These counts are structural, not scientific coverage.
Inventory used `Path.rglob` under `data/traits`, including ignored files, and
is retained with input hashes in `.temp/causal-20261210/initial-inventory.json`.
The protected spore-germination record was excluded from mutation.

## Evidence and changes

- Daims et al. 2015, [Complete nitrification by Nitrospira bacteria](https://doi.org/10.1038/nature16461):
  read the Europe PMC manuscript, especially *Discovery of comammox*, *Full
  nitrification by Ca. N. inopinata*, and the descriptions of Figures 1–2 and
  Extended Data Figures 3 and 7. Genome assignment and metaproteomics identify
  AMO, HAO and NXR; incubations show ammonium conversion, transient nitrite,
  and nitrate production. This is enrichment-culture evidence, not purification
  of the individual enzymes.
- Kits et al. 2017, [Kinetic analysis of a complete nitrifier reveals an oligotrophic lifestyle](https://doi.org/10.1038/nature23679):
  read the Europe PMC manuscript's main text and kinetic methods. Isolation
  of N. inopinata and ammonium- and nitrite-dependent oxygen consumption
  provide independent physiological evidence for the exemplar. Nitrite-only
  oxidation is not evidence for sustained growth on nitrite alone.
- Kits et al. 2019, [Low yield and abiotic origin of N2O formed by the complete nitrifier Nitrospira inopinata](https://doi.org/10.1038/s41467-019-09790-x):
  read the Europe PMC CC-BY article, especially genomic potential, NO dynamics,
  PTIO experiments and their limitations. HAO product and NO oxidation in
  comammox are qualified hypotheses in this source. PTIO inhibition does not
  uniquely prove NO dependence, because alternative cytotoxic effects remain.

The new parent graph describes the two coupled oxidation stages and uses
N. inopinata for a bounded enzyme branch. Nitrification need not occur within
one organism, and the bacterial complement is not universal across archaeal
and bacterial nitrifiers. The comammox graph makes the single-organism context
explicit and replaces the old three-edge sketch with separate stage and
substrate/product nodes. It no longer treats an AmoA accession as an isolated
catalytic unit or grounds the whole route to a stage-level label.

QuickGO verification found that GO:0019329 has the broad definition of ammonia
oxidation to another nitrogen compound, while GO:0019332 is currently labelled
*aerobic respiration, using nitrite as electron donor*. The new nodes use these
current labels and describe their context. GO:0018597 denotes AMO activity.
ChEBI verified ammonia, nitrite and nitrate as CHEBI:16134, CHEBI:16301 and
CHEBI:17632. InterPro IPR003393 covers both ammonia- and methane-monooxygenase
subunit A; it is not an exact identifier for the complete ammonia-specific
enzyme. Broad NxrA domain matches likewise do not identify the whole NXR.

Live UniProt records verified A0A0S4KUL9 (AmoA, version 22), A0A0S4KRS1
(NxrA, version 31), and A0A0S4KTM8 (HAO, version 33), all sequence version 1,
taxon 1715989 and proteome UP000066284. All three are unreviewed entries;
their exact organism match and primary source roles are retained explicitly.
The NxrA and AmoA examples denote components, not complete complexes. HAO's
pathway contribution remains an inference from homology and expression.

## Acquisition and limits

Discovery used CBORG Valency, Tavily search and extraction, and web search.
Tavily excerpts were leads; snippets were checked against downloaded Europe
PMC XML with inline markup joined without deleting scientific symbols.
Context7 supplied PyYAML API documentation for the curation helper.

The literature catalog was checked before acquisition. `get` failed both in
the workspace sandbox and with approved access to the configured store;
no successful Drive retrieval is claimed. Public manuscripts were then fetched
from Europe PMC and their DOI identities and rights statements checked.
All three were registered with `literature ingest`; each returned exit 2:
durable local import, Drive publication pending. Originals and receipts remain
in `.temp/causal-20261210/`. The two Nature manuscripts have restricted
manuscript-use notices and are not committed. No full article is committed.
Source hashes and public URLs are recorded in the companion JSON manifest.

This assessment does not independently reanalyze raw culture, imaging or
proteomics data. Figure captions and results were read; figure images and
supplements were not independently reanalyzed. Literature searches also
surfaced later NO-dynamics studies, but those were not used as evidence for
new product-level enzyme assignments. The graph records the supported
aggregate pathway and preserves that unresolved biochemical detail.

No paid provider was invoked. No claim is made that this two-record curation
establishes corpus-wide graph quality. The remaining graph-free records and
existing graphs still require scientific assessment.
