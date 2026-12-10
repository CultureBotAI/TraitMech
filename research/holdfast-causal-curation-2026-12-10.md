# Representative holdfast cell anchoring

The replacement graph separates HfaB-dependent HfaA/HfaD localization, anchoring
of the adhesive matrix to the cell, and attachment of that cell to an external
surface. Eleven nodes and ten edges replace the biofilm-to-holdfast sketch.
The graph identifier and historical discussion anchors are preserved. A new
discussion records unresolved linkage chemistry, sequence/strain matches and
upstream synthesis/export steps.

## Experimental support and limits

[Hardy et al. 2010](https://doi.org/10.1111/j.1365-2958.2010.07106.x) supports
HfaABD-dependent anchoring in CB15 through nonpolar deletion and complementation,
lectin imaging, adherence assays and protein localization. Main scientific text,
Tables1–4 and figure captions were inspected in the original PMC author manuscript;
Figures1 and10 were also inspected visually. Partial adherence defects are
distinguished from complete loss. In the hfaB mutant, induced tagged HfaA/HfaD
accumulated in the periplasm rather than the outer membrane. Native-expression
signals were undetectable, possibly because of degradation. These observations
support localization/stability dependence; they do not demonstrate a purified
secretion pore. The double hfaA hfaD mutant is less affected than hfaB, leaving an
additional HfaB function unresolved. Self-association observations do not establish
an HfaA–HfaD heteropolymer: significant direct interaction was not detected by the
reported co-immunoprecipitation assay. HfaC is not added as an essential anchor.

[Chepkwony et al. 2022](https://doi.org/10.1128/jb.00273-22) supports a
context-dependent HfaE contribution in C. crescentus and Hirschia baltica. Main
scientific text and captions1–8 were inspected in original PMC HTML, and
Figures2/3/5 visually. Deletion and in-trans rescue distinguish anchoring from
material production: washed mutant cells leave their adhesive holdfasts on glass.
Planktonic rosettes are comparatively preserved, and longer incubation improves
H. baltica attachment. These findings do not justify an all-condition necessity.
HfaE localization depends on HfaABD and HfsDAB, while it does not require HfsG;
this does not establish direct HfaB transport of HfaE. Heat/SDS-resistant material
is suggestive of aggregation, not proof of amyloid architecture or native complex
stoichiometry. The protein–polysaccharide linkage remains unresolved.

The output edge represents the cell-associated state of existing matrix, not
polysaccharide synthesis. The matrix-to-trait edge is an explicit morphological
interpretation; the surface-attachment edge describes participation under tested
conditions. Neither shed matrix alone nor biofilm formation is treated as the
cause of the complete cellular holdfast phenotype.

## Native identities and semantic grounding

The native CB15 query and direct UniProt responses identify HfaA P27342
(reviewed entry105/sequence3, CC_2628) and HfaB P27343 (reviewed entry128/sequence2,
CC_2629), taxon190650 and proteome UP000001816. The HfaB recommended name retains
an older putative transcription-activator annotation. It is retained as native
metadata; its regulatory interpretation is not adopted as causal evidence.
References to CB2, CB15 and tagged experimental constructs are distinguished.
These accessions do not independently sequence experimental stocks.

InterPro IPR049851, IPR049861 and IPR049860 identify the HfaA, HfaB and HfaD
families. IPR059261 identifies a DUF8217 domain and is not an exact identity for
whole HfaE, which remains reviewed label-only. Q45977 HfaD has a current
303-residue sequence with initiation/frameshift cautions, whereas the 2010 text
discusses 415-residue HfaD. CC_2639 entry Q9A530 is unreviewed and has a different
length from the 2022 alignment. The unavailable strain supplement also limits
exact stock matching. HfaD/HfaE experimental accession examples are deferred.

GO0060187 and GO0009279 identify the cell pole and outer membrane. Ontology
responses establish identity, not causality. Broad Biolink effects preserve the
HfaB localization dependence without applying process-only regulation semantics
to a protein input. Protein-family nodes remain taxon-agnostic.

## Acquisition, preservation and review scope

Library catalog/get, CBORG Valency/Tavily/Context7 and web discovery were used.
Tavily returned an abstract, not full text. Europe PMC requests timed out or
returned HTTP500; selected public PMC HTML succeeded independently. A 2019
challenge response and the HTML response to the 2022 supplement URL were retained
as failed acquisitions and excluded from evidence. No access-control bypass,
author contact or paid research job was used.

The source manifest records eighteen original object hashes and publication
receipts, including five inspected figure images, native identity responses and
two reused identity/predicate sources. All eighteen are durable library imports
with Drive publication pending; none is reported shared. Original rights and
acquisition times are preserved. No supplements, raw datasets, unlisted figures
or videos were independently analyzed. The exact 2022 strain table was not read.

The guarded writer and per-record event preserve definition, hierarchy,
canonical examples and legacy record-level evidence. In particular, the 2019
composition evidence is not re-adjudicated by this graph update. Focused graph,
predicate, snippet, protein and grounding checks passed after correcting one
initially short excerpt. Generated products and full repository QC accompany
the source commit; the final native scientific self-review records their actual
outcomes. Structural validation does not establish review of the remaining corpus.
