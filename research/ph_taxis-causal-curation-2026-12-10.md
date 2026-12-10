# pH taxis causal-graph curation — 2026-12-10

The representative Bacillus subtilis graph distinguishes receptor contributions
to migration toward lower and higher pH. It adds an eleven-node, eleven-edge
mechanism to the existing trait while preserving its definition, hierarchy and
proposed mapping status. Neutral-pH preference belongs to the tested branch and
is not imposed on all pH-tactic organisms.

## Primary experimental basis

[Tohidifar et al. 2020](https://doi.org/10.1128/JB.00491-19) was inspected in
original PMC HTML. Main Results, Discussion and Methods, selected strain rows,
and original Figures 1, 2, 4, 5 and 6 were read. Original supplements were not
inspected. The original article was first saved with an XML filename despite
being HTML; the original bytes were preserved and copied with the correct
extension after DOI/title/content validation. A PMC cloud inventory lookup
returned 404; selected original figures were acquired from links in the HTML.

The assay measures CFU accumulation in a pH 7 capillary after one hour at
37 degrees C, against cell suspensions at varied pH. Three biological replicates
on separate days are distinct from daily technical triplicates. The no-gradient
control is included. This is not direct single-cell run tracking, a growth-pH
optimum or a direct molecular binding assay. Reciprocal-gradient supplementary
experiments are described in the main text but no edge depends on uninspected
supplementary values. Reduced motility beyond the tested useful range is reported
as data not shown and does not justify a universal pH cutoff.

McpA sole-receptor expression and its deletion support the lower-pH branch.
McpB and TlpB sole-receptor and deletion experiments support the higher-pH
branch. The paired McpB/TlpB deletion eliminates the tested higher-pH response;
the four-receptor deletion nevertheless retains residual pH taxis. The graph
therefore uses contributions, not a universal complete receptor set.

TlpA deletion alone is nonsignificant. Its contribution at native expression
is inferred from the McpA/TlpA double deletion. Sole-receptor TlpA only responds
when overexpressed from the McpA promoter, then in both directions. The
overexpression-only higher-pH response is not encoded as a native branch.
Proposed receptor amplification is not represented as directly measured binding.

CheB deletion suppresses both assay responses. These edges describe a genetic
contribution; they do not prove pH-specific receptor demethylation, CheB
phosphorylation, or separation of all basal motility effects. CheR mutants were
not tested for pH taxis because excessive baseline tumbling impaired motility.
CheC and CheV deletion reduces the response; those additional adaptation systems
remain outside this selected subgraph.

Receptor chimeras and reciprocal residue swaps alter pH-response polarity but
can also reduce Casamino Acid or indole responses. Such controls do not establish
identical folding or isolate every sensing effect. I-TASSER structures and the
Figure 6 protonation/hydrogen-bond cartoon are models. No measured pKa, direct
proton binding, complete phosphorelay or motor transition is inferred from them.
Sequence conservation does not establish pH behavior in all homolog-bearing taxa.

## Organism and protein identity

The behavioral lineage is OI1085, described as trpF7 hisH2 metC che+; experimental
derivatives are specified separately. The canonical example uses species-level
NCBITaxon:1423, independently resolved to Bacillus subtilis by official NCBI
taxonomy. It does not assign the phenotype to every strain.

Receptor promoter/gene/terminator cassettes were amplified from strain 168 and
integrated at amyE in the OI1085-derived receptorless strain. Native strain 168
UniProt references have taxon 224308 and proteome UP000001570: McpA P39214
(661 aa, entry153/sequence2), McpB P39215 (662 aa,155/2), TlpA P39216
(662 aa,156/1), TlpB P39217 (662 aa,158/1), and CheB Q05522 (357 aa,162/2).
Exact OI1085 allele equality is not established, particularly for CheB; these
references are not substituted/chimeric constructs or proof of unmodified 168
behavior. The maintained audit correctly reports zero exact canonical/protein
taxon matches; species-level phenotype and strain-level donor/reference identity
are explicitly distinguished rather than forcing a false exact match.

The original gene query returned seven hits. Recommended gene names and locus
IDs reject CheY P24072 (historical cheB alias) and spore Tlp Q45060 (historical
tlpA alias). The initial five-result assertion failed after preserving source
responses; explicit selection of the five correct proteins resolves that
assumption. No accession was chosen solely by a gene-symbol match.

InterPro IPR008248 is the inspected whole CheB-type family, with HAMAP MF_00099
and PIRSF000876 member signatures. IPR000673 is a domain and is not substituted
for the whole protein. The four named receptors remain reviewed label-only:
IPR033479 is a shared partial dCache_1 region, and other inspected cross-references
are domains or broader sensor groups. No absence of every possible narrower term
is claimed. The prior registered IPR000673 original was reused after byte-hash
verification; catalog retrieval attempts failed and no replacement was downloaded.

## Scope and validation

Sixteen graph/protein excerpts exactly match normalized primary text. The private
canary passes graph, predicate, snippet and protein/taxon checks. Broader repository
checks and native final review are required after guarded application. Existing
abstract evidence for Helicobacter remains unchanged and is not promoted to a
molecular mechanism. The Bacillus evidence note now states the completed primary
inspection. Earlier open discussions remain historical context with a new explicit
scope discussion identifying the assessed portion and remaining work.

The source manifest records sixteen selected originals with verified hashes and
actual library receipts. All are currently durable local imports with pending
Drive publication; none is called shared. Original rights and source notices are
preserved. This is curator self-review, not independent or human approval.
