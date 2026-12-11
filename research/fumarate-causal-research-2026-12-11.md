# Fumarate respiration: native genetics, activity and conditional growth

Target: `traitmech:000196`, `data/traits/metabolism/fumarate_respiration.yaml`. This bounded microbiology assessment preserves the inherited definition, hierarchy and PROPOSED identity status. The existing graph is expanded to eight nodes and eight edges, with three qualified FrdCAB component references. No paid research or delegation was used.

## Scientific evidence and boundaries

[Baughn and Malamy (2003)](https://doi.org/10.1099/mic.0.26247-0) supply the principal native genetic evidence. Separate frdC/frdB deletions in ADB77, a TM4000 derivative, eliminate detectable extract FRD and reverse SDH signals while retaining the malate-dehydrogenase control. Whole-operon rescue restores growth; supplied succinate gives partial rescue. Lower dry mass per consumed glucose supports an energetic contribution, without directly measuring ATP. Table3 distinguishes technical replication from repeated experiments. Table4 does not show dispersion. The abstract swaps the A/B cofactor assignments; Figure1/body and the deposited sequence distinguish flavoprotein A, iron-sulfur B and cytochrome C. Table5 also disagrees with the body about the m7 insertion. The retained CBORG publisher-text extraction includes Methods, Tables1–5 and both figure captions. Native publisher retrieval failed, and the figure images were not assessed. Host and virulence interpretations are outside this graph.

[Ito et al. (2020)](https://doi.org/10.1128/mBio.03238-19) establish native NQR and NDH2 contributions to membrane NADH oxidation and menadione reduction through deletion and complementation. The double deletion impairs rich-medium growth, with substantial growth rescue after ndh2 restoration. Menadione is an analog; these assays do not directly trace native quinol transfer or measure ion pumping. Figure6 is a pathway model, and the NUO electron donor remains unresolved. All six main figures were inspected. Figure1 and Methods give different NQR locus ranges. Supplementary TableS3 clarifies ADB77-derived and thyA-restored strain backgrounds; TableS4 was read as a primer inventory, without complete-construct verification. The raw growth/host spreadsheets and host supplementary image were not assessed. Host competition does not become a fumarate-specific causal edge.

[Butler et al. (2023)](https://doi.org/10.1128/JB.00389-22) connect whole-frd deletion/restoration to membrane fumarate-dependent NADH oxidation in Figure3A. The deletion retains signal, and restoration exceeds wild type; residual signal is not proof of an alternative fumarate reductase. Figure1 shows conditional growth under low oxygen. Menaquinone measurements identify pool composition rather than electron flux. All five main figures were inspected; Figure5 is a model. Methods point to Figure3C for a chromatogram actually shown in Figure2C. Cyd expression, tagged-protein, oxygen-activity and heme measurements remain separate from the terminal fumarate mechanism. The supplementary package and article-linked PDF did not yield valid native assets; those bodies are excluded. Neither this study nor Ito provides a direct product or ATP balance for the graph's terminal reaction assignment.

## Identity and graph decisions

Active GO:0000104 represents the reversible oxidoreductase capability, with the graph explicitly following fumarate reduction. GO:0003954 represents upstream NADH dehydrogenase activity. CHEBI:29806 and CHEBI:30031 identify fumarate(2-) and succinate(2-); these identities do not specify all solution protonation states or a complete physiological reaction balance. The checked GO:0045283 complex definition specifies four A/B/C/D subunits, so the three-subunit FrdCAB module retains a reviewed contextual label rather than an exact mapping.

Native AY174185.1 names TM4000 and cites PMID12777495. All three complete CDS translations match the corresponding paper-linked UniProt sequences and the NCTC9343 reference-proteome entries:

| Study gene | Paper-linked entry | Reference entry | Current reference locus | Length |
|---|---|---|---|---:|
| frdA | Q7X479 | Q5L7E6 | BF9343_4225 | 647 |
| frdB | Q7X478 | Q5L7E5 | BF9343_4226 | 251 |
| frdC | Q7X480 | Q5L7E7 | BF9343_4224 | 230 |

The reference entries remain unreviewed, with UP000006731 and PE3/PE3/PE4. They lack native gene symbols, so no `gene_symbol` is invented. Their sequence equivalence resolves the component-identity gap without changing NCTC9343 into the experimental strain. The species-level canonical example is retained. Historical audit notes are preserved and qualified by the new resolution.

The graph separates acceptor use, terminal activity, upstream supply, Frd-dependent growth and partial succinate rescue. The rescued mutant growth has its own endpoint with no edge conferring fumarate respiration. Product identity is a biochemical assignment, not a newly quantified product balance. An open discussion retains the unresolved physiological quinol transfer, whole-complex identity/architecture, ion coupling and direct ATP measurements.

## Provenance and validation scope

The accompanying source manifest records twelve selected source objects and eleven short verified graph excerpts. Native originals, processed CBORG output, unchanged Europe PMC ZIPs and task-created figure bundles are distinguished. The library objects and receipts are verified separately; durable local ingestion with pending publication is not reported as verified Drive sharing.

Closed-schema and graph checks, native sequence verification, guarded writing, append-only repository history, maintained regeneration, exact-commit QC and a separate structured author review accompany the change. The source-linked assessment does not claim independent review, raw-data or image-integrity analysis, exhaustive bibliography coverage, or comprehensive revalidation of inherited record-level evidence.
