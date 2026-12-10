# Twitching motility: exposure, attachment and productive retraction

Target: `traitmech:000061`, `data/traits/morphology/twitching_motility.yaml`.
The graph is revised using the primary PAO1 sources also used for the adjacent
type IV pilus record. Definition, mapping status, record-level evidence and the
older species-level canonical example remain context. No paid research call
was launched; the existing Falcon report was inspected as a source-discovery
input, not primary evidence.

## Supported changes

The former graph called GO:0043107 pilus assembly. Live QuickGO instead identifies
that term as type IV pilus-dependent motility. It is now attached to the observed
surface-translocation process. Extension, retraction, surface exposure and
attachment remain separate named processes without forced exact ontology matches.
The mere presence of a pilus is no longer a direct sufficient-cause edge to the
motility trait.

PilA, PilB and PilT use the same live-verified PAO1 accessions and narrow primary
support documented in the paired pilus research note: P04739, P22608 and P24559.
Bertrand et al. 2010 supplies the PAO1 ATCC 15692 genetic/strain anchor. Talà et al.
2019 supplies label-free imaging, deletion/complementation controls, attachment
and retraction timing and displacement measurements. The model includes exposed
filament → attachment → contact-associated retraction → surface displacement.
An exposed pilus is available for attachment; it is not guaranteed to attach.
Retraction contributes to displacement when mechanically coupled to the substrate.
PilU effects remain load dependent. Glass imaging in liquid is distinct from
free swimming and from higher-friction agarose configurations.

[Guo et al. 2024](https://doi.org/10.1038/s41467-024-53638-y) supplies the
structural branch. Its Results explicitly identify the PAO1 background. Main
Results, relevant Methods, Figures 1–4 captions, Figure 3 image and Discussion
limitations were inspected. Cryo-ET maps and subtomogram averages are combined
with experimentally solved component structures and fitted AlphaFold models.
The PilQ secretin and PilM/N/O/P alignment subcomplex are represented as parts
of the envelope-spanning protein machine, with protein-complex node types.
Their identities remain reviewed label-only rather than being equated with a
cellular compartment, a single subunit or a broad secretin family.

The machinery-to-exposure edge represents the imaged central channel through
which a pilus exits the outer membrane. It does not assert transit kinetics or
necessity of every component from a static image. The PilMNOP component assignment
is an integrative structural conclusion; it is not presented as direct atomic
resolution of every interface. The paper's PilC trimer fit and probable motor
identity remain model-dependent. Its proposed PilY1 gate-keeping mechanism is
not asserted as an experimentally resolved dynamic sequence. PilY1 deletion
changes the density map, but the detailed contact and gate cycle interpretations
remain distinct from that perturbation observation. No new motor stoichiometry,
mechanical-force value or universal speed is imported.

The final phenotype edge uses direct pilus/cell displacement observations from
Talà. A static structural reconstruction, piliation phenotype or colony growth
zone is insufficient by itself to establish twitching. The earlier review-only
PilQ necessity claim is replaced by a bounded structural-route description;
no primary PilQ/pilT double-mutant result is claimed from a review quotation.

## Scope and verification

Directional chemotaxis, molecular contact sensing, direct ATPase coupling and
other microbial lineages remain separate work. Existing broad record-level
annotations are not silently promoted by this graph review. In particular,
record-level evidence[1] for Harshey 2003 has no snippet. The isolated check
identifies this unchanged warning by its exact locator, defect and reference;
new graph/protein snippet defects remain disallowed. The warning is retained
as a limitation, not erased or counted as graph completion.

The initial target and research inputs were captured through the native review
inspection command. The guarded mutator defaults to dry-run. All fourteen new
graph/protein excerpts match the acquired source text, and focused schema,
graph, domain and protein-coverage checks are recorded before applying changes.
Original PMC HTML and the inspected Figure 3 are registered through the
literature CLI with their actual CC-BY-NC-ND-4.0 license; derived reading text
is not represented as an original source. Latest publication receipts are
recorded in the paired source manifest. Raw cryo-ET maps and movies were not
independently reanalyzed. Final native product and full QC outcomes belong in
the structured review after they complete.
