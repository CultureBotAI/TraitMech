# Osmotaxis causal-graph curation — 2026-12-10

The representative E. coli graph connects receptor contributions to the response
to mild osmotic upshifts and clockwise motor behavior. Its connection to spatial
migration is explicitly an inference across complementary assays. It adds nine
nodes and eight edges while retaining the trait definition, hierarchy and proposed
mapping status. Uniform-shock motility, growth tolerance and passive redistribution
do not by themselves establish this spatial-migration trait.

## Primary experimental basis

All five original pages of [Li et al. 1988](https://doi.org/10.1073/pnas.85.24.9451)
and all four original pages of [Li and Adler 1993](https://doi.org/10.1128/jb.175.9.2564-2567.1993)
were visually inspected, including Methods, tables, figures and Discussion. The
PMC HTML for these papers supplies abstracts and links to original scans; it was
not mistaken for machine-readable full text. Original page scans are the source
of the graph excerpts and experimental interpretation.

The 1988 spatial assay measures clearance and ring formation around solute plugs
after thirty minutes at 30 degrees C. Chemically wild-type AW405 provides the
behavioral example. Ribitol, which lacks ordinary chemical attraction/repulsion
under the compared conditions, and multiple solutes support an osmotic component.
Chemical responses can coexist, especially at other concentrations. The plug
concentration differs from the unmeasured local concentration encountered by
bacteria. The figures do not define a universal preferred osmolarity or a precise
environmental threshold.

Nonmotile motA, motB and flaI controls do not form the spatial response. Individual
receptor mutants retain responses; more extensive deletions and Che/switch mutants
have different outcomes that covary with basal swimming bias. Loss of a spatial
ring in a smooth or persistently tumbling strain cannot isolate direct osmotic
sensing from the ability to navigate. The 1988 paper itself leaves the extent of
chemotaxis-pathway involvement uncertain. Its large temporal shocks are not
interchangeable with its spatial gradients.

The 1993 follow-up distinguishes mild shocks producing true tumbling from larger
shocks producing a transient stop followed by pseudotumbling. RP437, CP362 lacking
four receptors, and HCB326 lacking those receptors and six Che proteins are
separate backgrounds. CP362 retains weak salt responses but loses strong responses
to the tested mild shocks. Plasmid expression of Tsr, Tar or Trg restores strong
responses, with induced expression checked by Western blot. This supports receptor
contributions with retained downstream machinery, not individual necessity, native
expression levels or direct binding of every osmotic agent.

Tap gives weak responses; its abundance and the poor tumbling of Tap-only cells
complicate a conclusion about sensory competence. It is not declared an irrelevant
receptor. Permeant glycerol differs from the less permeant solutes and can also
elicit chemical responses. The four-receptor deletion's residual salt response
prevents claiming that the three represented receptors exhaust sensing.

The gutted strain lacks the mild response, supporting aggregate pathway involvement.
Tethered-cell observations associate true tumbling with clockwise rotation and
large-shock pseudotumbling with counterclockwise rotation after stopping. They do
not measure CheA catalysis, CheY phosphorylation or every adaptation reaction.
The graph therefore uses an aggregate response process. Large-shock pseudotumbling
can occur without the chemotaxis system and is excluded from this branch.

Figure 1 averages two to six experiments and displays their range, not a standard
error. The computer analysis excludes very weakly motile cells by its threshold.
The older tracking experiment counts cell-frames rather than independent cultures.
Plasmolysis, bundle disruption and mechanosensitive channels are proposed mechanisms,
not directly demonstrated sensors in these studies.

The motor-to-migration edge combines the spatial mutant patterns with the follow-up
temporal/tethered observations and the authors' explicit interpretation. It is a
bounded mechanism inference, not same-cell mediation or a quantitative drift law.
The graph does not assert that any change in speed or angular motion is osmotaxis.

## Later context and unextended branches

All main Results, Discussion and Methods of
[Rosko et al. 2017](https://doi.org/10.1073/pnas.1620945114) were read in original
PMC HTML. Original figures and supplement were not inspected. Chemotactic KAF84
and CheY-deletion KAF95 motor reporters differ from the hyperflagellated MG1655
population-swimming strain. Bead measurements and sealed-capillary differential
dynamic microscopy concern uniform shocks. Repeated motor intervals are not
independent cultures. Viscosity changes, recovery selection, missing early loading
time and oxygen depletion constrain comparison of the assays.

Its proposed accumulation relationship depends on a model of motility in gentle
gradients; no spatial gradient was assayed in those measurements. PMF changes,
stator recruitment, molecular crowding and receptor compression remain candidate
explanations. This source updates the record's inspection note but does not supply
the graph's spatial-migration evidence.

[Figarella et al. 2007](https://doi.org/10.1111/j.1365-2958.2007.05845.x) was acquired
as an original licensed PDF through LBNL Wiley TDM. Selected volume/osmotaxis
Results, Discussion and relevant Methods were read, and original pages 7 and 10
were visually inspected. Other transport/localization figures were not fully
assessed. L. major LmAQP1 was expressed in L. donovani LdBob promastigotes; donor
protein and assay organism must remain distinct. The endpoint is one-hour glucose
capillary accumulation, not a direct swimming-speed measurement. Mutants and vector
controls retain accumulation, and separate volume-recovery measurements do not
prove mediation of that phenotype. The assay alone does not isolate osmotic from
chemical stimulation, so no aquaglyceroporin mechanism is added here.

Leslie full text remained unavailable through the attempted lawful routes; the
Glasgow author repository explicitly reports no full text and a discovered
Citeseer link returned 404. Vaknin 2006 acquisition produced a challenge page;
Harvard download attempts returned 405. These are not article acquisitions and
were not registered as full texts. Existing Leslie and Barros evidence remains
abstract-level context. No challenge was solved, author contacted or paid call made.

## Reference identity and grounding

Both primary bacterial papers explicitly identify K-12 derivatives. The canonical
example uses NCBITaxon:83333 with an AW405 behavioral qualification. Native reviewed
reference entries use the same taxon and proteome UP000000625: Tsr P02942
(551 residues, entry210/sequence2), Tar P07017 (553 residues, entry209/sequence2),
and Trg P05704 (546 residues, entry193/sequence3; locus b1421/JW1417). The original
API responses were checked individually. Exact equivalence to RP437, AW405 or
the expression-plasmid alleles is unverified. Database citations on protein examples
support identity; primary paper citations on the edges support functional roles.

The inspected IPR004090 family includes Tar, Tsr, Trg, Tap and related receptors.
It is broader than each named node. Shared partial domains are not whole-protein
identities. All three nodes remain reviewed label-only relative to the inspected
candidates; no exhaustive absence of a narrower identifier is claimed.

## Validation and provenance

Twelve graph/protein excerpts were verified: nine short edge excerpts against the
original page scans and three protein names against original API fields. Excerpts
are accompanied by explicit page/table and assay notes; none is presented as an
OCR-derived automatic verification. One private check ran before a revised preview
finished and failed its excerpt assertion; the completed preview subsequently
passed. No curated mutation occurred during that check.

The isolated graph, predicate, snippet and protein/taxon audits pass. Broader
repository validation and native final review are required after guarded application.
The selected manifest contains sixteen original objects, all with byte hashes
verified against real library receipts. Each is durable locally with pending Drive
publication, not reported as shared. Failed imports and corrected retries remain
private provenance. Original source rights are retained; licensed files and full
article scans are not committed. This is curator self-review, not independent or
human approval.
