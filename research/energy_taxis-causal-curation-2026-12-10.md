# Energy-taxis causal-graph curation — 2026-12-10

The representative Sp7 graph connects electron-transport-dependent locomotor
control with a Tlp1 receptor contribution modulated by c-di-GMP. Ten nodes and
eleven edges preserve the definition, hierarchy and proposed mapping status.
The graph deliberately leaves the molecular connection from electron transport
to the primary Tlp1 input unspecified. A motor's use of metabolic energy alone
does not establish energy taxis.

## Primary experiments and assay scope

Original PMC main Methods, Results, Discussion and tables were inspected for
[Alexandre et al. 2000](https://doi.org/10.1128/JB.182.21.6042-6048.2000),
[Greer-Phillips et al. 2004](https://doi.org/10.1128/JB.186.19.6595-6604.2004),
[Russell et al. 2013](https://doi.org/10.1128/mBio.00001-13), and
[O'Neal et al. 2017](https://doi.org/10.1128/JB.00020-17). Original selected figures
were also visually inspected: all three 2000 figures; 2004 figures 1, 4, 5 and 6;
2013 figures 2–5; and 2017 figures 2–5. The 2004 root-colonization figure and the
later supplementary originals were not visually inspected. Failed downloads of
2013 supplements returned non-PDF HTML and are excluded from selected evidence.

The 2000 metabolic controls, respiratory inhibitors and transient donor bypass
support electron transport as information for behavior beyond propulsion.
Ascorbate/TMPD produces a temporary response after respiratory inhibition; it
is not a persistent rescue or a complete biochemical dissection. CytN effects
depend on aeration conditions. PHB accumulation and growth phase covary, and
capillary aerotaxis can confound apparent substrate chemotaxis. Redox-state
versus ion-motive-force sensing is not resolved by these experiments. The
metabolic cartoon does not independently verify every depicted reaction.

The 2004 SG323 strain carries an insertion in tlp1. Its residual responses,
baseline swimming and growth controls qualify the receptor contribution.
Swarm diameter includes growth; the fructose result differs from some other
assays. Receptor complementation comes from the later study, not this paper.
Its root results do not establish exclusive chemotactic mediation or universal
host specificity, and no root-colonization edge is added.

The 2013 binding assay uses an MBP fusion containing Tlp1 amino acids 344–660,
including MCP/PilZ regions. Equilibrium dialysis, ligand quantification and
mutants directly support binding in this construct. Its affinity and capacity
are not measurements of intact membrane-receptor occupancy. Wild-type receptor
complementation and binding-variant behavior support a physiological contribution.
Mutants also alter basal speed and reversal bias; abundance and degradation
reported in supplementary descriptions were not independently checked against
the original supplementary images.

Air addition and removal have different responses. Cellular c-di-GMP changes
are dynamic, including an initial increase after air removal; no simple
monotonic oxygen relationship is drawn. Population extracts do not measure
ligand at individual receptors. The main Che-background comparison includes a
retained reversal response in one binding-defective variant. Without the original
supplementary speed controls, no complete Che1/other-pathway split or individual
phosphotransfer chain is certified. Proposed conformational and adaptation
mechanisms remain interpretations. Source inconsistencies in an intracellular
concentration unit, gas-switch wording, significance wording and CheB/CheR
enzyme names are not copied as new claims.

The 2017 global optogenetic interventions and light/vector controls support
modulation of the aerotactic response. Short perturbations do not directly elicit
steady-state speed or reversal responses in the tested assays. Pretreatment,
starting atmosphere and genetic background affect band timing and adaptation;
effects are not a universal positive relation between c-di-GMP and motility.
The pBlue-PDE vector changes basal swimming speed regardless of light, and
other receptors/effectors can contribute. Tlp1 mutants retain taxis and respond
to global second-messenger perturbation. Carbon-source history changes both
metabolism and later behavior; this does not isolate exclusive c-di-GMP mediation.
The proposed metabolic-memory architecture is not an independently measured
biochemical chain.

Band position and image intensity are spatial population readouts, not local
oxygen/ATP measurements or individual trajectories. Temporal responses and
spatial migration are connected by a bounded cross-assay inference. The 2004
and 2013 papers report different directions of mutant band displacement; no
universal direction is assigned. Tracked cell counts and video frames are not
independent biological replicates. Where the 2017 figures/table specify three
biological replicates, that scope is retained. Rich-medium metabolite assays
and minimal-medium behavioral assays do not establish interchangeable absolute
concentrations. The 2017 text also contains inconsistent significance and
pre-equilibration wording; these are not silently harmonized into quantitative
claims.

## Native identity and semantic scope

The original [ENA AY584240 annotation](https://www.ebi.ac.uk/ena/browser/api/text/AY584240)
identifies Sp7 Tlp1, protein AAT76671.1 and UniProt Q64I05. The complete deposited
664-residue translation exactly matches the current
[Q64I05 API sequence](https://rest.uniprot.org/uniprotkb/Q64I05.json).
The entry is unreviewed, version 79/sequence 1, taxon 192, now named
“Cache domain-containing protein,” with locus SIM66_30110. The independently
inspected [UP001277471 proteome](https://rest.uniprot.org/proteomes/UP001277471)
is a reference proteome for ATCC 29145, with assembly GCA_033842335.1. The matching
sequence resolves reference identity; later laboratory stocks and constructs
were not independently sequenced.

Gene-name, locus/literature and protein-accession text searches missed this
entry or returned other products. A strain-filtered chemotaxis-name query also
missed it because of its current protein name. None of those negative or
off-target results was treated as universal absence. The sequence deposit's
direct cross-reference resolved the identity. No unrelated strain homolog was
substituted.

The inspected [IPR009875](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR009875/)
is a PilZ domain shared by different architectures, not the whole Tlp1 receptor.
HAMP, MCPsignal and sCache annotations are also partial. The named protein node
is reviewed label-only; its label does not equate all proteins called Tlp1 across
taxa. Protein-example citations distinguish native identity from primary
functional evidence. The existing species-level Sp7 canonical example remains
qualified by its experimental lineage.

The existing curated mapping for cyclic di-GMP is
[CHEBI:49537](https://www.ebi.ac.uk/chebi/CHEBI:49537). The original ChEBI entity
page was inspected, including its reference formula, neutral charge and conjugate
base CHEBI:58805. The mapping identifies the conventional reference entity; it
does not establish cellular or assay protonation. Context7 did not return ChEBI
API documentation, so this verification used the official entity page.

## Validation and provenance

Fifteen graph/protein excerpts were verified against original article-derived
text or native API fields. Detailed notes provide the experiment and limitations
that short excerpts alone cannot convey. An initial isolated check flagged two
excerpts as too short; revised exact phrases passed the repeated check. The
isolated graph, predicate, snippet and protein/taxon audits pass. Full corpus
validation, regeneration and native review are required after guarded application.

The source manifest records twenty-eight original objects whose hashes match
actual library receipts. All are durable locally and pending Drive publication.
The final empty-query publication attempt also completed with exit 2; an earlier
pending/publishing receipt snapshot remains private provenance. All twenty-eight
completed successful registration commands returned exit 2, with publication still pending.
Pending Drive publication is not described as shared. A provenance
retry corrected an unsupported query parameter while preserving the source and
failed attempt. The ChEBI registration also required a retry: a date-only
modification value was replaced with an unknown timestamp, preserving the reported
date in provenance text and retaining the failed attempt. Original source rights are retained; full articles and figures
are not committed. This is curator self-review, not independent review or human
approval. No paid research, author contact or access-control bypass was used.

The first full QC run on commit 0dbe4a6b1c failed the unapplied-grounding gate
because the new c-di-GMP node omitted that existing curated mapping. The source
was verified before the guarded correction. The private canary now checks for
unapplied curated mappings as well. The failed run remains preserved, and full
QC must pass again on the corrected committed state before native review.
