# Capsule binding and surface organization

The graph update represents a bounded group 1 capsule mechanism. Direct Wzi
binding, organization of cell-associated polymer, the physical capsule layer
and the morphology trait are separate entities. The previous graph combined
disconnected synthesis/export steps with protection outcomes and attributed
the Wzc phosphorylation cycle to Wzb alone. Those claims are replaced with
primary-supported relations and an explicit discussion of the remaining work.
Definition, hierarchy, canonical example and legacy record-level evidence are
preserved outside this mechanism review.

## Evidence and scope

[Rahn et al. 2003](https://doi.org/10.1128/JB.185.19.5882-5890.2003)
supports native Wzi localization and a contribution to coherent surface-layer
assembly in E. coli B44/E69. Disruption and rescue, ferritin microscopy, and
cell-associated versus released polysaccharide measurements distinguish
organization from synthesis. Quantitative complementation is incomplete under
the reported glucose conditions. Mutants retain polymer production; loss of
signal from washed cells is not evidence that synthesis has stopped.

[Bushell et al. 2013](https://doi.org/10.1016/j.str.2013.03.010)
supports direct binding of B44 Wzi to the K30/K20 polymer. Loop-variant binding
results align with the complementation phenotype in K. pneumoniae 889/50.
Polymer heterogeneity limits affinity quantification, and low-expression helix
variants are not clean binding-site tests. The proposed nucleation template,
precise contacts, stoichiometry and continuing anchor requirement remain models.
Wzi's closed barrel is not treated as a polymer export channel.

[Singh et al. 2022](https://doi.org/10.1128/spectrum.01517-21)
limits transfer of that mechanism: in B5055 O1:K2, the Wzi phenotype is weaker
than the WaaL/O-antigen phenotype. The graph does not make Wzi the sole or
dominant anchor in every capsule. O-antigen-mediated retention deserves a
separate grounded mechanism; the forces and an alternative direct-ligation
model remain unresolved. Host-outcome claims are excluded from this update.
The Figure 4C plotted growth ratios and the corresponding text use inconsistent
growth descriptions; no serum or blood-survival inference is adopted here.

[Dong et al. 2006](https://doi.org/10.1038/nature05267) was inspected as Wza
structural context. Its proposed gating and polymer-flux interpretations are
not encoded as demonstrated transport. Other capsule pathways, upstream
synthesis/export and host outcomes remain outside this representative graph.

All four papers' main scientific text and captions were read, together with
their main tables where present. Six original figure images were inspected:
Bushell 2/3, Rahn 4/5 and Singh 3/4. Supplements, raw datasets and other figure
images were not independently analyzed. Strain, expression-host and construct
identities are distinguished; no experimental-stock resequencing is claimed.

## Exact protein provenance and the validation change

Native UniProt Q8GNN6 is an unreviewed B44-linked sequence, entry version 79 and
sequence version 1, with source AAN52285.1/AF503612, protein-level evidence and
experimental PDB structure 2YNK linked to the Bushell primary citation. It has
no proteome identifier. The reviewed family-search candidate Q48449 belongs
to Chedid; A2V7T1 matches 889/50 but lacks the required structure/proteome route.
Neither substitutes for the exact B44 reference. The native deposited-chain
range and the paper's ordered-residue numbering are reported separately.

The prior blanket requirement for a proteome on every unreviewed example
excluded this experimentally characterized entry. The
[UniProt Consortium's policy](https://doi.org/10.1093/nar/gkae1010) explicitly
allows retained entries with significant functional information, including
structures. Only that policy paragraph and publication identity were inspected
in this additional paper; it is not capsule-mechanism evidence.

The optional `experimental_structure` field provides a narrow alternative.
Static checks require a PDB identifier, positive entry/sequence versions and
complete primary DOI/PMID evidence. Native checks require protein-level
evidence and the same experimental PDB identifier linked to the same primary
citation. Predicted models, unrelated structures/citations, stale versions and
missing proof fail. Existing accession, taxon, status and proteome checks remain.
Scientific review still determines the actual mechanistic support.

The maintained audit can migrate old clean report rows without inventing
structure proof. New declarations or primary-reference changes invalidate
reuse, and offline checks revalidate the saved proof, including repeated uses.
The guarded writer and closed schema continue to reject unknown or malformed
fields. Focused tests cover these boundaries; final source and review records
record the completed repository checks.

## Acquisition and remaining limits

Valency and web searches supplied leads; Tavily extraction failed for the two
initial Wzi pages. The existing provider report was used only as a partial
discovery input. Context7 UniProt API documentation informed native lookups.
The configured literature CLI was checked before acquiring public originals,
and selected originals were registered with exact hashes and acquisition times.
The accompanying JSON manifest records actual publication receipts. A pending
receipt is not a shared source; a running publication has no inferred exit code.
Two ChEBI registrations failed because an unsupported provenance parameter name
was supplied. Their receipts are preserved; the corrected attempt uses the
permitted public query descriptor.

The first private canary exposed the missing-proteome error and an unchanged
record-level missing-snippet warning. The provenance route resolves the former;
the legacy warning remains visible and no new snippet finding is suppressed.
No paid research call, author contact or access-control bypass was used.
This is curator self-review, not independent review or whole-corpus completion.
