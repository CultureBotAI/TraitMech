# Primary-supported sulfur oxidation modules

Target: `traitmech:000106`, `data/traits/metabolism/sulfur_oxidation.yaml`.
This is a focused mechanism, identity and exemplar correction. The inherited
definition, parent, synonyms, top-level review citations and REVIEWED mapping
status remain unchanged; this agent pass is not new human scientific sign-off.
The accompanying manifest records exact source hashes, inspection scope and
library receipts. Full texts and images remain in the private research library.

## Corrections and retained scope

The replacement graph separates protein identities, molecular activities and
whole-cell conversion. Its Paracoccus, Thiobacillus, engineered E. coli,
JMP134, Allochromatium and recombinant Acidithiobacillus experiments are
distinct contexts connected through shared chemicals. They are not one
universal pathway or a co-required enzyme set.

Native ontology responses correct thiosulfate from CHEBI:30087 (guanidinium)
to CHEBI:16094, sulfite from CHEBI:16526 (carbon dioxide) to CHEBI:17359,
and tetrathionate from CHEBI:30926 (3-oxalomalic acid) to CHEBI:15226.
The intended dianion formulas and charges were checked. The aqueous sulfide
assay pool is left without a single-species grounding because NaHS in buffer
does not identify one protonation state.

GO:0070224 and GO:0050338 now identify activity nodes. The SQR protein uses
the verified IPR015904 family, which the archived donor entry also names.
TsdA remains a reviewed protein label: IPR051459 is a broader dehydrogenase
family, and its unchecked generated description is not primary evidence.
The Sox module and bacterial PDO/Tth labels likewise avoid false complex,
subunit or broad-domain equivalences.

The former Q3SJ10/Tbd1407 SQR example is retracted. Its current unreviewed
entry carries predicted NADH-quinone annotations, while the cited experiment
measured transcription. The exact JMP134 donor SQR Q46V88 is deleted; its
archive is retained as provenance, not presented as an active example or
replaced with a convenient ortholog. Checked active examples are SoxA O33434,
TsdA D3RVD4 and Tth B7J3C9, with construct and reference-sequence limits.

## Evidence by experimental context

**Paracoccus Sox.** [Friedrich 2000](https://doi.org/10.1128/JB.182.17.4677-4687.2000)
and [Rother 2001](https://doi.org/10.1128/JB.183.15.4499-4508.2001)
support separable Sox component reconstitution and a distinct GB17-derived
multigene complementation/growth experiment. SoxA is one subunit, not the whole
module. The assay uses horse-heart cytochrome c; native acceptor identity,
ATP yield, covalent sulfur intermediates and a stable supercomplex are not
newly asserted. O33434 is a qualified reference: three peptide matches and
one retained P/F discrepancy do not certify an entire experimental stock.

**Thiobacillus.** [Beller 2006](https://doi.org/10.1128/JB.00568-06)
measured thiosulfate/sulfate by ion chromatography in ATCC25259 cultures.
Its aerobic and nitrate-respiring treatments differ in more than electron
acceptor alone. Expression of candidate sulfur genes is context, not direct
individual SQR catalysis or exclusive flux. The species-level canonical label
is explicitly tied to this strain evidence; the unrelated historical
Beggiatoa aside is removed from the example note.

**SQR product experiments.** [Wang 2022](https://doi.org/10.1128/aem.01941-21)
compares JMP134 SQR expressed in E. coli with an empty vector and examines
SQR-containing membrane fractions. Sulfide consumption and sulfur products
support net SQR-dependent oxidation. The fraction is not purified enzyme,
and measured sulfane sulfur contains multiple species. GSH changes product
partitioning; derivatization affects recovered polysulfide chains. The
native Corynebacterium comparison lacks an individual SQR knockout.

**Isolated PDO chemistry.** [Liu 2014](https://doi.org/10.1128/AEM.03281-13)
reports approximately matched GSSH/O2 consumption and GSH/sulfite production
by purified recombinant CnSdoA, with ion chromatography for sulfite and
separate GSSH/GSH assays. This directly supports the isolated reaction.
The historical organism name is C. necator JMP134; the relevant locus is
Reut_B3589. It does not establish native intracellular flux or energy yield.
The main reported balance was read; supplemental Figure S1 could not be
obtained as a valid PDF and is not independently visually certified.
[Sattler 2015](https://doi.org/10.1074/jbc.M115.652537) provides structural
and binding context, not new sulfite-product mass balance. The inherited
[Rudenko 2024](https://doi.org/10.3390/ijms252010962) citation explicitly
does not detect sulfite and treats the full mobilization route as hypothetical.

**Native JMP134 contributions.** [Xin 2020](https://doi.org/10.1128/AEM.01835-20)
uses induced resting cells, in-frame deletions and plasmid complementation.
SQR/PDO deletions alter sulfide conversion; loss of SoxYZ leaves rapid sulfide
disappearance but impairs thiosulfate turnover and sulfate formation.
These are contribution edges to a measured cellular process, not a claim
that every biochemical intermediate was observed in vivo. Heat-inactivated
and buffer controls show substantial abiotic sulfide loss. Sulfur recovery
is incomplete; complementation can be partial and polar effects remain
possible. Extracellular sulfite was undetected with a 10 µM detection limit.
The transporter and exact intracellular sulfite/GSSH chemistry remain
proposed. The graph therefore withholds the former direct sulfite-to-
thiosulfate reaction and does not assign ATP conservation to these assays.

**TsdA and Tth.** [Denkmann 2012](https://doi.org/10.1111/j.1462-2920.2012.02820.x)
links Alvin_0091 to tetrathionate formation by deletion/complementation and
recombinant enzyme work. Thiosulfate consumption and sulfate formation
persist without TsdA. Ferricyanide is the standard artificial acceptor;
heterologous TsdB acceptance does not identify the native acceptor.
[Kanao 2021](https://doi.org/10.1002/pro.3984) measures tetrathionate loss
with recombinant refolded Tth at pH 3 and loss of activity in D325N.
Similar overall fold and gel filtration constrain gross-folding explanations.
Detailed proton transfer and the proposed sulfur products are not directly
identified; the former broad TetH oxidation/product claim is replaced by
the bounded hydrolysis assay. [Twible 2024](https://doi.org/10.3389/fmicb.2024.1426584)
is ecological/metagenomic context, not direct purified-enzyme evidence.

## Inspection limits and provenance

The source manifest distinguishes complete scientific-main-text assessment
from selective reading, text derivatives, native figures and database
assertions. Supplementary data, complete bibliographies and raw measurements
were not universally inspected. No biological replication is inferred merely
from a paper reporting several samples. Original files remain unchanged.

CBORG Valency supplied discovery; Tavily supplied readable article text;
web and source-native responses supported verification. The maintained LBNL
access ladder obtained the Wiley Denkmann PDF and selected public native
articles. The shared-library catalog and `get` workflow were checked before
selected acquisitions; verified evidence was registered through the literature
CLI. Every selected receipt is currently pending Drive publication despite
durable local import. No cloud sharing success is claimed.

Failed or abstract-only Brito, de Jong and Xin 2016 leads remain acquisition
provenance, not direct mechanism support. No paid research, author contact,
PR, merge, protected-record edit or unrelated source collection was performed.
The private reference search included ignored files. The remaining broader
respiratory chemistry, energy coupling and inherited definition assessment are
explicit OPEN discussions, not silently filled gaps.

## Validation

Before mutation, the private canary passed closed-schema validation, causal
graph and predicate checks, active-example metadata checks and protein/taxon
coverage. All 26 new graph/example excerpts matched retained source text,
with no source exceeding 25 quoted words in this record. The unchanged
top-level Friedrich review citation retains its pre-existing missing-snippet
warning; it is outside this primary-mechanism assessment. Maintained
regeneration, corpus validation, full QC and the immutable structured review
are recorded separately with their actual outcomes and source commit.
