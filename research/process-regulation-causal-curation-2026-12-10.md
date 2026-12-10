# Correcting process-regulation identifiers in reviewed microbial graphs

This bounded follow-up corrects 35 predicate identifiers in 16 previously
reviewed records. The selected edges connect a protein, chemical, condition
or state to a process, or connect a process to a phosphorylation state. They
were grounded to RO process-regulation terms even though one endpoint was
not a process. The original biological claims, node identities, directional
labels, descriptions, evidence excerpts and experimental limitations are
preserved. Previous scientific reviews remain immutable historical records.

The official OLS object-property responses for RO:0002211, RO:0002212 and
RO:0002213 establish the process-to-process meaning. RO:0002304 was also
examined but was not used: its returned definitions include a necessity
formulation that should not be imposed on conditional or nonessential effects.
The repository mapping table currently permits all node types for the three
regulation identifiers, so its successful audit did not detect this mismatch.

The replacements were selected from the claim represented by each edge,
using the repository-pinned Biolink model and the official documentation:

- [affects](https://biolink.github.io/biolink-model/affects/) represents changes
  in an existing reaction, signaling pool or migratory behavior. Examples
  include altered phosphorylation output, changes in second-messenger
  abundance and changes in the direction of active migration.
- [affects likelihood of](https://biolink.github.io/biolink-model/affects_likelihood_of/)
  represents effects on a subsequent event, such as motor switching, granule
  biogenesis or pressure-induced vesicle collapse. The identifier is causal,
  not a statistical-association substitute. It adds no universal threshold,
  deterministic necessity or direct molecular sensor to the original claims.
- [regulates](https://biolink.github.io/biolink-model/regulates/) represents the
  evolved flagellar C-ring switch control of rotation direction. Its meaning
  permits the physical complex as subject. It is not applied indiscriminately
  to environmental perturbations.

The Biolink identifiers are broader than positive or negative effect labels.
Polarity and conditional direction therefore remain in the unchanged
human-readable predicates, descriptions and evidence. The identifiers alone
do not encode every qualifier. The accompanying decision manifest records
each edge and its rationale; no exact synonym equivalence is claimed.

Phosphorylation state remains distinct from a phosphorylation process. In
the represented assays the reaction affects the state of an existing protein
pool. The broader relation does not turn radiolabeled output into a measured
native occupancy, or resolve competition, transfer, kinase turnover and
phosphatase mechanisms that the primary experiments leave uncertain.
Likewise, the buoyancy edge retains its transcriptional-reporter limitation,
and the ferrosome edge retains its conditional iron-resupply time-course
scope. These predicates do not strengthen those existing claims.

A private canary checks both endpoints of every remaining RO regulation edge
in the previously reviewed cohort. It also runs maintained graph, protein and
predicate audits and verifies that all chosen Biolink identifiers exist in the
pinned model. The correction preserves all other semantic fields except one
appended curation event per target. Generated products and repository history
are regenerated through maintained commands before publication.

The source manifest records original ontology/documentation bytes and actual
library receipts. Initial Biolink imports failed before durable receipts;
the provenance validator passed and the library status check succeeded. A
retry with filesystem access to the configured store produced a durable
canary import. Failed attempts are retained in private provenance. Source
publication status is taken from receipts, not inferred from an attempted
command or enabled schedule.

This is a curator self-review of representation and provenance, not a second
independent assessment of every primary experiment. Prior source-based reviews
are linked for their exact historical revisions. Neither this bounded repair
nor its validation establishes completion of the remaining corpus.
