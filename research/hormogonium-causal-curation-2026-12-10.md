# Sigma-factor control of hormogonium morphology and locomotion

This curation adds a representative six-node, seven-edge graph to
`traitmech:000651`, hormogonium formation. The trait remains `PROPOSED`.
Its definition, hierarchy and original record evidence are unchanged.
The graph distinguishes morphological differentiation from movement and
records transcript dependence without claiming direct promoter binding.

## Primary experiments

[Gonzalez et al. 2019](https://doi.org/10.1128/mSphere.00231-19) compare
wild-type Nostoc punctiforme ATCC 29133/PCC 73102 with targeted sigma-factor
deletions. Figure 1B and Figure S1 support a contribution of SigJ and SigC
to the normal morphological program after sucralose removal in nitrogen-free
AA/4 medium. Their mutants retain larger cells and more attached heterocysts
than the differentiated wild type. Pre-induction size differences and rare
elongated sigC cells limit a uniquely stage-specific interpretation.
The data do not establish absolute absence of every cell division.

The sigF deletion retains morphological differentiation while losing
motility. Figure 1A supplies deletion and trans-complementation evidence
for colony spreading, with rescue below wild-type levels. That assay does
not separately quantify morphological rescue. Individual-filament movement
is also reported in the paper, but its movie was not independently inspected.
The graph therefore retains a SigF locomotion branch without making movement
necessary for the morphology trait.

Figures 3A and S3 compare time-resolved RNA-seq and RT-qPCR. SigJ deletion
prevents normal induction of sigC and sigF transcripts; SigC deletion
prevents the normal sigJ transcript increase. Many SigJ-dependent genes
can nevertheless be induced in the sigC deletion. The feedback edge thus
concerns transcript induction rather than a requirement for all SigJ activity.
These perturbations support regulatory dependence in an altered developmental
state. Motifs, regulon membership and transcript abundance do not independently
prove direct recognition, protein abundance, protein contacts or the proposed
posttranscriptional activation mechanism.

## Exact references and exemplar

Table S1A/B links the experimental names to exact loci. The native UniProt
search response and live accession audit verified:

| Study regulator | Locus | Reference | Entry / sequence version |
|---|---|---|---|
| SigC | Npun_F0996 | [B2IV51](https://www.uniprot.org/uniprotkb/B2IV51/entry) | 97 / 1 |
| SigJ | Npun_R1337 | [B2IYG2](https://www.uniprot.org/uniprotkb/B2IYG2/entry) | 96 / 1 |
| SigF | Npun_F4811 | [B2IZ53](https://www.uniprot.org/uniprotkb/B2IZ53/entry) | 90 / 1 |

All three are unreviewed reference entries in proteome UP000001191 and
taxon 63737, with concordant ATCC 29133/PCC 73102 culture aliases. Their
sequences have 416, 261 and 269 residues, respectively. The generic nodes
remain explicitly label-only because the inspected broad sigma-factor and
domain annotations do not establish exact identities for the three distinct
developmental regulators. Instance accessions are stored as protein examples.
Automated sigma-28/FliA/WhiG labels do not imply flagellar motility here.

The new canonical example is the wild-type culture's induced filament stage,
supported by Table S1A and Figure 1B/S1A. UCD153 is a reduced-motility laboratory
derivative used in the transposon screen; it is not silently substituted for
the targeted-deletion background or the natural exemplar. Native reference
identity is not independent sequencing of the experimental stock.

Main Methods name the sigF deletion plasmid pKDDR413, while Table S1 names
pDDR422. This unresolved construct-name discrepancy is retained. The table,
primers and native record agree on Npun_F4811, so the discrepancy does not
justify choosing a different locus or asserting an exact plasmid identity.

## Evidence scope and provenance

All main scientific text, Methods and figure/supplement captions were read.
Original Figures 1 and 3 were visually inspected, as were the complete
single-page Figures S1 and S3 and all three Table S1 pages. Raw expression
and motif spreadsheets, the movie and unlisted figure images were not
independently analyzed. Figure S1 reports three biological replicates, SD
and between-strain tests; no new measurements or statistical tests were made.

Valency, Tavily extraction and web search supplied discovery and source
cross-checks. Context7 supplied PDF-rendering API documentation, not biological
evidence. Later HrmX, Cappable-seq, septal-junction and cell-shape studies remain
leads for additional branches; no uninspected mechanism is copied from their
abstracts or a review. This graph is a bounded representative mechanism,
not a complete developmental pathway or a universal cyanobacterial rule.

The shared library was checked before acquisition. A pinned diagnostic
identified an active Drive transfer; failed lookups were retained. PMC
supplement links returned a download-preparation page. The original PDFs
were obtained from the official public PMC Cloud Service and matched its
advertised checksums. The initial figure downloads also match those checksums;
their recorded acquisition times use the original file-write timestamps.
No challenge, credential, deployment pin or transfer lock was bypassed.

The [source manifest](hormogonium-causal-sources-2026-12-10.json) records eight
verified originals and literal library receipts. All eight imports are durable;
the captured publication attempts remain pending. Four initial artifact
registrations used unsupported provenance parameter names and failed; those
attempts are preserved separately from the successful corrected imports.
Originals, rendering intermediates and receipts remain in durable private
staging. No paid research or author contact was used.
